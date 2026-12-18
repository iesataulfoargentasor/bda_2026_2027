---
title: "3.5 Diagnóstico y mantenimiento de HDFS"
tags:
  - Big Data
  - BDA
  - RA3
---

# 3.5 Diagnóstico y mantenimiento de HDFS

Retomad la terminal del [3.3](checksums.md). Debéis tener `aprobado.csv`, `candidato.csv` y `cierre.sha256` en el directorio temporal. Vamos a contrastar una predicción: **¿pueden los dos ficheros estar sanos en HDFS y dar totales distintos?**

## 1. Comprobad el entorno

```bash
pwd
ls aprobado.csv candidato.csv cierre.sha256
hdfs getconf -confKey fs.defaultFS
hdfs getconf -confKey dfs.replication
hdfs getconf -confKey dfs.blocksize
hdfs getconf -confKey dfs.bytes-per-checksum
hdfs getconf -confKey dfs.checksum.type
hdfs dfsadmin -report
```

El [config.env del aula](../assets/practicas/hotel-hadoop/config.env) fija `hdfs://namenode:8020` y replicación **1**. Confirmad **un DataNode vivo** y espacio disponible. Si aparece `file:///`, falta el montaje o no hay nodos vivos, deteneos y revisad el [arranque de 2.2](../ut2/ecosistema.md). Los valores de configuración son referencias para las nuevas escrituras. Consultad cada fichero para saber qué se hizo realmente.

## 2. Dejad dos versiones separadas

```bash
R="/user/$(id -un)/$(basename "$T")"
echo "$R"
hdfs dfs -mkdir -p "$R"
hdfs dfs -put aprobado.csv candidato.csv "$R/"
hdfs dfs -ls "$R"
hdfs fsck "$R" -files -blocks -locations
for f in aprobado.csv candidato.csv; do
  hdfs dfs -checksum "$R/$f"
done
```

Guardad la ruta que imprime `echo`. Cada CSV de aula cabe en un bloque. Buscad el identificador de cada bloque, el número de ubicaciones y el DataNode. Dos bloques con identificadores diferentes solo indican que son bloques distintos. Incluso dos subidas idénticas podrían recibir identificadores diferentes.

!!! info "Leed la salida completa"
    `fsck` consulta el estado de los bloques conocido por el NameNode. Revisad también los contadores de réplicas insuficientes. El resumen `HEALTHY` puede coexistir con menos copias de las solicitadas. Tampoco equivale a releer todos los bytes.

## 3. Verificad de extremo a extremo

```bash
for v in aprobado candidato; do
  mkdir "$v" || break
  hdfs dfs -get "$R/$v.csv" "$v/aprobado.csv" || break
  if (cd "$v" && sha256sum -c ../cierre.sha256); then
    echo "$v coincide con Finanzas"
  else
    echo "$v queda en revisión"
  fi
done
diff -u aprobado/aprobado.csv candidato/aprobado.csv
```

Cada descarga usa el nombre que figura en el manifiesto, dentro de una carpeta distinta. **Esperamos un fallo de comparación para el candidato**. Si falla la descarga, investigad primero la lectura. Si falla la comprobación, verificad que el manifiesto existe y leed el mensaje exacto.

| Prueba | Aprobado | Candidato |
| --- | --- | --- |
| Lectura HDFS ordinaria | Debe terminar | También debe terminar |
| SHA-256 frente al cierre | Coincide | Difiere |
| Noches | 62 | 68 |

Habéis escrito dos versiones válidas para HDFS. El cambio ocurrió **antes de la subida**. Sería incorrecto documentar el resultado como corrupción física de un bloque.

## 4. Observad una réplica pendiente

Solo en el Docker del aula y sobre el candidato recién creado, pedid temporalmente dos réplicas. Evitad la opción `-w` porque con un solo DataNode la espera podría no terminar.

```bash
hdfs dfs -setrep 2 "$R/candidato.csv"
hdfs fsck "$R/candidato.csv" -files -blocks -locations
hdfs dfs -cat "$R/candidato.csv" > lectura.csv
sha256sum lectura.csv candidato.csv
hdfs dfs -setrep 1 "$R/candidato.csv"
hdfs fsck "$R/candidato.csv" -files -blocks -locations
```

Comparad objetivo y ubicaciones. Podéis leer con una copia aunque falte otra. Si interrumpís el ensayo, volved a ejecutar la orden que restablece el factor 1. Conservad las rutas para [el ensayo de restauración](migracion.md).

## 5. Preparad el parte de mantenimiento

| Señal | Primera acción | Cómo cerrar la incidencia |
| --- | --- | --- |
| Menos copias que las solicitadas | Revisar nodos, capacidad y distribución. | Confirmar ubicaciones suficientes y lectura. |
| Lectura con error de checksum | Conservar el aviso y localizar el bloque y las alternativas sanas. | Verificar copia recuperada y redundancia. |
| Lectura correcta, huella distinta | Aislar el lote y contrastar el manifiesto y la versión. | Restaurar en otra ruta, comparar y conciliar. |
| Huella correcta, total incorrecto | Revisar el origen, los filtros y las uniones. | Recalcular y obtener conformidad de Finanzas. |

No editéis los ficheros internos del DataNode ni desactivéis las comprobaciones para conseguir una lectura. [Manual de administración de HDFS](https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HDFSCommands.html).
