---
title: "3.3 Sumas de verificación"
tags:
  - Big Data
  - BDA
  - RA3
---

# 3.3 Sumas de verificación

**Seguís de guardia en el grupo hotelero.** En el [3.1](calidad.md) descubristeis que la reserva 1 de Laredo tenía tres noches en el cierre de Finanzas y nueve en la entrada del panel. En el [3.2](volumen.md) calculasteis que releer los 500 GB del histórico llevaría más de media hora. Dirección abre el informe a las 8:00 y necesitáis una primera prueba sobre el lote afectado.

Finanzas os envía el CSV que aprobó a las 23:00 y una huella que guardó entonces. Sistemas os entrega el fichero que leyó el panel. Los dos tienen **20 reservas y 522 bytes**.

> Si los dos ficheros ocupan exactamente lo mismo, ¿cómo podemos demostrar que el panel leyó una versión diferente?

Vais a comprobarlo con tres herramientas. Una os dirá **si cambió el contenido**, otra os enseñará **dónde está la diferencia** y la tercera os permitirá **calcular sus consecuencias para el hotel**. Después explicaréis cómo puede HDFS aceptar y devolver correctamente los dos ficheros. Es la evidencia que vais a preparar para el [criterio c) del RA3](ra3.md).

## Vídeo introductorio

**¿Por qué aparece `OK` si acabáis de alterar la reserva de Laredo?** Antes de comprobar el manifiesto, decidid qué fichero va a leer el verificador. Después, seguid el cambio de tres a nueve noches desde la fila del CSV hasta el primer fragmento de HDFS.

<video controls playsinline preload="metadata" poster="../../assets/ut3/sumas-verificacion-portada.jpg" aria-label="3.3 Sumas de verificación. ¿Qué fichero leyó el panel?" style="width: 100%; max-width: 960px; height: auto; border-radius: 12px;">
  <source src="../../assets/ut3/sumas-verificacion.mp4" type="video/mp4">
  Tu navegador no permite reproducir este vídeo. Puedes descargarlo en el enlace siguiente.
</video>

[Descargar el vídeo](../assets/ut3/sumas-verificacion.mp4){target="_blank" rel="noopener"} · [Leer la transcripción](../assets/ut3/sumas-verificacion.txt){target="_blank" rel="noopener"} · [Descargar los subtítulos](../assets/ut3/sumas-verificacion.es.srt){target="_blank" rel="noopener"}

## Antes de calcular nada, haced una predicción

Mirad las dos versiones de la reserva. El resto de las filas permanece igual en este ensayo.

| Procedencia | Registro del CSV |
| --- | --- |
| Cierre de Finanzas | `1,Laredo,web,3,186.50` |
| Entrada del panel | `1,Laredo,web,9,186.50` |

Sin utilizar todavía el ordenador, anotad qué esperáis que ocurra con el número de filas, el tamaño en bytes, la suma de noches y la huella de cada fichero. ¿Qué comprobación os habría dado una falsa sensación de tranquilidad?

??? question "¿Por qué no aumenta el tamaño si la reserva gana seis noches?"
    El CSV guarda texto. El carácter `3` ocupa un byte en UTF-8 y el carácter `9` también. Habéis sustituido un carácter por otro. Siguen existiendo 20 filas de datos y el fichero ocupa lo mismo. La suma de noches sí aumenta de 62 a 68. Si hubierais escrito `12` en lugar de `3`, habríais añadido un carácter.

Una **suma de verificación** es un valor que se calcula a partir de una secuencia de bytes para detectar cambios. La palabra *suma* puede despistar. En la columna `noches` sumamos cantidades de negocio. Al verificar el fichero procesamos también la cabecera, las comas, las letras, los puntos decimales y los saltos de línea.

## Un ejemplo que podéis hacer a mano

Recordad el intercambio del [3.1](calidad.md#probad-a-enganar-al-total). Dos reservas de Laredo cambiaban, pero las noches del grupo seguían sumando 62. Para ver por qué ocurre, inventad una comprobación muy sencilla que solo sume las noches de las dos primeras reservas.

| Versión | Reserva 1 | Reserva 2 | Suma de control |
| --- | ---: | ---: | ---: |
| Aprobada | 3 | 2 | 5 |
| Candidata | 9 | 2 | 11 |
| Intercambio | 4 | 1 | 5 |

??? question "¿Qué cambio detecta esta regla y cuál se le escapa?"
    Distingue la candidata porque 11 es distinto de 5. En el intercambio, una reserva gana exactamente lo que pierde la otra. Dos entradas diferentes producen el mismo resultado. A esto lo llamamos **colisión**. Además, esta regla ignoraría por completo una modificación del hotel o del importe.

Probad ahora una ampliación de la regla. Multiplicad las noches de la primera reserva por 1 y las de la segunda por 2 antes de sumar. La versión aprobada da 1 × 3 + 2 × 2 = **7** y el intercambio da 1 × 4 + 2 × 1 = **6**.

??? example "¿Hemos encontrado ya una regla infalible?"
    Probad con cinco noches en la primera reserva y una en la segunda. El resultado es 1 × 5 + 2 × 1 = **7**. Vuelve a coincidir con la versión aprobada. Estas reglas sirven para entender el problema. En el laboratorio utilizaremos algoritmos diseñados para comprobar datos.

Una huella de longitud fija tiene un número limitado de resultados posibles. Por eso una coincidencia debe interpretarse según el algoritmo utilizado y la confianza que tengáis en la referencia. Para el cierre usaremos **SHA-256**. Para detectar daños accidentales en los fragmentos de HDFS estudiaremos **CRC32C**.

## La referencia de las 23:00

Imaginad que calculáis ahora la huella del fichero de 68 noches y la guardáis. Si dentro de cinco minutos volvéis a calcularla y coincide, ¿habéis probado que Finanzas aprobó esas 68 noches?

??? success "Qué habéis demostrado realmente"
    Tenéis una comprobación de que el contenido coincide con el que usasteis hace cinco minutos. Para contrastarlo con el cierre de ayer necesitáis una referencia obtenida de la versión que Finanzas aprobó entonces. Un fichero erróneo también puede conservarse intacto.

En el hotel, el procedimiento sería el siguiente.

1. **Al cerrar a las 23:00**, Finanzas valida las reservas y calcula la huella del CSV definitivo.
2. **Al registrar el cierre**, guarda el identificador de la versión, la hora, el nombre del archivo, el algoritmo y la huella. Ese registro permite saber qué se aprobó.
3. **Al investigar a las 7:40**, recuperáis la referencia de Finanzas y calculáis con el mismo algoritmo la huella del fichero que leyó el panel.
4. **Al decidir**, conserváis la evidencia y contrastáis las filas si los resultados difieren. Solo se comparan directamente las huellas de dos ficheros que debían contener los mismos bytes.

En el laboratorio representaréis el registro mediante un **manifiesto** llamado `cierre.sha256`. Es un fichero de texto que asocia una huella con un nombre de archivo. El comando que usaréis no añade la hora ni quién lo aprobó. Anotad esos datos en el cuaderno de incidencias.

!!! warning "¿Quién puede cambiar la referencia?"
    Si una misma cuenta puede sustituir el CSV y su manifiesto, también podría calcular una nueva huella para la versión equivocada. En producción, Finanzas debe custodiar la referencia de forma independiente, por ejemplo, en un registro con permisos restringidos o mediante un manifiesto firmado. En clase simulamos ese punto de partida con el original del repositorio.

## ¿Qué compara Hadoop?

En el [3.2](volumen.md#el-coste-de-guardar-las-comprobaciones) calculasteis que el CSV de 522 bytes cabe en un bloque de HDFS y necesita dos fragmentos de verificación de hasta 512 bytes. Volved a la reserva de Laredo. ¿Dónde caerá el carácter que habéis cambiado?

Si contáis los bytes desde 1, **el carácter modificado ocupa la posición 52** en el CSV original del repositorio. Está en el primer fragmento. Los diez últimos bytes pertenecen al segundo.

| Fragmento | Posiciones | CRC32C del aprobado | CRC32C del candidato |
| --- | --- | --- | --- |
| Primero · 512 bytes | 1 a 512 | `baa2c79a` | `cd2a74e9` |
| Segundo · 10 bytes | 513 a 522 | `f7e58c01` | `f7e58c01` |

Estos valores se han calculado por separado sobre los bytes del CSV de aula con saltos de línea LF. Cada CRC ocupa 32 bits, es decir, 4 bytes, y se representa aquí con ocho cifras hexadecimales. **Esta tabla muestra los CRC de los fragmentos.** Cuando pidáis a Hadoop la suma del fichero veréis un resultado agregado.

??? question "¿Cómo se explica que el segundo CRC sea igual si el fichero ha cambiado?"
    El segundo cálculo solo recibe los diez últimos bytes. Esos bytes siguen siendo idénticos. Si, en lugar de sustituir un carácter, insertáis uno al principio, se desplazarán los bytes posteriores y también puede cambiar el contenido del segundo fragmento.

El **CRC** o control de redundancia cíclica aplica operaciones binarias para detectar errores accidentales. CRC32 y CRC32C utilizan polinomios diferentes. Aunque ambos ocupen 32 bits, debéis identificar cuál se ha utilizado antes de comparar resultados.

| Qué queréis comprobar | Mecanismo | Qué resultado obtenéis |
| --- | --- | --- |
| ¿Se lee un fragmento sin detectar daños? | El cliente de HDFS verifica los CRC durante una lectura normal. | Si hay una discrepancia puede intentar leer otra réplica disponible. |
| ¿Qué suma comunica HDFS para este fichero? | `hdfs dfs -checksum` sobre la ruta de HDFS. | Una etiqueta de algoritmo y un valor calculado según el sistema de ficheros. |
| ¿Coinciden los bytes de la descarga con el cierre de Finanzas? | `sha256sum` sobre ambos contenidos completos. | Dos huellas comparables incluso si cambia la distribución en bloques. |

En un DataNode, cada réplica tiene un fichero de datos `blk_…` y un fichero asociado `.meta` que contiene una cabecera y los CRC de sus fragmentos. El fichero oculto `.reservas.csv.crc` que observasteis al descargar con `-get -crc` en [2.3](../ut2/hdfs.md) pertenece al sistema de ficheros local de Hadoop.

**¿Cómo se lee la etiqueta de Hadoop?** En el ensayo del aula apareció `MD5-of-0MD5-of-512CRC32C`. El modo clásico combina resúmenes derivados de los CRC de los bloques. El `512` indica los bytes por fragmento y `CRC32C` identifica el algoritmo. El cero intermedio puede aparecer en un fichero de un solo bloque y no significa que se hayan calculado cero CRC.

Si cambian las fronteras de los bloques, la suma clásica puede cambiar aunque los bytes del fichero sean iguales. Algunas configuraciones permiten un CRC compuesto. Guardad siempre **algoritmo y valor**. Comparar esta salida directamente con `md5sum` o `sha256sum` mezclaría cálculos diferentes.

## Laboratorio · Dos versiones del cierre

Vais a reproducir la incidencia de forma controlada. Primero trabajaréis con ficheros locales dentro del contenedor. En [3.5](mantenimiento.md) subiréis las dos versiones a HDFS y repetiréis la comprobación después de descargarlas.

**En el equipo anfitrión.** Recuperad la carpeta del [entorno de 2.2](../ut2/ecosistema.md). Si os falta algún archivo, guardad los cuatro juntos con sus nombres originales.

| Archivo | Función |
| --- | --- |
| [compose.yaml](../assets/practicas/hotel-hadoop/compose.yaml) | Define los servicios y los volúmenes del clúster. |
| [config.env](../assets/practicas/hotel-hadoop/config.env) | Contiene los parámetros de Hadoop del aula. |
| [reservas.csv](../assets/practicas/hotel-hadoop/reservas.csv) | Representa el cierre de referencia de Finanzas. |
| [preparar_ut3.sh](../assets/practicas/hotel-hadoop/preparar_ut3.sh) | Comprueba los volúmenes e inicia los servicios. |

Con Docker activo, abrid Bash en esa carpeta. En Windows podéis utilizar Git Bash o WSL con Docker. Conservad los saltos de línea LF del script.

```bash
bash preparar_ut3.sh
docker compose ps
```

El script ajusta el propietario de un volumen vacío si hace falta. Solo inicializa un NameNode nuevo si los dos volúmenes están vacíos. Si encuentra datos sin permisos de escritura o metadatos incompletos, deteneos y revisad el aviso con el docente. Evitad formatear el almacenamiento.

Comprobad que siguen activos `namenode`, `datanode`, `resourcemanager` y `nodemanager`. A continuación entrad en el contenedor.

```bash
docker compose exec namenode bash
```

!!! info "A partir de aquí, dentro del contenedor"
    El directorio `/practicas` muestra los archivos de la carpeta compartida. Trabajaréis sobre copias en `/tmp`. Ejecutar una orden en el contenedor llamado `namenode` no convierte esa orden en una operación sobre HDFS. Mantened abierta esta terminal para los pasos siguientes.

## Paso 1 · Guardad la huella antes del cambio

Cread un directorio temporal exclusivo de vuestro ensayo. Copiad el CSV aprobado y calculad su huella antes de generar la versión candidata.

```bash
T=$(mktemp -d /tmp/ut3.XXXXXXXX) || exit 1
cd "$T" || exit 1
pwd
cp /practicas/reservas.csv aprobado.csv
sha256sum aprobado.csv > cierre.sha256
cat cierre.sha256
```

`mktemp -d` crea una carpeta nueva. `T` conserva su ruta. El operador `>` escribe la salida del comando en el manifiesto. Si usáis de nuevo ese operador sobre el mismo destino, sustituiréis el contenido anterior. **No regeneréis la referencia a partir del candidato.**

Con el archivo de 522 bytes del repositorio obtendréis esta línea.

```text
064a43be25f2fb375b0a9e448f5e5ba7a65cf52540a585c9b28fe6ed33c32621  aprobado.csv
```

La primera parte es la huella SHA-256. Son **64 cifras hexadecimales**. Cada cifra representa 4 bits, por lo que 64 × 4 = 256 bits. Al final figura el nombre que utilizará el verificador para localizar el archivo. El nombre no forma parte de los bytes que se han resumido.

??? question "Si copiáis aprobado.csv con otro nombre, ¿cambiará su huella?"
    Si los bytes son exactamente los mismos, la primera parte de la salida de `sha256sum` será idéntica. Cambiará el nombre que aparece a su lado. En el paso 3 aprovecharéis esta distinción para comprobar dos versiones con un único manifiesto.

## Paso 2 · Reproducid las seis noches de más

El siguiente comando busca al principio de línea la reserva 1 de Laredo, del canal web, con tres noches. Sustituye el 3 por un 9 y escribe la salida en **otro fichero**. El original se conserva.

```bash
sed 's/^1,Laredo,web,3,/1,Laredo,web,9,/' aprobado.csv > candidato.csv
wc -c aprobado.csv candidato.csv
sha256sum aprobado.csv candidato.csv
diff -u aprobado.csv candidato.csv
```

Leed las pruebas en ese orden. `wc -c` cuenta bytes. `sha256sum` permite comparar el contenido completo. `diff -u` enseña las líneas que han cambiado.

```text
064a43be25f2fb375b0a9e448f5e5ba7a65cf52540a585c9b28fe6ed33c32621  aprobado.csv
2ebb4d891ddcad3676fed288a0c4799036ee4d7514b8662d398218290371466f  candidato.csv
```

Aunque solo cambia un carácter, las huellas son muy diferentes. **La magnitud de la diferencia visual entre las huellas no mide cuántos bytes cambiaron.** Para localizar la modificación, buscad estas dos líneas en la salida de `diff`.

```diff
-1,Laredo,web,3,186.50
+1,Laredo,web,9,186.50
```

El signo `-` identifica la línea de la primera versión y el signo `+` la que aparece en la segunda. Cuando encuentra diferencias, `diff` devuelve el código 1. En este paso es el resultado esperado. Un código mayor que 1 indica un problema de ejecución.

??? question "¿Qué comprobaríais si las dos huellas fueran iguales?"
    Mirad la primera reserva del fichero original con `head -n 2 aprobado.csv`. Si la fila tiene otro separador, contiene comillas o ya tiene nueve noches, la expresión de `sed` puede no haber encontrado el patrón. Comprobad también que habéis pasado dos nombres distintos a `sha256sum`.

Ahora medid el efecto en el informe. El programa `awk` separa las columnas por comas, omite la cabecera con `NR>1`, suma la cuarta columna y acumula aparte las noches de Laredo. Este ejemplo funciona con el CSV sencillo del aula, sin comas dentro de los campos.

```bash
for f in aprobado.csv candidato.csv; do
  awk -F, 'NR>1 {n+=$4; if ($2=="Laredo") l+=$4}
    END {print FILENAME, NR-1, "reservas", n, "noches", l, "en Laredo"}' "$f"
done
```

| Fichero | Bytes | Reservas | Noches del grupo | Noches en Laredo |
| --- | ---: | ---: | ---: | ---: |
| `aprobado.csv` | 522 | 20 | 62 | 12 |
| `candidato.csv` | 522 | 20 | 68 | 18 |

Si vuestros resultados no coinciden, revisad la entrada antes de continuar. Guardad las dos huellas completas y la salida de `diff` junto a la tabla.

## Paso 3 · ¿Qué fichero acaba de aprobar el verificador?

Ejecutad esta orden en el directorio temporal. Antes de pulsar Intro, decidid si esperáis que el resultado sea `OK` o `FAILED`.

```bash
sha256sum -c cierre.sha256
```

??? success "¿Por qué aparece aprobado.csv: OK si tenemos una versión alterada?"
    La opción `-c` lee el manifiesto y busca cada nombre que figura en él. Solo contiene `aprobado.csv`. La orden ha verificado el original. Todavía no ha examinado `candidato.csv`. Un resultado correcto solo responde por los archivos que se han comprobado.

Ahora vais a simular que recibís una copia con el nombre que espera Finanzas. Usad una subcarpeta para que el original permanezca intacto. Los paréntesis hacen que el cambio de directorio afecte únicamente a esa comprobación.

```bash
mkdir ensayo
cp candidato.csv ensayo/aprobado.csv
(cd ensayo && sha256sum -c ../cierre.sha256)
pwd
```

El resultado esperado en la subcarpeta es **`aprobado.csv: FAILED`** o el aviso equivalente en vuestro idioma. Es la prueba de que el candidato no coincide con la referencia. `pwd` debe volver a mostrar el directorio temporal inicial.

| Mensaje | Qué ha ocurrido | Siguiente comprobación |
| --- | --- | --- |
| `OK` | El contenido leído coincide con la huella de referencia. | Confirmad la ruta, la versión y la procedencia del manifiesto. |
| `FAILED` por discrepancia | El fichero se ha leído y su huella difiere. | Conservad la copia y localizad el cambio con `diff`. |
| Archivo inexistente o sin permiso de lectura | No se ha podido calcular la huella del fichero solicitado. | Revisad `pwd`, el nombre, la ruta y los permisos. |

??? question "¿Cómo probaríais que el fallo se debe al contenido y no al nombre?"
    Los dos ficheros comprobados se llaman `aprobado.csv`, pero están en directorios distintos. Ejecutad `sha256sum aprobado.csv ensayo/aprobado.csv` desde la carpeta temporal. La segunda huella coincide con la de `candidato.csv`. Renombrar una copia no altera sus bytes.

## Un caso distinto · Cambia la huella y se mantienen las noches

Un compañero abre el CSV en otro equipo y lo guarda con finales de línea de Windows. En el original, cada línea termina en un byte LF. En la nueva copia termina en dos bytes, CR y LF. Al añadir un byte en cada una de las 21 líneas, incluidas la cabecera y la última reserva, el tamaño pasa de **522 a 543 bytes**.

| Prueba | Original LF | Copia CRLF |
| --- | ---: | ---: |
| Filas de datos | 20 | 20 |
| Noches del grupo | 62 | 62 |
| Primeras 12 cifras de SHA-256 | `064a43be25f2` | `6b9377a4aca7` |

Mostramos solo el principio de cada huella para que la tabla se lea bien. En una verificación utilizad siempre el valor completo. Si vuestra descarga ya ocupa 543 bytes, examinad los saltos de línea antes de atribuir el cambio a las reservas.

??? question "¿Aceptaríais esa copia en el hotel?"
    Si Finanzas exige conservar una copia exacta del fichero aprobado, guardad el original y solicitad una transferencia sin conversiones. Si el destino permite una transformación de formato, documentadla, comparad los registros por identificador y calculad una referencia propia para el resultado. Una huella distinta demuestra que cambiaron los bytes. Por sí sola no demuestra que cambió una estancia.

## El parte de guardia · ¿Qué podéis afirmar?

Recuperad la pregunta de Finanzas. Redactad una respuesta con tres evidencias. Separad lo que habéis observado en el laboratorio de lo que todavía tendríais que averiguar en una incidencia real.

??? example "Un posible parte para dirección"
    Los dos ficheros tienen 20 reservas y el mismo tamaño. La entrada del panel no coincide con la huella del cierre aprobado. La comparación de las filas sitúa el cambio en la reserva 1 de Laredo, que pasa de tres a nueve noches. Esto explica las seis noches de diferencia. Recomendamos conservar ambas versiones y verificar la ruta y la hora de la copia antes de volver a generar el informe.

En vuestro ensayo sabéis que `sed` introdujo la diferencia **antes de subir los datos a HDFS**. En una incidencia real, para averiguar cuándo se produjo el cambio compararíais la referencia de Finanzas, la copia inmediatamente anterior a la subida y la descarga de la misma versión. Si la copia previa ya tenía nueve noches, investigaríais la exportación y las transformaciones anteriores.

!!! tip "Dejad preparado el laboratorio de 3.5"
    Anotad la ruta que muestra `pwd` y mantened abierta la sesión. En la carpeta indicada por `$T` deben quedar `aprobado.csv`, `candidato.csv` y `cierre.sha256`. La carpeta `ensayo` puede quedarse allí. Si cerráis la terminal, volved a entrar en el mismo contenedor, asignad a `T` la ruta que anotasteis y ejecutad `cd "$T"`. Si el contenedor se ha recreado y la carpeta temporal ya no existe, repetid los pasos 1 y 2.

Guardad el manifiesto y las salidas relevantes para la [práctica integradora](practica-integradora.md). A continuación subiréis dos versiones distintas, cada una con sus propios CRC. **Si el cliente se ejecuta dentro del contenedor llamado `namenode`, ¿quién calcula las sumas y quién decide dónde se guardan los bloques?** Seguid el recorrido en [3.4 · Cliente, NameNode y DataNodes](servidor.md).

[Guía de comandos del sistema de ficheros de Hadoop](https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-common/FileSystemShell.html) · [Opciones de verificación de GNU Coreutils](https://www.gnu.org/software/coreutils/manual/html_node/cksum-common-options.html)
