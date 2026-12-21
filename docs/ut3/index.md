---
title: "U.T. 3. Integridad de datos y mantenimiento de sistemas de ficheros"
tags:
  - Big Data
  - BDA
  - RA3
---

# U.T. 3. Integridad de datos y mantenimiento de sistemas de ficheros

!!! tip "Laboratorio del grupo hotelero · UT3"
    [Abrir la guía de UT3](https://iesataulfoargentasor.github.io/bda-laboratorios/ut3/) · [Preparar el equipo](https://iesataulfoargentasor.github.io/bda-laboratorios/empezar/)

    Conservad el original y decidid si el candidato se puede publicar. Seguid primero 3.3 a 3.6 con un DataNode. Guardad las evidencias antes de pasar a las réplicas reales y la recuperación entre clústeres.


¿Recordáis las **tres noches de Ana en Laredo**? En la [UT1](../ut1/caso-hotel.md) seguisteis su reserva desde recepción hasta el informe de gerencia. En la [UT2](../ut2/hdfs.md) aprendisteis a guardar las reservas en HDFS y a recuperarlas. Ahora os toca decidir **si dirección puede fiarse del informe que va a abrir a las 8:00**.

En esta unidad aprenderéis a **localizar un dato que ha cambiado, averiguar en qué momento cambió y recuperar la versión correcta**. También tendréis que calcular cuánto tiempo y espacio cuestan esas comprobaciones cuando el histórico del grupo hotelero alcanza los 500 GB.

## Vídeo introductorio

**¿Abrimos el panel de las ocho?** Acompañad al equipo de guardia desde el aviso de Finanzas hasta la decisión que tendrá que comunicar a dirección. Cuando aparezcan las reservas A y B, pausad el vídeo y comparad las dos filas.

<video controls playsinline preload="metadata" poster="../assets/ut3/la-unidad-portada.jpg" aria-label="UT3. ¿Abrimos el panel de las ocho? El caso de las seis noches de más" style="width: 100%; max-width: 960px; height: auto; border-radius: 12px;">
  <source src="../assets/ut3/la-unidad.mp4" type="video/mp4">
  Tu navegador no permite reproducir este vídeo. Puedes descargarlo en el enlace siguiente.
</video>

[Descargar el vídeo](../assets/ut3/la-unidad.mp4){target="_blank" rel="noopener"} · [Leer la transcripción](../assets/ut3/la-unidad.txt){target="_blank" rel="noopener"} · [Descargar los subtítulos](../assets/ut3/la-unidad.es.srt){target="_blank" rel="noopener"}

## El caso de las seis noches de más

Son las **7:40**. Estáis de guardia en el equipo de datos del grupo hotelero de Cantabria. Recibís este mensaje de Finanzas.

> Anoche cerramos el día con 20 reservas y 62 noches. Esta mañana el panel muestra las mismas 20 reservas, pero suma 68 noches. En veinte minutos empieza la reunión de dirección. ¿De dónde salen esas seis noches? ¿Podemos usar el informe?

Para entender el problema, pensad en cómo se prepara el panel. Cada fila del [fichero de reservas de la UT2](https://github.com/iesataulfoargentasor/bda-laboratorios/blob/main/practicas/reservas.csv) representa una reserva. Una familia que se queda tres noches aporta **una reserva y tres noches** al informe. El programa cuenta las filas para obtener el número de reservas y suma la columna `noches` para obtener el segundo indicador.

**¿Cómo pueden coincidir las reservas y cambiar las noches?** Probad con estas dos filas inventadas antes de investigar el fichero del hotel.

| Reserva | Noches en el cierre | Noches que lee el panel |
| --- | ---: | ---: |
| A | 2 | 4 |
| B | 3 | 1 |
| **Total** | **5** | **5** |

??? question "¿Daríais por bueno este ejemplo si solo vierais los totales?"
    Los dos informes muestran dos reservas y cinco noches. Sin embargo, a la reserva A le han añadido dos noches y a la B le han quitado dos. Los errores se compensan. Para descubrirlos hay que comparar las filas usando el identificador de cada reserva. En el caso que vais a investigar, la diferencia sí se ve en el total, pero todavía desconocéis a qué hotel afecta.

## Del cierre de Pentaho a la incidencia

**El cierre** es la versión de las reservas que Finanzas aprobó a las 23:00. Si un huésped amplía su estancia a medianoche, recepción puede tener hoy un dato distinto y perfectamente válido. Dirección ha pedido el informe de **ayer a las 23:00**. Esa hora determina qué versión tenéis que buscar.

1. **A las 23:00, Finanzas guarda el cierre.** Conserva el CSV aprobado y una huella digital del fichero. Esa huella es un valor calculado a partir de su contenido que os servirá para detectar cambios.
2. **Durante la madrugada, el proceso de carga lleva una copia a HDFS.** Es el sistema de ficheros distribuido de Hadoop que utilizasteis en la UT2. El proceso que prepara el panel lee un fichero de allí y agrupa las noches por hotel.
3. **A las 7:40, salta la discrepancia.** Sistemas os comunica que HDFS indica `HEALTHY`. El sistema considera que los bloques están en buen estado. ¿Cómo podría saber si una estancia duraba tres noches o nueve?

!!! example "Vuestra primera decisión como equipo de guardia"
    Imaginad que descargáis de HDFS una copia idéntica al cierre de Finanzas y que el panel sigue sumando 68 noches. **¿En qué parte del proceso investigaríais ahora?**

??? success "Comprobad vuestro razonamiento"
    Primero averiguaríais qué ruta y qué versión leyó el proceso que generó el panel. Si fueron las correctas, revisaríais cómo se sumaron las noches y si alguna reserva se contó dos veces. Si la descarga ya difiere del cierre, compararíais la copia previa a la subida con el original para acotar cuándo se produjo el cambio.

## Qué vais a aprender y cómo lo vais a comprobar

| Al terminar sabréis… | En el laboratorio lo demostraréis cuando… |
| --- | --- |
| **Valorar la calidad de los datos.** | Identifiquéis las reservas afectadas y expliquéis cómo cambia la cifra de cada hotel. |
| **Comprobar si un fichero conserva su contenido.** | Comparéis las huellas del original y de la descarga y expliquéis por qué dos archivos del mismo tamaño pueden contener datos distintos. |
| **Explicar qué comprueba HDFS.** | Sigáis una escritura y distingáis qué hace el cliente, qué decide el NameNode y qué guarda el DataNode. |
| **Recuperar un cierre y comprobar que funciona.** | Restauréis el CSV en otra ruta, lo volváis a leer y comprobéis las reservas y las noches. |
| **Valorar el riesgo y el coste de verificar los datos.** | Midáis cuánto tarda una comprobación y calculéis si da tiempo a revisar 500 GB antes de la reunión. |

## Qué haréis en clase

Trabajaréis con el **mismo clúster de Docker de la UT2**. Empezaréis con 20 reservas para poder seguir los cambios fila a fila. En el laboratorio reproduciréis la incidencia modificando una copia y conservaréis el original. Así podréis comprobar qué detecta cada herramienta y qué se le escapa. Para estudiar el coste usaréis ficheros de prueba y haréis una estimación para el histórico de 500 GB.

En vuestro cuaderno aparecerán tres versiones del fichero. Conviene distinguirlas desde el principio.

| Versión | Qué representa | Para qué la necesitáis |
| --- | --- | --- |
| `aprobado.csv` | El cierre que conserva Finanzas. | Sirve de referencia para las comprobaciones. |
| `candidato.csv` | La entrada que reproduce el problema del panel. | Permite investigar la diferencia sin tocar el original. |
| `recuperado/aprobado.csv` | La copia restaurada en una ruta nueva de HDFS. | Permite comprobar que el panel puede volver a trabajar con el cierre correcto. |

Al terminar la [práctica integradora](practica-integradora.md) tendréis que entregar **la ruta recuperada, un procedimiento que otro compañero pueda repetir y un parte breve para dirección**. En ese parte explicaréis qué ocurrió, a qué hotel afectó, qué prueba respalda vuestra conclusión y si autorizáis la publicación del informe de las 8:00.

## Recorrido de trabajo

1. [Calidad e integridad](calidad.md). Localizad las seis noches de diferencia y construid otro error que el total oculte.
2. [Volumen, riesgo y sobrecarga](volumen.md). Presupuestad espacio y tiempo para el histórico de 500 GB.
3. [Sumas de verificación](checksums.md). Cambiad un solo carácter en una copia y comparad las huellas.
4. [Cliente y servidores](servidor.md). Seguid el viaje de los datos y de los metadatos.
5. [Diagnóstico en Docker](mantenimiento.md). Subid dos versiones y comprobad qué certifica cada herramienta.
6. [Migración y recuperación](migracion.md). Diseñad la copia del cierre y ensayad la restauración.
7. [Integridad y recuperación del índice vectorial](integridad-vectorial.md) · Ampliación optativa. Detectad qué opiniones faltan, sobran o han cambiado en el índice de Qdrant y verificad su reconstrucción.

El [taller de AWS EMR](emr.md) permite contrastar la configuración con la del aula. Podéis completar la [práctica integradora](practica-integradora.md) y la [autoevaluación](autoevaluacion.md) con Docker, sin abrir recursos de pago.

### Videoguía de la ampliación

En [¿Qué versión devuelve el buscador?](https://iesataulfoargentasor.github.io/bda-laboratorios/integridad-vectorial/) retomaréis las opiniones de [2.12](../ut2/retrieval.md). Antes de cambiar al perfil `ut3-vectorial`, terminad la restauración manual y guardad las pruebas de HDFS. La ampliación utiliza una copia de las opiniones y mantiene separado el cierre de reservas de la práctica integradora.

!!! tip "Preparad el cuaderno de incidencias"
    Abrid una tabla con hora, ruta, orden ejecutada, resultado e interpretación. Dejad una última columna para **qué falta por demostrar**. Consultad el [RA3 y los criterios](ra3.md) antes de empezar.

## Material de partida

Se han adaptado los apuntes de aula sobre introducción a la integridad, mecanismos de verificación, papel del servidor, movimiento entre clústeres y recomendaciones prácticas, junto con el trabajo de configuración de EMR. Como lectura complementaria tenéis el [apartado 1.3 de Jaime Rabasco, IES Gran Capitán](https://jaimerabasco.github.io/CE-IABD_BigDataAplicado_IESGranCapitan/UD1%20-%20Almacenamiento%20Distribuido/1.3_mecanismos_integridad_hdfs.html).
