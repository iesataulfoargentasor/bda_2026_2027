---
title: "3.4 Cliente, NameNode y DataNodes"
tags:
  - Big Data
  - BDA
  - RA3
---

# 3.4 Cliente, NameNode y DataNodes

!!! tip "Laboratorio del grupo hotelero · UT3"
    [Abrir la práctica guiada](https://iesataulfoargentasor.github.io/bda-laboratorios/huellas/) · [Preparar el equipo](https://iesataulfoargentasor.github.io/bda-laboratorios/empezar/)
    Ejecutad las órdenes del PC en `bda-laboratorios`. En Ubuntu usad `python3`. Guardad las evidencias antes de cambiar de perfil.


**Seguís en la terminal del [3.3](checksums.md).** En la carpeta temporal tenéis el cierre de Finanzas, la versión que leyó el panel y el manifiesto con la huella de referencia. Sabéis que en la reserva 1 de Laredo el carácter `3` pasó a ser un `9`. También sabéis que esa diferencia explica las seis noches de más.

Un compañero mira la terminal y comenta:

> «Hemos entrado en el contenedor `namenode` y allí hemos calculado la huella. Supongo que el NameNode recibe el CSV, comprueba si es el bueno y después lo reparte entre los DataNodes. Entonces, ¿por qué dejaría subir el fichero de 68 noches?».

Antes de seguir, dibujad el recorrido que propone vuestro compañero. **¿Por dónde pasarían los 522 bytes del CSV? ¿Quién tendría que conocer la cifra de 62 noches para rechazar el candidato?** Guardad el dibujo. Al final vais a corregirlo con las pruebas del cierre.

En este apartado aprenderéis a distinguir **quién autoriza la escritura, quién calcula las sumas y quién conserva los datos**. Es lo que tendréis que justificar en el [criterio d) del RA3](ra3.md).

## Vídeo introductorio

**¿Por dónde pasan los 522 bytes del cierre de Laredo?** Dibujad el recorrido antes de darle al play. Después, usad dos colores para distinguir las peticiones al NameNode del envío de datos y sumas a los DataNodes. Al final tendréis que explicar cómo puede aparecer `HEALTHY` si todavía falta una réplica.

<video controls playsinline preload="metadata" poster="../../assets/ut3/cliente-namenode-datanodes-portada.jpg" aria-label="3.4 Cliente, NameNode y DataNodes. El recorrido del cierre de Laredo" style="width: 100%; max-width: 960px; height: auto; border-radius: 12px;">
  <source src="../../assets/ut3/cliente-namenode-datanodes.mp4" type="video/mp4">
  Tu navegador no permite reproducir este vídeo. Puedes descargarlo en el enlace siguiente.
</video>

[Descargar el vídeo](../assets/ut3/cliente-namenode-datanodes.mp4){target="_blank" rel="noopener"} · [Leer la transcripción](../assets/ut3/cliente-namenode-datanodes.txt){target="_blank" rel="noopener"} · [Descargar los subtítulos](../assets/ut3/cliente-namenode-datanodes.es.srt){target="_blank" rel="noopener"}

## Una terminal, tres operaciones distintas

En el [laboratorio de la UT2](../ut2/ecosistema.md) entrasteis en el contenedor `namenode` con `docker compose --profile ut2-hadoop exec namenode bash`. Esa orden abrió una consola en una máquina donde ya estaba funcionando el servicio NameNode. Desde esa consola podéis ejecutar muchos programas. El nombre del contenedor indica **dónde** los ejecutáis. Para saber **quién hace el trabajo**, tenéis que mirar qué programa habéis lanzado.

Comparad estas tres órdenes. Son ejemplos para interpretar. La subida la haréis en el [3.5](mantenimiento.md), cuando hayáis preparado la ruta de destino.

| Orden | ¿Quién trabaja? | ¿Qué contenido lee? |
| --- | --- | --- |
| `sha256sum aprobado.csv` | La herramienta local `sha256sum`. | Los bytes del fichero de la carpeta actual. |
| `hdfs dfs -ls /` | El cliente HDFS pide al NameNode el listado de la raíz. | Recibe nombres, permisos y otros metadatos. No necesita descargar los CSV. |
| `hdfs dfs -put aprobado.csv /cierres/` | El cliente HDFS solicita la creación y envía los datos a los DataNodes elegidos. | Lee el CSV local y lo escribe en el sistema distribuido si el destino está preparado y tiene permiso. |

??? question "Si ejecutáis sha256sum con el clúster parado, ¿podéis obtener la huella?"
    Sí, siempre que el programa y el fichero local sigan accesibles en el equipo desde el que trabajáis. Por ejemplo, podéis calcularla sobre una copia de vuestro portátil. Si habéis detenido el contenedor que contiene la única copia en `/tmp`, primero necesitaréis volver a acceder a ella. Para calcular SHA-256 no hace falta consultar el catálogo de HDFS.

Imaginad ahora que el grupo hotelero instala el cliente Hadoop en un equipo de Finanzas con configuración, conectividad y permisos adecuados. Al lanzar `-put` desde allí, **el cliente estará en Finanzas**. El servicio NameNode y los DataNodes seguirán en sus equipos. El reparto de responsabilidades se mantiene.

## ¿Qué sabe cada uno del cierre de Laredo?

Para guardar un fichero distribuido hay que resolver dos problemas. Alguien debe recordar **qué bloques forman el fichero y dónde encontrarlos**. Otros procesos deben conservar **los bytes de esos bloques**. La aplicación que escribe o lee coordina las peticiones que necesita.

| Participante | Qué hace con el cierre | Qué desconoce |
| --- | --- | --- |
| **Cliente HDFS** | Lee los bytes locales, solicita la creación, calcula los CRC al escribir y envía paquetes. Al leer, puede comprobar los CRC recibidos. | El significado de las columnas, salvo que la aplicación incorpore reglas de negocio. |
| **NameNode** | Gestiona rutas, permisos y bloques. Elige destinos para nuevas réplicas y mantiene información sobre su ubicación. | Si las tres noches de la reserva 1 son las que aprobó Finanzas. |
| **DataNode** | Guarda réplicas de bloques y sus metadatos de verificación. Atiende peticiones de lectura y escritura. | Qué informe de dirección utiliza esos bytes. |
| **Equipo de datos y Finanzas** | Custodian la referencia, contrastan las reservas con el cierre y deciden si se publica el panel. | Qué réplicas están disponibles en este momento, hasta consultar el clúster. |

Fijaos en que la palabra **metadatos** aparece en dos sitios. En el NameNode interesa la relación entre la ruta y los bloques. En un DataNode, el fichero `.meta` que acompaña a cada réplica contiene información necesaria para verificar sus fragmentos. En el hotel, el manifiesto `cierre.sha256` es una tercera referencia que habéis preparado vosotros.

??? example "¿Dónde buscaríais cada respuesta?"
    Si os preguntan en qué nodo está el bloque, consultad las ubicaciones conocidas por el NameNode. Para comprobar un fragmento durante la lectura, el cliente utiliza los CRC asociados a la réplica. Para decidir si la descarga coincide con el cierre de las 23:00, utilizad el manifiesto de Finanzas. Cada referencia responde a una pregunta diferente.

## Antes de guardar el primer bloque

Vamos a seguir `aprobado.csv` desde la carpeta temporal. En [3.5](mantenimiento.md) utilizaréis una ruta propia para cada ensayo. Para leer el ejemplo, imaginad que el directorio de destino ya existe y se llama `/user/hadoop/ut3.ejemplo/`.

```bash
hdfs dfs -put aprobado.csv /user/hadoop/ut3.ejemplo/
```

**1. El cliente distingue el origen del destino.** Con `-put`, el primer argumento identifica el fichero local. El segundo es la ruta de destino. Al no llevar un esquema explícito, el cliente consulta `fs.defaultFS`. En el aula vale `hdfs://namenode:8020`. Por eso dirige la solicitud de creación al servicio NameNode.

**2. El NameNode comprueba si la escritura puede empezar.** Examina la ruta, los permisos del usuario y las condiciones de creación. Si la operación se admite, registra la escritura en curso. En una escritura ordinaria, el cliente mantiene el derecho a seguir escribiendo ese fichero mientras la operación permanece activa. Esa concesión temporal se conoce como *lease*.

**3. El cliente prepara los datos.** A medida que recibe los bytes de la aplicación, los agrupa en fragmentos y calcula sus CRC. Reúne datos y sumas en paquetes que enviará por la red. Puede empezar a preparar información en memoria antes de conocer el destino del primer bloque.

**4. El cliente pide un bloque al NameNode.** El NameNode asigna un identificador y propone destinos según la replicación solicitada, los nodos disponibles, su capacidad y la política de colocación. Ahora el cliente sabe con qué DataNode debe abrir la conexión de datos.

!!! info "La pregunta clave del criterio d)"
    ¿Necesita el cliente conocer la dirección del DataNode para calcular el CRC de los primeros 512 bytes? Puede calcularlo en memoria con esos bytes y el algoritmo elegido. Para enviar el bloque sí necesita los destinos que proporciona el NameNode. La autorización de escritura, el cálculo de las sumas y la elección de destino son operaciones distintas.

??? question "Si el NameNode admite la creación, ¿está ya a salvo el CSV?"
    Todavía no. Podría no haber un DataNode apto para el primer bloque, fallar la conexión o interrumpirse el envío. El cliente debe completar la escritura y cerrar el fichero. Después comprobaréis que se puede descargar y que coincide con la referencia.

## Seguid los 522 bytes por el clúster del aula

Recuperad los números del [3.2](volumen.md#el-coste-de-guardar-las-comprobaciones). El tamaño de bloque configurado es de 128 MiB. El CSV original tiene 522 bytes y el tamaño de fragmento es de 512 bytes. La replicación del aula es 1.

| Concepto | Resultado para `aprobado.csv` | Cómo se obtiene |
| --- | --- | --- |
| Bloques lógicos | 1 | Los 522 bytes caben en un bloque. |
| Fragmentos de verificación | 2 | El primero contiene 512 bytes y el segundo los 10 restantes. |
| CRC32C | 2 valores, 8 bytes en total | Cada fragmento tiene un CRC de 4 bytes. Se excluye la cabecera de metadatos. |
| Réplicas del bloque | 1 | El entorno básico tiene un DataNode y solicita una copia. |

**Bloque, fragmento y paquete** describen aspectos distintos. El bloque es la unidad que HDFS distribuye y replica. El fragmento delimita los bytes que cubre un CRC. El paquete agrupa información para transportarla por la red. Contar dos CRC no permite concluir que se hayan enviado dos paquetes o que existan dos copias.

Leed el diagrama de arriba abajo. Seguid primero las flechas que llegan al NameNode. Después localizad la única flecha que transporta el contenido del CSV hacia el DataNode. Se omiten los detalles de conexión y los mensajes repetidos.

```mermaid
sequenceDiagram
    participant C as Cliente HDFS
    participant N as NameNode
    participant A as DataNode A
    C->>N: Solicitar creación
    N-->>C: Admitir escritura
    C->>C: Preparar fragmentos y CRC
    C->>N: Solicitar bloque
    N-->>C: Identificador y destino A
    C->>A: Enviar datos y CRC
    A->>A: Guardar réplica y metadatos
    A-->>C: Confirmar paquetes
    C->>N: Solicitar cierre
    N-->>C: Confirmar finalización
```

El cliente envía los bytes al **DataNode A**. El NameNode interviene al crear, asignar y completar el fichero. En una escritura ordinaria de HDFS, los bytes del CSV no pasan a través del NameNode.

??? question "¿Qué cambia al repetir el recorrido con candidato.csv?"
    El cliente recibe nueve noches en la reserva 1. Calcula el primer CRC con esos bytes. El segundo fragmento sigue igual. HDFS asigna al candidato su propio bloque y lo puede almacenar en el mismo DataNode. Las dos escrituras pueden terminar correctamente aunque solo una versión coincida con Finanzas.

## Dos versiones del cierre o dos réplicas

Un compañero os dice que ya tenemos una copia de seguridad porque en HDFS aparecen `aprobado.csv` y `candidato.csv`. Antes de contestarle, fijad la atención en lo que identifica cada nombre.

| Situación | Ficheros visibles | Bloques lógicos | Réplicas físicas de bloques |
| --- | ---: | ---: | ---: |
| Solo el aprobado, con factor 1 | 1 | 1 | 1 |
| Aprobado y candidato, cada uno con factor 1 | 2 | 2 | 2 en total, una de cada bloque |
| Solo el aprobado, con factor 2 alcanzado | 1 | 1 | 2 del mismo bloque, en dos DataNodes |
| Solo el aprobado, con factor 2 solicitado y un único DataNode | 1 | 1 | 1 disponible y otra pendiente |

En el segundo caso, si se pierde el único DataNode, podríais perder **las dos versiones**. En el tercero, si falla un nodo, el cliente puede intentar leer la réplica del otro. Pero si alguien cargó el fichero equivocado desde el principio, la replicación conservará ese contenido equivocado.

Para estudiar el tercer caso, imaginad que el grupo hotelero dispone de dos DataNodes aptos y solicita dos réplicas. El NameNode asigna el bloque y devuelve la lista de destinos. El cliente abre una **cadena de escritura**, también llamada *pipeline*.

```mermaid
sequenceDiagram
    participant C as Cliente HDFS
    participant N as NameNode
    participant A as DataNode A
    participant B as DataNode B
    C->>N: Solicitar bloque con dos copias
    N-->>C: Bloque y destinos A y B
    C->>A: Enviar paquete con datos y CRC
    A->>B: Reenviar paquete
    B-->>A: Confirmar recepción
    A-->>C: Confirmar la cadena
    C->>N: Solicitar cierre del fichero
    N-->>C: Confirmar finalización
```

El cliente se conecta al primer destino. A recibe y reenvía hacia B mientras se procesa la escritura. Las confirmaciones de los paquetes, llamadas **ACK**, vuelven en sentido inverso. En el recorrido normal, el cliente no tiene que enviar el fichero completo dos veces desde el portátil.

??? question "¿Qué flechas borraríais para representar vuestro Docker?"
    Eliminad B, el reenvío de A a B y la confirmación de B a A. El NameNode devuelve un único destino y A confirma al cliente. La preparación de CRC sigue siendo necesaria con una sola réplica.

??? question "Si el cliente recibe la confirmación de la cadena, ¿puede autorizar el panel de las 8:00?"
    El ACK informa sobre el procesamiento de un paquete en la cadena. Aún hay que completar y cerrar la escritura del fichero. Para autorizar el panel también debéis contrastar el contenido con la referencia de las 23:00 y revisar los totales. Ninguna confirmación de red certifica las noches de Laredo.

## Al volver a leer

A las 7:40 queréis recuperar el cierre que está en HDFS. En la terminal del cliente se ejecutaría una orden como esta, suponiendo que la ruta de ejemplo existiera y la descarga local no existiera todavía.

```bash
hdfs dfs -get /user/hadoop/ut3.ejemplo/aprobado.csv descarga.csv
```

1. **Localizar.** El cliente solicita al NameNode las ubicaciones de los bloques. Para este fichero basta un bloque. Si hay varias réplicas, normalmente se intenta utilizar una próxima.
2. **Leer.** El cliente se conecta al DataNode seleccionado y recibe los datos y la información de verificación necesaria.
3. **Comprobar.** En una lectura normal con verificación activa, el cliente vuelve a calcular los CRC y los compara con los de la réplica. Si detecta una discrepancia, puede intentar otra ubicación y comunicar la sospecha al NameNode.
4. **Contrastar con Finanzas.** Una vez descargado el CSV, calculáis su SHA-256 y lo comparáis con la referencia externa. La lectura de HDFS y la aprobación del cierre responden a preguntas distintas.

| Qué os ha ocurrido | Qué podéis afirmar | Qué debéis investigar |
| --- | --- | --- |
| La descarga termina y el SHA-256 coincide con el aprobado. | La descarga coincide con la referencia de Finanzas. | Si el panel utilizó esa misma versión y sumó bien. |
| La descarga termina, pero el SHA-256 corresponde al candidato. | Habéis recuperado bytes distintos de los aprobados. | Qué versión se cargó, qué ruta se leyó y cuándo cambió el contenido. |
| Falla el CRC al leer A y la lectura termina desde B. | Otra réplica permitió recuperar los datos. | Qué réplica falló y si se ha restablecido la redundancia. |
| Falla la lectura de la única réplica y no hay otra disponible. | En ese momento no podéis recuperar el bloque desde otra réplica de HDFS. | Si el problema es de acceso o de datos y qué copia independiente podéis restaurar. |

??? question "¿Puede el NameNode reconstruir las noches perdidas a partir del CRC?"
    El CRC sirve para detectar discrepancias. Su valor no contiene información suficiente para recuperar todo el fragmento original. En el esquema de replicación de aula, la recuperación necesita una copia sana o una fuente independiente, como el cierre guardado por Finanzas.

## ¿Cómo sabe el NameNode que falta una copia?

Los DataNodes se comunican con el NameNode incluso cuando nadie está leyendo el panel. Para interpretar las alertas del hotel, distinguid dos tipos de mensaje.

| Mensaje | Qué comunica | Qué límite tiene |
| --- | --- | --- |
| **Latido** (*heartbeat*) | El DataNode sigue comunicándose y aporta información sobre su estado y capacidad. | Un nodo activo puede tener un bloque dañado. |
| **Informe de bloques** (*block report*) | Informa de los bloques que conserva el DataNode. También se notifican cambios de forma incremental. | El inventario no demuestra que las reservas coincidan con el cierre aprobado. |

Si un DataNode deja de enviar latidos durante el intervalo establecido, el NameNode puede considerarlo fuera de servicio. Si faltan copias, puede ordenar la creación de nuevas réplicas a partir de otras sanas, siempre que existan destinos aptos. Los datos se transfieren entre los DataNodes.

En el [ensayo del aula](https://github.com/iesataulfoargentasor/bda_2026_2027/actions/runs/50390760671) se solicitó una segunda réplica del candidato. Estas tres líneas, abreviadas, resumen lo que comunicó HDFS.

```text
Live datanodes (1)
Target Replicas is 2 but found 1 live replica(s)
Status: HEALTHY
```

??? question "¿Cómo pueden aparecer HEALTHY y una réplica pendiente a la vez?"
    El bloque conserva una copia accesible y no aparece como perdido. El objetivo es tener dos, pero solo existe un DataNode. Podéis leer el fichero mientras ese nodo funcione, aunque falte la protección que esperabais. En el 3.5 revisad tanto el estado general como el contador de bloques con réplicas insuficientes.

## ¿Dónde se ha producido el cambio?

Volved a la incidencia del hotel. Para acotar el problema, marcad tres puntos de control. Usaremos **A** para la huella de la versión de tres noches y **B** para la de nueve. Son etiquetas abreviadas de las huellas del [3.3](checksums.md), independientes de los nombres de los DataNodes.

| Caso | Cierre de Finanzas | Copia justo antes de `-put` | Descarga de HDFS | Panel |
| --- | --- | --- | --- | ---: |
| 1 | A | B | B | 68 noches |
| 2 | A | A | B | 68 noches |
| 3 | A | A | A | 68 noches |

Intentad explicar cada fila sin consultar la solución. Suponed que el cierre debía copiarse sin transformaciones y que solo hay dos versiones conocidas.

??? success "Caso 1 · El candidato ya tenía nueve noches"
    La primera diferencia aparece antes de la escritura. Revisad la exportación, las transformaciones y la selección del fichero local. Es lo que provocasteis con `sed` en el 3.3. Si HDFS conserva B y devuelve B, ha conservado lo que se le entregó.

??? success "Caso 2 · La huella cambia entre la subida y la descarga"
    Comprobad que las evidencias pertenecen al mismo envío, ruta y versión. Puede haberse leído el candidato por error, haberse sustituido el fichero o haberse registrado otra ejecución. Consultad los registros y las incidencias de lectura antes de atribuir la diferencia a un daño físico.

??? success "Caso 3 · El fichero recuperado contiene las 62 noches"
    Confirmad qué ruta leyó realmente el panel. Si leyó A, revisad las uniones con cobros, las filas duplicadas, las agrupaciones y si el panel muestra un resultado anterior. La descarga de A no demuestra por sí sola que el panel leyera A.

!!! tip "¿Y si Pentaho debe transformar las reservas?"
    Guardad una referencia del original y otra del resultado de la transformación. Para comprobar la transferencia utilizad la huella del fichero que realmente subisteis. Para verificar la transformación, aplicad las reglas de calidad del [3.1](calidad.md). Un cambio de formato autorizado puede cambiar la huella sin alterar las noches.

## Preparad la prueba del 3.5

Recuperad ahora el dibujo inicial. Para la [fase 2 de la práctica integradora](practica-integradora.md), trazad con un color las peticiones de metadatos y con otro el recorrido de los bytes. Indicad dónde se calcula el primer CRC, dónde queda guardado y quién lo contrasta en la lectura. Añadid a un lado el manifiesto que conserva Finanzas.

En la **misma terminal del contenedor** que utilizasteis en el 3.3, podéis recoger estas evidencias de solo lectura. Si habéis perdido la sesión, seguid las indicaciones del [final del 3.3](checksums.md#el-parte-de-guardia-que-podeis-afirmar). No ejecutéis todavía los ejemplos de subida y descarga de esta página.

```bash
pwd
ls aprobado.csv candidato.csv cierre.sha256
hdfs getconf -confKey fs.defaultFS
hdfs getconf -confKey dfs.blocksize
hdfs getconf -confKey dfs.replication
hdfs dfsadmin -report
```

| Pregunta para el cuaderno | Dónde mirar | Resultado de referencia en el aula |
| --- | --- | --- |
| ¿Qué servicio recibe las peticiones de metadatos? | `fs.defaultFS` | `hdfs://namenode:8020` |
| ¿Cuántos bloques necesita cada CSV de 522 bytes? | `dfs.blocksize` | 134 217 728 bytes por bloque. Basta uno por fichero. |
| ¿Cuántas copias se solicitan por defecto? | `dfs.replication` | 1 por bloque. |
| ¿Cuántos destinos de datos están activos? | `Live datanodes` en el informe | 1 en el entorno básico. |

Los ajustes del cliente indican valores predeterminados. En el [3.5](mantenimiento.md) consultaréis los bloques y las ubicaciones **reales** de cada fichero. Si el sistema predeterminado aparece como `file:///` o no hay DataNodes vivos, revisad el entorno antes de subir nada.

??? question "¿Cómo responderíais ahora al compañero del principio?"
    Al ejecutar `sha256sum` usamos una herramienta local. Durante `-put` el cliente HDFS calcula los CRC, el NameNode autoriza la escritura y elige los destinos, y los DataNodes almacenan los bytes y sus sumas. El candidato puede guardarse correctamente con nueve noches porque eso es lo que entregamos. Para saber si sirve para el cierre hay que compararlo con la referencia de Finanzas.

**Dejad por escrito una predicción.** Cuando subáis los dos CSV, ¿qué esperáis que ocurra con la lectura de cada uno, con su huella frente al cierre y con el número de ubicaciones si pedís dos copias? Contrastad las tres respuestas en [3.5 · Diagnóstico y mantenimiento de HDFS](mantenimiento.md).

[Arquitectura de HDFS](https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html) · [Comandos de administración de HDFS](https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HDFSCommands.html)
