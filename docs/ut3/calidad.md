---
title: "3.1 Calidad e integridad"
tags:
  - Big Data
  - BDA
  - RA3
---

# 3.1 Calidad e integridad

!!! tip "Laboratorio del grupo hotelero · UT3"
    [Abrir la práctica guiada](https://iesataulfoargentasor.github.io/bda-laboratorios/calidad/) · [Preparar el equipo](https://iesataulfoargentasor.github.io/bda-laboratorios/empezar/)
    Ejecutad las órdenes del PC en `bda-laboratorios`. En Ubuntu usad `python3`. Guardad las evidencias antes de cambiar de perfil.


**Son las 7:40 y tenéis dos cifras encima de la mesa.** Finanzas cerró ayer con 62 noches. El panel de dirección muestra 68. En ambos casos aparecen 20 reservas. Sistemas acaba de confirmar que HDFS indica `HEALTHY`.

Volved al [mensaje de Finanzas](index.md#el-caso-de-las-seis-noches-de-mas). Imaginad que llamáis a recepción y os preguntan «¿Qué reserva queréis que revise?». Con la información que tenéis ahora, ¿sabríais responder?

En este apartado vais a **pasar de una diferencia de seis noches a una reserva concreta**. Al terminar podréis explicar qué dato merece confianza, qué consecuencias tendría publicar el otro y qué queda por investigar. Es la primera evidencia del [criterio a) del RA3](ra3.md).

## Vídeo introductorio

**¿De dónde salen las seis noches de más?** Abrid una copia del [CSV de reservas](https://github.com/iesataulfoargentasor/bda-laboratorios/blob/main/practicas/reservas.csv) y acompañad al equipo de guardia. Cuando aparezcan los cinco hoteles, pausad el vídeo y decidid a qué recepción llamaríais primero.

<video controls playsinline preload="metadata" poster="../../assets/ut3/calidad-integridad-portada.jpg" aria-label="3.1 Calidad e integridad. ¿De dónde salen las seis noches de más?" style="width: 100%; max-width: 960px; height: auto; border-radius: 12px;">
  <source src="../../assets/ut3/calidad-integridad.mp4" type="video/mp4">
  Tu navegador no permite reproducir este vídeo. Puedes descargarlo en el enlace siguiente.
</video>

[Descargar el vídeo](../assets/ut3/calidad-integridad.mp4){target="_blank" rel="noopener"} · [Leer la transcripción](../assets/ut3/calidad-integridad.txt){target="_blank" rel="noopener"} · [Descargar los subtítulos](../assets/ut3/calidad-integridad.es.srt){target="_blank" rel="noopener"}

## Antes de contar, ¿qué representa cada fila?

Abrid el [CSV de reservas de la UT2](https://github.com/iesataulfoargentasor/bda-laboratorios/blob/main/practicas/reservas.csv). Podéis seguir la investigación con una hoja de cálculo o con las tablas de esta página. De momento no necesitáis arrancar Docker. Conservad el original y trabajad sobre una copia.

| id_reserva | hotel | canal | noches | importe |
| ---: | --- | --- | ---: | ---: |
| 1 | Laredo | web | 3 | 186,50 |
| 2 | Laredo | ota | 2 | 124,00 |
| 3 | Potes | recepcion | 5 | 410,00 |

Cada fila representa **una reserva en el momento del cierre**. El campo `id_reserva` permite reconocerla aunque ordenéis el CSV de otra manera. El canal indica si llegó por la web del hotel, por una agencia de viajes en línea (`ota`) o a través de recepción. En el CSV, el separador decimal del importe es el punto.

??? question "Si estas fueran las únicas filas, ¿qué debería mostrar dirección?"
    Hay **3 reservas y 10 noches**. Laredo aporta dos reservas y cinco noches. Potes aporta una reserva y también cinco noches. Si contáis filas, Laredo tiene el doble de reservas que Potes. Si sumáis noches, empatan. Antes de validar una cifra tenéis que saber qué mide.

El cierre es una **foto de ayer a las 23:00**. No contiene todas las modificaciones históricas de cada reserva. Tampoco hay una columna con la hora de exportación. Para saber de qué cierre procede tendréis que consultar el registro que acompaña al fichero.

## Tres comprobaciones diferentes

En la reunión de las 8:00 pueden haceros tres preguntas. Cada una exige una prueba distinta.

| Pregunta | Concepto | Qué comprobaríais en el hotel |
| --- | --- | --- |
| ¿Podemos abrir el fichero cuando lo necesitamos? | **Disponibilidad** | Leedlo y comprobad si existe otra copia accesible en caso de fallo. |
| ¿Se han conservado los bytes que se enviaron? | **Integridad del fichero** | Comparad la huella calculada justo antes de la carga con la de la descarga. |
| ¿Representa fielmente las reservas del cierre solicitado? | **Calidad de los datos** | Contrastad la versión, las claves y los valores con la referencia de las 23:00. |

Una **huella** se calcula a partir de los bytes del fichero. Si dos huellas obtenidas con el mismo algoritmo son distintas, los bytes han cambiado. Para decidir qué versión aceptar, necesitáis saber quién obtuvo la referencia, cuándo y sobre qué fichero. En [3.3](checksums.md) generaréis y comprobaréis esas huellas.

Pensad en dos situaciones que pueden darse durante la carga.

- **Una copia fiel de un error.** Alguien exporta dos veces la misma reserva. Hadoop guarda esa exportación y la devuelve exactamente como la recibió. La huella coincide, pero el informe cuenta noches de más.
- **Los mismos datos con otros bytes.** Una herramienta cambia los saltos de línea de Linux a Windows. La huella cambia, aunque al leer el CSV sigan apareciendo las mismas reservas con los mismos valores. Si se exigía una copia exacta, hay que explicar esa transformación.

!!! info "Qué significa HEALTHY en esta incidencia"
    HDFS informa del estado de los bloques que conoce. No consulta el registro de recepción ni sabe cuántas noches contrató un huésped. Incluso si pudierais leer tres réplicas idénticas, las tres podrían conservar el mismo error de origen. En [3.5](mantenimiento.md) lo comprobaréis con dos versiones del cierre.

## Primera pista · Las dos listas tienen 20 filas

Finanzas confirma que en este lote didáctico espera una vez cada identificador del 1 al 20. Es una regla de este ejercicio. En un hotel real pediríais la lista de claves del cierre, porque puede haber saltos en la numeración.

**Contar 20 filas solo resuelve la primera comprobación.** Imaginad que, al copiar el fichero, se pierde la reserva 2 y se añade otra vez la 1.

| Comprobación | Cierre aprobado | Copia de este ejemplo |
| --- | ---: | ---: |
| Filas de datos, sin cabecera | 20 | 20 |
| Identificadores distintos | 20 | 19 |
| Apariciones del identificador 1 | 1 | 2 |
| Apariciones del identificador 2 | 1 | 0 |

??? question "¿Explicaría este ejemplo las 68 noches del panel?"
    La reserva 2 aporta dos noches y la 1 aporta tres. Si quitáis dos y añadís tres, el total pasa de 62 a **63**. Habéis encontrado una forma de mantener las 20 filas y cambiar el total, pero ese cambio concreto no explica las seis noches. Es una hipótesis de prueba.

En la incidencia de hoy, al comparar las claves de ambos ficheros, encontráis **los mismos 20 identificadores, una sola vez cada uno**. Ya podéis emparejar las filas por `id_reserva`. Si las comparaseis por posición, bastaría ordenar una copia por hotel para que parecieran distintas muchas reservas correctas.

## Segunda pista · ¿En qué hotel cambia el total?

Vais a hacer una **conciliación**. Consiste en comparar dos fuentes que deberían coincidir, localizar las diferencias y explicar su causa. Empezad por una cifra que podáis calcular de forma independiente.

1. En el CSV aprobado, filtrad por `hotel` y sumad las noches de cada establecimiento. Si usáis una tabla dinámica, colocad `hotel` en las filas y `noches` en los valores con la operación **Suma**.
2. Comparad vuestro resultado con la columna del panel. Calculad **panel menos cierre** para cada hotel.
3. Elegid a qué recepción llamaríais primero. Comprobad que las diferencias por hotel explican la diferencia del grupo.

| Hotel | Cierre de Finanzas | Panel de dirección |
| --- | ---: | ---: |
| Comillas | 11 | 11 |
| Laredo | 12 | 18 |
| Noja | 15 | 15 |
| Potes | 14 | 14 |
| Santander | 10 | 10 |
| **Grupo** | **62** | **68** |

??? success "Comprobad la conciliación por hotel"
    Laredo aporta **18 − 12 = 6 noches de más**. En los otros cuatro hoteles el saldo es cero. Empezaríais por Laredo. Recordad el ejemplo de la introducción: un saldo cero todavía puede ocultar dos errores que se compensan. Para cerrar la incidencia hay que comparar las 20 filas.

## Tercera pista · ¿Qué reserva explica las seis noches?

Pedís al equipo que prepara el panel **el fichero que leyó esa madrugada**, identificado por su ruta y versión. Esta es la comparación de las cinco reservas de Laredo. Tapad la columna del panel y reconstruid primero el total de Finanzas.

| id_reserva | Canal | Noches aprobadas | Noches leídas por el panel |
| ---: | --- | ---: | ---: |
| 1 | web | 3 | 9 |
| 2 | ota | 2 | 2 |
| 11 | recepcion | 1 | 1 |
| 15 | web | 4 | 4 |
| 20 | ota | 2 | 2 |
| **Total** | | **12** | **18** |

La **reserva 1** recuerda a las tres noches de Ana en Laredo. El CSV identifica la reserva por su número y no incluye el nombre del huésped. Estos son los dos registros que vais a reproducir en el laboratorio.

| Versión | Registro completo del CSV |
| --- | --- |
| Cierre aprobado | `1,Laredo,web,3,186.50` |
| Entrada del panel | `1,Laredo,web,9,186.50` |

Ha cambiado un único carácter. El importe y el tamaño de la fila se conservan. La diferencia **9 − 3 = 6** explica el desvío de Laredo y el del grupo. En el lote de prácticas las otras 19 reservas coinciden.

!!! question "La pregunta que ahora sí podéis hacer a recepción"
    «¿Cuántas noches figuraban en la reserva 1 de Laredo ayer a las 23:00? ¿Hay alguna modificación posterior y a qué hora se registró?»

??? success "¿Qué haríais si recepción ve nueve noches ahora?"
    Pedid el historial. Si el huésped amplió la estancia después de medianoche, tres noches pueden ser correctas para el cierre y nueve para la consulta actual. Si a las 23:00 ya figuraban nueve, tendréis que pedir a Finanzas que revise su exportación. El importe de 186,50 € por sí solo no resuelve la duda. Podría haber una oferta o una actualización pendiente.

**Ya sabéis dónde está la diferencia. Todavía no sabéis quién la introdujo.** Para situarla en el tiempo tendréis que conservar y comparar las versiones intermedias.

## Qué controles de calidad habéis aplicado

Un dato tiene calidad cuando sirve para el uso previsto. En el hotel, el uso previsto es reconstruir el cierre de las 23:00. Convertid esa necesidad en reglas que otro equipo pueda repetir.

| Dimensión | Regla que podéis comprobar | Qué haríais si falla |
| --- | --- | --- |
| **Completitud** | Están todas las claves esperadas y los campos obligatorios tienen valor. | Enumerar las claves o campos ausentes y pedir el reenvío. |
| **Unicidad** | Cada reserva aparece una sola vez en la foto del cierre. | Revisar si se repitió una carga o una unión multiplicó las filas. |
| **Validez** | Para este lote, las noches son enteros positivos y el canal pertenece al catálogo. | Separar las filas que incumplen la regla y registrar el motivo. |
| **Exactitud** | Las noches de cada reserva coinciden con el historial de recepción a las 23:00. | Contrastar la clave afectada y solicitar la corrección a quien mantiene el dato. |
| **Coherencia** | El desglose de cada hotel coincide con el detalle del mismo lote y sus sumas cuadran con el grupo. | Revisar filtros, agrupaciones y versiones utilizadas. |
| **Adecuación temporal** | El fichero corresponde al cierre y a la fecha solicitados. | Revisar la hora de corte, la versión y la ruta de entrada. |

Fijaos en la diferencia entre **validez y exactitud**. El valor 9 pasa la regla de entero positivo. Solo al compararlo con la estancia registrada a la hora del cierre podéis decidir si es exacto. Una regla que rechazara todas las estancias de nueve noches también descartaría reservas legítimas.

## Del dato al efecto en gerencia

Dirección pregunta si seis noches son muchas. La respuesta depende de la cifra con la que las comparéis. Usad como base el valor aprobado.

| Ámbito | Cálculo del exceso | Interpretación |
| --- | --- | --- |
| Grupo | 6 / 62 × 100 ≈ **9,68 %** | El panel muestra casi un 10 % más de noches reservadas. |
| Laredo | 6 / 12 × 100 = **50 %** | El panel atribuye al hotel una vez y media las noches aprobadas. |

Si dirección compara establecimientos para decidir dónde reforzar una campaña, la conclusión cambia. En el cierre, **Noja encabeza el grupo con 15 noches**. En el panel, **Laredo parece primero con 18**. Una sola fila ha cambiado el orden de los hoteles.

!!! warning "Cuidado con el indicador"
    Estos porcentajes miden el exceso de noches respecto al cierre. Para obtener una tasa de ocupación necesitaríais las habitaciones ocupadas y las disponibles durante un periodo concreto. Tampoco podéis afirmar que los ingresos hayan crecido un 50 %. En la fila que hemos comparado el importe sigue igual.

## Probad a engañar al total

Volved a una **copia nueva del original de 62 noches**. Esta prueba es independiente del candidato de 68. En la reserva 1 cambiad las noches de 3 a 4 y en la 2 de 2 a 1. Guardad la copia como `intercambio.csv`.

Antes de mirar la solución, anotad qué pasará con el número de filas, las claves distintas, las noches del grupo, las de Laredo y las de cada canal. Elegid un control que detecte el cambio y otro que lo deje pasar.

??? example "Solución razonada"
    Siguen siendo 20 filas, 20 claves, 62 noches en el grupo y 12 en Laredo. La web pasa de **22 a 23** noches y las agencias en línea de **19 a 18**. Recepción se mantiene en **21**. El desglose por canal descubre el intercambio porque las reservas pertenecen a canales distintos. Si fueran del mismo canal, también podría cuadrar ese desglose. La comparación por identificador descubre las dos modificaciones.

    Una huella distinta os avisaría de que los bytes cambiaron. Para saber qué reservas se modificaron necesitáis examinar el contenido.

## El parte de las 7:40

Antes de autorizar el informe, separad **lo observado** de **la causa que os falta comprobar**. Imaginad que recibís estas tres evidencias en días distintos. ¿A qué equipo pediríais que investigara en cada caso?

| Qué habéis observado | Dónde seguir la investigación |
| --- | --- |
| El cierre dice 3 y la copia preparada para subir ya dice 9. | Revisad la exportación y las transformaciones previas a la carga. |
| La copia previa dice 3 y la descarga dice 9. | Comprobad primero que se descargó la misma ruta y versión. Después contrastad huellas y registros de escritura y lectura. |
| El fichero que leyó el proceso dice 3 y el panel atribuye 9 a esa reserva. | Revisad las uniones, los filtros y el cálculo que alimenta el panel. |

**Vuestro turno.** Escribid tres frases para dirección. Indicad qué cifra está en duda, cómo lo habéis comprobado y qué recomendáis hacer antes de las 8:00.

??? success "Un posible parte de guardia"
    El panel muestra 68 noches frente a las 62 del cierre aprobado. La reserva 1 de Laredo figura con nueve noches en la entrada del panel y con tres en el cierre, lo que cambia el hotel que encabeza el informe. Recomendamos retener el panel hasta verificar la versión de las 23:00, volver a generar el informe y comprobar los totales por hotel.

Guardad la comparación por hotel, la fila afectada y el ejemplo de errores compensados para la [primera fase de la práctica integradora](practica-integradora.md). Con 20 reservas habéis podido revisar cada fila. **¿Qué haríais si a las 7:40 os quedaran 500 GB por comprobar?** En [3.2](volumen.md) calcularéis si llegáis a tiempo.
