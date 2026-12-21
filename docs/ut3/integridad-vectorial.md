---
title: "3.7 Integridad y recuperación del índice vectorial"
tags:
  - Big Data
  - BDA
  - RA3
  - Qdrant
---

# 3.7 Integridad y recuperación del índice vectorial

!!! tip "Laboratorio del grupo hotelero · Ampliación optativa de la UT3"
    [Abrir la práctica guiada](https://iesataulfoargentasor.github.io/bda-laboratorios/integridad-vectorial/) · [Preparar el equipo](https://iesataulfoargentasor.github.io/bda-laboratorios/empezar/)

    Usad el perfil `ut3-vectorial`. Si venís de la práctica de HDFS, terminad primero la recuperación manual y guardad las evidencias antes de cambiar de perfil.

**«¿Por qué sigue apareciendo esta opinión entre las quejas por ruido si el cliente dice que durmió de maravilla?»** La responsable de calidad de Laredo os enseña la pantalla. Las consultas funcionan y el buscador devuelve resultados. En MongoDB hay 24 opiniones y en Qdrant hay 24 puntos. ¿Qué comprobaríais antes de culpar al modelo?

En [2.12](../ut2/retrieval.md) buscasteis opiniones por su significado. Ahora vais a comprobar si el buscador trabaja con la **versión vigente** de cada opinión, cuánto cuesta ponerlo al día y qué haríais para reconstruirlo si se perdiera.

## 1. Seguid la pista de la opinión 1

En la UT2 trabajasteis con `hotel.opiniones_vectoriales` y `bda_opiniones`. Para esta incidencia utilizad la copia de MongoDB `hotel.opiniones_vectoriales_incidencia` y la colección de Qdrant `bda_opiniones_incidencia`. El programa de Python lee el campo `texto`, obtiene un vector de 384 componentes con `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` y guarda un punto con el mismo identificador. Los datos asociados al vector se llaman *payload*.

Imaginad que recepción corrige la opinión 1 en MongoDB y el proceso de actualización se interrumpe antes de escribir en Qdrant.

| Momento | Texto en MongoDB | ¿Qué representa el vector 1 de Qdrant? |
|---|---|---|
| Antes de la corrección | «No pudimos pegar ojo en toda la noche.» | La queja sobre el descanso. |
| Tras la interrupción | «Dormimos de maravilla, pero el aparcamiento nos salió carísimo.» | Todavía representa el texto anterior. |
| Tras sincronizar y verificar | Se conserva el texto corregido. | Debe representar la opinión sobre el precio del aparcamiento. |

Si la aplicación recupera el identificador de Qdrant y después muestra el texto actual de MongoDB, el alumno puede ver **un texto nuevo elegido por un vector antiguo**. Si muestra el texto almacenado en el *payload*, puede leer directamente la versión anterior.

??? question "¿Basta con que la opinión 1 aparezca en una búsqueda sobre descanso para afirmar que el vector es antiguo?"
    El texto corregido también habla de dormir. Una búsqueda semántica puede recuperar frases sobre el mismo tema aunque expresen valoraciones opuestas. Necesitáis comparar las versiones del texto y comprobar cómo se calculó el vector. El orden de los resultados aporta una pista, pero por sí solo no demuestra la causa.

## 2. Guardad una referencia que podáis comprobar

Igual que en [3.3](checksums.md), acordad primero qué bytes vais a comparar. En este ejercicio se utiliza el texto literal codificado en UTF-8. Conservad las mayúsculas, los espacios, las tildes y el punto final. Las comillas del ejemplo solo delimitan la cadena de Python.

Podéis ejecutar esta celda sin conectaros a ninguna base de datos.

```python
from hashlib import sha256

def huella(texto):
    return sha256(texto.encode("utf-8")).hexdigest()

antes = "No pudimos pegar ojo en toda la noche."
despues = "Dormimos de maravilla, pero el aparcamiento nos salió carísimo."

print("Antes", huella(antes))
print("Después", huella(despues))
print("¿Coinciden?", huella(antes) == huella(despues))
```

La primera huella empieza por `0f8b6973` y la segunda por `fd82de87`. Estos prefijos os ayudan a reconocer la salida. **Comparad los 64 caracteres** al tomar una decisión.

| Dato que debéis contrastar | Pregunta que responde |
|---|---|
| `id` | ¿Se trata de la misma opinión en ambos sistemas? |
| `huella` | ¿La huella registrada al generar el vector coincide con el texto vigente de MongoDB? |
| `texto`, `hotel`, `fecha` y `canal` | ¿Se muestra la versión correcta y funcionan los filtros con los datos actuales? |
| `modelo` y `revision` | ¿Se utilizó la misma versión del modelo prevista para la colección y las consultas? |
| Dimensión, distancia y preparación del texto | ¿Los vectores se pueden comparar bajo las mismas condiciones? |

!!! warning "La huella del texto tiene un alcance concreto"
    Alguien podría actualizar el texto y su huella en el *payload* y dejar el vector antiguo. La huella coincidiría. Para investigar esa sospecha, volved a generar el vector desde la fuente con el mismo modelo, revisión y preparación. Comparadlo con el almacenado bajo la misma normalización y justificad la tolerancia numérica. Tener 384 componentes tampoco identifica por sí solo el modelo utilizado.

## 3. Decidid qué necesita actualización

Tomad una referencia estable de las 24 opiniones. Mientras hacéis el ensayo, evitad otras escrituras sobre la misma copia de trabajo. Comparad los **conjuntos de identificadores** de MongoDB y Qdrant. Comprobad antes que el origen no contiene dos documentos con el mismo `id`.

| Hallazgo | Actuación razonada |
|---|---|
| Falta un identificador en Qdrant. | Generad el vector y guardad el punto con el identificador del origen. |
| El texto cambió. | Calculad de nuevo el vector y actualizad juntos el vector y los datos del punto. |
| Solo se corrigió el hotel. | Si únicamente se vectoriza `texto`, actualizad los metadatos y probad el filtro de hotel. |
| Hay un punto sin documento de origen. | Confirmad la baja y que habéis leído el lote completo antes de retirar ese punto del índice. |
| Ha cambiado el modelo o su revisión. | Preparad otra colección coherente y verificadla con consultas generadas con esa misma versión. |
| El inventario y los controles coinciden. | Conservad el punto. Anotad qué comprobaciones justifican reutilizarlo. |

En Qdrant, una escritura mediante *upsert* con el mismo identificador permite sustituir el punto. Usar un identificador nuevo en cada intento dejaría varias representaciones de una misma opinión. Tras escribir, **repetid la comprobación**. Si nadie ha cambiado la fuente, una segunda sincronización bien resuelta debería dejar cero cambios pendientes.

??? question "En la simulación falta el punto 2 y hay otro con id 99. ¿Qué diría un recuento?"
    Seguiréis viendo 24 documentos y 24 puntos. El origen contiene el 2 y carece del 99. Al contrastar identificadores encontraréis un punto que falta y otro que sobra. Comprobad además la opinión 1, que conserva su identificador aunque su texto cambió. Es el mismo problema que detectasteis en [3.1](calidad.md) al comprobar las claves de las reservas.

## 4. Comprobad la recuperación semántica

Antes de la modificación, después de la interrupción y tras la reparación, repetid estas preguntas con el mismo modelo de consulta, el mismo límite de resultados y los mismos filtros.

1. «¿Qué huéspedes tuvieron problemas para descansar?»
2. «¿Quién se quejó del precio del aparcamiento?»

Anotad los tres primeros identificadores y leed los textos. ¿En qué consulta consideraríais relevante la opinión 1 en cada momento? Acordadlo **antes de mirar la clasificación**.

!!! example "También cambian las respuestas de referencia"
    Si solo se modifica la opinión 1, retirad su identificador de los resultados que consideráis correctos para problemas de descanso y añadidlo a los de aparcamiento caro. Conservad las etiquetas del lote inicial y preparad una copia para el lote corregido. Usad cada referencia con la versión que corresponda al calcular precisión y exhaustividad en los tres primeros puestos.

Para dar por reparado el índice, distinguid dos conclusiones. La revisión de puntos os permite explicar si se actualizó la información. Los juicios de relevancia os permiten valorar si el buscador resulta útil al equipo de calidad. Un modelo puede estar al día y seguir confundiendo una valoración positiva con una queja.

## 5. ¿Cuánto cuesta mantener el índice?

Recuperad el método de [3.2](volumen.md). Para comparar una actualización incremental y una reconstrucción completa, empezad cada repetición desde un estado conocido y utilizad el mismo lote final. Cronometrad también la lectura y la comprobación. Si repetís una sincronización que ya había terminado, estaréis midiendo el coste de revisar una colección al día.

| Ensayo | Documentos revisados | Vectores calculados | Tiempo total | Prueba final |
|---|---|---|---|---|
| Revisar sin cambios | | | | |
| Reparar el punto 1, recuperar el 2 y retirar el 99 | | | | |
| Reconstruir en otra colección | | | | |

Anotad si el modelo ya estaba en memoria. Si ampliáis el volumen, mantened separado el lote sintético de rendimiento de las 24 opiniones etiquetadas. Más documentos y más transferencias ofrecen más ocasiones para que una actualización se interrumpa. Para valorar el riesgo, indicad también cuánto tiempo podría permanecer desactualizado el buscador y qué consulta se vería afectada.

## 6. ¿Qué hacemos si perdemos la colección?

En [3.5](mantenimiento.md) visteis que replicar un dato incorrecto conserva su error. En [3.6](migracion.md) restaurasteis una versión en otra ruta antes de proponerla al panel. Aplicad la misma prudencia al buscador.

1. **Conservad la fuente.** Identificad el corte válido de MongoDB, sus documentos, las huellas y el procedimiento de vectorización. Una colección derivada estará tan actualizada como la fuente desde la que se reconstruya.
2. **Preparad una colección de prueba.** En el laboratorio usaréis `bda_opiniones_reconstruccion`, con 384 componentes y distancia coseno. Generad los puntos desde la copia de MongoDB que contiene la corrección sin sobrescribir la colección en uso.
3. **Contrastad el resultado.** Revisad identificadores, huellas, versiones, metadatos y las consultas de control. Si llegaron cambios durante la reconstrucción, incorporadlos antes de autorizar la nueva colección.
4. **Documentad la vuelta al servicio.** Indicad qué colección debe consultar el buscador, cómo comprobaríais que la está usando y cómo volveríais a la anterior si fallara la prueba.

??? info "Ampliación · ¿Qué aporta una instantánea de Qdrant?"
    Una instantánea o *snapshot* permite conservar el estado de una colección en un momento determinado. Podéis estudiar su restauración en un entorno compatible y aislado. Si la instantánea precede a la corrección de Laredo, tendréis que incorporar después los cambios de MongoDB. Guardar la instantánea en el mismo ordenador tampoco resuelve la pérdida del equipo. Diferenciad en el parte una restauración realmente probada de una propuesta de recuperación.

## 7. El parte para la responsable de calidad

Entregad una comparación de la opinión 1 antes y después, el inventario de diferencias, los tiempos y una decisión breve. Explicad qué habéis verificado directamente y qué queda pendiente. Si solo habéis probado una actualización, indicad cómo ensayaríais la pérdida completa de la colección.

| Relación con el [RA3](ra3.md) | Evidencia complementaria |
|---|---|
| **a) Calidad** | Mostrad cómo un texto desactualizado puede alterar una decisión del hotel. |
| **b) Volumen y riesgo** | Comparad costes, ventanas de desactualización y puntos de fallo al aumentar el volumen. |
| **c) Sumas de verificación** | Contrastad la huella del texto con las sumas por tramos de HDFS y explicad qué detecta cada control. |

La huella de este taller la calcula la aplicación. Para demostrar cómo intervienen el cliente y los servidores del sistema de ficheros, mantened las pruebas de [3.3](checksums.md), [3.4](servidor.md) y la [práctica integradora de HDFS](practica-integradora.md).

### Fuentes para profundizar

- [Modelo multilingüe del aula y dimensión de sus vectores](https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2)
- [Qdrant · Puntos, identificadores y actualizaciones](https://qdrant.tech/documentation/manage-data/points/)
- [Qdrant · Colecciones y cambio de alias](https://qdrant.tech/documentation/manage-data/collections/)
- [Qdrant · Instantáneas y recuperación](https://qdrant.tech/documentation/snapshots/)
