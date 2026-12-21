---
title: "2.10 Embeddings y similitud semántica"
tags:
  - Big Data
  - BDA
  - RA2
---

# 2.10. Embeddings y similitud semántica

!!! tip "Laboratorio del grupo hotelero · UT2"
    [Abrir la práctica de vectores](https://iesataulfoargentasor.github.io/bda-laboratorios/vectorial/) · [Preparar el equipo](https://iesataulfoargentasor.github.io/bda-laboratorios/empezar/)

    Usad el perfil `ut2-vectorial`. Ejecutad las celdas de esta página en Jupyter, dentro del servicio `vectores`, después de preparar las opiniones según la guía.

En [2.9](pymongo.md) recepción preguntaba cuántas noches se habían reservado en Laredo. Podíais filtrar por hotel y sumar el campo `noches`. Hoy llama la responsable de calidad. Quiere leer **opiniones de clientes que tuvieron problemas para descansar** antes de decidir si conviene mejorar el aislamiento de las habitaciones.

Abrid una reseña. Hay un hotel, una fecha y un texto. ¿En qué columna aparece la respuesta a «¿Pudo descansar esta persona?»?

## La palabra que falta

Partiremos de seis opiniones del **nuevo conjunto de 24 reseñas ficticias**. La colección de 2.9 se conserva para poder repetir su práctica. Aquí cada identificador representa una opinión. El número 1 de esta tabla y la reserva 1 de Laredo pertenecen a conjuntos distintos.

| ID | Hotel | Texto |
|---|---|---|
| 1 | Laredo | No pudimos pegar ojo en toda la noche. |
| 2 | Santander | Las voces del pasillo nos despertaron tres veces de madrugada. |
| 3 | Comillas | La música del bar de enfrente no me dejó dormir hasta las tres. |
| 4 | Laredo | ¡Qué maravilla de aislamiento! Oímos cada ronquido del vecino y amanecimos agotados. |
| 5 | Laredo | Vinimos a descansar y dormimos de maravilla. |
| 6 | Noja | El ruido del comedor era molesto durante el almuerzo. |

**Antes de programar**, apuntad qué opiniones enviaríais a calidad y qué frase os permite defender cada elección. Haced una segunda lista con los textos en los que aparece la cadena `descansar`. ¿Coinciden?

??? success "Comparad las dos listas"
    Para investigar dificultades de descanso elegiríamos 1, 2, 3 y 4. La única coincidencia literal en estas seis filas es la 5, que describe una experiencia positiva. La 6 menciona ruido, pero localiza la molestia durante el almuerzo. Si investigásemos el comedor, cambiaría su relevancia.

    Incluso entre las quejas pertinentes, solo algunas respaldan la hipótesis del aislamiento. En la 1 no se identifica la causa. Recuperar la opinión es el comienzo de la investigación.

Podemos reproducir el control literal con [PyMongo](pymongo.md). Solicitad solo los campos necesarios y ordenad por identificador para reconocer las mismas seis filas.

```python
from pymongo import MongoClient

with MongoClient("mongodb://mongo:27017") as cliente:
    opiniones = cliente["hotel"]["opiniones_vectoriales"]
    seis = list(opiniones.find(
        {"id": {"$in": [1, 2, 3, 4, 5, 6]}},
        {"_id": 0, "id": 1, "hotel": 1, "texto": 1}
    ).sort("id", 1))

assert [o["id"] for o in seis] == [1, 2, 3, 4, 5, 6]
print([o["id"] for o in seis if "descansar" in o["texto"].casefold()])
```

La última línea busca una **subcadena** en Python. Es una referencia deliberadamente sencilla. Un buscador léxico con sinónimos o análisis lingüístico podría dar otra salida. En cambio, para acotar un hotel concreto, interesa mantener la condición exacta `hotel = Laredo`.

## De la frase al vector

Un **embedding** representa una entrada mediante una lista ordenada de números. Nuestro modelo ha aprendido a situar en direcciones próximas muchas frases que expresan ideas parecidas. La intención es poder comparar «no pegar ojo» con «dificultades para dormir» aunque compartan pocas palabras. Tendremos que comprobar cómo funciona con las opiniones del hotel.

| Decisión del laboratorio | Consecuencia |
|---|---|
| Una reseña breve por vector | Al recuperar un resultado podemos leer la opinión completa y justificarla. |
| Campo `texto` sin añadir hotel ni fecha | La similitud se calcula sobre el mensaje. Podremos filtrar por hotel aparte. |
| `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` en CPU | Cada texto genera 384 componentes. El equipo puede trabajar sin GPU. |
| Mismo modelo, revisión y preparación para preguntas y opiniones | Los vectores se pueden comparar en el mismo espacio. Cambiar de modelo exige revisar también los vectores guardados. |

¿Es la coordenada 17 «ruido» y la 18 «limpieza»? No tenemos esa correspondencia. El significado se reparte entre muchas posiciones y debemos valorar el comportamiento del conjunto con ejemplos conocidos.

!!! warning "¿Qué ocurre con una opinión larga?"
    La ficha del modelo indica una longitud máxima de 128 *tokens*. Un token puede ser una palabra o parte de ella. Si el texto se trunca antes de llegar a la queja, el vector puede perder justo lo que buscábamos. En un documento largo convendría estudiar una división en fragmentos y guardar el identificador de origen de cada fragmento.

## Cómo comparar dos direcciones

Usaremos la **similitud coseno**. Multiplicad las coordenadas correspondientes, sumad los productos y dividid por el producto de las longitudes de ambos vectores. Para dos vectores no nulos, el resultado está entre −1 y 1. Un valor próximo a 1 indica direcciones muy parecidas. Un valor 0 indica perpendicularidad.

Para hacer las cuentas a mano, imaginad una pregunta representada por `(1, 0)`. Los siguientes números son inventados y solo sirven para explicar el cálculo.

| Vector de ejemplo | Producto escalar con la pregunta | Longitud del vector | Similitud coseno |
|---|---:|---:|---:|
| A = (3, 4) | 3 | 5 | 0,6 |
| B = (4, 3) | 4 | 5 | 0,8 |
| C = (8, 6) | 8 | 10 | 0,8 |

B y C apuntan en la misma dirección. Si los ordenásemos por producto escalar sin normalizar, C adelantaría a B solo por su longitud. Al **normalizar** cada vector dividimos todas sus coordenadas por su longitud. Así obtenemos vectores de longitud uno y su producto escalar coincide con el coseno.

## Primera búsqueda sin índice

Volved a las seis reseñas. La función `codificar` del laboratorio aplica el modelo y devuelve vectores normalizados. La primera ejecución puede tardar mientras se carga el modelo. Conservad las celdas en el mismo cuaderno.

```python
import numpy as np
from motor_vectorial import codificar

pregunta = "¿Qué huéspedes tuvieron problemas para descansar?"
matriz = np.asarray(codificar([o["texto"] for o in seis]))
consulta = np.asarray(codificar([pregunta])[0])

assert matriz.shape == (6, 384) and consulta.shape == (384,)
assert np.allclose(np.linalg.norm(matriz, axis=1), 1, atol=1e-5)
assert np.isclose(np.linalg.norm(consulta), 1, atol=1e-5)

puntuaciones = matriz @ consulta
for i in np.argsort(-puntuaciones):
    print(seis[i]["id"], round(float(puntuaciones[i]), 4), seis[i]["texto"])
```

`matriz @ consulta` produce seis puntuaciones, una por fila. El signo menos permite ordenar de mayor a menor con `argsort`. Conservad los tres primeros identificadores y leed los textos. **Una puntuación de 0,8 no equivale a un 80 % de probabilidad de que exista una queja.** El modelo puede aproximar «dormimos de maravilla» a una pregunta sobre el descanso y pasar por alto la diferencia de intención.

### ¿Qué conviene guardar?

Si cada mañana repetís la pregunta con otras palabras, ¿necesitáis volver a codificar todas las opiniones? Podéis conservar sus vectores mientras se mantengan el texto, el modelo y la preparación. Cada pregunta nueva requiere su propia representación.

Calculad un presupuesto mínimo para 100.000 opiniones. Suponed un vector por opinión y cuatro bytes por componente en formato `float32`. Separad el espacio de los vectores del espacio del texto, los índices y las copias.

??? success "Comprobad las unidades"
    Un vector requiere 384 × 4 = 1.536 bytes. Para 100.000 opiniones son 153.600.000 bytes, unos 146,48 MiB. Es una estimación del contenido numérico sin comprimir. Para conocer la ocupación del servicio hay que medir también las demás estructuras.

## Qué guardar en el parte

Para el [RA2](ra2.md), conservad la selección razonada, los resultados literales y los tres primeros resultados semánticos. Explicad qué nueva pregunta habéis podido hacer al texto almacenado **(d)** y qué coste evitáis al conservar los vectores **(a)**. Seis filas permiten revisar el cálculo a mano. Para justificar el rendimiento a escala habrá que repetir la medición con otros volúmenes.

En [2.11 · Almacenamiento vectorial con Qdrant](qdrant.md) guardaremos una representación por opinión y comprobaremos si podemos recuperar la fuente.

## Fuentes de consulta

- [Ficha del modelo, arquitectura y ejemplos de uso](https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2)
- [Sentence Transformers · Similitud semántica entre textos](https://sbert.net/docs/sentence_transformer/usage/semantic_textual_similarity.html)
- [Scikit-learn · Definición del coseno](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html)
