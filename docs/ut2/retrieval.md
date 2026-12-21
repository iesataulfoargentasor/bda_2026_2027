---
title: "2.12 Recuperación semántica y evaluación"
tags:
  - Big Data
  - BDA
  - RA2
---

# 2.12. Recuperación semántica y evaluación

!!! tip "Laboratorio del grupo hotelero · UT2"
    [Abrir la práctica de recuperación](https://iesataulfoargentasor.github.io/bda-laboratorios/retrieval/) · [Preparar el equipo](https://iesataulfoargentasor.github.io/bda-laboratorios/empezar/)

    Guardad el trabajo anterior. Utilizad el perfil `ut2-retrieval` y preparad el conjunto de 24 opiniones según la guía. Las celdas se ejecutan en orden en el cuaderno del servicio `vectores`.

La responsable de calidad tiene tiempo de leer **tres opiniones** antes de la reunión. Quiere entender los problemas de descanso en los hoteles de Cantabria. ¿Qué tres textos le enseñaríais? ¿Cómo defenderíais que esa selección le ayuda?

A la operación de localizar y devolver documentos pertinentes para una necesidad de información la llamamos **recuperación** o *retrieval*. La salida que buscamos contiene opiniones originales, sus identificadores y el motivo de la selección. Generar una respuesta redactada con un modelo de lenguaje sería otro paso.

## Antes de consultar, fijad qué cuenta como acierto

En [2.10](embeddings.md) vimos que mencionar el descanso y describir un problema de descanso son cosas distintas. Leed las 24 opiniones y marcad las que aportaríais a cada reunión de calidad. Acordad las reglas antes de mirar el orden del buscador.

| Pregunta de calidad | Cuenta como relevante | Ejemplo que dejaríamos fuera |
|---|---|---|
| ¿Qué huéspedes tuvieron problemas para descansar? | Dificultad para dormir o despertar involuntario | Ruido en el comedor durante el almuerzo |
| ¿Quién se quejó del precio del aparcamiento? | Coste excesivo de estacionar el vehículo | Dar vueltas por falta de plazas |
| ¿En qué estancias hubo problemas de limpieza en el baño? | Suciedad o falta de higiene en el baño | Esperar a que salga agua caliente |

«Quién» se refiere a la opinión que aporta la evidencia. Los textos son ficticios y los identificadores representan opiniones. Para este trabajo no necesitamos nombres ni direcciones de correo.

??? success "Comprobad los juicios de relevancia del ejemplo"
    La referencia del aula identifica 1, 2, 3 y 4 para descanso, 7, 8, 9 y 10 para aparcamiento, y 13, 14, 15 y 16 para higiene del baño. Se conserva aparte de los textos que se codifican. Si discrepáis sobre una reseña, justificadlo con una frase de la opinión y anotad el desacuerdo antes de cambiar la referencia.

## Dos maneras de elegir los textos

En ambos recorridos usaremos las mismas opiniones y un máximo de tres resultados. Empezad con los datos iniciales del laboratorio, antes de modificar documentos en la UT3.

=== "Coincidencia literal"

    Buscad una cadena acordada para cada consulta, sin distinguir mayúsculas de minúsculas. Cuando haya varias coincidencias, mantened el orden de identificador. Esta regla no puntúa la relevancia.

    ```python
    from datos_opiniones import base, CASOS

    datos = sorted(base(), key=lambda o: o["id"])
    terminos = ["descansar", "aparcamiento", "limpieza"]

    def literal(termino):
        return [o["id"] for o in datos
                if termino.casefold() in o["texto"].casefold()][:3]

    for palabra in terminos:
        print(palabra, literal(palabra))
    ```

=== "Similitud semántica"

    Codificad cada pregunta con el modelo empleado para las opiniones. Enviad el vector a la colección de [2.11](qdrant.md). `limit=3` pide los tres puntos más próximos, el *Top-K* con K igual a tres. Con `with_payload=True` podemos leer el texto devuelto.

    ```python
    from qdrant_client import QdrantClient, models
    from motor_vectorial import codificar
    from datos_opiniones import CASOS

    q = QdrantClient(url="http://qdrant:6333")
    coleccion = "bda_opiniones"
    assert q.count(collection_name=coleccion, exact=True).count == 24

    def recuperar(pregunta, filtro=None):
        vector = codificar([pregunta])[0]
        return q.query_points(
            collection_name=coleccion,
            query=vector,
            query_filter=filtro,
            limit=3,
            with_payload=True,
            with_vectors=False,
        ).points

    for punto in recuperar(CASOS[0]["consulta"]):
        print(punto.id, round(punto.score, 4),
              punto.payload["hotel"], punto.payload["texto"])
    ```

Ejecutad las dos pestañas para comparar resultados. `base()` devuelve el conjunto inicial de referencia. Si vuestra colección ha cambiado, revisad que se corresponden los identificadores y los textos antes de atribuir una diferencia al método de búsqueda.

**Deteneos en el primer resultado dudoso.** Si aparece la opinión 5, «Vinimos a descansar y dormimos de maravilla», señalad qué parte la acerca al tema y qué parte la descarta. El buscador ordena por semejanza. Un resultado puede estar muy cerca de la pregunta y expresar lo contrario de lo que necesita el equipo.

## ¿Cuántas de las tres lecturas son útiles?

Supongamos que un buscador devuelve `[2, 5, 1]` para la pregunta de descanso. Es un **ejemplo de cálculo**. Sustituidlo después por vuestra salida.

| Posición | Opinión | Decisión según la referencia |
|---|---|---|
| 1 | 2 · Voces del pasillo | Relevante |
| 2 | 5 · Descanso satisfactorio | Falso positivo |
| 3 | 1 · No pegar ojo | Relevante |

De los cuatro documentos relevantes se recuperan dos. Quedan fuera 3 y 4. Podemos presentar la misma búsqueda desde dos puntos de vista.

| Métrica | Pregunta que responde | Cálculo |
|---|---|---|
| Precisión en tres, `Precision@3` | ¿Qué proporción de las tres posiciones es útil? | 2 / 3 ≈ 66,7 % |
| Exhaustividad en tres, `Recall@3` | ¿Qué proporción de las opiniones relevantes hemos encontrado? | 2 / 4 = 50 % |

Usaremos un presupuesto fijo de tres posiciones. Si el método literal solo devuelve una opinión, las otras dos posiciones quedan vacías y aportan cero aciertos. Para evaluar el acierto **entre los documentos efectivamente devueltos** tendríamos que calcular otra proporción e indicar el denominador utilizado.

??? question "¿Podemos llegar al 100 % de Recall@3 en estas tres preguntas?"
    Cada pregunta tiene cuatro opiniones relevantes. Con tres posiciones, incluso recuperando tres aciertos, la exhaustividad máxima es 3 / 4 = 75 %. Para localizar las cuatro habría que permitir al menos cuatro resultados. Si la reunión consiste en revisar todas las incidencias, tres lecturas pueden ser insuficientes.

### Medid las dos estrategias

Ejecutad esta celda después de las dos pestañas. El conjunto de identificadores evita contar dos veces el mismo acierto. En nuestros tres casos siempre existe alguna opinión relevante.

```python
def evaluar(ids, relevantes):
    referencia = set(relevantes)
    aciertos = len(set(ids[:3]) & referencia)
    return aciertos / 3, aciertos / len(referencia)

for caso, termino in zip(CASOS, terminos):
    print(caso["consulta"])
    resultados = {
        "literal": literal(termino),
        "vectorial": [p.id for p in recuperar(caso["consulta"])],
    }
    for metodo, ids in resultados.items():
        precision, exhaustividad = evaluar(ids, caso["relevantes"])
        print(metodo, ids, f"P@3={precision:.1%}", f"R@3={exhaustividad:.1%}")
```

Anotad los aciertos y errores por pregunta. El resultado depende también de la elección de las palabras literales y de su ordenación. Este experimento compara dos estrategias concretas sobre una muestra pequeña. Para recomendar un cambio a toda la cadena necesitaríamos más preguntas, otras formas de redactarlas y una muestra representativa de cada hotel.

## La reunión pasa a ser solo de Laredo

Dirección pide las mismas quejas, pero **solo del hotel de Laredo**. Si recuperáis tres opiniones del grupo y después descartáis las de otros hoteles, podéis dejar fuera una reseña de Laredo que ocupaba la cuarta posición. Aplicad la condición al formular la consulta para que las tres posiciones se disputen entre las opiniones permitidas.

```python
solo_laredo = models.Filter(must=[
    models.FieldCondition(key="hotel", match=models.MatchValue(value="Laredo"))
])
locales = recuperar(CASOS[0]["consulta"], filtro=solo_laredo)
assert locales and all(p.payload["hotel"] == "Laredo" for p in locales)

relevantes_laredo = [o["id"] for o in datos
                     if o["hotel"] == "Laredo"
                     and o["id"] in CASOS[0]["relevantes"]]
print([p.id for p in locales], relevantes_laredo)
print(evaluar([p.id for p in locales], relevantes_laredo))
q.close()
```

??? success "¿Qué cambia en el denominador?"
    En Laredo las opiniones relevantes para descanso son 1 y 4. Si el buscador encuentra las dos entre las tres primeras, la precisión será 2 / 3 y la exhaustividad 2 / 2. Las opiniones relevantes de Santander y Comillas quedan fuera de esta pregunta. No tendría sentido penalizar su ausencia.

## Parte para calidad y defensa en el aula

Entregad una fila por pregunta y método. Incluid la consulta, el filtro si existe, la lista ordenada de identificadores, las puntuaciones cuando proceda, los aciertos, ambas métricas y una frase del texto que justifique un error o un acierto. Añadid el modelo y su revisión, el tamaño del conjunto y el momento de la prueba.

- **[RA2, criterio d](ra2.md).** Explicad cómo habéis reutilizado las opiniones para estudiar el descanso, el aparcamiento y la limpieza sin añadir una clasificación manual a cada documento de MongoDB.
- **[RA2, criterio a](ra2.md).** Relacionad los resultados con el tiempo y el espacio medidos en [2.11](qdrant.md). Separad el conjunto de evaluación de las muestras mayores usadas para rendimiento. Sin juicios de relevancia para las nuevas opiniones no se pueden trasladar directamente estas métricas.

**Para el siguiente turno.** En una copia de MongoDB, la opinión 1 se corrige y pasa a decir que el cliente durmió de maravilla, pero que el aparcamiento le salió carísimo. ¿Seguirá apareciendo la antigua queja? En [3.7 · Integridad vectorial](../ut3/integridad-vectorial.md) investigaréis cómo detectar un índice desactualizado y comprobar su recuperación.

## Fuentes de consulta

- [Qdrant · Consultas desde el cliente de Python](https://qdrant.tech/documentation/quickstart/)
- [Qdrant · Filtros sobre metadatos](https://qdrant.tech/documentation/search/filtering/)
- [Introducción a la recuperación de información · Precisión y exhaustividad](https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html)
