---
title: "3.2 Volumen, riesgo y sobrecarga"
tags:
  - Big Data
  - BDA
  - RA3
---

# 3.2 Volumen, riesgo y sobrecarga

!!! tip "Laboratorio del grupo hotelero · UT3"
    [Abrir la práctica guiada](https://iesataulfoargentasor.github.io/bda-laboratorios/calidad/) · [Preparar el equipo](https://iesataulfoargentasor.github.io/bda-laboratorios/empezar/)
    Ejecutad las órdenes del PC en `bda-laboratorios`. En Ubuntu usad `python3`. Guardad las evidencias antes de cambiar de perfil.


**Son las 7:40. Faltan veinte minutos para que dirección abra el panel.** En el [apartado 3.1](calidad.md) habéis localizado las seis noches de más en la reserva 1 de Laredo. Finanzas os hace una pregunta razonable.

> Si hemos encontrado un error en una reserva, ¿cómo sabemos que no hay más? ¿Podéis revisar todo el histórico antes de las ocho?

Con las 20 reservas del CSV pudisteis comparar cada fila. Ahora recuperamos los **500 GB de la [transición a la UT2](../ut1/transicion-ut2.md)**. Son el histórico del grupo hotelero. El fichero de 20 reservas sigue siendo nuestro ejemplo para entender lo que ocurre dentro de un cierre.

Al terminar sabréis **justificar qué revisar ahora, qué dejar para más tarde y qué riesgo asumís con esa decisión**. Para defenderla tendréis que estimar la probabilidad de una incidencia, calcular cuánto espacio cuesta proteger los datos y medir cuánto se tarda en comprobarlos. Así trabajaréis el [criterio b) del RA3](ra3.md).

## Vídeo introductorio

**¿Da tiempo a revisar 500 GB antes de las ocho?** Calculad cuánto podéis leer si el panel tarda cuatro minutos en prepararse. Después, usad los resultados de una prueba de lectura con y sin huella para explicar a Finanzas qué revisaríais primero y qué riesgo quedaría pendiente.

<video controls playsinline preload="metadata" poster="../../assets/ut3/volumen-riesgo-portada.jpg" aria-label="3.2 Volumen, riesgo y sobrecarga. ¿Da tiempo a revisarlo todo antes de las ocho?" style="width: 100%; max-width: 960px; height: auto; border-radius: 12px;">
  <source src="../../assets/ut3/volumen-riesgo.mp4" type="video/mp4">
  Tu navegador no permite reproducir este vídeo. Puedes descargarlo en el enlace siguiente.
</video>

[Descargar el vídeo](../assets/ut3/volumen-riesgo.mp4){target="_blank" rel="noopener"} · [Leer la transcripción](../assets/ut3/volumen-riesgo.txt){target="_blank" rel="noopener"} · [Descargar los subtítulos](../assets/ut3/volumen-riesgo.es.srt){target="_blank" rel="noopener"}

## ¿Qué quiere decir Finanzas con «revisarlo todo»?

Antes de abrir una terminal, preguntad a Finanzas qué necesita saber. Según la respuesta, cambia la prueba que tendréis que hacer.

| Pregunta de Finanzas | Comprobación que propondríais | Qué quedaría por demostrar |
| --- | --- | --- |
| ¿Hay más reservas con noches equivocadas? | Comparar por identificador con el registro de recepción a la hora de cada cierre. | Si la referencia también contiene errores, necesitaréis otra evidencia. |
| ¿Ha cambiado algún fichero desde que se aprobó? | Volver a calcular su huella y cotejarla con la que se guardó al aprobarlo. | Si la exportación original era correcta para el negocio. |
| ¿Podemos recuperar un cierre si falla el almacenamiento? | Restaurar una copia independiente, leerla y conciliar sus datos. | Si podríais cumplir el mismo plazo para todo el histórico. |

Imaginad que el programa de exportación escribió nueve noches en vez de tres **antes de guardar la primera huella**. Podríais releer 500 GB, obtener todas las huellas esperadas y seguir publicando una cifra equivocada. Por eso el primer paso es elegir una prueba capaz de detectar el fallo que os preocupa.

??? question "¿Por dónde empezaríais en Laredo?"
    Pedid el historial de la reserva 1 a las 23:00 y averiguad qué proceso preparó la copia que recibió el panel. Si ese proceso se usó en los cinco hoteles, ampliad la revisión a los lotes que generó. Si solo se modificó a mano una copia local de Laredo, la investigación inicial puede ser más acotada. En ambos casos necesitáis pruebas para delimitar el alcance.

## Más oportunidades de fallo

Pensad en lo que ocurre cada madrugada. Los hoteles exportan ficheros, el equipo de datos los transfiere, una tarea los transforma y el panel lee el resultado. En cada paso puede aparecer un problema distinto.

- **Más operaciones.** Si hay que seleccionar una ruta por envío, cuantos más envíos hagáis, más ocasiones habrá de elegir una ruta equivocada.
- **Más bytes.** A igual velocidad, un fichero mayor tarda más en copiarse y en volver a leerse. Si hay que repetir la operación, queda menos margen antes de la reunión.
- **Más datos afectados por un mismo fallo.** Una regla equivocada en el exportador común puede alterar miles de reservas de varios hoteles en una sola ejecución.

El **riesgo** depende tanto de la probabilidad de que ocurra algo como de sus consecuencias. En el [3.1](calidad.md#del-dato-al-efecto-en-gerencia), una única fila cambió el hotel que encabezaba el informe. Para dirección, el impacto de esa fila depende de la decisión que vaya a tomar con el panel.

| Dos formas de mover los mismos 500 GB | Selecciones de ruta si hacéis una por fichero | Datos que repetir si falla un fichero y se copia entero |
| --- | ---: | ---: |
| 5 ficheros de 100 GB | 5 | 100 GB |
| 1 000 ficheros de 0,5 GB | 1 000 | 0,5 GB |

??? question "¿Qué opción elegiríais si el problema habitual son los reintentos?"
    Con los ficheros de 0,5 GB repetir un envío cuesta mucho menos. A cambio, tendréis que gestionar más rutas, aperturas y metadatos. Si el sistema puede reanudar una copia desde el punto de fallo, cambia el coste de repetirla. Indicad siempre cuál es la unidad que se vuelve a procesar.

## ¿Qué probabilidad hay de que falle al menos un envío?

Empezad con un ejemplo pequeño. Imaginad que Laredo y Potes hacen un envío cada uno. Para practicar, suponed que cada envío tiene un **10 %** de probabilidad de incidencia y que lo que ocurre en uno no afecta al otro.

1. La probabilidad de que Laredo termine bien es del 90 %.
2. La de que **ambos** terminen bien es 0,90 × 0,90 = 0,81.
3. Todos los demás casos incluyen al menos una incidencia. Su probabilidad es 1 − 0,81 = **0,19**, es decir, **19 %**.

¿Por qué no da un 20 %? Al sumar directamente el 10 % de cada hotel contaríais dos veces el caso en que fallan los dos. Calcular primero la probabilidad de que todo vaya bien evita ese problema.

Aplicad ahora el mismo razonamiento a muchos envíos. Llamaremos **p** a la probabilidad de incidencia por envío y **n** al número de envíos. Si son independientes y mantienen la misma probabilidad, multiplicamos la probabilidad de éxito por sí misma tantas veces como envíos haya.

- Probabilidad de que todos salgan bien → `(1 − p)ⁿ`.
- Probabilidad de al menos una incidencia → `1 − (1 − p)ⁿ`.
- Número medio de incidencias que esperaríamos al repetir muchas veces ese conjunto de envíos → `n × p`.

Para la siguiente simulación usamos **p = 0,0001**, que equivale al **0,01 %** por transferencia. Es un supuesto didáctico. Para estimarlo en el hotel necesitaríais contar incidencias y operaciones comparables durante un periodo conocido.

| Transferencias | Incidencias esperadas | Probabilidad de al menos una |
| ---: | ---: | ---: |
| 100 | 0,01 | 1,00 % |
| 1 000 | 0,10 | 9,52 % |
| 10 000 | 1,00 | 63,21 % |

??? question "Si esperamos una incidencia en 10 000 envíos, ¿por qué la probabilidad no es del 100 %?"
    El promedio permite que una noche no haya fallos y otra haya dos o más. En el modelo, la probabilidad de terminar los 10 000 envíos sin incidencias es aproximadamente del **36,79 %**. El resto de los casos, el **63,21 %**, incluye uno o más fallos.

!!! warning "Cuándo deja de servir el modelo"
    Si todos los hoteles usan el mismo exportador y una actualización altera las noches, sus errores pueden estar relacionados. Investigad qué versión se ejecutó y qué lotes produjo. No apliquéis la fórmula de envíos independientes a ese fallo común.

## ¿Llegamos a las ocho?

Sistemas os comunica que, al revisar los datos, el clúster mantiene **250 MB/s entre todos los nodos**. Es una velocidad agregada. Si tres tareas comparten ese caudal, no podéis asignar 250 MB/s a cada una.

En este cálculo usamos unidades decimales. **1 GB = 1 000 MB**. Suponemos que la velocidad se mantiene, que basta una pasada y que no hay esperas ni reintentos.

1. Convertid el histórico a la unidad de la velocidad. **500 GB × 1 000 = 500 000 MB**.
2. Dividid el volumen por el rendimiento. **500 000 MB ÷ 250 MB/s = 2 000 s**.
3. Pasad los segundos a minutos. **2 000 s = 33 min y 20 s**.
4. Sumad ese tiempo a las 7:40. La lectura terminaría a las **8:13:20**.

| Volumen que vais a leer | Tiempo a 250 MB/s | Fin si empezáis a las 7:40 |
| ---: | ---: | ---: |
| 5 GB | 20 s | 7:40:20 |
| 50 GB | 3 min 20 s | 7:43:20 |
| 200 GB | 13 min 20 s | 7:53:20 |
| 500 GB | 33 min 20 s | 8:13:20 |

**Leer no es lo último que hay que hacer.** En la práctica, el panel tarda otros cuatro minutos en recalcularse. Si ese trabajo empieza después de la lectura, tenéis que terminar de comprobar los datos a las **7:56**.

??? question "¿Cuántos GB podéis revisar como máximo si reserváis cuatro minutos para el panel?"
    Quedan 16 minutos, es decir, 960 segundos. Multiplicad 250 MB/s × 960 s = 240 000 MB = **240 GB**. Es un límite ideal. Si usáis los 240 GB completos, no queda margen para resolver una incidencia. Con 200 GB, el informe estaría listo a las 7:57:20 y sobrarían 2 min y 40 s.

??? question "¿Qué velocidad necesitaríais para verificar los 500 GB completos?"
    Para dedicar los 20 minutos solo a leer, necesitaríais 500 000 / 1 200 ≈ **416,7 MB/s**. Si reserváis los cuatro minutos del panel, necesitáis 500 000 / 960 ≈ **520,83 MB/s**. Si contratáis capacidad en MB/s enteros, redondead hacia arriba. Incluso 521 MB/s deja muy poco margen.

## El coste de guardar las comprobaciones

Finanzas propone guardar varias copias. Antes de calcular el espacio, distinguid tres piezas que ya habéis empezado a ver en [HDFS](../ut2/hdfs.md).

| Pieza | Para qué sirve | Parámetro del ejemplo |
| --- | --- | --- |
| Bloque | Divide un fichero en partes que HDFS puede distribuir. | Hasta 128 MiB por bloque. |
| Fragmento de verificación | Delimita los bytes sobre los que se calcula una suma de verificación. | Hasta 512 bytes por fragmento. |
| Réplica | Conserva otra copia de un bloque y sus sumas en un nodo de datos. | Una copia en el aula. Tres en el ejemplo de capacidad. |

Una **suma de verificación** es un valor que se calcula a partir de los datos para poder detectar cambios al volver a leerlos. En nuestro ejemplo, HDFS calcula un **CRC de 32 bits**, que ocupa 4 bytes, por cada fragmento. En [3.3](checksums.md) veréis cómo se diferencia de la huella SHA-256 del fichero completo.

!!! info "Por qué ahora usamos MiB"
    HDFS expresa el tamaño de bloque en bytes. Un **MiB** son 1 048 576 bytes y un **GiB** son 1 024 MiB. Para calcular el tiempo usábamos MB y GB decimales. Mantened la misma unidad en el numerador y en el denominador de cada cálculo.

Empezad por el fichero que acabáis de investigar. La versión del CSV del repositorio ocupa **522 bytes** con los saltos de línea originales. Un fragmento cubre los primeros 512 bytes y otro cubre los 10 restantes. Cada uno necesita su CRC completo.

| Tamaño de los datos | Fragmentos | Espacio para CRC por copia |
| ---: | ---: | ---: |
| 512 bytes | 1 | 4 bytes |
| 513 bytes | 2 | 8 bytes |
| 522 bytes | 2 | 8 bytes |
| 128 MiB | 262 144 | 1 MiB |

Para el bloque lleno, dividid 134 217 728 bytes entre 512. Los 262 144 fragmentos necesitan 262 144 × 4 = 1 048 576 bytes de CRC. Eso añade **1 MiB por cada 128 MiB de datos**, un **0,78125 %**. En el CSV pequeño, el último fragmento está casi vacío y el porcentaje sube a 8 / 522 × 100 ≈ **1,53 %**.

Ahora añadid las réplicas. Un factor de replicación 3 significa **tres copias en total**. Cada una lleva sus propias sumas.

| Fichero | Bloques lógicos | Copias por bloque | Datos físicos | CRC de todas las copias |
| --- | ---: | ---: | ---: | ---: |
| 128 MiB | 1 | 1 | 128 MiB | 1 MiB |
| 128 MiB | 1 | 3 | 384 MiB | 3 MiB |
| 130 MiB | 2 | 3 | 390 MiB | 3,046875 MiB |
| 1 GiB | 8 | 3 | 3 GiB | 24 MiB |

??? question "¿Por qué un fichero de 130 MiB con tres copias no ocupa 768 MiB de datos?"
    El primer bloque aporta 128 MiB y el segundo solo 2 MiB. Se almacenan (128 + 2) × 3 = **390 MiB de datos**. Para obtener los CRC, calculad 390 / 128 = **3,046875 MiB**. En este ejemplo todos los fragmentos están completos.

??? example "Aplicadlo al histórico del hotel de 500 GB"
    Con tres copias completas almacenaríais 1 500 GB de datos. Si predominan los fragmentos llenos, sus CRC ocuparían aproximadamente 1 500 × 4 / 512 ≈ **11,72 GB** adicionales. En total, unos **1 511,72 GB**. Es una estimación parcial. Faltan cabeceras, metadatos, espacio del sistema de ficheros y margen operativo.

El Docker del aula tiene **un único DataNode**. Pedirle tres copias no crea tres ubicaciones independientes. En [3.5](mantenimiento.md) comprobaréis la diferencia entre las réplicas solicitadas y las que realmente existen.

## Medid antes de decidir

El equipo de sistemas os propone calcular además una huella SHA-256 de cada cierre. **¿Cuánto tiempo añade esa operación?** Para contestar, comparad dos lecturas del mismo contenido en vuestro equipo. En la primera solo leéis los bytes. En la segunda los leéis y calculáis la huella mientras pasan por la memoria.

En el PC, desde `bda-laboratorios`, ejecutad `python practicas/medir_ut3.py 8 64` o `python3 practicas/medir_ut3.py 8 64` en Ubuntu. El programa utiliza la biblioteca estándar y elimina los datos sintéticos temporales al finalizar.

Los números **8 y 64 son tamaños en MiB**. Para cada tamaño el programa realiza una lectura previa de referencia y después alterna cinco pasadas de cada modalidad. Guardad la salida completa. Interpretad juntos los campos antes de calcular porcentajes.

| Campo | Qué representa | Pregunta que responde |
| --- | --- | --- |
| Tiempo real | Segundos transcurridos, incluidas las esperas. | ¿Cuánto tarda en terminar la tarea? |
| CPU | Tiempo de procesador consumido por el proceso. | ¿Cuánto trabajo de CPU exige? |
| MiB/s | Tamaño dividido por tiempo real. | ¿A qué ritmo se ha procesado el fichero? |
| Pasadas | Cinco tiempos reales para la misma modalidad. | ¿Son estables las mediciones? |

El programa muestra la **mediana**. Ordenad de menor a mayor los cinco tiempos y elegid el tercero. Así una pasada excepcionalmente lenta influye menos en la cifra con la que compararéis las dos modalidades.

??? example "Calculad la mediana con una ejecución de prueba"
    Para 8 MiB, una ejecución de lectura simple dio 0,010213, 0,007481, 0,006454, 0,006753 y 0,006353 segundos. Ordenados quedan 0,006353 · 0,006454 · **0,006753** · 0,007481 · 0,010213. La mediana es 0,006753 s. Con SHA-256 fue 0,035792 s. La diferencia es de unos **29 milisegundos**. Vuestros tiempos dependerán del equipo.

Para expresar la **sobrecarga temporal**, restad el tiempo base al tiempo con huella. Dividid esa diferencia entre el tiempo base y multiplicad por 100.

**Sobrecarga (%) = 100 × (tiempo con huella − tiempo base) / tiempo base**

| Tamaño | Mediana de lectura | Mediana con SHA-256 | Segundos añadidos | Sobrecarga |
| --- | ---: | ---: | ---: | ---: |
| Ejemplo didáctico | 0,20 s | 0,32 s | 0,12 s | 60 % |
| 8 MiB | | | | |
| 64 MiB | | | | |

??? question "¿Cómo puede una diferencia de solo 29 milisegundos superar el 400 %?"
    La lectura base del ensayo de 8 MiB duró unos 6,75 milisegundos. Añadir unos 29 milisegundos supone aproximadamente un **430 % adicional** sobre esa base tan pequeña. Informad del tiempo absoluto y del porcentaje. Un porcentaje aislado no permite decidir si se incumple el plazo.

La lectura previa puede dejar el fichero en la **caché** del sistema operativo. Las siguientes pasadas pueden leer desde memoria, mucho más rápido que desde el disco. Si obtenéis tiempos muy dispares, una CPU de 0 s por falta de resolución del reloj o una sobrecarga negativa, repetid el ensayo con un tamaño mayor y anotad qué otras tareas se estaban ejecutando.

!!! warning "Qué podéis concluir de la medición"
    Habéis medido el coste local de añadir SHA-256. En el clúster también intervienen el disco, la red y los CRC de HDFS. No extrapoléis directamente la velocidad local a los 500 GB ni suméis el porcentaje de tiempo al porcentaje de almacenamiento. Para planificar el cierre necesitáis el rendimiento del proceso completo.

## ¿Qué dejamos comprobado antes de las ocho?

Volved al encargo de Finanzas. Supongamos que el histórico está dividido en **particiones**, carpetas que agrupan los datos por fecha y hotel. El equipo conserva un registro de qué versión se verificó, con qué huella y a qué hora. Los cierres ya aprobados están protegidos frente a modificaciones.

| Estrategia | Qué permite afirmar | Qué riesgo queda |
| --- | --- | --- |
| Releer los 500 GB ahora | Podríais contrastar todo el histórico con sus huellas, si existen y son fiables. | Acabaríais tarde. Un error anterior a la huella podría pasar inadvertido. |
| Revisar las particiones afectadas | Podéis comprobar los lotes nuevos o sospechosos dentro del plazo si caben en el tiempo disponible. | Dependéis de que las versiones anteriores sigan intactas y de haber delimitado bien el fallo. |
| Revisar una muestra de reservas | Podéis encontrar indicios y decidir dónde profundizar. | Una fila equivocada puede quedar fuera de la muestra. |

??? question "Si elegís 5 de las 20 reservas al azar, ¿qué probabilidad tenéis de detectar la única fila alterada?"
    Si todas tienen la misma posibilidad de ser elegidas y seleccionáis cinco distintas, la probabilidad de incluir la reserva 1 es 5 / 20 = **25 %**. En el **75 %** de las muestras no aparecería. Una muestra sin errores no certifica el cierre.

**Propuesta de guardia.** Conservad el candidato y contrastad el lote de Laredo con la referencia de las 23:00. Identificad qué otros hoteles compartieron la transformación sospechosa. Si podéis acotar el fallo, verificad esas particiones, restaurad la versión correcta y repetid la conciliación por hotel. Si falta una referencia fiable o se agota el tiempo, retened el informe y comunicad la hora del último cierre validado.

Para la próxima noche, comprobad cada lote al llegar y registrad el resultado. Reservad una franja fuera del cierre para las revisiones completas y los ensayos de recuperación.

## Vuestro turno · El parte para Finanzas

Preparad una respuesta de cuatro líneas. Indicad el volumen que podéis comprobar, el tiempo que reserváis para el panel, la evidencia que permite reutilizar cierres anteriores y el riesgo que todavía queda.

Para la [fase 4 de la práctica integradora](practica-integradora.md), aplicad el mismo método a **dos lotes de 250 GB**. El primero quedó validado e inmutable a medianoche. El segundo termina a las 7:40. Disponéis de 250 MB/s en total y el panel necesita cuatro minutos después de la lectura.

1. Dibujad la hora de inicio y fin si releéis ambos lotes y si releéis solo el segundo.
2. Comparad el segundo lote con el volumen máximo que habéis calculado. ¿Cuánto margen sobra o falta?
3. Proponed un cambio de horario, rendimiento o división de los lotes. Demostrad con números que vuestra solución llega a tiempo e indicad qué supuesto necesitáis para que funcione.
4. Adjuntad las mediciones de 8 y 64 MiB. Explicad qué habéis medido en vuestro ordenador y qué habéis estimado para el hotel.

Queda una pregunta. Si conserváis la huella del cierre, **¿cómo podéis comprobar que la descarga contiene exactamente los bytes que aprobó Finanzas?** En [3.3 · Sumas de verificación](checksums.md) cambiaréis un solo carácter de la reserva de Laredo y observaréis qué pruebas lo detectan.
