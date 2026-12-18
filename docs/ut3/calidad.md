---
title: "3.1 Calidad e integridad"
tags:
  - Big Data
  - BDA
  - RA3
---

# 3.1 Calidad e integridad

La primera fila del [CSV de la UT2](../assets/practicas/hotel-hadoop/reservas.csv) recuerda a las tres noches de Ana en Laredo. En el fichero solo hay un identificador. Para investigar utilizad **id_reserva = 1**. Trabajamos con el lote didáctico de Hadoop, que incluye también registros de Noja.

=== "Cierre aprobado"

    ```csv
    id_reserva,hotel,canal,noches,importe
    1,Laredo,web,3,186.50
    ```

=== "Entrada del panel"

    ```csv
    id_reserva,hotel,canal,noches,importe
    1,Laredo,web,9,186.50
    ```

Ambas filas se pueden leer. Nueve noches son posibles y el importe podría incluir una oferta. **¿En qué os basáis para elegir tres?** En la versión aprobada a las 23:00 y en el registro de recepción de ese cierre. Si consultáis el sistema de reservas a las 7:40, una ampliación posterior podría ser legítima. Pedid la versión y la hora de corte.

## Tres comprobaciones diferentes

| Pregunta | Control | Ejemplo de lo que se escapa |
| --- | --- | --- |
| ¿Se conservan los bytes? | Comparar con una huella de confianza del mismo fichero. | El origen ya contenía nueve noches por error. |
| ¿El lote es apto para el informe? | Validar esquema, claves, rangos, totales y corte. | Dos reservas intercambian noches y conservan la suma. |
| ¿Sigue accesible si falla un disco? | Revisar ubicaciones y probar recuperación. | Todas las réplicas contienen la misma exportación equivocada. |

Un cambio de finales de línea de LF a CRLF puede modificar la huella sin cambiar las reservas. A la inversa, una exportación con una reserva duplicada puede llegar intacta. **Guardad el original** y documentad por separado las transformaciones que hagáis con Pentaho.

## Del dato al efecto en gerencia

El hotel de Laredo aparece en las reservas 1, 2, 11, 15 y 20. Sumad las noches de esas filas antes de desplegar la respuesta.

??? success "Conciliación por hotel"
    En el cierre, Laredo suma 3 + 2 + 1 + 4 + 2 = **12 noches**. En el panel suma **18**. El desvío local es del 50 % y el del grupo es 6 / 62 ≈ **9,68 %**. El importe registrado no cambia. Con este CSV no podéis calcular ocupación sin conocer las habitaciones disponibles y el periodo.

| Dimensión | Regla para este lote | Acción si falla |
| --- | --- | --- |
| Completitud | Llegan las 20 claves esperadas y los campos obligatorios están informados. | Identificar las claves ausentes y solicitar reenvío. |
| Unicidad | Una fila por reserva en esta foto del cierre. | Revisar si se ha cargado dos veces una partición. |
| Validez | Noches enteras positivas y canal del catálogo. | Separar filas y guardar el motivo. |
| Exactitud | Las noches coinciden con recepción al corte. | Contrastar el historial por identificador. |
| Actualidad | El lote pertenece al cierre solicitado. | Comprobar el manifiesto y la ruta que leyó el proceso. |

## Probad a engañar al total

En una copia, pasad la reserva 1 de 3 a 4 noches y la 2 de 2 a 1. ¿Qué controles siguen pasando? ¿Qué necesitaríais para detectar el intercambio?

??? example "Solución razonada"
    Se conservan las 20 filas, las claves, las 62 noches y las 12 de Laredo. Cambian los totales por canal y la asociación de cada clave con sus noches. Comparar por identificador con el cierre aprobado descubre ambos errores. Una huella diferente os avisaría del cambio de bytes sin localizar las filas.

**Decisión de guardia.** Conservad ambos lotes, bloquead la publicación del dudoso y comunicad qué indicador está afectado. Si dirección necesita una referencia provisional, indicad la fecha del último cierre validado. En [3.2](volumen.md) decidiréis qué controles caben antes de las 8:00.
