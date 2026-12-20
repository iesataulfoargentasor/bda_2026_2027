---
title: "3.5 Diagnóstico y mantenimiento de HDFS"
tags:
  - Big Data
  - BDA
  - RA3
---

# 3.5 Diagnóstico y mantenimiento de HDFS

!!! tip "Laboratorio del grupo hotelero · UT3"
    [Abrir la práctica guiada](https://iesataulfoargentasor.github.io/bda-laboratorios/integridad/) · [Preparar el equipo](https://iesataulfoargentasor.github.io/bda-laboratorios/empezar/)
    Ejecutad las órdenes del PC en `bda-laboratorios`. En Ubuntu usad `python3`. Guardad las evidencias antes de cambiar de perfil.

**Falta poco para abrir el panel de las 8:00.** Finanzas cerró a las 23:00 con 20 reservas y 62 noches. El proceso de madrugada ha contado las mismas 20 reservas, pero suma 68 noches. En el [3.3](checksums.md) localizasteis la diferencia en la reserva 1 de Laredo. Ahora el responsable de sistemas os dice que HDFS informa de que el directorio está sano.

> «Si Hadoop dice que todo está bien, ¿por qué seguimos sin abrir el panel?»

Sois el equipo de guardia. Para contestar vais a reconstruir la incidencia en el Docker del aula. Primero subiréis las dos versiones sin modificar ninguna. Después pediréis una segunda copia del candidato. **El orden importa**. Si las seis noches de diferencia ya existían antes de pedir la réplica, ¿qué podría arreglar esa réplica?

Recuperad las predicciones del [3.4](servidor.md). Dejad una columna libre junto a cada una para anotar el resultado que observéis.

| Pregunta de guardia | Evidencia que vais a recoger |
| --- | --- |
| ¿Podemos leer los dos CSV completos? | Resultado de descargar cada uno desde HDFS. |
| ¿Ha vuelto lo mismo que enviamos? | Comparación de cada descarga con su propio original local. |
| ¿Qué versión corresponde al cierre? | Manifiesto de Finanzas y recuento por hotel. |
| ¿Podemos perder un DataNode y seguir leyendo? | Número de ubicaciones reales de cada bloque. |

!!! tip "Cómo trabajar en esta página"
    Ejecutad los bloques Bash por orden, uno a uno, en la misma terminal. Leed la salida antes de abrir cada explicación. Guardad la orden, la ruta y las líneas que justifican vuestra conclusión para la [fase 3 de la práctica integradora](practica-integradora.md). Los ejemplos de salida están abreviados. Utilizad en vuestro informe los valores de vuestro ensayo.

## Vídeo introductorio

**HDFS indica `HEALTHY`. ¿Abriríais el panel de 68 noches?** Acompañad al equipo de guardia en la subida y la descarga de los dos CSV. Comparad cada descarga con su origen y con el manifiesto de Finanzas. Después, seguid el mismo bloque antes, durante y después de pedir una segunda réplica en el Docker del aula.

<video controls playsinline preload="metadata" poster="../../assets/ut3/diagnostico-hdfs-portada.jpg" aria-label="3.5 Diagnóstico y mantenimiento de HDFS. ¿Abrimos el panel de las 8:00?" style="width: 100%; max-width: 960px; height: auto; border-radius: 12px;">
  <source src="../../assets/ut3/diagnostico-hdfs.mp4" type="video/mp4">
  Tu navegador no permite reproducir este vídeo. Puedes descargarlo en el enlace siguiente.
</video>

[Descargar el vídeo](../assets/ut3/diagnostico-hdfs.mp4){target="_blank" rel="noopener"} · [Leer la transcripción](../assets/ut3/diagnostico-hdfs.txt){target="_blank" rel="noopener"} · [Descargar los subtítulos](../assets/ut3/diagnostico-hdfs.es.srt){target="_blank" rel="noopener"}

## 1. Comprobad el entorno

### ¿Desde dónde estamos trabajando?

Seguís en la consola Bash del contenedor `namenode`. Recordad que allí se ejecuta vuestro cliente HDFS. Antes de hablar con el NameNode, comprobad qué va a enviar el cliente.

```bash
printf 'Directorio del ensayo: %s\n' "${T:-sin definir}"
pwd
ls aprobado.csv candidato.csv cierre.sha256
sha256sum -c cierre.sha256
sha256sum aprobado.csv candidato.csv
```

`pwd` debe mostrar el directorio temporal que figura en `T`. El manifiesto debe validar `aprobado.csv`. Anotad las dos huellas completas junto al nombre de cada fichero **antes de la subida**. En este ensayo tienen que ser distintas. Conservad el manifiesto original fuera de HDFS.

!!! warning "Si falta la variable T o alguna comprobación inicial falla"
    Deteneos. Si habéis cerrado la consola, volved al [laboratorio del 3.3](checksums.md) y preparad un ensayo nuevo. Si falla la huella del aprobado, investigad el origen. Regenerar el manifiesto con el fichero que tenéis delante eliminaría la referencia que necesitáis para comprobarlo.

### ¿A qué sistema va a llegar el CSV?

```bash
hdfs getconf -confKey fs.defaultFS
hdfs getconf -confKey dfs.replication
hdfs getconf -confKey dfs.blocksize
hdfs getconf -confKey dfs.bytes-per-checksum
hdfs getconf -confKey dfs.checksum.type
hdfs dfsadmin -report
```

Las cinco consultas con `getconf` leen la configuración que utiliza el cliente. La última orden pregunta al clúster por su estado. Buscad en el informe la capacidad restante y los DataNodes vivos.

| Dato | Referencia del aula | Interpretación para el cierre |
| --- | --- | --- |
| Sistema predeterminado | `hdfs://namenode:8020` | El cliente utilizará este servicio para resolver las rutas HDFS. |
| Replicación | `1` | Al crear un fichero se solicitará una copia por bloque. |
| Tamaño de bloque | `134217728` bytes | Cada CSV de 522 bytes cabe en un bloque de hasta 128 MiB. |
| Bytes por suma | `512` | El primer fragmento tiene 512 bytes y el último, 10. |
| Tipo de suma | `CRC32C` | Se calcula un CRC por fragmento. |
| Informe del clúster | `Live datanodes (1)` | Solo hay un DataNode vivo para guardar réplicas. |

Si aparece `file:///`, si el cliente no conecta o si no hay DataNodes vivos con espacio, revisad el [arranque de la UT2](../ut2/ecosistema.md) y el [config.env del aula](https://github.com/iesataulfoargentasor/bda-laboratorios/blob/main/config.env). No sigáis hasta identificar el clúster de prácticas.

??? question "¿Podemos afirmar ya que el candidato tiene una réplica?"
    Todavía no lo habéis subido. Sabéis qué se pedirá por defecto y cuántos nodos hay disponibles. Para saber cuántas copias existen tendréis que consultar el bloque después de escribirlo.

## 2. Dejad dos versiones separadas

### Dos rutas para un mismo ensayo

`T` identifica la carpeta local del contenedor. Vamos a construir otra ruta, `R`, dentro de HDFS. Al reutilizar el último componente de `T` podréis emparejar las evidencias locales y las remotas aunque varios equipos trabajen a la vez.

```bash
R="/user/$(id -un)/$(basename "$T")"
echo "$R"
hdfs dfs -mkdir -p "$R" &&
hdfs dfs -put aprobado.csv candidato.csv "$R/" &&
hdfs dfs -ls "$R"
```

Guardad el valor de `R`. Por ejemplo, si trabajáis como `root` y la carpeta temporal es `/tmp/ut3.aB12cD34`, la ruta HDFS será `/user/root/ut3.aB12cD34`. La vuestra tendrá otro sufijo. Usad siempre la variable.

El cliente solicita la creación de cada fichero al NameNode y envía los datos al DataNode. El listado final debe mostrar dos rutas terminadas en `aprobado.csv` y `candidato.csv`, ambas de 522 bytes. Si una subida falla, comprobad qué se llegó a crear. Evitad sobrescribir una prueba anterior.

??? question "Los dos ficheros ocupan lo mismo. ¿Cómo pueden sumar seis noches de diferencia?"
    En el CSV, tanto el carácter 3 como el 9 ocupan un byte. La sustitución conserva la longitud de la fila y del fichero. El número de noches cambia aunque el listado muestre el mismo tamaño.

### Aprended a leer el informe de bloques

```bash
hdfs fsck "$R" -files -blocks -locations
```

Leed el informe **desde la ruta hasta el bloque**. `-files` separa los ficheros, `-blocks` muestra sus bloques y `-locations` indica dónde está cada réplica. En esta consulta, `fsck` recoge el estado que conoce el NameNode. La descarga completa llegará en el paso 3.

| Buscad en la salida | Qué debéis anotar | Qué significa en este caso |
| --- | --- | --- |
| Ruta y longitud | Nombre y bytes | Se está inspeccionando la versión esperada. |
| `blk_…` y `len=…` | Identificador y tamaño de cada bloque | Un bloque de 522 bytes por fichero. |
| `Live_repl` y ubicaciones | Réplicas vivas y DataNode de cada bloque | Ambos bloques pueden residir en la misma máquina. |
| Bloques ausentes o corruptos | Contadores y rutas afectadas | Si hay avisos, guardadlos e investigadlos antes de continuar. |
| `Under-replicated blocks` | Bloques con menos copias de las solicitadas | Debería valer cero en esta ruta antes de cambiar el factor. |

Dibujad los dos bloques dentro del único DataNode. Escribid en cada uno su identificador real. Guardad este primer informe como **antes**. Más adelante consultaréis solo el candidato, así que comparad siempre el mismo bloque.

??? question "¿Hay dos réplicas del cierre porque aparecen dos bloques en el mismo DataNode?"
    Cada fichero tiene su propio bloque. Una segunda réplica del bloque del aprobado tendría el mismo identificador de bloque y estaría en otro DataNode. Incluso dos subidas de contenido idéntico pueden tener identificadores distintos. El identificador sirve para localizar el bloque, no para comparar su contenido.

### ¿Qué suma devuelve Hadoop?

```bash
for f in aprobado.csv candidato.csv; do
  hdfs dfs -checksum "$R/$f"
done
```

Copiad de cada línea la ruta, el algoritmo y el valor. En el aula apareció `MD5-of-0MD5-of-512CRC32C`. Como visteis en el [3.3](checksums.md), Hadoop combina información derivada de los CRC. Aquí las dos versiones se escribieron con los mismos ajustes y se esperan resultados distintos.

??? question "¿Con qué columna del manifiesto se compara el resultado de Hadoop?"
    Con ninguna. El manifiesto contiene un SHA-256 calculado sobre los bytes del CSV. Para comprobarlo hay que obtener esos bytes y aplicar el mismo algoritmo. Dos cadenas distintas obtenidas con algoritmos diferentes no demuestran una alteración.

## 3. Verificad de extremo a extremo

### Haced dos viajes de vuelta

En la sala de guardia hay dos preguntas distintas. Sistemas quiere saber si se ha perdido o alterado algo durante el recorrido. Finanzas quiere saber si el fichero que alimenta el panel corresponde al cierre de las 23:00. Vais a utilizar las mismas descargas para responder a ambas.

```bash
mkdir aprobado candidato &&
hdfs dfs -get "$R/aprobado.csv" aprobado/aprobado.csv &&
hdfs dfs -get "$R/candidato.csv" candidato/aprobado.csv &&
echo "Dos descargas completas"
```

Si no aparece el mensaje final, deteneos y conservad el error. La cadena con `&&` se interrumpe en la primera orden que falla. Si ya existían las carpetas, comprobad de qué ensayo son. Si aparece un error de lectura, no saquéis conclusiones a partir de una descarga parcial.

¿Por qué las dos descargas se llaman `aprobado.csv`? Leed `cat cierre.sha256`. El manifiesto incluye ese nombre y `sha256sum -c` lo busca en la carpeta desde la que se ejecuta. Las carpetas separadas permiten usar el mismo manifiesto sin editarlo y conservan la procedencia de cada copia.

### Primera comparación · ¿Ha vuelto lo que salió?

```bash
sha256sum aprobado.csv aprobado/aprobado.csv
sha256sum candidato.csv candidato/aprobado.csv
```

Comparad las dos líneas de cada pareja con la huella anotada **antes** de la subida. La primera pareja debe conservar la huella del aprobado y la segunda, la del candidato. Si alguna no coincide, revisad nombres, rutas y versiones antes de atribuir el cambio a un componente del clúster.

??? question "Si el candidato regresa con la misma huella que tenía al salir, ¿podemos publicarlo?"
    Habéis comprobado el viaje de ida y vuelta del candidato. Falta averiguar si ese era el fichero autorizado. Una copia exacta de una versión equivocada conserva también el error.

### Segunda comparación · ¿Ha vuelto el cierre de Finanzas?

```bash
(cd aprobado && sha256sum -c ../cierre.sha256)
(cd candidato && sha256sum -c ../cierre.sha256)
```

Los paréntesis crean un subshell para cada comprobación. Al terminar seguís en `T`. Esperamos un resultado correcto en la primera y un **fallo de coincidencia** en la segunda. Leed el mensaje exacto. Si indica que falta el manifiesto o que no se pudo abrir el fichero, la comparación está pendiente.

### Localizad las seis noches

```bash
diff -u aprobado/aprobado.csv candidato/aprobado.csv
```

En la salida, los signos de las filas indican qué línea sale de la primera versión y cuál entra en la segunda. El código de salida 1 de `diff` indica que encontró diferencias. Un valor mayor indica un error de ejecución.

```text
-1,Laredo,web,3,186.50
+1,Laredo,web,9,186.50
```

La clave sigue siendo 1. El hotel, el canal y el importe se mantienen. El cuarto campo pasa de 3 a 9. Comprobad ahora el efecto sobre los dos indicadores del panel utilizando **las descargas**.

```bash
for f in aprobado/aprobado.csv candidato/aprobado.csv; do
  awk -F, 'NR>1 {n+=$4; if ($2=="Laredo") l+=$4}
    END {print FILENAME, NR-1, "reservas", n, "noches", l, "en Laredo"}' "$f"
done
```

| Evidencia | Aprobado | Candidato |
| --- | --- | --- |
| Lectura HDFS completa | Correcta | Correcta |
| Huella frente a su propio origen | Coincide | Coincide |
| Huella frente al manifiesto de Finanzas | Coincide | Difiere |
| Reservas | 20 | 20 |
| Noches en Laredo | 12 | 18 |
| Noches del grupo | 62 | 68 |
| Noches del resto del grupo | 62 − 12 = 50 | 68 − 18 = 50 |

??? question "¿Qué evidencia sitúa el cambio antes de la escritura en HDFS?"
    Ya habíais observado el cambio de la reserva 1 en los originales locales del 3.3. Las huellas registradas antes de la subida eran distintas y cada descarga conserva la de su propio origen. En este ensayo el candidato llegó al cliente con nueve noches. Si solo tuvierais el resultado final de fsck, no podríais fechar el cambio.

??? question "¿Por qué interesa calcular las noches del resto de hoteles?"
    Las seis noches adicionales de Laredo explican toda la diferencia neta del grupo. El total de 50 podría ocultar cambios que se compensasen en otros hoteles. En este caso, la comparación línea a línea permite comprobar que solo cambia una fila.

## 4. Observad una réplica pendiente

### Antes de intervenir

Dirección plantea guardar dos copias del candidato para evitar otro incidente. Separad las dos cuestiones. Una segunda réplica en otro nodo mejoraría la disponibilidad ante una avería. ¿Qué valor de la reserva 1 copiaría?

!!! warning "Solo en la ruta temporal del Docker del aula"
    Confirmad que hay un único DataNode vivo, que el objetivo inicial es 1 y que la ruta termina en vuestro `candidato.csv`. Aplicad el cambio únicamente a ese fichero. Si indicáis un directorio, `-setrep` puede modificar todos sus ficheros. Evitad `-w`, que esperaría a que se alcanzase el objetivo.

```bash
echo "$R/candidato.csv"
hdfs dfs -ls "$R/candidato.csv"
hdfs fsck "$R/candidato.csv" -files -blocks -locations
```

En el listado de un fichero replicado, el número que sigue a los permisos indica el factor solicitado. Contrastadlo con las ubicaciones de `fsck`. Antes de intervenir deben coincidir.

### Durante el cambio

```bash
hdfs dfs -setrep 2 "$R/candidato.csv"
hdfs dfs -ls "$R/candidato.csv"
hdfs fsck "$R/candidato.csv" -files -blocks -locations
```

Guardad el informe **durante** el cambio. Estas líneas abreviadas del [ensayo del aula](https://github.com/iesataulfoargentasor/bda_2026_2027/actions/runs/50390760671) pueden aparecer juntas.

```text
Target Replicas is 2 but found 1 live replica(s)
Status: HEALTHY
```

El NameNode ha aceptado el objetivo 2. El único DataNode ya tiene una réplica de ese bloque. Guardar otro ejemplar en el mismo nodo dejaría las dos copias expuestas a la misma avería. HDFS necesita otro DataNode apto para completar la petición.

??? question "¿Cómo pueden aparecer HEALTHY y una réplica pendiente a la vez?"
    En este caso el NameNode conoce una réplica viva y el bloque no figura como perdido. Queda pendiente una copia para alcanzar el objetivo. La última línea del informe no garantiza por sí sola el nivel de redundancia ni que se hayan leído todos los bytes.

Ahora intentad leer el fichero mientras falta esa copia. La redirección guarda el contenido en una ruta local. Solo calculamos las huellas si la lectura termina correctamente.

```bash
hdfs dfs -cat "$R/candidato.csv" > lectura.csv &&
sha256sum lectura.csv candidato.csv
```

Las dos huellas deberían coincidir. Habéis vuelto a obtener el candidato de 68 noches. Si aparece un error, conservadlo y restableced igualmente la configuración del ensayo.

### Después del cambio

```bash
hdfs dfs -setrep 1 "$R/candidato.csv"
hdfs dfs -ls "$R/candidato.csv"
hdfs fsck "$R/candidato.csv" -files -blocks -locations
```

Guardad el informe **después**. Si interrumpisteis el ensayo, recuperad la ruta anotada, comprobad que es la vuestra y ejecutad este último bloque. Comparad los tres momentos.

| Momento | Objetivo | Réplicas vivas | Copias pendientes | ¿Qué cambió? |
| --- | --- | --- | --- | --- |
| Antes | 1 | 1 | 0 | Estado inicial del aula. |
| Durante | 2 | 1 | 1 | El NameNode registró un objetivo mayor. |
| Después | 1 | 1 | 0 | Se recuperó el objetivo inicial. |

??? question "¿Hemos reparado una réplica al desaparecer el aviso?"
    No se ha creado ninguna copia. El número de ubicaciones ha permanecido en uno. En el laboratorio hemos deshecho un cambio temporal. Si la política del hotel exigiese dos copias, habría que recuperar o añadir capacidad en otro DataNode apto y confirmar las dos ubicaciones.

??? question "¿Qué pasaría si ahora se averiase el único DataNode?"
    El NameNode podría seguir conociendo las rutas, pero el cliente carecería de una réplica accesible para leer esos bloques. Si la pérdida fuese definitiva, necesitaríais una copia independiente. Por eso habéis conservado el cierre de Finanzas.

## 5. Preparad el parte de mantenimiento

### Decidid qué incidencia estáis tratando

En una guardia real recibiréis señales incompletas. Empezad por la observación concreta. Para cada caso de la tabla, tapad la última columna e indicad qué evidencia pediríais antes de cerrar el aviso.

| Señal | Primera actuación | Evidencia necesaria para cerrar |
| --- | --- | --- |
| Menos réplicas que las previstas | Revisar nodos vivos, capacidad y destinos posibles con el equipo de sistemas. | Ubicaciones suficientes según la política y lectura correcta. |
| Fallo de checksum al leer | Guardar el error, identificar bloque y réplicas, comprobar si el cliente ha podido leer otra copia sana. | Lectura verificada, huella esperada y redundancia recuperada. |
| Bloque sin copia accesible | Revisar conectividad y estado de los nodos. Localizar una copia independiente si se confirma la pérdida. | Datos recuperados en otra ruta, verificados y accesibles para el proceso. |
| Lectura correcta y SHA-256 distinto al del cierre | Apartar la versión candidata del panel y revisar el origen del lote. | Versión autorizada verificada y cifras conciliadas. |
| Huella correcta y panel con 68 noches | Revisar la ruta que consume el proceso, los filtros, las uniones y la actualización del panel. | Ejecución repetida con la entrada correcta y totales validados por Finanzas. |

No editéis los ficheros internos del DataNode, no desactivéis las comprobaciones y no borréis el candidato. El diagnóstico debe poder repetirse a partir de las evidencias conservadas.

### ¿Qué le diríais a dirección a las 8:00?

Redactad tres frases. Indicad si abriríais el panel actual, qué dato justifica la decisión y qué falta para levantar el bloqueo. Evitad enviar a dirección una captura de la terminal sin explicar su efecto sobre el cierre.

??? success "Comparad vuestro mensaje con una propuesta de guardia"
    Mantenemos en pausa el panel de 68 noches porque supera en seis el cierre aprobado, todas ellas en la reserva 1 de Laredo. Hemos comprobado que el fichero candidato ya contenía esa diferencia antes de almacenarlo y que el cierre de Finanzas conserva las 62 noches. Abriremos el panel cuando el proceso lea la versión recuperada y confirmemos 20 reservas, 62 noches en el grupo y 12 en Laredo.

### ¿Qué dejaríais preparado para mañana?

- **Al cerrar a las 23:00**, Finanzas conserva el manifiesto, la hora de corte y los totales por hotel junto con una copia protegida del lote.
- **Antes de alimentar el panel**, el equipo de datos comprueba la versión de entrada y concilia los indicadores. Si hay diferencias, aparta el lote y registra la ruta afectada.
- **Durante la operación**, sistemas vigila los nodos y los bloques con réplicas insuficientes. Tras intervenir, compara el estado anterior y posterior con la política acordada.
- **En los ensayos de recuperación**, el equipo de guardia mide cuánto tarda en restaurar, validar y volver a servir el cierre.

!!! tip "Continuad en la misma sesión"
    Conservad `T`, `R`, los dos CSV originales, `cierre.sha256` y las descargas. Dejad el candidato en su ruta con factor 1. En el [3.6 · Migración y recuperación con DistCp](migracion.md) restauraréis el aprobado en una ruta nueva y comprobaréis si el proceso puede volver a trabajar con él.

[Guía de administración de HDFS](https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HDFSCommands.html) · [Comandos del sistema de ficheros](https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-common/FileSystemShell.html)

## Ampliación · Comprobar dos copias reales

Terminada la secuencia manual hasta 3.6, exportad las evidencias y salid de Bash. Desde el PC, iniciad el escenario de tres DataNodes.

```bash
python aula.py parar
python aula.py iniciar ut3-integridad
python aula.py probar ut3-integridad
```

Anotad la ruta nueva que muestra la prueba. En el informe de bloques buscad `Live_repl=2` para el aprobado y `Live_repl=1` para el candidato. ¿Qué evidencia faltaba cuando solo disponíais de un DataNode?
