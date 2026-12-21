---
title: "2.11 Almacenamiento vectorial con Qdrant"
tags:
  - Big Data
  - BDA
  - RA2
---

# 2.11. Almacenamiento vectorial con Qdrant

!!! tip "Laboratorio del grupo hotelero · UT2"
    [Abrir la práctica de vectores](https://iesataulfoargentasor.github.io/bda-laboratorios/vectorial/) · [Preparar el equipo](https://iesataulfoargentasor.github.io/bda-laboratorios/empezar/)

    Continuad con `ut2-vectorial` en el cuaderno del servicio `vectores`. La primera demostración de esta página solo usa memoria. Para la segunda, preparad los datos en los servicios del laboratorio.

En [2.10](embeddings.md) convertisteis seis opiniones en vectores para responder a una pregunta sobre el descanso. A primera hora llega otro turno. Quiere buscar problemas con el precio del aparcamiento. ¿Tendríais que volver a procesar cada opinión porque ha cambiado la pregunta?

Si guardamos los vectores, podremos reutilizarlos para nuevas consultas. También necesitamos **saber de qué opinión procede cada vector**. De poco sirve enseñar a gerencia una lista de números si nadie puede recuperar el texto que motivó la selección.

## Dos almacenes con tareas distintas

| Necesidad del hotel | Dónde la resolvemos | Qué debe poder comprobar el siguiente turno |
|---|---|---|
| Leer la opinión original y sus datos | MongoDB, base `hotel`, colección `opiniones_vectoriales` | Identificador, hotel, fecha, canal y texto original |
| Preparar la representación numérica | Python, con el modelo de [2.10](embeddings.md) | Texto utilizado, revisión del modelo y longitud del vector |
| Buscar opiniones parecidas y acotar el hotel | Qdrant, colección `bda_opiniones` | Identificador devuelto, metadatos y puntuación |
| Explicar el resultado | Contraste con el origen en MongoDB | Que el texto sigue siendo el que se utilizó para indexar |

En este diseño MongoDB conserva la fuente. Qdrant contiene una representación derivada que podemos reconstruir. Una modificación en MongoDB **no actualiza por sí sola** el vector guardado. Habrá que detectar y propagar los cambios.

## Cómo se guarda una opinión

Una **colección** de Qdrant agrupa puntos con una configuración de vectores. En nuestro ejemplo cada punto contiene tres elementos.

| Elemento | Ejemplo de la opinión 1 | Para qué sirve |
|---|---|---|
| ID del punto | `1` | Identificarlo de forma estable. En la base de origen buscamos el campo `id`, distinto del `_id` interno de MongoDB. |
| Vector | 384 números calculados a partir de «No pudimos pegar ojo en toda la noche.» | Comparar su dirección con la de una pregunta. |
| `payload` o datos asociados | Hotel Laredo, fecha, canal, texto e información de procedencia | Filtrar por hotel, leer la evidencia y contrastarla con el origen. |

Qdrant admite enteros sin signo de 64 bits o UUID como identificadores de punto. En clase reutilizamos el entero de cada reseña. Si dos hoteles generasen ambos una «opinión 1», necesitaríamos resolver la colisión antes de cargar el segundo hotel. En una operación de inserción o sustitución (`upsert`), reutilizar un identificador puede sustituir el punto anterior.

### Predecid el efecto de volver a cargar

Vamos a ensayar una sustitución sin escribir en la colección de clase. El cliente de Python incluye un modo local en memoria. Utilizaremos números de dos dimensiones inventados para observar el comportamiento del ID. Al cerrar el cliente se pierde este ejemplo.

```python
from qdrant_client import QdrantClient, models

demo = QdrantClient(":memory:")
demo.create_collection(
    collection_name="turno",
    vectors_config=models.VectorParams(size=2, distance=models.Distance.COSINE),
)

def guardar(identificador, coordenadas, hotel):
    punto = models.PointStruct(
        id=identificador, vector=coordenadas, payload={"hotel": hotel}
    )
    demo.upsert(collection_name="turno", points=[punto], wait=True)
    print(demo.count(collection_name="turno", exact=True).count)

guardar(1, [1.0, 0.0], "Laredo")
guardar(2, [0.0, 1.0], "Santander")
guardar(1, [1.0, 0.0], "Laredo")
```

Anotad los tres recuentos. ¿Qué pasará si ahora cambiamos el vector y el hotel, pero conservamos el ID 1?

```python
guardar(1, [0.0, 1.0], "Potes")
punto = demo.retrieve(
    collection_name="turno", ids=[1], with_payload=True, with_vectors=True
)[0]
print(punto.id, punto.payload, punto.vector)
demo.close()
```

??? success "¿Se ha creado una tercera opinión?"
    Los recuentos son 1, 2, 2 y 2. Al final el punto 1 corresponde a Potes y su vector es `[0.0, 1.0]`. La repetición de la misma escritura evitó duplicados. Después, una escritura diferente sustituyó una opinión por otra sin cambiar el recuento. El total de puntos es un control insuficiente para detectar esa pérdida.

## Inspeccionad el servicio del laboratorio

En la práctica ya trabajamos con vectores reales de 384 dimensiones y distancia coseno. Antes de guardar las evidencias, consultad el servidor. Las direcciones `qdrant` y `mongo` son nombres de servicio dentro de la red de Docker.

```python
from pymongo import MongoClient
from qdrant_client import QdrantClient

q = QdrantClient(url="http://qdrant:6333")
coleccion = "bda_opiniones"

config = q.get_collection(collection_name=coleccion).config.params.vectors
print("Dimensión y distancia", config.size, config.distance)
print("Puntos", q.count(collection_name=coleccion, exact=True).count)

hallados = q.retrieve(
    collection_name=coleccion, ids=[1], with_vectors=True, with_payload=True
)
assert len(hallados) == 1, "Revisad la carga del conjunto de 24 opiniones"
punto = hallados[0]

with MongoClient("mongodb://mongo:27017") as mongo:
    origen = mongo.hotel.opiniones_vectoriales.find_one({"id": punto.id})

assert origen is not None, "El punto ya no tiene una opinión de origen"
assert len(punto.vector) == config.size == 384
for campo in ("hotel", "fecha", "canal", "texto"):
    assert punto.payload[campo] == origen[campo], campo
print(punto.id, punto.payload["hotel"], punto.payload["texto"])
q.close()
```

**Interpretad la comprobación.** En el conjunto inicial esperamos recuperar la opinión de Laredo sobre la dificultad para dormir. Si falla la búsqueda por ID, comprobad primero el perfil, la colección y la carga. Si coinciden los campos, hemos revisado la procedencia de un punto. Para saber si su vector se calculó realmente con el texto vigente, habría que verificar el proceso de generación o recalcularlo en condiciones conocidas.

!!! question "¿Podemos mezclar vectores de dos modelos si ambos tienen 384 componentes?"
    La dimensión coincide, pero cada modelo puede situar las frases en un espacio diferente. Para probar otro modelo, registrad su revisión, generad una colección de prueba independiente y volved a codificar opiniones y consultas. Comparad los resultados con las mismas preguntas antes de reemplazar nada.

## Almacenar, indexar y buscar

Imaginad un turno con 24 opiniones. Podemos comparar la pregunta con cada vector y ordenar las puntuaciones. Si el histórico crece, el coste de visitar todos los puntos en cada consulta puede resultar importante.

Qdrant puede utilizar **HNSW**, un índice que conecta vectores cercanos en un grafo con varios niveles. Para una consulta se exploran candidatos y se refinan los vecinos que parecen prometedores. La búsqueda aproximada puede dejar fuera alguno de los vecinos que encontraría un recorrido exacto. Construir y mantener esas conexiones también consume tiempo y memoria.

Por otra parte, un **índice de campos del payload** ayuda a aplicar condiciones como `hotel = Laredo`. Resuelve una pregunta distinta a la cercanía entre los vectores. Para colecciones pequeñas o filtros muy restrictivos el planificador puede preferir un recorrido completo. Que una colección permita buscar no demuestra que esa consulta haya recorrido un grafo.

### Cómo valorar el coste sin confundir las medidas

1. Mantened fijas las preguntas, el modelo y el equipo. Identificad el tamaño de cada conjunto utilizado.
2. Cronometrad por separado la generación de vectores y la carga. Son costes de preparación.
3. Preparad el vector de consulta una vez y medid varias llamadas de búsqueda con idénticos filtros y límite. Anotad la mediana. Medid aparte el tiempo que percibe el usuario, incluida la codificación de la pregunta.
4. Si comparáis búsqueda exacta y aproximada, examinad también qué identificadores se recuperan. Con 24 puntos, resultados idénticos y tiempos parecidos no permiten concluir qué pasaría con millones.

## Qué guardar en el parte

Documentad el recorrido del punto 1 desde MongoDB hasta Qdrant, una evidencia de dimensión y distancia y el efecto de reutilizar un ID. Relacionad los costes con el [criterio a del RA2](ra2.md) y explicad qué consultas nuevas permite hacer el índice sobre información conservada **(d)**. El modo en memoria y el servidor individual de aula no prueban tolerancia a fallos, reparto entre máquinas ni ampliación de un clúster.

En [2.12 · Recuperación semántica](retrieval.md) la responsable de calidad decidirá qué tres opiniones merece la pena leer primero.

## Fuentes de consulta

- [Qdrant · Colecciones y métricas](https://qdrant.tech/documentation/manage-data/collections/)
- [Qdrant · Puntos e identificadores](https://qdrant.tech/documentation/manage-data/points/)
- [Qdrant · Índices vectoriales y de campos](https://qdrant.tech/documentation/manage-data/indexing/)
- [Cliente oficial de Python y modo local](https://github.com/qdrant/qdrant-client)
