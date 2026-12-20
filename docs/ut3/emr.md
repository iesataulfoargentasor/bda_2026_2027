---
title: "Taller de configuración en AWS EMR"
tags:
  - Big Data
  - BDA
  - RA3
---

# Taller de configuración en AWS EMR

!!! tip "Laboratorio del grupo hotelero · UT3"
    [Abrir la práctica guiada](https://iesataulfoargentasor.github.io/bda-laboratorios/emr/) · [Preparar el equipo](https://iesataulfoargentasor.github.io/bda-laboratorios/empezar/)

**Son las 7:40 del día siguiente.** En el [3.6](migracion.md) recuperasteis el cierre de Finanzas. Ya sabéis qué debe mostrar el panel de las 8:00 para el lote de las 23:00. Hay 20 reservas y 62 noches, 12 de ellas en Laredo. El candidato de 68 noches sigue apartado como evidencia.

El grupo hotelero quiere repetir ese control en **Amazon EMR sobre EC2**. La idea es poner en marcha un clúster para procesar los cierres de todos los hoteles y terminarlo al acabar. Antes de aprobar la propuesta, dirección os hace dos preguntas.

> Si mañana arrancamos otro clúster, ¿dónde encontraremos el cierre de hoy? ¿Cómo demostraremos que hemos vuelto a leer las tres noches de la reserva 1 y no las nueve del candidato?

Vuestra tarea es preparar un **manual gráfico de guardia** que permita a otro equipo repetir las comprobaciones. Tendréis que localizar una ruta, explicar qué servicios intervienen, verificar el contenido y decidir qué debe conservarse cuando termine el clúster.

!!! info "Dos formas de hacer el taller"
    **Con EMR disponible**, utilizad únicamente el clúster sobre EC2 y las rutas de prácticas autorizadas por el docente. Trabajad en la terminal del nodo principal por el método de acceso del aula.

    **Sin acceso a AWS**, haced las comprobaciones en Docker y resolved el caso simulado del apartado 4. En la columna de observaciones reales de EMR escribid «pendiente de comprobar». Podéis completar la práctica integradora sin crear recursos de AWS.

    Este taller es de consulta. No tenéis que crear ni terminar clústeres, cambiar permisos, editar los XML o subir el CSV a una cuenta personal.

## Vídeo introductorio

**HDFS conserva dos copias sanas del cierre de 62 noches. ¿Por qué sigue mostrando 68 el panel?** Seguid la ruta que utiliza el proceso y preparad las cuatro fichas del manual de guardia. En el caso simulado, decidid qué debe quedar disponible cuando termine el clúster a las 8:15.

<video controls playsinline preload="metadata" poster="../../assets/ut3/taller-aws-emr-portada.jpg" aria-label="Taller de configuración en AWS EMR. ¿Por qué vuelven las seis noches de más?" style="width: 100%; max-width: 960px; height: auto; border-radius: 12px;">
  <source src="../../assets/ut3/taller-aws-emr.mp4" type="video/mp4">
  Tu navegador no permite reproducir este vídeo. Puedes descargarlo en el enlace siguiente.
</video>

[Descargar el vídeo](../assets/ut3/taller-aws-emr.mp4){target="_blank" rel="noopener"} · [Leer la transcripción](../assets/ut3/taller-aws-emr.txt){target="_blank" rel="noopener"} · [Descargar los subtítulos](../assets/ut3/taller-aws-emr.es.srt){target="_blank" rel="noopener"}

## 1. Identificad el sistema de ficheros

### Del portátil del aula a los nodos de EMR

Amazon EMR permite ejecutar aplicaciones de procesamiento de datos, entre ellas Hadoop, en un clúster administrado por AWS. En este taller trabajamos con la modalidad en la que los nodos son máquinas virtuales de Amazon EC2. Volved al dibujo del [3.4](servidor.md) y situad los servicios antes de abrir la terminal.

| En el Docker del aula | En un clúster EMR sobre EC2 con Hadoop | Papel en el cierre |
| --- | --- | --- |
| Servicios `namenode` y `resourcemanager` | Nodo principal (*primary*) en una configuración sencilla | El NameNode gestiona rutas y ubicaciones HDFS. El ResourceManager coordina recursos de YARN. |
| Servicios `datanode` y `nodemanager` | Nodos de datos (*core*) | Guardan bloques HDFS y pueden ejecutar tareas de cálculo. |
| No hay trabajadores adicionales dedicados solo al cálculo | Nodos de tareas (*task*), si existen | Ejecutan tareas sin almacenar réplicas HDFS como DataNodes. |
| Carpeta local del contenedor | Disco local de una instancia | Sirve para trabajo temporal en esa máquina. |
| Fuente de Finanzas que en clase representaba el respaldo | Por ejemplo, una versión protegida en Amazon S3 | Permite volver a obtener el lote desde otro clúster si se conserva y se mantiene el acceso. |

La correspondencia es funcional. En Docker habéis visto servicios en contenedores separados. En EMR una máquina puede ejecutar varios servicios. Haber entrado en la terminal del nodo principal tampoco os dice dónde está el CSV.

??? question "Tenemos un nodo principal, dos core y cuatro task. ¿Podemos contar seis destinos para las réplicas HDFS?"
    Los cuatro nodos de tareas aportan capacidad de cálculo. En esta distribución solo los dos core alojan DataNodes. Para conocer las copias de un bloque concreto aún tendréis que consultar sus ubicaciones. Contar máquinas encendidas no basta.

### Leed la orden que alimenta el panel

Supongamos que en la ficha del trabajo figura `aprobado.csv`. El nombre por sí solo resulta ambiguo. En el 3.5 incluso descargasteis el candidato bajo ese nombre para comprobarlo con el mismo manifiesto. Pedid la **ruta completa de entrada** y anotad también dónde se escribe el resultado.

Las siguientes rutas son ejemplos de lectura. Los nombres de servidores y depósitos son ficticios.

| Ruta que recibe el cliente Hadoop | Cómo la interpreta | Pregunta que debéis hacer |
| --- | --- | --- |
| `/cierres/lote-023/aprobado.csv` | Utiliza el sistema predeterminado del cliente. | ¿Qué valor tiene `fs.defaultFS` en ese trabajo? |
| `hdfs://hotel:8020/cierres/lote-023/aprobado.csv` | Utiliza el servicio HDFS indicado. | ¿Qué bloque contiene el CSV y en qué DataNodes está? |
| `s3://hotel-ejemplo/cierres/lote-023/aprobado.csv` | Accede a un objeto de Amazon S3 mediante un conector. | ¿Qué depósito, clave y versión se han leído? |
| `file:///tmp/aprobado.csv` | Lee el disco local de la máquina que ejecuta la operación. | ¿Estará ese fichero en las demás máquinas o en el siguiente clúster? |

En S3, `hotel-ejemplo` es el depósito (*bucket*) y `cierres/lote-023/aprobado.csv` es la clave del objeto. Si se utiliza versionado, registrad además el identificador de la versión realmente leída. Una misma clave puede apuntar a contenido distinto mañana.

??? question "¿Por qué puede funcionar ls /tmp/aprobado.csv y fallar hadoop fs -ls /tmp/aprobado.csv?"
    La primera orden utiliza el sistema local de la terminal. La segunda entrega una ruta sin esquema al cliente de Hadoop. Si el sistema predeterminado es HDFS, estará buscando en el directorio /tmp de HDFS. Son dos ubicaciones diferentes.

### Recoged la primera evidencia

En Docker, si seguís en la terminal del [3.6](migracion.md), mantenedla abierta para conservar vuestras variables. Si solo vais a consultar la configuración, podéis entrar desde la carpeta de Compose con `docker compose --profile ut2-hadoop exec namenode bash`. En EMR utilizad la terminal autorizada del nodo principal.

```bash
hadoop version
hdfs getconf -confKey fs.defaultFS
hdfs getconf -confKey dfs.replication
hdfs getconf -confKey dfs.blocksize
hdfs getconf -confKey dfs.bytes-per-checksum
hdfs getconf -confKey dfs.checksum.type
```

Anotad la primera línea de `hadoop version`. En la consola de Amazon EMR, dentro de los detalles del clúster asignado, localizad por separado la etiqueta de versión de EMR (*release label*), las aplicaciones instaladas y los tipos de nodos. La versión de Hadoop identifica un componente de la distribución. La etiqueta de EMR identifica la distribución completa.

| Consulta | Referencia del Docker del curso | En vuestro EMR |
| --- | --- | --- |
| `fs.defaultFS` | `hdfs://namenode:8020` | Anotad esquema y servicio, ocultando el nombre privado. |
| `dfs.replication` | 1 | Objetivo para nuevas escrituras HDFS replicadas. |
| `dfs.blocksize` | 134217728 bytes, equivalentes a 128 MiB | Convertid a MiB dividiendo dos veces entre 1024. |
| `dfs.bytes-per-checksum` | 512 bytes | Calculad cuántos fragmentos tendría el CSV de 522 bytes. |
| `dfs.checksum.type` | `CRC32C` | Anotad el algoritmo configurado para HDFS. |

Los valores de Docker proceden del ensayo de la unidad. Contrastadlos con los de vuestra terminal y anotad cualquier diferencia. Si una consulta devuelve un error, conservad el mensaje y dejad el valor pendiente.

??? question "El bloque admite 128 MiB. ¿Se reservan 128 MiB completos para las 20 reservas?"
    El CSV ocupa 522 bytes de contenido y cabe en un bloque. Con 512 bytes por suma se comprueban dos fragmentos, uno de 512 bytes y otro de 10. El tamaño máximo del bloque y el tamaño del fragmento protegido por cada CRC responden a preguntas distintas.

## 2. Localizad las propiedades

### ¿Quién utiliza cada ajuste?

En el [config.env del aula](https://github.com/iesataulfoargentasor/bda-laboratorios/blob/main/config.env) aparece `HDFS-SITE.XML_dfs.replication=1`. La imagen de Docker utiliza esa entrada para preparar la configuración. En Amazon EMR podéis encontrar ajustes de la aplicación agrupados por **clasificación**. Por ejemplo, `hdfs-site` agrupa propiedades de `hdfs-site.xml`.

| Fichero | Clave | Qué os ayuda a explicar |
| --- | --- | --- |
| `core-site.xml` | `fs.defaultFS` | Dónde busca el cliente si no se ha escrito el esquema. |
| `core-site.xml` | `fs.s3.impl`, `fs.s3a.impl` | Qué implementación puede gestionar cada esquema en ese cliente. |
| `hdfs-site.xml` | `dfs.replication` | Cuántas copias se pedirán por defecto al escribir un fichero replicado. |
| `hdfs-site.xml` | `dfs.blocksize` | Cómo se dividiría un lote grande en bloques. |
| `hdfs-site.xml` | `dfs.bytes-per-checksum`, `dfs.checksum.type` | Qué longitud se comprueba por fragmento y con qué algoritmo. |
| `yarn-site.xml` | `yarn.resourcemanager.hostname` | Dónde se coordina la asignación de recursos en una configuración sencilla. |
| `yarn-site.xml` | `yarn.nodemanager.resource.memory-mb` | Cuánta memoria ofrece un NodeManager a los contenedores de YARN. |
| `mapred-site.xml` | `mapreduce.framework.name` | En qué entorno se ejecuta MapReduce, por ejemplo, el trabajo de DistCp del 3.6. |

Leed este **ejemplo ficticio** de configuración de EMR. Es una propuesta para interpretar sobre el papel. No la apliquéis al clúster.

```json
[
  {
    "Classification": "hdfs-site",
    "Properties": {
      "dfs.replication": "2",
      "dfs.blocksize": "134217728"
    }
  }
]
```

El equipo ha pedido dos réplicas por defecto y bloques de hasta 128 MiB. Para saber si el cierre tiene dos copias, hay que comprobar además qué sistema contiene el fichero, cuándo se escribió y cuántas ubicaciones tiene ahora.

??? question "El cierre de ayer se escribió con factor 1. Si hoy cambiase el valor predeterminado a 2, ¿habríamos duplicado el cierre de ayer?"
    El nuevo valor orienta las nuevas escrituras que usan ese ajuste. El fichero existente conserva su propio objetivo hasta que se modifique. Y aunque se soliciten dos copias, el 3.5 mostró que hace falta otro DataNode apto para materializarlas.

### Consultad solo las claves del taller

Si disponéis de Python 3, pegad este bloque en la terminal Bash del equipo que estáis examinando. Busca los XML en `HADOOP_CONF_DIR` y, si esa variable no está definida, prueba `/etc/hadoop/conf`. El programa solo lee los ficheros y muestra las claves seleccionadas.

```bash
python3 - <<'PY'
import os
from pathlib import Path
import xml.etree.ElementTree as ET

base = Path(os.environ.get("HADOOP_CONF_DIR") or "/etc/hadoop/conf")
claves = {
    "core": ["fs.defaultFS", "fs.s3.impl", "fs.s3a.impl"],
    "hdfs": ["dfs.replication", "dfs.blocksize",
             "dfs.bytes-per-checksum", "dfs.checksum.type"],
    "yarn": ["yarn.resourcemanager.hostname",
             "yarn.nodemanager.resource.memory-mb"],
    "mapred": ["mapreduce.framework.name"]
}
for nombre, lista in claves.items():
    ruta = base / (nombre + "-site.xml")
    try:
        raiz = ET.parse(ruta)
    except (OSError, ET.ParseError) as error:
        print(ruta.name, type(error).__name__)
        continue
    for clave in lista:
        valores = [(p.findtext("value") or "").strip()
                   for p in raiz.iter("property")
                   if (p.findtext("name") or "").strip() == clave]
        print(ruta.name, clave, valores or "sin valor explícito")
PY
```

Si no disponéis de Python, utilizad las consultas del apartado 1 y las propiedades visibles en el material de Docker o en los detalles de configuración de EMR. Indicad cuáles no habéis podido consultar.

| Lo que aparece | Qué significa | Siguiente comprobación |
| --- | --- | --- |
| `FileNotFoundError` | No se encontró ese fichero en la ruta examinada. | Comprobad el directorio de configuración del cliente. |
| `PermissionError` | Vuestra identidad no puede leer ese XML. | Anotad la limitación y utilizad la información autorizada. |
| `sin valor explícito` | El XML examinado no declara la clave. | Consultad el valor que utiliza el cliente. Puede proceder de un valor predeterminado u otra fuente. |
| Dos valores o una expresión como `${…}` | El texto necesita interpretación. | Contrastadlo con la configuración que utiliza la aplicación al ejecutarse. |

### Contrastad las fuentes

Imaginad que el programa imprime `hdfs-site.xml dfs.blocksize sin valor explícito` y que `hdfs getconf -confKey dfs.blocksize` devuelve `134217728`. Ambas observaciones pueden ser correctas. El programa ha examinado un XML. El cliente ha resuelto la propiedad al cargar su configuración.

En el manual separad **lo declarado** en la configuración, **lo que consulta el cliente** y **lo que observáis en el fichero**. Una aplicación puede aportar ajustes propios. Para las tareas de cálculo, si el aula lo permite, ejecutad también la siguiente consulta.

```bash
yarn node -list
```

Buscad los NodeManagers registrados en estado `RUNNING`. Contrastad la memoria con la interfaz de YARN disponible en el laboratorio. Tened en cuenta que el XML del nodo principal puede diferir del de los trabajadores. Una cifra de memoria en ese XML no informa de la memoria libre en este instante.

??? question "El trabajo de DistCp está en ACCEPTED y todavía no copia datos. ¿Cambiaríais el tamaño de los bloques?"
    Primero comprobaríais si YARN tiene trabajadores disponibles y recursos suficientes para iniciar la aplicación, así como el estado de su cola. El tamaño de bloque no os indica por qué el trabajo sigue esperando.

## 3. Verificad el cierre que leerá el panel

### Si la entrada está en HDFS

En Docker recuperad el valor de `ENTRADA` del [3.6](migracion.md). Si acabáis de abrir la terminal, buscad la ruta real en el parte de recuperación. En EMR el docente os indicará si existe una copia HDFS del lote de prácticas. **Las variables de Docker no se trasladan a EMR**.

Si necesitáis introducir la ruta en Bash, ejecutad esta orden y pegad la ruta cuando la terminal la solicite. Utilizad una ruta de fichero concreta, sin comodines. Nunca incluyáis credenciales ni enlaces firmados.

```bash
read -r -p "Ruta autorizada del CSV de cierre: " ENTRADA
```

Solo para el HDFS del clúster que estáis examinando, con el servicio predeterminado HDFS confirmado y permisos de consulta, ejecutad las siguientes órdenes. Si la entrada está en S3, pasad al siguiente apartado.

```bash
hdfs dfs -ls "${ENTRADA:?Falta la ruta del cierre}"
hdfs fsck "${ENTRADA:?Falta la ruta del cierre}" -files -blocks -locations
hdfs dfs -checksum "${ENTRADA:?Falta la ruta del cierre}"
```

En el listado buscad longitud y factor solicitado. En `fsck` anotad el identificador de bloque y las ubicaciones reales. En la última salida registrad el algoritmo de Hadoop. Comparad los resultados con las predicciones del apartado 2.

??? question "El cliente devuelve dfs.replication igual a 2 y fsck muestra una ubicación. ¿Qué dato falta para diagnosticar el problema?"
    Consultad el objetivo del propio fichero. Si se creó con factor 1, una ubicación puede ser suficiente para ese objetivo. Si el fichero pide 2 y solo existe una réplica viva, investigad la copia pendiente. En ambos casos queda por comprobar el contenido frente a Finanzas.

### Si la entrada está en Amazon S3

En S3 el lote se almacena como un objeto. Para trabajar desde Hadoop se utiliza un conector. Según la [guía de migración de AWS](https://docs.aws.amazon.com/emr/latest/ReleaseGuide/emr-s3a-migrate.html), desde EMR 7.10.0 el conector predeterminado para `s3://`, `s3a://` y `s3n://` es S3A. Puede haber ajustes que cambien ese comportamiento. Anotad la versión de EMR y contrastad el esquema utilizado con su implementación.

Si os han facilitado una URI de S3 para el CSV de aula, introducidla con `read` como en el paso anterior. Consultad el objeto concreto con el cliente de Hadoop.

```bash
hadoop fs -ls "${ENTRADA:?Falta la URI autorizada}"
```

Si tenéis acceso a sus propiedades en la consola de S3, localizad tamaño, versión si existe y suma de comprobación si está disponible. Si no tenéis acceso, indicadlo en la ficha. Para este objeto, dejad los campos «bloques HDFS» y «réplicas HDFS» como **no aplicables**.

| Evidencia | Pregunta que responde | Precaución |
| --- | --- | --- |
| Longitud de 522 bytes | ¿Tiene el tamaño del CSV del aula? | Las dos versiones tienen esa longitud. |
| Versión de objeto | ¿Qué versión estamos examinando? | Aseguraos de que el trabajo leyó esa misma versión. |
| `ETag` | ¿Qué etiqueta devuelve S3 para el objeto? | Una carga en varias partes puede producir un ETag que no es el MD5 del contenido. |
| Suma de S3 | ¿Qué comprobación de integridad está registrada? | Revisad algoritmo, formato y si corresponde al objeto completo o combina partes. |
| SHA-256 de los bytes leídos | ¿Coincide el contenido con la referencia de Finanzas? | Comparad la huella completa con el manifiesto protegido del mismo corte. |

??? question "¿Podemos aumentar dfs.replication para proteger el CSV que ya está en S3?"
    Esa propiedad se aplica a escrituras replicadas en HDFS. Para el objeto revisad la conservación de versiones, los permisos, la política de retención y la posibilidad de recuperar el cierre desde otro entorno. El informe de bloques de HDFS no describe ese objeto.

### Una prueba común para ambas rutas

Para el **CSV ficticio de la unidad**, usad una sola lectura de la ruta elegida. Guardad la descarga en un directorio temporal local y haced todas las comprobaciones sobre ella. Así evitáis que una sustitución entre dos lecturas os haga calcular la huella de una versión y las noches de otra.

El siguiente bloque se ejecuta en Bash. Utiliza la huella del CSV original de 522 bytes del [3.3](checksums.md). Si trabajáis con otro lote, necesitáis el manifiesto y los totales aprobados para ese lote.

```bash
(
  set -e
  : "${ENTRADA:?Indicad la ruta del CSV de aula}"
  revision=$(mktemp -d)
  echo "Directorio local de la prueba: $revision"
  hadoop fs -get "$ENTRADA" "$revision/aprobado.csv"
  cd "$revision"
  esperado=064a43be25f2fb375b0a9e448f5e5ba7a65cf52540a585c9b28fe6ed33c32621
  printf '%s  aprobado.csv\n' "$esperado" | sha256sum -c -
  awk -F, 'NR>1 {
      ids[$1]++
      total+=$4
      if ($2=="Laredo") laredo+=$4
      if ($1==1 && $2=="Laredo") reserva=$4
    }
    END {
      for (i=1;i<=20;i++) if (ids[i]!=1) fallo=1
      print NR-1, total, laredo, reserva
      exit (fallo || NR!=21 || total!=62 || laredo!=12 || reserva!=3)
    }' aprobado.csv
  echo "Cierre de aula verificado"
)
```

La sesión secundaria se detiene si falla la descarga, la huella o la conciliación. La ruta de origen permanece intacta. El nombre local `aprobado.csv` permite verificar la descarga aunque la entrada se llamase de otra manera.

| Salida esperada | Interpretación |
| --- | --- |
| `aprobado.csv: OK` o equivalente | Los bytes descargados coinciden con la referencia del aula. |
| `20 62 12 3` | Hay 20 reservas, 62 noches en el grupo, 12 en Laredo y 3 en la reserva 1. |
| `Cierre de aula verificado` | Se superaron además los controles de claves y todos los pasos anteriores. |

Si podéis hacerlo en Docker, repetid la prueba con la ruta de `candidato.csv` del 3.5. Anotad el primer control que interrumpe la secuencia y volved a seleccionar la ruta recuperada antes de preparar el parte.

??? question "Al leer el candidato no ha aparecido 20 68 18 9. ¿Se ha estropeado el programa?"
    Si la descarga terminó y la huella falló, la secuencia se detuvo antes de ejecutar awk. Esa es la respuesta prevista. En el 3.5 ya medisteis las cifras del candidato para investigar el problema. En este control de admisión solo pasan a la conciliación las entradas que coinciden con la referencia.

### Medid el coste de comprobar

Hemos hecho una descarga y dos lecturas locales, una para la huella y otra para los recuentos. Para 522 bytes esa decisión resulta cómoda. Imaginad ahora un lote de 250 GB y un nodo principal con 80 GB libres. El procedimiento dejaría de ser viable por espacio incluso antes de calcular el tiempo.

??? question "¿Cómo adaptaríais la prueba para todos los hoteles?"
    Dividid el lote por ficheros cerrados, conservad una huella por fichero y repartid las comprobaciones entre trabajadores. Contrastad también el inventario completo y las claves entre particiones. Medid lecturas, red y tiempo de cálculo como en el 3.2. Una colección de huellas parciales no equivale por sí sola al SHA-256 del fichero completo.

## 4. Resolved la incidencia de las 7:40

**Caso simulado para toda la clase.** El equipo de noche ha dejado estas anotaciones. Los nombres de equipos y rutas son ficticios. Quienes dispongáis de EMR mantened esta tabla separada de vuestras mediciones.

| Evidencia del turno de noche | Valor simulado |
| --- | --- |
| Clúster | Un nodo principal, dos core y dos task. |
| Cliente | `fs.defaultFS = hdfs://hotel:8020` y `dfs.replication = 2`. |
| Ruta recuperada en HDFS | `/recuperado/aprobado.csv`, dos ubicaciones, huella de Finanzas y 62 noches. |
| Entrada configurada en el proceso | `s3://hotel-ejemplo/entrada/candidato.csv`, 522 bytes y 68 noches. |
| Versión protegida en S3 | `s3://hotel-ejemplo/cierres/lote-023/aprobado.csv`, pendiente de verificar desde el proceso. |
| Fin previsto del clúster | 8:15. |

Un compañero propone añadir otro nodo de tareas para que el panel muestre las 62 noches. Otra compañera sugiere que basta con enseñar a dirección las dos ubicaciones del fichero recuperado. Antes de leer las soluciones, escribid qué consultaríais primero.

??? question "¿Qué fichero lee realmente el panel y por qué sigue mostrando 68 noches?"
    El proceso tiene configurada una URI explícita de S3 que apunta al candidato. Esa entrada prevalece sobre el sistema predeterminado. Las dos réplicas sanas pertenecen a un fichero de HDFS que el proceso no está leyendo. Añadir capacidad de cálculo tampoco corrige la selección de la versión.

??? question "¿Qué haríais antes de autorizar la reapertura?"
    Comprobad la versión protegida de S3 con la identidad del proceso, el manifiesto y los recuentos. Proponed esa ruta como entrada del trabajo. Tras el cambio autorizado, repetid el cálculo y verificad en el panel el corte de las 23:00, las 62 noches del grupo y las 12 de Laredo. Si falta esa prueba, mantened la reapertura pendiente.

??? question "¿Qué quedaría a las 8:15 si la única versión correcta siguiera en HDFS?"
    Al terminar el clúster se pierde su HDFS temporal. Tampoco podéis depender de una descarga en el disco del nodo principal. Antes del cierre necesitáis una versión verificada fuera del clúster, el manifiesto, el inventario y los resultados que deba consultar el panel. Probad que otro entorno autorizado puede leerlos.

Volved a la propuesta inicial. Si se va a terminar el clúster cada mañana, el cierre y el resultado que seguirá consultando recepción deben permanecer accesibles después. Acordad quién conserva las versiones, quién puede leerlas y cómo comprobaréis la restauración al día siguiente. Seguid el procedimiento de cierre del laboratorio asignado.

<a id="3-entregad-un-manual-grafico-breve"></a>

## 5. Entregad un manual gráfico breve

Preparad una guía que pueda utilizar el siguiente turno sin preguntaros qué terminal abristeis. La podéis organizar en cuatro capturas recortadas o fichas. Para cada prueba incluid la orden o pantalla, el valor con su unidad, una interpretación y una decisión.

| Ficha | Qué enseñaréis | Qué debe poder explicar el siguiente equipo |
| --- | --- | --- |
| 1. Entorno | Versión de Hadoop, etiqueta de EMR si se conoce y tipos de nodos. | Quién gestiona los metadatos, quién almacena bloques y quién ejecuta las tareas. |
| 2. Configuración | Una propiedad del XML o de `config.env` y su consulta en el cliente. | De dónde sale el valor y hasta dónde se aplica. |
| 3. Entrada | Ruta anonimizada, sistema real y prueba de lectura. | Qué versión alimentaría el panel y qué controles ha superado. |
| 4. Continuidad | Ubicación del respaldo, manifiesto, resultado y prueba pendiente. | Cómo recuperar el cierre aunque ya no exista el clúster. |

Usad esta plantilla para reunir las evidencias. Sustituid los huecos por datos observados o por el motivo que impidió obtenerlos.

| Dato | Docker | EMR real | Fuente y conclusión |
| --- | --- | --- | --- |
| Versión de Hadoop y sistema predeterminado | … | … | … |
| Objetivo de réplicas y ubicaciones del CSV, si es HDFS | … | … | … |
| Tamaño de bloque, bytes por suma y algoritmo | … | … | … |
| NodeManagers y entorno de MapReduce | … | … | … |
| Ruta de entrada, huella y totales | … | … | … |
| Datos que seguirán disponibles al terminar el clúster | … | … | … |

**Distinguid «pendiente de comprobar» de «no aplicable».** Si no habéis entrado en EMR, desconocéis su configuración real. Si la entrada verificada pertenece a S3, no tiene sentido asignarle el número de réplicas de HDFS. Ocultad credenciales, identificadores de cuenta, rutas privadas, nombres de depósitos reales y direcciones internas en las capturas.

??? success "Ejemplo de parte para dirección con las evidencias simuladas disponibles a las 7:40"
    El panel sigue leyendo el candidato de 68 noches. La copia de HDFS conserva las 62 aprobadas, pero dejará de estar disponible al terminar el clúster. Mantenemos el panel en pausa hasta verificar la versión protegida de Finanzas desde el proceso y comprobar el resultado actualizado. Mientras tanto, recepción puede consultar el informe provisional identificado con el corte de las 23:00.

Revisad la [tabla de evidencias del RA3](ra3.md) y completad la [práctica integradora](practica-integradora.md). Para defender el taller, explicad qué dato os permitió identificar la entrada real y qué prueba os faltaría para asegurar que mañana se podrá recuperar.

### Documentación de consulta

- [Tipos de nodo en Amazon EMR](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-master-core-task-nodes.html)
- [Almacenamiento y sistemas de ficheros en EMR](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-plan-file-systems.html)
- [Configuración de aplicaciones en Amazon EMR](https://docs.aws.amazon.com/emr/latest/ReleaseGuide/emr-configure-apps.html)
- [Comandos de HDFS](https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HDFSCommands.html)
- [Comprobaciones de integridad de objetos en S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity-upload.html)
