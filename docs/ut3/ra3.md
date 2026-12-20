---
title: "RA3 y criterios de evaluación"
tags:
  - Big Data
  - BDA
  - RA3
---

# RA3 y criterios de evaluación

!!! tip "Laboratorio del grupo hotelero · UT3"
    [Abrir la guía de UT3](https://iesataulfoargentasor.github.io/bda-laboratorios/ut3/) · [Preparar el equipo](https://iesataulfoargentasor.github.io/bda-laboratorios/empezar/)


## Resultado de aprendizaje 3

**RA3.** Genera mecanismos de integridad de los datos, comprobando su mantenimiento en los sistemas de ficheros distribuidos y valorando la sobrecarga que conlleva en el tratamiento de los datos.

## Criterios de evaluación

| CE | Criterio | Dónde lo trabajáis |
| --- | --- | --- |
| **a)** | Se ha valorado la importancia de la calidad de los datos en los sistemas de ficheros distribuidos. | [3.1](calidad.md) y [recuperación](migracion.md) |
| **b)** | Se ha valorado que a mayor volumen de tratamiento de datos corresponde un mayor peligro relacionado con la integridad de los datos. | [3.2](volumen.md) y [migración](migracion.md) |
| **c)** | Se ha reconocido que los sistemas de ficheros distribuidos implementan una suma de verificación para la comprobación de los contenidos de los archivos. | [3.3](checksums.md) y [laboratorio](mantenimiento.md) |
| **d)** | Se ha reconocido el papel del servidor en los procesos previos a la suma de verificación. | [3.4](servidor.md) y [configuración](emr.md) |

## Cómo demostrarlo en el cierre

| CE | Evidencia suficiente para defender vuestra decisión | Si solo aportáis esto, falta trabajo |
| --- | --- | --- |
| a | Identificáis la reserva afectada, contrastáis con origen y explicáis el efecto en el panel. | El número de filas. |
| b | Comparáis dos volúmenes, explicáis los supuestos y medís el coste de una comprobación. | «Más datos implican más riesgo». |
| c | Generáis una referencia, detectáis una diferencia y verificáis una restauración con lectura completa. | Una captura de `HEALTHY`. |
| d | Dibujáis las dos rutas, situáis el primer CRC y explicáis qué ocurre si falta un destino. | Una lista de servicios. |

La [práctica integradora](practica-integradora.md) reúne las cuatro evidencias. La [autoevaluación](autoevaluacion.md) sirve para repasar. Consultad en Moodle las condiciones de entrega.
