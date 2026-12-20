---
title: "Práctica integradora de la UT3"
tags:
  - Big Data
  - BDA
  - RA3
---

# Práctica integradora de la UT3

!!! tip "Laboratorio del grupo hotelero · UT3"
    [Abrir la práctica guiada](https://iesataulfoargentasor.github.io/bda-laboratorios/recuperacion/) · [Preparar el equipo](https://iesataulfoargentasor.github.io/bda-laboratorios/empezar/)
    Ejecutad las órdenes del PC en `bda-laboratorios`. En Ubuntu usad `python3`. Guardad las evidencias antes de cambiar de perfil.


## ¿Abrimos el panel de las 8:00?

Sois el equipo de guardia del [grupo hotelero](../ut1/caso-hotel.md). Finanzas confirma que cerró a las 23:00 con 20 reservas y 62 noches. El proceso de madrugada ha leído un candidato con 68. Tenéis que entregar **una ruta recuperada, un procedimiento repetible y una decisión para dirección**. Conservad las dos versiones para que otro equipo pueda auditar lo sucedido.

### Material

- El perfil `ut2-hadoop` con un DataNode y `/practicas/reservas.csv`. Seguid la [preparación de 3.3](checksums.md) para entrar en Bash.
- Python 3.9 o posterior en el PC para `python practicas/medir_ut3.py 8 64`. Completad la secuencia manual antes de cambiar de perfil.
- Una carpeta de evidencias con el manifiesto original, las salidas relevantes y vuestro informe. Usad solo los datos ficticios de aula.

## Fase 1 · Reconstruid el cierre (a)

Partid del [laboratorio de dos versiones](checksums.md). Registrad el total de filas de datos, claves distintas, noches del grupo y noches por hotel. Verificad que no falta ninguna clave del 1 al 20. Localizad el primer cambio por identificador y cuantificad su efecto en Laredo. Guardad la hora de corte y la huella antes de continuar.

**Prueba adicional.** Construid en otra copia el intercambio de [3.1](calidad.md) o inventad uno equivalente. Mostrad un control que siga pasando y otro que detecte el problema. Explicad por qué tener una huella correcta de la copia modificada no basta para aprobarla.

## Fase 2 · Identificad quién interviene (d)

Antes de subir los ficheros, dibujad por separado las peticiones de metadatos y el recorrido de los bytes. Anotad el servicio al que se dirige el cliente, quién admite la creación, quién elige destinos y dónde aparece el CRC. Comparad vuestro dibujo con [3.4](servidor.md).

Recoged el sistema predeterminado, el tamaño de bloque y el factor de replicación. Predecid qué ocurrirá si pedís dos copias y solo hay un DataNode. Justificadlo antes de ejecutar la prueba.

## Fase 3 · Demostrad qué versión se puede usar (c)

Ejecutad [3.5](mantenimiento.md) y guardad las rutas reales. Registrad las salidas antes, durante y después de solicitar dos réplicas. Incluid una lectura completa de cada versión, el algoritmo que devuelve Hadoop y la comparación independiente. Explicad en qué punto se introdujo el cambio.

| Versión | Ruta HDFS | Bloques y ubicaciones | Resultado de lectura | SHA-256 frente al cierre | Decisión |
| --- | --- | --- | --- | --- | --- |
| Aprobada | | | | | |
| Candidata | | | | | |
| Recuperada | | | | | |

Restaurad en una ruta nueva siguiendo [3.6](migracion.md). Cronometrad hasta que finalice la conciliación. Verificad que otro compañero pueda reproducirla sin reutilizar vuestras carpetas temporales.

## Fase 4 · Presupuestad la comprobación (b)

Usad el [ensayo de 3.2](volumen.md) con dos tamaños. Registrad todas las pasadas y comparad las medianas de tiempo real y CPU. Separad el coste local de SHA-256 del espacio de CRC y réplicas.

Ahora Finanzas propone procesar **dos lotes de 250 GB**. El primero quedó validado e inmutable a medianoche. El segundo termina a las 7:40. Disponéis de 250 MB/s agregados y el panel tarda 4 minutos en recalcularse. Calculad el tiempo de releer uno y ambos. ¿Qué cambio de planificación proponéis? Justificad cómo cambia la exposición a errores si aumenta el número de transferencias.

## Parte de cierre

Redactad cinco líneas para dirección: indicador afectado, alcance, evidencia de la causa, ruta o versión autorizada y hora prevista. Si no podéis confirmar una versión antes de las 8:00, proponed una alternativa identificada como provisional. No presentéis tiempos estimados como resultados medidos.

!!! tip "Antes de cerrar la terminal"
    Copiad las evidencias al equipo anfitrión. Anotad la ruta que muestra `pwd` dentro del contenedor. Desde otra terminal, en la carpeta de Compose, utilizad `docker compose --profile ut2-hadoop cp namenode:/tmp/ut3.XXXXXXXX ./evidencias-ut3` sustituyendo la ruta por la real y escogiendo una carpeta nueva. Guardad aparte las salidas de consola y la medición local. Comprobad que el candidato vuelve a tener factor 1.

## Defensa en el aula

- Si las dos descargas coinciden con sus propios CRC, ¿por qué habéis rechazado una?
- ¿Qué conclusión cambiaría con tres DataNodes y cuál seguiría igual?
- ¿Cómo distinguiríais un error previo a la carga de uno introducido durante la elaboración del informe?
- ¿Qué parte del tiempo habéis medido y cuál habéis estimado?

Revisad la [tabla de evidencias del RA3](ra3.md) y las instrucciones de Moodle antes de entregar. Podéis practicar con la [autoevaluación](autoevaluacion.md).
