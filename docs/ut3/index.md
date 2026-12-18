---
title: "U.T. 3. Integridad de datos y mantenimiento de sistemas de ficheros"
tags:
  - Big Data
  - BDA
  - RA3
---

# U.T. 3. Integridad de datos y mantenimiento de sistemas de ficheros

Son las **7:40**. En el [grupo hotelero de Cantabria](../ut1/caso-hotel.md), Finanzas dejó cerrado a las **23:00** un lote con **20 reservas y 62 noches**. El proceso de madrugada ha terminado sin errores. El panel que verá dirección a las **8:00** suma **68 noches**. El equipo de sistemas os envía un mensaje: «HDFS dice `HEALTHY`».

**¿Qué pediríais antes de dar el visto bueno?** Guardad vuestra primera respuesta. Al final tendréis que justificar qué versión habéis elegido y qué prueba os ha hecho descartar la otra.

## Del cierre de Pentaho a la incidencia

En la [UT1](../ut1/tarea-clase.md) cruzasteis reservas y cobros. En la [UT2](../ut2/hdfs.md) aprendisteis a localizar los bloques y a recuperar el fichero. Ahora vais a seguir **la misma entrada en varios momentos**. Si descubrís cuándo cambió, sabréis a quién pedir la corrección.

| Momento | Pregunta que debéis contestar | Evidencia |
| --- | --- | --- |
| 23:00 · Origen | ¿Qué aprobó Finanzas? | Versión cerrada, identificadores y totales |
| 23:05 · Ingesta | ¿Entraron los mismos bytes? | Huella externa de origen y de la descarga |
| Madrugada · Almacenamiento | ¿Podemos leer los bloques? ¿Hay otra copia? | Lectura, ubicaciones y réplicas efectivas |
| 7:40 · Panel | ¿Procesamos el lote correcto una sola vez? | Ruta de entrada, control por hotel y registro de ejecución |

## Recorrido de trabajo

1. [Calidad e integridad](calidad.md). Localizad las seis noches de diferencia y construid otro error que el total oculte.
2. [Volumen, riesgo y sobrecarga](volumen.md). Presupuestad espacio y tiempo para el histórico de 500 GB.
3. [Sumas de verificación](checksums.md). Cambiad un solo carácter en una copia y comparad las huellas.
4. [Cliente y servidores](servidor.md). Seguid el viaje de los datos y de los metadatos.
5. [Diagnóstico en Docker](mantenimiento.md). Subid dos versiones y comprobad qué certifica cada herramienta.
6. [Migración y recuperación](migracion.md). Diseñad la copia del cierre y ensayad la restauración.

El [taller de AWS EMR](emr.md) permite contrastar la configuración con la del aula. Podéis completar la [práctica integradora](practica-integradora.md) y la [autoevaluación](autoevaluacion.md) con Docker, sin abrir recursos de pago.

!!! tip "Preparad el cuaderno de incidencias"
    Abrid una tabla con hora, ruta, orden ejecutada, resultado e interpretación. Dejad una última columna para **qué falta por demostrar**. Consultad el [RA3 y los criterios](ra3.md) antes de empezar.

## Material de partida

Se han adaptado los apuntes de aula sobre introducción a la integridad, mecanismos de verificación, papel del servidor, movimiento entre clústeres y recomendaciones prácticas, junto con el trabajo de configuración de EMR. Como lectura complementaria tenéis el [apartado 1.3 de Jaime Rabasco, IES Gran Capitán](https://jaimerabasco.github.io/CE-IABD_BigDataAplicado_IESGranCapitan/UD1%20-%20Almacenamiento%20Distribuido/1.3_mecanismos_integridad_hdfs.html).
