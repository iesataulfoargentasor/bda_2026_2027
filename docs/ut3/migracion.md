---
title: "3.6 Migración y recuperación con DistCp"
tags:
  - Big Data
  - BDA
  - RA3
---

# 3.6 Migración y recuperación con DistCp

El grupo hotelero quiere conservar los registros de cada cierre en otro clúster. La recepción sigue trabajando mientras se copian los datos. Si una reserva cambia a mitad del proceso, podéis acabar con un fichero de reservas de las 23:00 y otro de cobros de las 23:05, ambos íntegros por separado.

## Acordad qué se va a copiar

Pedid un lote cerrado o una instantánea coherente. Guardad la hora de corte, versión, rutas relativas, tamaños, huellas, claves y totales. Inventariad propietario, grupo, permisos, ACL y atributos que deban mantenerse. Un CSV recuperado con los permisos equivocados podría quedar expuesto o resultar inutilizable por el proceso de cierre.

| Mecanismo | Qué permite | Qué queda pendiente |
| --- | --- | --- |
| Réplicas HDFS | Leer aunque se pierda una copia. | Recuperar una versión borrada por el usuario. |
| Distribución entre racks | Reducir el efecto de perder un rack completo. | Verificar que la topología está configurada y hay destinos. |
| Codificación de borrado | Reconstruir datos a partir de fragmentos y paridad. | Reservar CPU y red para reconstruir y suficientes nodos para la política. |
| Copia independiente versionada | Recuperar un cierre anterior si se conserva y protege. | Probar que se restaura a tiempo y con permisos correctos. |

Como ejemplo, una franja completa RS(6,3) guarda seis unidades de datos y tres de paridad: un 50 % adicional frente al 200 % adicional de tres réplicas. Las lecturas de reconstrucción y los ficheros pequeños cambian el balance. [Codificación de borrado en HDFS](https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HDFSErasureCoding.html).

## Cómo plantearíais DistCp entre dos clústeres

DistCp reparte la copia mediante tareas de MapReduce. Los equipos que ejecutan los mapas necesitan conectividad y permisos en ambos sistemas. El Docker de aula solo tiene un clúster. Este ejemplo es para interpretar y adaptar en un entorno con dos servicios HDFS autorizados.

```bash
hadoop distcp -update -pugpt \
  hdfs://origen:8020/cierres/lote-023/ \
  hdfs://respaldo:8020/entrada/lote-023/
```

- Con `-update` se compara el origen con el destino y se copian entradas nuevas o diferentes según las comprobaciones disponibles. En este modo se copia el **contenido** del directorio origen. Verificad la ruta final con un lote pequeño.
- `-pugpt` solicita conservar usuario, grupo, permisos y tiempos. Necesitáis privilegios adecuados. Las ACL y los atributos extendidos requieren opciones y soporte adicionales. Controlad también los ficheros omitidos.
- Si se interrumpe el trabajo, revisad su informe, mantened el destino fuera del panel y repetid sobre el mismo origen cerrado. No propagáis borrados con esta orden. Una actualización sobre una única ruta mutable puede reemplazar una versión buena.

Antes de publicar, comparad el inventario en ambos sentidos, verificad huellas de contenido y permisos, abrid el lote como el usuario de explotación y repetid la conciliación. Conservad una versión anterior recuperable. [Guía de DistCp](https://hadoop.apache.org/docs/current/hadoop-distcp/DistCp.html).

## Restauración que sí podéis ensayar en clase

Continuad en la sesión de [3.5](mantenimiento.md). Suponed que el proceso solo conoce la ruta candidata. Usad como fuente independiente el CSV local de Finanzas. Es un ensayo funcional en el mismo equipo, sin aislamiento frente a la pérdida del portátil.

```bash
sha256sum -c cierre.sha256 &&
hdfs dfs -mkdir "$R/recuperado" &&
hdfs dfs -put aprobado.csv "$R/recuperado/" &&
mkdir vuelta &&
hdfs dfs -get "$R/recuperado/aprobado.csv" vuelta/ &&
(cd vuelta && sha256sum -c ../cierre.sha256) &&
awk -F, 'NR>1 {s+=$4; ids[$1]++; if ($2=="Laredo") l+=$4}
  END {for(i=1;i<=20;i++) if(ids[i]!=1) fallo=1
       print NR-1, s, l
       exit (fallo || NR!=21 || s!=62 || l!=12)}' vuelta/aprobado.csv &&
echo "Controles del lote superados"
```

Si falla un paso, la cadena se detiene. Revisad qué se creó antes de repetir. La salida esperada es **20 62 12**. Contrastad también la ruta que lee el panel y el resultado tras relanzarlo. Conservad el candidato como evidencia.

## ¿Cada cuánto y con cuánto margen?

Si solo guardáis el cierre diario, un fallo justo antes del siguiente puede hacer perder casi 24 horas de cambios (**RPO**, pérdida temporal tolerable si el negocio acepta ese límite). Si dirección admite 20 minutos para volver a operar (**RTO**), una restauración de 12 minutos más 10 de validación incumple el objetivo. Medid desde el aviso hasta la disponibilidad verificada.

??? question "Plan de guardia"
    Proponed controles por lote al cerrar, revisión de alertas y réplicas durante la operación, y ensayos periódicos de restauración fuera del pico de recepción. Para cada uno indicad quién actúa, qué umbral dispara el aviso y qué evidencia permite cerrarlo. Ajustad la frecuencia al tiempo medido y a la pérdida que acepte Finanzas.
