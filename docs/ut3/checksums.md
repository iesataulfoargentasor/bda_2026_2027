---
title: "3.3 Sumas de verificación"
tags:
  - Big Data
  - BDA
  - RA3
---

# 3.3 Sumas de verificación

Dos ficheros pueden ocupar lo mismo y contar historias distintas. En el cierre basta con sustituir el carácter `3` por `9`. Para detectar cambios aplicamos una función a una secuencia de bytes y guardamos su resultado como referencia. Al leer, repetimos el cálculo con el mismo algoritmo.

## Un ejemplo que podéis hacer a mano

Imaginad una suma de juguete que conserva solo las dos últimas cifras del total. Para los valores 10, 20 y 35 obtenéis 65. Si el último cambia a 36 obtenéis 66. ¿Qué ocurre si pasan a ser 11, 19 y 35?

??? success "Colisión"
    El resultado vuelve a ser 65. Entradas distintas pueden dar la misma suma. Esta función también ignora el orden. Un CRC utiliza operaciones binarias con un polinomio y detecta muchos patrones de error que esta suma deja pasar.

## ¿Qué compara Hadoop?

| Nivel | Qué se calcula | Cuándo resulta útil |
| --- | --- | --- |
| Fragmento de un bloque | CRC32 o CRC32C, ambos de 32 bits, con polinomios diferentes. | Durante una lectura verificada, para detectar daños accidentales. |
| Fichero en HDFS | `hdfs dfs -checksum` solicita al sistema una suma del fichero. | Para comparar ficheros con algoritmos y parámetros compatibles. |
| Contenido de extremo a extremo | SHA-256 de todos los bytes, calculado por vosotros. | Para comparar el original y la descarga incluso si cambia la distribución en bloques. |

En HDFS podéis encontrar una etiqueta como `MD5-of-…MD5-of-512CRC32C`. El modo clásico combina resúmenes derivados de los CRC de los bloques. Cambiar las fronteras de bloque puede alterar el resultado. Algunas versiones admiten CRC compuestos. Copiad **algoritmo y valor** y evitad comparar esa salida directamente con `md5sum` o `sha256sum`.

En un DataNode, una réplica tiene su fichero de datos `blk_…` y un compañero `.meta` con cabecera y sumas de fragmentos. El fichero oculto `.reservas.csv.crc` que podéis obtener con `-get -crc` pertenece al sistema local de Hadoop. El [apartado 2.3](../ut2/hdfs.md) os enseña a verlo.

## Laboratorio · Dos versiones del cierre

Descargad [preparar_ut3.sh](../assets/practicas/hotel-hadoop/preparar_ut3.sh) junto a `compose.yaml`. Ejecutadlo con Bash desde esa carpeta (en Windows podéis usar Git Bash o WSL con Docker). El script comprueba si el usuario de Hadoop puede escribir en los volúmenes de datos. Al iniciar por primera vez, inicializa el NameNode únicamente si ambos volúmenes están vacíos. Conserva los metadatos en los siguientes arranques. Solo ajusta el propietario de un volumen vacío si hace falta y arranca los servicios. Si encuentra datos sin permiso de escritura, se detiene. Conservad el volumen y revisad los permisos con el docente. Evitad formatearlo. Una vez iniciado, verificad con `docker compose ps` que los cuatro servicios siguen activos.

Desde la carpeta del [entorno de 2.2](../ut2/ecosistema.md) ejecutad en el **equipo anfitrión**:

```bash
bash preparar_ut3.sh
docker compose exec namenode bash
```

A partir de aquí trabajáis **dentro del contenedor**. Aunque hayáis entrado en `namenode`, las órdenes de consola actúan como cliente. Mantened la sesión para [3.5](mantenimiento.md). Si la cerráis, repetid este bloque para crear un espacio nuevo.

```bash
T=$(mktemp -d /tmp/ut3.XXXXXXXX) || exit 1
cd "$T" || exit 1
cp /practicas/reservas.csv aprobado.csv
sha256sum aprobado.csv > cierre.sha256
sed 's/^1,Laredo,web,3,/1,Laredo,web,9,/' aprobado.csv > candidato.csv
wc -c aprobado.csv candidato.csv
sha256sum aprobado.csv candidato.csv
diff -u aprobado.csv candidato.csv
```

`diff` devuelve 1 cuando encuentra diferencias. Esperad una sola fila modificada, igual número de bytes y dos huellas distintas. Si la primera fila no coincide con la del [3.1](calidad.md), revisad qué CSV habéis montado.

```bash
for f in aprobado.csv candidato.csv; do
  awk -F, 'NR>1 {n+=$4; if ($2=="Laredo") l+=$4}
    END {print FILENAME, NR-1, "reservas", n, "noches", l, "en Laredo"}' "$f"
done
sha256sum -c cierre.sha256
```

El manifiesto contiene el nombre `aprobado.csv`. La última orden verifica solo ese nombre en el directorio actual. ¿Cómo comprobaríais una descarga sin sobrescribir el original? En [3.5](mantenimiento.md) lo haréis en directorios separados.

!!! warning "¿Quién protege la referencia?"
    En clase partimos de una copia de confianza. En producción, Finanzas debe custodiar la huella y la versión en un registro independiente con permisos restringidos o firmar el manifiesto. Quien pueda sustituir a la vez fichero y referencia podría hacer pasar una versión falsa. Un CRC está pensado para detectar errores accidentales.

[Guía de comandos del sistema de ficheros de Hadoop](https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-common/FileSystemShell.html) · [Seguid el recorrido de una escritura](servidor.md)
