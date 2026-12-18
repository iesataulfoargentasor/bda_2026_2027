---
title: "3.2 Volumen, riesgo y sobrecarga"
tags:
  - Big Data
  - BDA
  - RA3
---

# 3.2 Volumen, riesgo y sobrecarga

En la [transición a la UT2](../ut1/transicion-ut2.md) manejabais **500 GB**. Ahora os quedan veinte minutos. ¿Hay tiempo para volver a leerlos? Para decidirlo separad tres costes: cuánto se guarda, cuánto se mueve y cuánto tarda la comprobación.

## Más oportunidades de fallo

Imaginad que cada transferencia de un lote tiene una probabilidad de incidencia de **0,0001**. Es una hipótesis para practicar. Si las transferencias son independientes y el riesgo es constante, la probabilidad de que todas salgan bien es `(1 − p)ⁿ`. El complemento es la probabilidad de **al menos una incidencia**.

| Transferencias | Incidencias esperadas (n × p) | Probabilidad de al menos una |
| ---: | ---: | ---: |
| 100 | 0,01 | 1,00 % |
| 1 000 | 0,1 | 9,52 % |
| 10 000 | 1 | 63,21 % |

Una incidencia esperada por cada diez mil operaciones permite que una noche no haya ninguna y otra haya varias. Un fallo común del exportador podría afectar a todos los hoteles a la vez. En ese caso falla la hipótesis de independencia.

!!! question "¿Duplicar los GB duplica la probabilidad?"
    Indicad primero qué estáis contando. Si cada fichero tiene el doble de bytes y el riesgo considerado es equivocarse de ruta una vez por fichero, el número de selecciones es el mismo. En cambio, se leen más bytes y una repetición tarda más.

## El coste de guardar las comprobaciones

Para el ejemplo usaremos bloques de **128 MiB**, fragmentos de **512 bytes** y un CRC de **4 bytes** por fragmento. Confirmad los parámetros en [3.5](mantenimiento.md). Un MiB equivale a 1 048 576 bytes.

1. Un bloque lleno contiene 134 217 728 / 512 = **262 144 fragmentos**.
2. Sus CRC ocupan 262 144 × 4 = **1 MiB** por réplica, aproximadamente un **0,78125 %** adicional sobre los datos.
3. Con tres réplicas completas se guardan **384 MiB de datos y 3 MiB de CRC**. Aparte quedan cabeceras, metadatos y costes del sistema local.

| Fichero | Bloques lógicos | Réplicas por bloque | Datos físicos | CRC aproximados |
| --- | ---: | ---: | ---: | ---: |
| 128 MiB | 1 | 1 | 128 MiB | 1 MiB |
| 130 MiB | 2 | 3 | 390 MiB | 3,046875 MiB |
| 1 GiB | 8 | 3 | 3 GiB | 24 MiB |

El último bloque de 130 MiB solo aporta 2 MiB de contenido. Para un fichero pequeño de 513 bytes hacen falta dos fragmentos y **8 bytes de CRC**. El redondeo importa con muchos ficheros pequeños. Además, cada ruta y cada bloque necesitan metadatos en el NameNode.

## ¿Llegamos a las ocho?

En esta tabla usamos unidades decimales (1 GB = 1 000 MB) y un rendimiento agregado sostenido de **250 MB/s**. Calculad `tiempo = bytes / rendimiento`.

| Lectura | Tiempo ideal | Si empezáis a las 7:40 |
| --- | ---: | --- |
| 5 GB | 20 s | 7:40:20 |
| 50 GB | 200 s | 7:43:20 |
| 500 GB | 2 000 s | 8:13:20 |

Para completar 500 GB en 1 200 s hacen falta **416,7 MB/s** como mínimo, sin margen para relanzar el panel. Si los cierres anteriores son inmutables y están verificados, podéis validar cada partición al llegar y revisar ahora la afectada. Programad aparte las revisiones completas. Una muestra deja bytes sin verificar.

## Medid antes de decidir

Descargad [medir_ut3.py](../assets/practicas/hotel-hadoop/medir_ut3.py) y ejecutadlo en vuestro equipo con Python 3. Usa datos sintéticos en un directorio temporal y la biblioteca estándar.

```bash
python medir_ut3.py 8 64
```

El programa alterna cinco pasadas de lectura simple y lectura con SHA-256 por tamaño. Anotad medianas de tiempo real y CPU. Calculad `100 × (tiempo con huella / tiempo base − 1)`. Si sale negativo, repetid y examinad caché, carga y dispersión. Este ensayo mide el coste local de añadir una huella externa. La red, los CRC de HDFS y la replicación requieren medidas distintas.

??? tip "Cómo leer un resultado hipotético"
    Si la lectura sola tarda 0,20 s y con huella tarda 0,32 s, se añaden 0,12 s, un 60 % sobre la base. No suméis ese 60 % al 0,78 % de almacenamiento. Son magnitudes distintas.
