---
title: "Taller de configuración en AWS EMR"
tags:
  - Big Data
  - BDA
  - RA3
---

# Taller de configuración en AWS EMR

**Encargo.** El equipo que mantiene el cierre quiere saber si puede trasladar sus comprobaciones a Amazon EMR sobre EC2. Preparad una ficha que permita a otro compañero localizar los parámetros y explicar las diferencias con Docker.

Utilizad un clúster de prácticas ya autorizado por el docente. Si no está disponible, haced el inventario de Docker y dejad la columna EMR como **pendiente de comprobar**. No hace falta crear recursos para la práctica integradora.

## 1. Identificad el sistema de ficheros

En la terminal del nodo principal autorizada por el aula ejecutad las mismas consultas que en [3.5](mantenimiento.md). Anotad además la versión de EMR que muestra la consola y la de Hadoop.

```bash
hadoop version
hdfs getconf -confKey fs.defaultFS
hdfs getconf -confKey dfs.replication
hdfs getconf -confKey dfs.blocksize
hdfs getconf -confKey dfs.bytes-per-checksum
hdfs getconf -confKey dfs.checksum.type
```

La URI de una ruta explícita puede seleccionar un sistema distinto del predeterminado. `hdfs://` identifica HDFS. Si el trabajo lee de `s3://` o `s3a://`, documentad el conector y los controles de objetos. El factor de HDFS no determina el número de copias de un objeto de S3. Un ETag tampoco es una garantía general de MD5 del contenido.

## 2. Localizad las propiedades

| Fichero | Clave | Qué os permite interpretar |
| --- | --- | --- |
| `core-site.xml` | `fs.defaultFS` | Destino de una ruta sin esquema. |
| `hdfs-site.xml` | `dfs.replication` | Objetivo predeterminado para nuevas escrituras replicadas. |
| `hdfs-site.xml` | `dfs.blocksize` | Tamaño de bloque solicitado por defecto, en bytes. |
| `yarn-site.xml` | `yarn.resourcemanager.hostname` | Servidor de coordinación de recursos en una configuración simple. |
| `yarn-site.xml` | `yarn.nodemanager.resource.memory-mb` | Memoria ofrecida por el NodeManager a los contenedores. |
| `mapred-site.xml` | `mapreduce.framework.name` | Entorno de ejecución de MapReduce. |

Para consultar únicamente estas claves en los XML locales, si tenéis Python 3, ejecutad lo siguiente en el nodo principal. En Docker también podéis leer las entradas del [config.env](../assets/practicas/hotel-hadoop/config.env).

```bash
python3 - <<'PY'
import os
from pathlib import Path
import xml.etree.ElementTree as ET

base = Path(os.environ.get("HADOOP_CONF_DIR") or "/etc/hadoop/conf")
for nombre, claves in {
    "core": ["fs.defaultFS"],
    "hdfs": ["dfs.replication", "dfs.blocksize"],
    "yarn": ["yarn.resourcemanager.hostname",
             "yarn.nodemanager.resource.memory-mb"],
    "mapred": ["mapreduce.framework.name"]
}.items():
    ruta = base / (nombre + "-site.xml")
    if not ruta.is_file():
        print(ruta, "no localizado")
        continue
    for clave in claves:
        valores = [p.findtext("value") for p in ET.parse(ruta).iter("property")
                   if (p.findtext("name") or "").strip() == clave]
        print(ruta.name, clave, valores or "sin valor explícito")
PY
```

Una propiedad ausente puede proceder de valores predeterminados, otra configuración o una sustitución. Un XML local describe ese equipo. Contrastad la configuración del cliente con la consola de EMR, la interfaz de YARN y las ubicaciones reales del fichero. Indicad siempre la fuente y el alcance.

## 3. Entregad un manual gráfico breve

Incluid la orden, una captura recortada, valor y unidad, interpretación y una diferencia concreta entre entornos. Ocultad credenciales, direcciones privadas e identificadores de cuenta. Explicad qué tendríais que conservar fuera del HDFS temporal antes de terminar el clúster. Seguid el procedimiento de cierre del laboratorio.

[Configuración de aplicaciones en Amazon EMR](https://docs.aws.amazon.com/emr/latest/ReleaseGuide/emr-configure-apps.html) · [Comprobaciones de integridad en S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html)
