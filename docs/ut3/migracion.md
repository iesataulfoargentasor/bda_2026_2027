---
title: "3.6 Migración y recuperación con DistCp"
tags:
  - Big Data
  - BDA
  - RA3
---

# 3.6 Migración y recuperación con DistCp

!!! tip "Laboratorio del grupo hotelero · UT3"
    [Abrir la práctica guiada](https://iesataulfoargentasor.github.io/bda-laboratorios/migracion/) · [Preparar el equipo](https://iesataulfoargentasor.github.io/bda-laboratorios/empezar/)
    Ejecutad las órdenes del PC en `bda-laboratorios`. En Ubuntu usad `python3`. Guardad las evidencias antes de cambiar de perfil.

**El panel de las 8:00 sigue en pausa.** En el [3.5](mantenimiento.md) demostrasteis que HDFS devolvió exactamente lo que recibió. El candidato conserva 20 reservas y 68 noches. En la reserva 1 de Laredo aparecen nueve noches donde Finanzas había aprobado tres. Volver a copiar ese candidato conservaría también las seis noches de más.

La responsable de recepción os pregunta si ya puede consultar el cierre. Mientras tanto, dirección quiere que, a partir de mañana, cada cierre quede guardado en un segundo clúster. Tenéis dos trabajos con plazos distintos.

| Encargo | Pregunta que debéis contestar | Evidencia que entregaréis |
| --- | --- | --- |
| Recuperar el servicio de hoy | ¿Qué ruta puede leer el proceso para obtener las 62 noches aprobadas? | Ruta nueva, lectura completa, huella, recuentos y tiempo medido. |
| Preparar la migración de mañana | Si perdemos el clúster principal, ¿qué versión podremos recuperar? | Inventario del lote, destino independiente, criterios de aceptación y procedimiento de vuelta. |

!!! tip "Cómo seguir el apartado"
    Empezad por diseñar la copia entre dos clústeres sobre el papel. Después, en la [restauración del aula](#restauracion-que-si-podeis-ensayar-en-clase), recuperaréis el CSV local de Finanzas en el HDFS de Docker. Al final podréis practicar DistCp dentro del mismo clúster. Solo la restauración forma parte de la fase 3 de la [práctica integradora](practica-integradora.md).

## Vídeo introductorio

**¿Podemos reabrir el panel si la copia ha terminado correctamente?** Buscad tres errores en el inventario del lote y seguid la restauración del cierre de Finanzas en una ruta nueva. Después, comparad lo que mide vuestro cronómetro en Docker con el tiempo que necesita el hotel para volver a prestar el servicio.

<video controls playsinline preload="metadata" poster="../../assets/ut3/migracion-distcp-portada.jpg" aria-label="3.6 Migración y recuperación con DistCp. ¿Podemos consultar ya el cierre de anoche?" style="width: 100%; max-width: 960px; height: auto; border-radius: 12px;">
  <source src="../../assets/ut3/migracion-distcp.mp4" type="video/mp4">
  Tu navegador no permite reproducir este vídeo. Puedes descargarlo en el enlace siguiente.
</video>

[Descargar el vídeo](../assets/ut3/migracion-distcp.mp4){target="_blank" rel="noopener"} · [Leer la transcripción](../assets/ut3/migracion-distcp.txt){target="_blank" rel="noopener"} · [Descargar los subtítulos](../assets/ut3/migracion-distcp.es.srt){target="_blank" rel="noopener"}

## Acordad qué se va a copiar

### Elegid una versión y una hora de corte

Llamaremos `lote-023` al cierre de las 23:00. En el aula contamos con un CSV. Imaginad ahora que en producción también hay un fichero de cobros. Mientras se ejecuta la copia, recepción sigue aceptando reservas.

| Hora | Qué sucede en el hotel | Qué puede llegar al destino |
| --- | --- | --- |
| 23:00 | Finanzas cierra el día con 20 reservas. | El proceso copia el fichero de reservas con 20 filas de datos. |
| 23:03 | Recepción registra una nueva reserva y cobra una señal. | La nueva operación pertenece al siguiente corte. |
| 23:05 | El proceso copia los cobros desde el directorio que sigue activo. | Llega una señal asociada a una reserva que falta en el cierre. |

Cada fichero podría coincidir byte a byte con lo que se leyó en su momento. Al cruzarlos por identificador, faltaría la reserva de la señal. Para evitarlo, pedid a la aplicación que termine las escrituras del cierre y publique juntos los ficheros de esa versión en una carpeta que ya no modifique. También podéis utilizar una instantánea tomada después de coordinar ese cierre.

??? question "¿Bastaría con arrancar las dos copias a las 23:00?"
    El inicio simultáneo no garantiza que las lecturas terminen antes del siguiente cambio. Lo decisivo es que ambas lean el mismo corte acordado. Si la aplicación todavía está registrando un cobro, una instantánea puede conservar esa operación a medias.

### Preparad el inventario de salida

El inventario es la lista contra la que aceptaréis o rechazaréis el destino. Registrad una fila por fichero y conservad una copia protegida de la referencia fuera del directorio que vais a sustituir. Para el fichero del aula podéis completar esta ficha con lo obtenido en [3.3](checksums.md) y [3.5](mantenimiento.md).

| Campo | Valor del ejemplo | Para qué lo necesitaréis |
| --- | --- | --- |
| Corte y versión | 23:00, `lote-023` | Evitar mezclar cierres de días distintos. En producción, añadid fecha y zona horaria. |
| Ruta relativa | `aprobado.csv` | Localizar el mismo fichero aunque cambie la raíz del almacén. |
| Longitud | 522 bytes | Detectar una copia truncada. El candidato también mide 522 bytes. |
| SHA-256 | Empieza por `064a43be25f2` | Comparar los 64 caracteres del manifiesto original. El prefijo solo ayuda a reconocerlo. |
| Claves | Una aparición de cada identificador del 1 al 20 | Detectar ausencias o duplicados aunque se conserven 20 filas. |
| Indicadores | 62 noches, 12 de ellas en Laredo | Conciliar el fichero con el cierre del negocio. |
| Acceso | Propietario, grupo, permisos y, si procede, ACL y atributos extendidos | Comprobar que el proceso autorizado puede leerlo y que la copia mantiene las restricciones. |

??? question "¿Por qué no crear el manifiesto después de copiar, directamente en el destino?"
    Esa huella describe lo que ha llegado. Si se eligió el candidato de 68 noches, su propia huella volverá a validarlo. Necesitáis una referencia anterior a la transferencia, asociada al cierre que autorizó Finanzas.

## ¿Qué protege cada copia?

En el laboratorio anterior pedisteis dos réplicas y solo había un DataNode. Imaginad que el grupo amplía el clúster y consigue tres réplicas del candidato. Si perdéis un nodo, todavía podréis leer las nueve noches de la reserva 1. Para recuperar las tres originales necesitáis conservar otra **versión**.

| Mecanismo | Incidencia que ayuda a resolver | Límite que queda en el hotel |
| --- | --- | --- |
| Réplicas HDFS en nodos distintos | Se avería un DataNode y el cliente puede leer otra réplica sana. | Todas las réplicas representan la misma versión. |
| Distribución entre racks | Un armario pierde alimentación y hay copias accesibles en otro. | Deben existir destinos adecuados y una topología bien configurada. |
| Codificación de borrado | Se reconstruyen unidades perdidas mediante datos y paridad dentro del límite de la política. | Reconstruir consume CPU y red. Tampoco recupera por sí sola el cierre de ayer. |
| Instantánea HDFS | Se necesita volver a un estado anterior conservado del directorio. | Depende del clúster que almacena la instantánea. |
| Respaldo independiente y versionado | Se pierde el clúster principal o se sustituye el lote por una versión errónea. | Hay que proteger las versiones anteriores y ensayar la recuperación. |

**¿Cuánto espacio supone?** Retomad el volumen del [3.2](volumen.md). Para 600 GB de datos en franjas completas, tres réplicas consumen 1.800 GB. Con una política RS(6,3), cada seis unidades de datos llevan tres de paridad. Serían 600 GB de datos más 300 GB de paridad, 900 GB en total. El espacio adicional pasa del 200 % al 50 % en este cálculo ideal.

Quedan fuera los metadatos y el efecto de las franjas incompletas. No apliquéis esos porcentajes directamente a nuestro CSV de 522 bytes. El Docker de un solo DataNode tampoco permite ensayar esa distribución. Podéis ampliar el ejemplo en la [guía de codificación de borrado de HDFS](https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HDFSErasureCoding.html).

??? question "Si guardamos cada noche el cierre en un segundo clúster bajo el mismo nombre, ¿qué puede salir mal?"
    Una actualización puede reemplazar el último cierre bueno por el candidato erróneo. Reservad una ruta por versión, limitad quién puede modificarla y conservad el lote anterior hasta verificar la recuperación del nuevo.

## Cómo plantearíais DistCp entre dos clústeres

### Seguid el viaje de un fichero

**DistCp** significa *Distributed Copy*. Cuando el grupo tiene miles de ficheros de distintos hoteles, un único programa que los copia en serie puede tardar demasiado. DistCp prepara una lista de rutas y utiliza MapReduce para repartir el trabajo entre tareas de copia llamadas *mapas*.

1. El equipo de guardia identifica la versión cerrada y reserva una ruta de entrada fuera del panel.
2. El cliente de DistCp enumera los ficheros de origen y prepara el trabajo. En un entorno con YARN, este asigna recursos para ejecutar las tareas.
3. Cada mapa actúa como cliente de los dos sistemas. Consulta los metadatos, lee de los DataNodes de origen y escribe en los de destino, siguiendo el recorrido del [3.4](servidor.md).
4. El equipo revisa el resultado del trabajo y contrasta el destino con el inventario de Finanzas antes de autorizar su uso.

Por eso hay que verificar que **los equipos que ejecutan los mapas** resuelven los nombres de ambos clústeres, alcanzan sus servicios y disponen de las credenciales y permisos necesarios. Poder listar el origen desde vuestro portátil solo comprueba una parte del recorrido.

??? question "¿Cuatro mapas terminarán siempre en la cuarta parte de tiempo?"
    Si el lote contiene un único CSV pequeño, apenas hay trabajo que repartir y arrancar MapReduce puede costar más que copiar el fichero. Con muchos ficheros, varios mapas pueden aprovechar recursos disponibles hasta que la red, los discos o el clúster limiten la transferencia.

### Interpretad la orden antes de utilizarla

!!! warning "Ejemplo de diseño para dos clústeres"
    `origen` y `respaldo` son nombres ficticios. No ejecutéis esta orden en el Docker del aula. Para el ejemplo suponemos que el directorio de destino está reservado para este lote y que el panel todavía no lo consulta.

```bash
hadoop distcp -update -pugpt \
  hdfs://origen:8020/cierres/lote-023/ \
  hdfs://respaldo:8020/entrada/lote-023/
```

| Parte de la orden | Cómo se interpreta | Qué comprobaréis |
| --- | --- | --- |
| `hadoop distcp` | Lanza el trabajo de copia distribuida. | Identificador del trabajo, estado final e informe de ficheros. |
| `-update` | Copia entradas nuevas o que detecta como diferentes según las comprobaciones disponibles. | Qué se copió y qué se omitió. Pueden quedar ficheros adicionales en destino. |
| `-pugpt` | Tras `-p` se piden usuario (`u`), grupo (`g`), permisos (`p`) y tiempos (`t`). | Que las identidades sean válidas y el usuario pueda conservar esos atributos. |
| Primera URI | Clúster y directorio de origen. | Se lee el lote cerrado, fuera de la carpeta activa de recepción. |
| Segunda URI | Clúster y directorio de entrada. | La ruta pertenece al ensayo previsto y conserva separadas las versiones. |

Con `-update` se copia el **contenido** del directorio de origen. Para este ejemplo, seguid la ruta relativa `aprobado.csv`.

```text
Origen    hdfs://origen:8020/cierres/lote-023/aprobado.csv
Destino   hdfs://respaldo:8020/entrada/lote-023/aprobado.csv
```

No añadáis otro `lote-023` al final. Antes de mover todo el histórico, comprobad la estructura con un lote pequeño. Si necesitáis conservar listas de control de acceso (ACL) o atributos extendidos, revisad las opciones `a` y `x` de preservación y el soporte en ambos sistemas. Si DistCp omite un fichero que ya existe, verificad sus permisos igualmente. Un cambio exclusivo de metadatos puede quedar pendiente con `-update`.

??? question "¿Usaríais como origen la carpeta completa del ensayo del 3.5?"
    Incluiríais también el candidato. Un proceso que lea todos los CSV de esa carpeta podría sumar 62 y 68, es decir, 130 noches. Construid la entrada con los ficheros autorizados y conservad las evidencias rechazadas en una ubicación separada del consumo.

## ¿Cuándo se puede aceptar la migración?

### Un trabajo terminado y un lote incompleto

Imaginad que se corta la red a mitad de la copia. Conservad el identificador del trabajo, el informe y la ruta de entrada. Mientras investigáis, el panel debe seguir separado de esa carpeta. Verificad que el origen continúa cerrado, corregid el fallo y repetid la copia sobre la entrada de ese mismo lote. Revisad tanto las entradas copiadas como las omitidas y fallidas.

Tras el reintento, un compañero os entrega este inventario de ejemplo. Usamos letras para abreviar las huellas completas. Intentad identificar **tres problemas** antes de desplegar la respuesta.

| Ruta relativa | Inventario de origen | Inventario de destino |
| --- | --- | --- |
| `aprobado.csv` | 522 bytes, huella A | 522 bytes, huella B |
| `cobros.csv` | Huella C | Ausente |
| `hoteles.csv` | Huella D | Huella D |
| `candidato.csv` | Ausente | Huella B |

??? question "¿Qué le responderíais al compañero que propone dar el lote por bueno?"
    Falta cobros.csv, sobra candidato.csv y aprobado.csv contiene otros bytes. Revisad si se seleccionó la versión correcta y si alguien reutilizó el destino. Conservad las evidencias y preparad una entrada limpia si no podéis asegurar su procedencia. No autoricéis el lote.

Habéis comparado en los dos sentidos. **Del origen al destino** se detectan las ausencias y se contrastan las huellas. **Del destino al origen** se descubren las entradas inesperadas. El segundo recorrido evita que un fichero de otro día acabe sumándose al cierre. La orden anterior no propaga automáticamente los borrados.

### Probad también el camino de vuelta

Una vez validada la entrada, proteged la versión aceptada en el respaldo. Para ensayar una pérdida del principal, elegid ese respaldo como **origen** y un directorio nuevo del sistema de recuperación como **destino**. Nunca ensayéis escribiendo encima de la última versión utilizable. Repetid inventario, permisos, lectura completa y conciliación sobre lo que ha vuelto.

??? question "El administrador abre el CSV y la huella coincide, pero el panel recibe Permission denied. ¿Ha terminado la recuperación?"
    Falta la prueba con la identidad que ejecuta el panel. Revisad su grupo, los permisos de recorrido de los directorios y los de lectura del fichero. Corregid el acceso necesario y repetid la prueba con esa identidad antes de dar el servicio por recuperado.

Consultad la [guía de DistCp de Apache Hadoop](https://hadoop.apache.org/docs/current/hadoop-distcp/DistCp.html) para interpretar las opciones de la versión instalada.

## Restauración que sí podéis ensayar en clase

Volved a la misma terminal Bash del contenedor `namenode` que utilizasteis en el [3.5](mantenimiento.md). Suponed que el proceso solo conoce la ruta candidata. El CSV local de Finanzas representa la copia que habéis rescatado. Como está en el mismo equipo, este ensayo permite comprobar los pasos de recuperación, pero no protege frente a la pérdida del portátil.

### Paso 1 · Reconoced las rutas

```bash
pwd
printf 'Carpeta local: %s\nRuta HDFS: %s\n' "$T" "$R"
ls aprobado.csv candidato.csv cierre.sha256
hdfs dfs -ls "$R"
```

Comprobad que `pwd` coincide con `T`, que `R` es la ruta de vuestro ensayo y que el candidato ha vuelto al factor 1. Si faltan las variables, recuperad las rutas que anotasteis en el 3.5 antes de continuar. Si habéis perdido los ficheros locales, repetid la preparación del [3.3](checksums.md) y el laboratorio del [3.5](mantenimiento.md).

| Ruta | Función durante la prueba |
| --- | --- |
| `$T/aprobado.csv` y `$T/cierre.sha256` | Fuente local y referencia original de Finanzas. |
| `$R/candidato.csv` | Evidencia HDFS de las 68 noches. Se conserva intacta. |
| `$R/recuperado/aprobado.csv` | Nueva entrada HDFS que proponéis al proceso. |
| `$T/vuelta/aprobado.csv` | Descarga desde la ruta recuperada. Se utilizará para validar el resultado. |

### Paso 2 · Preparad la conciliación

Definid esta función en la terminal. Todavía no ejecuta la recuperación. Recibe una ruta local, interpreta el CSV sencillo del aula y comprueba las condiciones acordadas.

```bash
conciliar() {
  awk -F, 'NR>1 {s+=$4; ids[$1]++; if ($2=="Laredo") l+=$4}
    END {for(i=1;i<=20;i++) if(ids[i]!=1) fallo=1
         print NR-1, s, l
         exit (fallo || NR!=21 || s!=62 || l!=12)}' "$1"
}
```

`NR>1` salta la cabecera. La primera columna identifica la reserva, la segunda contiene el hotel y la cuarta indica las noches. `ids[$1]++` cuenta cuántas veces aparece cada clave. El bucle final exige una aparición de cada identificador del 1 al 20. Contamos 21 líneas porque hay una cabecera y 20 filas de datos.

Probad primero el control con las dos versiones conocidas. Si el control aceptase ambas, no serviría para decidir qué publicar.

```bash
conciliar aprobado.csv && echo "Cierre aceptado"
conciliar candidato.csv || echo "Revisad el candidato y los mensajes de error"
```

Esperad `20 62 12` para el aprobado y `20 68 18` para el candidato. Si veis un error de apertura, resolvedlo antes de interpretar el rechazo.

??? question "¿Por qué comprobar las claves si ya tenemos el número de reservas y el total de noches?"
    En el CSV, las reservas 2 y 20 son de Laredo y tienen dos noches cada una. Sustituir la fila 20 por una segunda copia de la fila 2 mantendría los tres totales. El control de claves detectaría la repetición del 2 y la ausencia del 20.

### Paso 3 · Restaurad y medid en una sola ejecución

Leed primero la secuencia completa. Al pegarla en Bash como un bloque, el cronómetro incluye la comprobación inicial, la creación de la ruta, la subida, la descarga y la conciliación. Así evitáis medir el tiempo que tardáis en leer los apuntes entre órdenes.

```bash
(
  set -e
  test -n "$T" && test -n "$R" && test "$PWD" = "$T" || {
    echo "Revisad T, R y el directorio actual"; exit 1
  }
  inicio=$SECONDS
  sha256sum -c cierre.sha256
  hdfs dfs -mkdir "$R/recuperado"
  hdfs dfs -put aprobado.csv "$R/recuperado/"
  mkdir vuelta
  hdfs dfs -get "$R/recuperado/aprobado.csv" vuelta/
  (cd vuelta && sha256sum -c ../cierre.sha256)
  conciliar vuelta/aprobado.csv
  printf 'Controles del lote superados en %s segundos\n' "$((SECONDS-inicio))"
)
```

El bloque entre paréntesis se ejecuta en una sesión secundaria. `set -e` interrumpe esa secuencia si falla una de las órdenes de recuperación. La terminal principal conserva `T`, `R` y la función. `SECONDS` mide segundos enteros en Bash. Anotad vuestro valor real.

| Momento | Qué demuestra el resultado |
| --- | --- |
| Primer `sha256sum -c` | La fuente local coincide con el manifiesto original. |
| `-mkdir` y `-put` | Se ha creado una ruta nueva y se ha escrito el fichero. |
| `-get` y segundo `sha256sum -c` | Se puede leer la copia de HDFS completa y sus bytes coinciden con la referencia. |
| `conciliar vuelta/aprobado.csv` | La descarga conserva las claves y devuelve `20 62 12`. |

!!! warning "Si falta el mensaje final"
    Localizad la primera orden que falló y guardad el error. Si ya existe `vuelta` o `recuperado`, averiguad de qué ensayo procede. No borréis las evidencias ni forcéis una sobrescritura. Para repetir desde cero podéis preparar otro ensayo del 3.3 y 3.5 con rutas nuevas. Si falla la huella inicial, solicitad otra fuente verificada.

??? question "¿Qué fallo pasaría inadvertido si al final ejecutásemos conciliar aprobado.csv?"
    Volveríais a comprobar el original local. Aunque el proceso hubiese descargado otro fichero, seguiríais obteniendo 62 noches. La evidencia de recuperación debe salir de vuelta/aprobado.csv.

### Paso 4 · Indicad qué debe leer el panel

```bash
ENTRADA="$R/recuperado/aprobado.csv"
echo "$ENTRADA"
hdfs dfs -ls "$ENTRADA"
hdfs fsck "$ENTRADA" -files -blocks -locations
hdfs dfs -checksum "$ENTRADA"
```

Completad la fila **Recuperada** de la práctica con la ruta real, el bloque, las ubicaciones, el algoritmo de Hadoop, la lectura y la comparación SHA-256. Conservad también la hora del ensayo y la duración medida.

Ahora simulad la lectura del proceso desde esa ruta exacta. La opción `pipefail` permite detectar un fallo de HDFS aunque el último programa de la tubería termine correctamente.

```bash
(
  set -o pipefail
  hdfs dfs -cat "$ENTRADA" | conciliar - &&
  echo "Lectura de prueba conciliada"
)
```

El guion indica a `awk` que lea los datos de la tubería. Esta vez los bytes llegan desde la ruta que habéis seleccionado para el proceso. La salida esperada vuelve a ser `20 62 12`.

??? question "¿Asignar ENTRADA cambia la configuración del panel del hotel?"
    Solo habéis elegido una ruta en vuestra terminal y simulado la lectura. En producción hay que configurar el proceso con esa ruta, ejecutarlo con su usuario, refrescar el panel y comprobar las cifras y la hora de corte visibles. Conservad la configuración anterior y una versión validada a la que volver si falla el cambio.

## Ensayo opcional de DistCp en Docker

El [entorno de la UT2](../ut2/ecosistema.md) incluye YARN. Podéis practicar la mecánica de DistCp copiando **solo el directorio recuperado** a otra carpeta del mismo HDFS. El destino será hermano de `recuperado`, de modo que quede fuera del directorio que vais a copiar.

### Comprobad que hay recursos

```bash
yarn node -list
hdfs dfs -ls "$R/recuperado"
```

Buscad un NodeManager en estado `RUNNING` y comprobad que solo aparece el CSV aprobado en el listado HDFS. El NodeManager ofrece recursos para las tareas de cálculo. El DataNode que consultasteis en el 3.5 guarda bloques. Tener uno disponible no demuestra que el otro lo esté.

Si YARN no tiene recursos disponibles, dejad esta ampliación pendiente. La restauración anterior sigue siendo válida. Para un ensayo nuevo, elegid una ruta de destino que todavía no exista.

```bash
DESTINO="$R/ensayo-distcp"
hdfs dfs -mkdir "$DESTINO" &&
hadoop distcp -m 1 -update "$R/recuperado/" "$DESTINO/" &&
hdfs dfs -ls "$DESTINO"
```

Aquí `-m 1` limita el trabajo a un mapa de copia porque solo hay un fichero pequeño. Ambas rutas usan el HDFS predeterminado. Anotad el identificador de la aplicación y revisad el estado en la consola de YARN del aula, en el puerto 8088. Si el trabajo queda en `ACCEPTED`, comprobad los recursos disponibles antes de enviar otro.

Cuando el trabajo termine correctamente, buscad `aprobado.csv` directamente en `DESTINO`. Volved a leerlo y utilizad la referencia de Finanzas.

```bash
mkdir vuelta-distcp &&
hdfs dfs -get "$DESTINO/aprobado.csv" vuelta-distcp/ &&
(cd vuelta-distcp && sha256sum -c ../cierre.sha256) &&
conciliar vuelta-distcp/aprobado.csv &&
echo "Copia de DistCp verificada"
```

??? question "¿Qué habéis probado si la copia de DistCp se valida?"
    Habéis lanzado un trabajo, comprobado la ubicación final y leído el contenido. Las dos rutas dependen del mismo DataNode. Si ese nodo se pierde de forma definitiva, ambas pueden quedar inaccesibles. Sigue pendiente demostrar la recuperación desde otro clúster.

### Ampliación · Ida y vuelta entre dos clústeres

Al acabar el recorrido manual, guardad vuestras evidencias fuera del contenedor y salid con `exit`. Ejecutad en el PC

```bash
python aula.py parar
python aula.py iniciar ut3-migracion
python aula.py probar ut3-migracion
```

Seguid el aprobado desde `hdfs://namenode:8020` hasta `hdfs://destino:8020` y localizad su recuperación en una ruta distinta del origen. Contrastad [origen](http://localhost:9870) y [destino](http://localhost:19870), anotad las rutas y justificad la igualdad de los bytes. Ambos clústeres comparten un ordenador. ¿Qué pasaría si se avería su disco?

## ¿Cada cuánto y con cuánto margen?

Dirección os plantea ahora dos preguntas. La primera se refiere a los datos que puede permitirse perder. La segunda, al tiempo que puede esperar hasta volver a trabajar.

| Objetivo | Pregunta del hotel | Cómo se comprueba |
| --- | --- | --- |
| **RPO**, punto de recuperación objetivo | ¿Cuánto trabajo reciente podemos perder como máximo? | Comparad la hora del incidente con el último estado coherente recuperable. |
| **RTO**, tiempo de recuperación objetivo | ¿Cuánto tiempo puede estar interrumpido el servicio? | Medid desde el inicio de la interrupción hasta que el servicio vuelve a estar disponible y validado. |

### El cierre de ayer y las reservas de hoy

Para el panel histórico, Finanzas quiere ver exactamente el corte de las 23:00. Incorporar una reserva de las 23:03 alteraría el informe. Para recepción, en cambio, perder esa reserva impediría atender correctamente al cliente. Cada servicio necesita su propio objetivo.

Si solo se conserva un respaldo diario a las 23:00, una avería a las 22:55 del día siguiente deja **23 horas y 55 minutos** de cambios posteriores al último respaldo. Ese es el intervalo expuesto en el ejemplo. El RPO lo acuerda el negocio. Si recepción tolera perder como máximo 15 minutos, la copia diaria por sí sola resulta insuficiente.

??? question "¿Basta con programar una copia cada 15 minutos para garantizar ese RPO?"
    Comprobad cuándo termina y queda utilizable cada copia, qué ocurre si una falla y hasta qué operación se puede restaurar. Si el proceso tarda demasiado, valorad conservar también los cambios entre copias y ensayad su aplicación en orden.

### ¿Llegamos a las 8:00?

Suponed que el servicio se interrumpe a las 7:40 y dirección fija un RTO de 20 minutos. Los tiempos de esta tabla son un supuesto para calcular, independiente de vuestra medición en Docker.

| Trabajo consecutivo | Duración | Hora de fin |
| --- | --- | --- |
| Restaurar la versión aprobada | 12 min | 7:52 |
| Verificar huellas, claves y totales | 10 min | 8:02 |
| Recalcular y comprobar el panel | 4 min | 8:06 |

La restauración y la validación ya suman 22 minutos. El servicio completo tarda 26. Faltan seis minutos de margen para cumplir el objetivo. Comparad este ejemplo con vuestro cronómetro. ¿Qué tareas incluye vuestra cifra y cuáles tendríais que medir todavía?

??? question "¿Cómo ganaríais tiempo sin eliminar la comprobación de integridad?"
    Podéis preparar y verificar una copia del lote cerrado antes del turno de mañana, reservar recursos para la recuperación y automatizar la conciliación. Medid de nuevo el proceso completo. Si el volumen aumenta, revisad la tasa de lectura y la carga simultánea antes de prometer una hora.

## El parte de las 8:00

Volved a la pregunta de recepción. Redactad cinco líneas para dirección con el indicador afectado, el alcance, la evidencia, la ruta autorizada y la hora prevista. Distinguid lo que habéis medido de lo que habéis calculado. Si el panel aún no se ha actualizado, dejadlo indicado.

??? success "Ejemplo de comunicación para el supuesto de las 7:40"
    El panel de las 8:00 sigue en pausa. El candidato añade seis noches a la reserva 1 de Laredo y eleva el total del grupo de 62 a 68. Las huellas de origen permiten situar el cambio antes de la subida a HDFS. Usaremos la versión aprobada del lote 023, en la ruta recuperada, cuando confirme 20 reservas, 62 noches y 12 en Laredo. Estimamos la reapertura a las 8:06 y, hasta entonces, ofrecemos el cierre validado de Finanzas de las 23:00 como informe provisional identificado con su hora de corte.

Antes de cerrar la terminal, guardad el manifiesto, las rutas, las salidas y la medición según la [práctica integradora](practica-integradora.md). Pedid a otro equipo que repita el procedimiento con su propia carpeta temporal. En el [taller de AWS EMR](emr.md) investigaréis qué ajustes tendríais que volver a comprobar al cambiar de entorno.
