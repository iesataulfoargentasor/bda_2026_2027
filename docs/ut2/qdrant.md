---
title: "2.11 Almacenamiento vectorial con Qdrant"
tags:
  - Big Data
  - BDA
  - RA2
---

# 2.11. Almacenamiento vectorial con Qdrant

<style>
/* Recursos del caso de Laredo. Mantienen su propio contraste en los dos temas. */
.md-typeset .bda211{--vino:#910f21;--tinta:#202d3f;--verde:#09665e;--gris:#516075;--linea:#d5dde5;color:var(--tinta);background:#fff;border:1px solid var(--linea);border-radius:.55rem;margin:1.15em 0;overflow:hidden;font-size:.95em;line-height:1.43;box-shadow:0 2px 6px #20304009;font-variant-numeric:tabular-nums}
.bda211 .cab{padding:.75em 1em;color:white;background:#202d3f;font-weight:650;letter-spacing:.01em}
.bda211 .cab span{display:inline-block;margin-right:.65em;color:#ffddac;font-size:.84em;font-weight:700;letter-spacing:.08em}
.bda211 .pie{padding:.8em 1.1em;background:#f2f5f8;font-size:.91em;color:#314158}
.bda211 .dos{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,14em),1fr));gap:.9em;padding:1em}
.bda211 .paso b,.bda211 .item b{font-size:.87em;color:var(--vino);letter-spacing:.025em}
.bda211 .item:nth-child(2) b{color:var(--verde)}
.bda211 .paso{padding:.85em 1.15em;text-align:center;position:relative}
.bda211 .paso+.paso{border-top:1px solid var(--linea);padding-top:1.22em}
.bda211 .paso+.paso:before{content:"↓";position:absolute;top:-.77em;left:calc(50% - .77em);width:1.54em;line-height:1.54em;border-radius:50%;background:#213247;color:white;font-weight:700}
.bda211 .paso b,.bda211 .item b{display:block;margin-bottom:.35em}
.bda211 .nota{display:block;font-size:.88em;color:var(--gris);margin-top:.45em}
.bda211 .item{border-radius:.4em;background:#f9f1f1;padding:.8em .95em}
.bda211 .item:nth-child(2){background:#e9f6f4}
.bda211 .item div{padding:.56em 0;border-bottom:1px solid #29334626}
.bda211 .item div:last-child{border:0;padding-bottom:0}
.bda211 .item div+div:before{content:"↓  ";font-weight:bold;color:#4a586b}
.bda211 .lista{padding:.2em 1em .45em}
.bda211 .fila{padding:.58em 0;display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:.3em .65em;align-items:center}
.bda211 .fila+.fila{border-top:1px solid #edf0f4}
.bda211 .orden{font-size:.85em;color:var(--gris)}
.bda211 .pista{height:.62em;background:#edf1f6;border-radius:.17em;grid-column:2/4}
.bda211 .pista i{width:var(--avance);height:100%;display:block;background:var(--verde);border-radius:inherit}
.bda211 .fila.destaca{color:var(--vino);font-weight:650}
.bda211 .destaca .pista i{background:var(--vino)}
.bda211 .valor{font-size:.92em;font-weight:650}
.bda211 .dibujo{display:block;width:100%;max-width:37em;margin:0 auto}
.bda211 .dibujo text{font-family:inherit}
@media print{.md-typeset .bda211{break-inside:avoid;box-shadow:none}.bda211 .cab,.bda211 .cab span{color:#222}.bda211 .pista i{print-color-adjust:exact}}
.bda211 .cab{display:flex;gap:.45em;align-items:baseline}
.bda211 .cab span{flex:none}
.bda211 .campo{display:grid;grid-template-columns:6.7em minmax(0,1fr);gap:.5em 1em;align-items:start;padding:1em 1.15em}
.bda211 .campo+.campo{border-top:1px solid var(--linea)}
.bda211 .clave{display:block;color:var(--vino);font-size:.94em;font-weight:700}
.bda211 .dato{font-weight:650;color:var(--verde);display:block;overflow-wrap:anywhere}
.bda211 .numeros{font-family:ui-monospace,Consolas,monospace;font-size:.95em}
.bda211 .rejilla{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:.34em;max-width:37em;margin:.4em auto .6em}
.bda211 .rejilla span{display:grid;align-items:center;text-align:center;min-height:2.1em;background:#edf2f7;border-radius:.32em;font-size:.95em;border:1px solid #d5dde5;color:#38495c;font-weight:600}
.bda211 .rejilla .marca{background:#e5f5f2;color:#07534c;border:2px solid #09665e}
.bda211 .cuerpo{padding:.86em 1em}
.bda211 .ficha{padding:.75em 1em;border-radius:.38em;border-left:4px solid var(--verde);background:#eff8f6;overflow-wrap:anywhere}
.bda211 .ficha+.ficha{margin-top:.7em}
.bda211 .cambio{border-color:var(--vino);background:#fceff1}
.bda211 .cambio .dato{color:var(--vino)}
.bda211 .fila{grid-template-columns:auto minmax(0,1fr) auto}
.bda211 .ficha .numeros{font-weight:600}
.bda211 .estado{background:#eef1f7;padding:.58em .93em;font-weight:600;font-size:.92em}
.bda211 .sin{color:var(--gris);border:1px dashed #7b8b9b;border-left:4px solid #7b8b9b;background:#fafbfd}
.bda211 .medida{display:flex;align-items:center;gap:.65em;padding:.35em 0;justify-content:space-between}
.bda211 .medida .pista{flex:1;height:1.15em;display:flex}
.bda211 .medida .pista i+ i{background:var(--vino)}
.bda211 .medida strong{min-width:2.2em;text-align:right}
.bda211 .dibujo{max-width:33em}
@media(max-width:520px){.md-typeset .bda211{font-size:.94em}.bda211 .rejilla{grid-template-columns:repeat(6,minmax(0,1fr))}.bda211 .campo{grid-template-columns:minmax(0,1fr);padding:.75em .9em;gap:.16em}.bda211 .lista{padding:0 .6em .4em}.bda211 .fila{gap:.22em .4em}.bda211 .dos{padding:.7em}.bda211 .medida{gap:.4em}}
</style>

A las ocho, recepción entrega el turno en Laredo. Ayer, en [2.10](embeddings.md), probamos dos preguntas sobre el descanso. Una misma reseña pasó del quinto al primer puesto entre las seis que leímos. ¿Recordáis cuál era?

> «No pudimos pegar ojo en toda la noche.»

La responsable de Calidad se quedó con el **ID 1**. Esta mañana os llama dos veces.

<div class="bda211" role="group" aria-label="Dos peticiones de la responsable de Calidad">
<div class="cab"><span>01</span> ¿Qué tendríais que buscar en cada llamada?</div>
<div class="dos">
<div class="item"><b>08:05 · Conocemos el número</b><div>«Abridme la opinión 1. Quiero comprobar exactamente qué escribió la familia.»</div><div>Tenemos el identificador. Podemos pedir esa ficha directamente.</div></div>
<div class="item"><b>08:15 · Conocemos el problema</b><div>«¿A qué huéspedes les costó dormir? Solo me interesan los de Laredo.»</div><div>Tenemos una pregunta y un hotel. Aún desconocemos los identificadores.</div></div>
</div>
<div class="pie">Si apuntasteis «primer resultado» en lugar de «opinión 1», ¿podríais garantizar que al cambiar la pregunta abriréis la misma reseña?</div>
</div>

En el turno anterior, los vectores estaban en una tabla de números de Python llamada `matriz`. Si reiniciamos el programa, perdemos esa variable. Las 24 opiniones originales siguen en MongoDB. **¿Cómo conservamos también los vectores para que el siguiente turno pueda buscar sin calcularlos todos otra vez?**

!!! tip "Qué sabréis hacer al terminar"
    Seguiréis una opinión desde el texto original hasta su ficha en Qdrant, distinguiréis una consulta por ID de una búsqueda por parecido y comprobaréis qué ocurre si dos recepciones usan el mismo número.

    [Ir directamente a la práctica de Google Colab · Celdas 20–34](#practica-colab)

## Vídeo introductorio

Tened a mano la nota del turno de ayer. Vamos a seguir la **opinión 1** desde MongoDB hasta Qdrant y a comprobar qué cambia cuando buscamos solo en Laredo. Después, el envío de una reseña desde Potes pondrá a prueba la forma de numerar las fichas. **Duración de 15 minutos y 32 segundos.**

<video controls playsinline preload="metadata" poster="../../assets/ut2/qdrant-almacenamiento-portada.jpg" aria-label="Almacenamiento vectorial con Qdrant. Dos llamadas a la recepción de Laredo" style="width: 100%; max-width: 960px; height: auto; border-radius: 12px;">
  <source src="../../assets/ut2/qdrant-almacenamiento.mp4" type="video/mp4">
  Tu navegador no permite reproducir este vídeo. Puedes descargarlo en el enlace siguiente.
</video>

Los subtítulos están visibles en la imagen. La transcripción incluye las marcas de tiempo de las 26 escenas.

[Descargar el vídeo](../assets/ut2/qdrant-almacenamiento.mp4){target="_blank" rel="noopener"} · [Leer la transcripción](../assets/ut2/qdrant-almacenamiento.txt){target="_blank" rel="noopener"} · [Descargar los subtítulos](../assets/ut2/qdrant-almacenamiento.es.srt){target="_blank" rel="noopener"}

??? tip "Cuatro pausas para trabajar en clase"
    | Minuto | Antes de seguir, comentad en parejas |
    |---|---|
    | **03:32** | Dibujad la ficha del punto 1. ¿Dónde buscaríais el nombre del hotel? ¿Qué parte utilizaríais para comparar dos reseñas? |
    | **08:17** | Tachad Comillas en la lista A. ¿Obtendréis esa misma lista si pedís a Qdrant tres resultados de Laredo? |
    | **10:39** | Anotad el número de puntos y el hotel del ID 1 tras cada envío. ¿Qué pasará cuando Potes envíe su ficha? |
    | **14:15** | Quitad el filtro de Laredo. Leed las tres reseñas sobre el aparcamiento. ¿Cuáles llevaríais a una reunión sobre quejas y por qué? |

## ¿Qué es Qdrant?

Una **base de datos** permite guardar información organizada y volver a consultarla. **Qdrant** es una base de datos vectorial. Está preparada para guardar vectores junto con los datos que los identifican y para localizar los vectores más parecidos al de una consulta.

Volvamos al hotel. Un *embedding* es la lista de números que un modelo calcula a partir de un texto para poder compararlo con otros. En nuestro laboratorio cada lista tiene **384 números**. El modelo se ejecuta en Python. Primero le damos la reseña. Después enviamos el resultado a Qdrant.

¿Qué aporta guardarlo? Imaginad que tenemos las 24 opiniones preparadas y que ahora nos preguntan por el precio del aparcamiento. Mientras sigan iguales las opiniones, el modelo y la forma de preparar los textos, solo tendremos que calcular el vector de **una pregunta nueva**.

<div class="bda211" role="group" aria-label="Comparación del número de textos que hay que convertir en vectores para una consulta nueva, con y sin los vectores previos">
<div class="cab"><span>02</span> ¿Cuántos textos procesa el modelo esta mañana?</div>
<div class="cuerpo">
<strong>Si solo conservamos los textos originales</strong>
<div class="medida"><div class="pista" aria-hidden="true"><i style="--avance:96%"></i><i style="--avance:4%"></i></div><strong>25</strong></div>
<span class="nota">24 reseñas en verde y una pregunta en granate.</span>
</div>
<div class="cuerpo">
<strong>Si ya tenemos guardados los 24 vectores</strong>
<div class="medida"><div class="pista" aria-hidden="true"><i style="--avance:0%"></i><i style="--avance:4%"></i></div><strong>1</strong></div>
<span class="nota">Solo convertimos la pregunta nueva.</span>
</div>
<div class="pie">Contamos textos que pasan por el modelo. El buscador todavía tiene que comparar vectores y devolver los resultados.</div>
</div>

Podríamos guardar los vectores en un fichero y programar la búsqueda nosotros mismos. Qdrant ya ofrece operaciones para añadirlos, actualizarlos, pedir una ficha por su número o buscar por similitud dentro de un hotel concreto.

## Dos almacenes con tareas distintas

En el laboratorio hemos elegido conservar el original en MongoDB y preparar otra colección en Qdrant para buscar. Vamos a seguir el recorrido de la opinión 1. Fijaos en **qué datos se copian, cuál se calcula y qué número permanece igual**.

<div class="bda211" role="group" aria-label="Recorrido de la opinión 1 de Laredo desde MongoDB hasta Qdrant">
<div class="cab"><span>03</span> Del mensaje del huésped al buscador</div>
<div class="paso"><b>1 · MongoDB conserva la opinión</b>«No pudimos pegar ojo en toda la noche.»<span class="nota">ID 1 · Laredo · 1 de enero de 2026 · web</span></div>
<div class="paso"><b>2 · Python envía solo el texto al modelo</b><span class="numeros">[−0,0198 · 0,0094 · 0,0538 · … · −0,0505]</span><span class="nota">Mostramos cuatro de las 384 componentes, redondeadas como en 2.10.</span></div>
<div class="paso"><b>3 · Python reúne las piezas y las envía a Qdrant</b><strong>ID 1</strong> + vector de la reseña + datos asociados<span class="nota">El hotel y la fecha se conservan como campos que podemos consultar.</span></div>
<div class="pie">El camino de vuelta es corto. Si el buscador devuelve el ID 1, podemos localizar el documento con ese mismo identificador en MongoDB y leer el original.</div>
</div>

¿Os habéis fijado en que el huésped no menciona «Laredo»? Sabemos dónde se alojó porque recepción anotó el hotel en otro campo. Si queremos limitar la búsqueda a Laredo, utilizaremos ese dato. Así evitamos pedir al modelo que adivine dónde ocurrió el problema.

??? question "Si recepción corrige una frase en MongoDB, ¿cuándo se entera Qdrant?"
    En este laboratorio las dos bases de datos son independientes. Nuestro programa tiene que detectar el cambio, calcular el vector del texto corregido y actualizar la ficha en Qdrant. Hasta entonces, el buscador puede devolver la versión anterior. Lo investigaréis en [3.7 · Integridad y recuperación del índice vectorial](../ut3/integridad-vectorial.md).

## Cómo se guarda una opinión

### La colección reúne las fichas

Imaginad que en recepción abrís un archivador y le ponéis la etiqueta «Opiniones del grupo». En Qdrant llamamos **colección** al conjunto de registros que queremos consultar juntos. Para el laboratorio hemos elegido el nombre `bda_opiniones`. Cada registro de esa colección se llama **punto**.

<div class="bda211" role="group" aria-label="Colección de 24 puntos. Los ID 1, 4, 5 y 17 pertenecen al hotel de Laredo">
<div class="cab"><span>04</span> Colección bda_opiniones · 24 puntos</div>
<div class="cuerpo">
<div class="rejilla"><span class="marca">1</span><span>2</span><span>3</span><span class="marca">4</span><span class="marca">5</span><span>6</span><span>7</span><span>8</span><span>9</span><span>10</span><span>11</span><span>12</span><span>13</span><span>14</span><span>15</span><span>16</span><span class="marca">17</span><span>18</span><span>19</span><span>20</span><span>21</span><span>22</span><span>23</span><span>24</span></div>
<span class="nota">Cada casilla es una opinión. Las cuatro con borde verde son de Laredo, con los ID 1, 4, 5 y 17.</span>
</div>
<div class="pie">Las casillas están ordenadas por identificador. Que dos números estén juntos en el dibujo no indica que sus opiniones se parezcan.</div>
</div>

**Una opinión ocupa un punto.** Los 384 números caben dentro de ese único punto. Por tanto, en esta práctica tenemos 24 puntos y 24 vectores. La pregunta que escribimos para buscar se utiliza durante la consulta. No la añadimos como una opinión número 25.

### Abrid la ficha del punto 1

En el código encontraréis tres campos. Leedlas como si estuvieseis respondiendo a tres preguntas de recepción.

<div class="bda211" role="group" aria-label="Las tres partes del punto 1 de Qdrant">
<div class="cab"><span>05</span> Ficha de la opinión de Laredo</div>
<div class="campo"><span class="clave">ID</span><div><span class="dato">¿Cuál es? · 1</span>Identifica esta ficha dentro de la colección. Se mantiene aunque cambie su puesto en los resultados.</div></div>
<div class="campo"><span class="clave">Vector</span><div><span class="dato">¿Con qué comparamos? · 384 números</span>Es el <em>embedding</em> del texto. Lo comparamos con el vector de la pregunta.</div></div>
<div class="campo"><span class="clave">Payload</span><div><span class="dato">¿Qué sabemos de ella?</span>Hotel Laredo · Fecha 2026-01-01 · Canal web<br>Texto «No pudimos pegar ojo en toda la noche.»<span class="nota">También guardamos el ID, la huella del texto, el nombre del modelo y su versión.</span></div></div>
<div class="pie">El ID sirve para localizar, el vector para comparar y el <em>payload</em> para leer información y aplicar condiciones.</div>
</div>

El **payload** es el conjunto de datos que decidimos asociar al vector. Qdrant permite elegir qué guardar en él. Aquí incluimos una copia del texto para que Calidad pueda leer los resultados al instante. Una **huella** es un valor que calculamos a partir de ese texto para comprobar después si ha cambiado. La versión del modelo indica con qué herramienta se generó el vector.

??? question "¿Por qué guardamos el número 1 en varios sitios?"
    Hemos decidido usar el campo `id` de la opinión de MongoDB como identificador del punto en Qdrant. Además, el programa copia ese número en el `payload` junto con el resto de datos. El ID del punto es el que decide qué registro se lee o se sustituye. El `id` del `payload` es un dato más. MongoDB tiene también su propio campo `_id`, que no utilizamos para este enlace.

### ¿Qué hay que decidir antes de crear la colección?

La configuración del laboratorio fija dos reglas que se aplican al vector de cada reseña.

| Regla | Valor en el hotel | Qué significa |
|---|---|---|
| Tamaño del vector, `size` | `384` | Cada vector debe contener 384 números. La colección puede guardar muchas más de 384 opiniones. |
| Forma de comparar, `distance` | `Cosine` | Usamos la similitud coseno de [2.10](embeddings.md#como-comparar-dos-direcciones). Cuanto más parecidas son las direcciones, mayor es la puntuación. |

!!! question "Dos modelos devuelven 384 números. ¿Podemos mezclarlos?"
    Imaginad dos fichas de reservas. Una anota primero las noches y después los huéspedes. La otra lo hace al revés. Ambas tienen dos números y, sin embargo, compararlos posición a posición llevaría a errores. Con los modelos sucede algo parecido. Si probamos otro modelo, prepararemos otra colección y volveremos a calcular con él los vectores de las opiniones y de las preguntas.

## ¿Pedimos una ficha o buscamos por parecido?

Ya podemos contestar las dos llamadas del turno de mañana.

<div class="bda211" role="group" aria-label="Dos caminos para recuperar una opinión de Qdrant">
<div class="cab"><span>06</span> Elegid el camino según lo que ya sabéis</div>
<div class="dos">
<div class="item"><b>Conozco el ID</b><div>«Abridme la opinión 1».</div><div>Enviamos el número <strong>1</strong> a Qdrant.</div><div>Pedimos la ficha con <strong>retrieve</strong>.</div><div>Recibimos el punto 1 si existe. No hay que ordenar opiniones.</div></div>
<div class="item"><b>Tengo una pregunta</b><div>«¿Quién no pudo dormir por la noche?»</div><div>El modelo calcula el <strong>vector de la pregunta</strong>.</div><div>Pedimos los más parecidos con <strong>query_points</strong>.</div><div>Recibimos una lista ordenada con ID, puntuaciones y los datos solicitados.</div></div>
</div>
<div class="pie">Si además pedimos «solo Laredo», enviamos una condición sobre el campo hotel del <em>payload</em> en la consulta.</div>
</div>

El nombre `retrieve` significa aquí «recuperar por identificador». Con `query_points` podemos preguntar por similitud sin saber de antemano qué ID nos interesan. La **puntuación** se calcula al hacer la consulta. Una reseña mantiene su identificador cuando cambiamos de pregunta, pero puede ocupar otro puesto y obtener una puntuación distinta.

### Cambiad el filtro y después la pregunta

Probad las tres pestañas en orden. Al pasar de **A a B**, mantenemos la pregunta sobre el descanso y limitamos los resultados a Laredo. Al pasar de **B a C**, mantenemos Laredo y preguntamos por el aparcamiento. Antes de abrir cada pestaña, decidid qué creéis que ocurrirá con el ID 1.

=== "A · Todo el grupo"

    <div class="bda211" role="group" aria-label="Tres resultados de la consulta A">
    <div class="cab"><span>A</span>¿Quién no pudo dormir por la noche?</div>
    <div class="estado">Todos los hoteles · 24 opiniones · Se piden 3 resultados</div>
    <div class="lista">
    <div class="fila destaca"><span class="orden">1.ª</span><span><b>ID 1 · Laredo</b> · No pudimos pegar ojo</span><span class="valor">0,6963</span><span class="pista" aria-hidden="true"><i style="--avance:69.63%"></i></span></div>
    <div class="fila"><span class="orden">2.ª</span><span><b>ID 3 · Comillas</b> · Música del bar</span><span class="valor">0,5587</span><span class="pista" aria-hidden="true"><i style="--avance:55.87%"></i></span></div>
    <div class="fila"><span class="orden">3.ª</span><span><b>ID 4 · Laredo</b> · Ronquidos del vecino</span><span class="valor">0,4697</span><span class="pista" aria-hidden="true"><i style="--avance:46.97%"></i></span></div>
    </div>
    <div class="pie">Similitud coseno · El granate identifica la opinión 1. La longitud de cada barra representa su puntuación en la escala de 0 a 1 que usamos para estos resultados positivos.</div>
    </div>

    Entra en la lista el **ID 3**, de Comillas. Su huésped no pudo dormir por la música del bar. Es una queja útil para el grupo, pero ¿la enviaríais a la dirección de Laredo?

=== "B · Solo Laredo"

    <div class="bda211" role="group" aria-label="Tres resultados de la consulta B">
    <div class="cab"><span>B</span>¿Quién no pudo dormir por la noche?</div>
    <div class="estado">Hotel de Laredo · 4 opiniones · Se piden 3 resultados</div>
    <div class="lista">
    <div class="fila destaca"><span class="orden">1.ª</span><span><b>ID 1 · Laredo</b> · No pudimos pegar ojo</span><span class="valor">0,6963</span><span class="pista" aria-hidden="true"><i style="--avance:69.63%"></i></span></div>
    <div class="fila"><span class="orden">2.ª</span><span><b>ID 4 · Laredo</b> · Ronquidos del vecino</span><span class="valor">0,4697</span><span class="pista" aria-hidden="true"><i style="--avance:46.97%"></i></span></div>
    <div class="fila"><span class="orden">3.ª</span><span><b>ID 5 · Laredo</b> · Dormimos de maravilla</span><span class="valor">0,4137</span><span class="pista" aria-hidden="true"><i style="--avance:41.37%"></i></span></div>
    </div>
    <div class="pie">Similitud coseno · El granate identifica la opinión 1. La longitud de cada barra representa su puntuación en la escala de 0 a 1 que usamos para estos resultados positivos.</div>
    </div>

    El **ID 3** queda fuera y el **ID 5** ocupa la tercera plaza. El filtro sí funciona. Las tres reseñas son de Laredo. Leed la 5 antes de decidir si aporta una queja.

=== "C · Aparcamiento en Laredo"

    <div class="bda211" role="group" aria-label="Tres resultados de la consulta C">
    <div class="cab"><span>C</span>¿Quién se quejó del precio del aparcamiento?</div>
    <div class="estado">Hotel de Laredo · 4 opiniones · Se piden 3 resultados</div>
    <div class="lista">
    <div class="fila"><span class="orden">1.ª</span><span><b>ID 4 · Laredo</b> · Ronquidos del vecino</span><span class="valor">0,2552</span><span class="pista" aria-hidden="true"><i style="--avance:25.52%"></i></span></div>
    <div class="fila destaca"><span class="orden">2.ª</span><span><b>ID 1 · Laredo</b> · No pudimos pegar ojo</span><span class="valor">0,0849</span><span class="pista" aria-hidden="true"><i style="--avance:8.49%"></i></span></div>
    <div class="fila"><span class="orden">3.ª</span><span><b>ID 5 · Laredo</b> · Dormimos de maravilla</span><span class="valor">0,0643</span><span class="pista" aria-hidden="true"><i style="--avance:6.43%"></i></span></div>
    </div>
    <div class="pie">Similitud coseno · El granate identifica la opinión 1. La longitud de cada barra representa su puntuación en la escala de 0 a 1 que usamos para estos resultados positivos.</div>
    </div>

    Leed los textos. Los tres hablan del descanso. Ninguna de las cuatro opiniones de Laredo menciona el precio del aparcamiento. Podéis comunicar que **en esta muestra no habéis encontrado una queja de ese tipo**. Eso deja abierta la posibilidad de que existan otras quejas fuera de la muestra.

Los gráficos muestran resultados calculados con las **24 opiniones ficticias del laboratorio** y el modelo de 2.10. Podéis repetir las tres consultas en Jupyter. Las etiquetas de las barras resumen las reseñas. Para decidir si una opinión nos sirve, leed el texto completo.

??? example "Abrid las cuatro opiniones de Laredo y revisad la pestaña C"
    | ID | Texto original |
    |---|---|
    | 1 | No pudimos pegar ojo en toda la noche. |
    | 4 | ¡Qué maravilla de aislamiento! Oímos cada ronquido del vecino y amanecimos agotados. |
    | 5 | Vinimos a descansar y dormimos de maravilla. |
    | 17 | El baño estaba impecable, hasta los grifos brillaban. |

    Solo hay cuatro candidatas. Al pedir las tres más cercanas sin fijar una puntuación mínima, el buscador puede devolver tres aunque ninguna responda a la pregunta. La primera de la lista C, la de los ronquidos, es una queja. ¿Qué prueba aporta sobre el aparcamiento?

!!! tip "Una última comprobación del filtro"
    Si tomásemos los tres resultados de A y después quitásemos Comillas, nos quedarían solo dos fichas. En B pedimos a Qdrant que elija hasta tres **dentro de Laredo**. Por eso puede aparecer otra opinión en la tercera plaza.

## ¿Qué pasa al repetir un identificador?

En el hotel de Laredo llaman «opinión 1» a su primera reseña. En el de Potes podrían hacer lo mismo. Si ambos hoteles enviasen ese número como ID del punto a **la misma colección**, ¿cómo distinguiría Qdrant las dos fichas?

La operación que utiliza el laboratorio para guardar se llama **`upsert`**. Combina dos posibilidades. Si el ID está libre, añade un punto. Si ese ID ya existe en la colección, la operación que usamos **sustituye el punto anterior**.

### Predecid el efecto de volver a cargar

Vamos a ensayarlo en una colección de prueba llamada `turno`. Usaremos vectores inventados de dos números para verlos completos. La colección de 24 opiniones permanecerá intacta.

**Recorred las cuatro pestañas.** Antes de pasar a la siguiente, anotad cuántos puntos esperáis encontrar y qué hotel debería aparecer al pedir el ID 1.

=== "1 · Alta"

    <div class="bda211" role="group" aria-label="Paso 1 del ensayo en memoria">
    <div class="cab"><span>01</span>Añadimos el ID 1 de Laredo.</div>
    <div class="estado">Colección turno · 1 punto</div>
    <div class="cuerpo">
    <div class="ficha"><span class="dato">ID 1 · Laredo</span>Vector de ejemplo <span class="numeros">[1, 0]</span></div>
    <div class="ficha sin">La segunda ficha todavía no se ha enviado.</div>
    </div>
    <div class="pie">La colección estaba vacía. Ahora solo contiene la ficha de Laredo.</div>
    </div>

=== "2 · Otra alta"

    <div class="bda211" role="group" aria-label="Paso 2 del ensayo en memoria">
    <div class="cab"><span>02</span>Añadimos el ID 2 de Santander.</div>
    <div class="estado">Colección turno · 2 puntos</div>
    <div class="cuerpo">
    <div class="ficha"><span class="dato">ID 1 · Laredo</span>Vector de ejemplo <span class="numeros">[1, 0]</span></div>
    <div class="ficha"><span class="dato">ID 2 · Santander</span>Vector de ejemplo <span class="numeros">[0, 1]</span></div>
    </div>
    <div class="pie">El ID 2 estaba libre, de modo que se añade una ficha.</div>
    </div>

=== "3 · Repetición"

    <div class="bda211" role="group" aria-label="Paso 3 del ensayo en memoria">
    <div class="cab"><span>03</span>Volvemos a enviar el ID 1 con los mismos datos.</div>
    <div class="estado">Colección turno · 2 puntos</div>
    <div class="cuerpo">
    <div class="ficha"><span class="dato">ID 1 · Laredo</span>Vector de ejemplo <span class="numeros">[1, 0]</span></div>
    <div class="ficha"><span class="dato">ID 2 · Santander</span>Vector de ejemplo <span class="numeros">[0, 1]</span></div>
    </div>
    <div class="pie">Hemos enviado la misma ficha dos veces. El ID 1 sigue apareciendo una sola vez.</div>
    </div>

=== "4 · Sustitución"

    <div class="bda211" role="group" aria-label="Paso 4 del ensayo en memoria">
    <div class="cab"><span>04</span>Potes envía por error otro punto con el ID 1.</div>
    <div class="estado">Colección turno · 2 puntos</div>
    <div class="cuerpo">
    <div class="ficha cambio"><span class="dato">ID 1 · Potes</span>Vector de ejemplo <span class="numeros">[0, 1]</span></div>
    <div class="ficha"><span class="dato">ID 2 · Santander</span>Vector de ejemplo <span class="numeros">[0, 1]</span></div>
    </div>
    <div class="pie">El recuento no cambia y los ID siguen siendo 1 y 2. La ficha de Laredo ha sido sustituida por la de Potes.</div>
    </div>

??? success "¿Qué habría que comprobar para descubrir el error?"
    En los pasos 3 y 4 hay dos puntos con los mismos ID. Para ver el problema hay que abrir el punto 1 y contrastarlo con el original. Si solo miramos el contador o la lista de ID, se nos escapa la sustitución.

    En una cadena de hoteles asignaríamos a cada opinión un identificador único para todo el grupo y conservaríamos el número local y el hotel entre sus datos asociados. La muestra de clase ya tiene identificadores únicos del 1 al 24.

??? info "¿Se puede poner Laredo-1 como identificador de un punto?"
    Qdrant admite enteros sin signo de 64 bits y UUID, un formato estándar de identificadores. Podéis usar un número global o un UUID para el punto y guardar una referencia legible como `Laredo-1` en el `payload`.

## Almacenar, indexar y buscar

Cuando tenéis 24 fichas sobre la mesa, podéis revisarlas todas. Si llegaran millones de reseñas, comparar la pregunta con cada vector en cada consulta podría consumir mucho tiempo. Aquí aparece una palabra que ya conocéis de los libros, **índice**. Un índice es una estructura auxiliar que ayuda a localizar información.

| Acción | Qué se hace con las opiniones |
|---|---|
| **Almacenar** | Conservar los puntos para que sigan disponibles en el siguiente turno. |
| **Indexar** | Preparar estructuras que ayuden a encontrar candidatos o a aplicar un filtro. |
| **Buscar** | Usar una pregunta y, si hace falta, un filtro para devolver las opiniones que vamos a revisar. |

### ¿Cómo se puede buscar sin recorrerlo todo?

Imaginad que tenemos doce vectores. A la izquierda revisamos los doce. A la derecha, algunos tienen conexiones con otros cercanos. Partimos de uno y seguimos varias conexiones para explorar una zona prometedora.

<div class="bda211" role="group" aria-label="Comparación ilustrativa de una búsqueda exacta con una aproximada">
<div class="cab"><span>07</span> Un mismo conjunto, dos formas de buscar</div>
<div class="estado">★ Pregunta · Puntos verdes revisados · Aro oscuro sobre el mejor candidato encontrado</div>
<div class="dos">
<div class="mapa"><strong>Recorrido completo</strong><svg xmlns="http://www.w3.org/2000/svg" class="dibujo" viewBox="0 0 288 180" role="img" aria-label="Se comparan los doce puntos con la misma pregunta. El punto más próximo está encima, a la izquierda de la estrella."><g stroke="#c7d2dc" stroke-dasharray="3 4"><path d="M224 65L26 112"/><path d="M224 65L42 50"/><path d="M224 65L73 140"/><path d="M224 65L94 87"/><path d="M224 65L104 34"/><path d="M224 65L140 120"/><path d="M224 65L149 58"/><path d="M224 65L184 95"/><path d="M224 65L208 38"/><path d="M224 65L211 151"/><path d="M224 65L237 99"/><path d="M224 65L262 64"/></g><circle cx="26" cy="112" r="7" stroke="#065a53" fill="#128679" stroke-width="1.8"/><circle cx="42" cy="50" r="7" stroke="#065a53" fill="#128679" stroke-width="1.8"/><circle cx="73" cy="140" r="7" stroke="#065a53" fill="#128679" stroke-width="1.8"/><circle cx="94" cy="87" r="7" stroke="#065a53" fill="#128679" stroke-width="1.8"/><circle cx="104" cy="34" r="7" stroke="#065a53" fill="#128679" stroke-width="1.8"/><circle cx="140" cy="120" r="7" stroke="#065a53" fill="#128679" stroke-width="1.8"/><circle cx="149" cy="58" r="7" stroke="#065a53" fill="#128679" stroke-width="1.8"/><circle cx="184" cy="95" r="7" stroke="#065a53" fill="#128679" stroke-width="1.8"/><circle cx="208" cy="38" r="7" stroke="#065a53" fill="#128679" stroke-width="1.8"/><circle cx="211" cy="151" r="7" stroke="#065a53" fill="#128679" stroke-width="1.8"/><circle cx="237" cy="99" r="7" stroke="#065a53" fill="#128679" stroke-width="1.8"/><circle cx="262" cy="64" r="7" stroke="#065a53" fill="#128679" stroke-width="1.8"/><circle cx="208" cy="38" r="12" stroke="#202d3f" fill="none" stroke-width="2.2"/><path d="M224 51L228 60L239 61L231 68L233 79L224 73L215 79L217 68L209 61L220 60Z" fill="#9b1024" stroke="white" stroke-width="1.6"/></svg><span class="nota">Comparamos 12 de 12. El mejor candidato está justo encima y a la izquierda de la estrella.</span></div>
<div class="mapa"><strong>Exploración parcial</strong><svg xmlns="http://www.w3.org/2000/svg" class="dibujo" viewBox="0 0 288 180" role="img" aria-label="Se resaltan cinco candidatos entre doce. El punto más cercano a la pregunta queda fuera del recorrido de ejemplo."><path d="M26 112L42 50" fill="none" stroke="#b1bbc6" stroke-width="1.6"/><path d="M26 112L73 140" fill="none" stroke="#b1bbc6" stroke-width="1.6"/><path d="M26 112L94 87" fill="none" stroke="#b1bbc6" stroke-width="1.6"/><path d="M42 50L94 87" fill="none" stroke="#b1bbc6" stroke-width="1.6"/><path d="M42 50L104 34" fill="none" stroke="#b1bbc6" stroke-width="1.6"/><path d="M73 140L94 87" fill="none" stroke="#b1bbc6" stroke-width="1.6"/><path d="M73 140L140 120" fill="none" stroke="#b1bbc6" stroke-width="1.6"/><path d="M94 87L104 34" fill="none" stroke="#b1bbc6" stroke-width="1.6"/><path d="M94 87L140 120" fill="none" stroke="#b1bbc6" stroke-width="1.6"/><path d="M94 87L149 58" fill="none" stroke="#b1bbc6" stroke-width="1.6"/><path d="M104 34L149 58" fill="none" stroke="#b1bbc6" stroke-width="1.6"/><path d="M140 120L184 95" fill="none" stroke="#b1bbc6" stroke-width="1.6"/><path d="M149 58L184 95" fill="none" stroke="#b1bbc6" stroke-width="1.6"/><path d="M149 58L208 38" fill="none" stroke="#b1bbc6" stroke-width="1.6"/><path d="M184 95L237 99" fill="none" stroke="#b1bbc6" stroke-width="1.6"/><path d="M184 95L211 151" fill="none" stroke="#b1bbc6" stroke-width="1.6"/><path d="M208 38L262 64" fill="none" stroke="#b1bbc6" stroke-width="1.6"/><path d="M211 151L237 99" fill="none" stroke="#b1bbc6" stroke-width="1.6"/><path d="M237 99L262 64" fill="none" stroke="#b1bbc6" stroke-width="1.6"/><polyline points="26,112 94,87 149,58 184,95 237,99" fill="none" stroke="#077366" stroke-width="3.6"/><circle cx="26" cy="112" r="7" stroke="#065a53" fill="#128679" stroke-width="1.8"/><circle cx="42" cy="50" r="7" stroke="#718297" fill="#fff" stroke-width="1.8"/><circle cx="73" cy="140" r="7" stroke="#718297" fill="#fff" stroke-width="1.8"/><circle cx="94" cy="87" r="7" stroke="#065a53" fill="#128679" stroke-width="1.8"/><circle cx="104" cy="34" r="7" stroke="#718297" fill="#fff" stroke-width="1.8"/><circle cx="140" cy="120" r="7" stroke="#718297" fill="#fff" stroke-width="1.8"/><circle cx="149" cy="58" r="7" stroke="#065a53" fill="#128679" stroke-width="1.8"/><circle cx="184" cy="95" r="7" stroke="#065a53" fill="#128679" stroke-width="1.8"/><circle cx="208" cy="38" r="7" stroke="#718297" fill="#fff" stroke-width="1.8"/><circle cx="211" cy="151" r="7" stroke="#718297" fill="#fff" stroke-width="1.8"/><circle cx="237" cy="99" r="7" stroke="#065a53" fill="#128679" stroke-width="1.8"/><circle cx="262" cy="64" r="7" stroke="#718297" fill="#fff" stroke-width="1.8"/><circle cx="237" cy="99" r="12" stroke="#202d3f" fill="none" stroke-width="2.2"/><path d="M224 51L228 60L239 61L231 68L233 79L224 73L215 79L217 68L209 61L220 60Z" fill="#9b1024" stroke="white" stroke-width="1.6"/></svg><span class="nota">Revisamos 5 de 12. Entre los visitados gana otro punto, el que está debajo y a la derecha de la estrella.</span></div>
</div>
<div class="pie">Dibujo didáctico con posiciones inventadas en dos dimensiones. La proximidad en el papel representa el parecido. El recorrido ilustra una posible omisión, sin reproducir el algoritmo interno de Qdrant.</div>
</div>

**¿Qué ganamos y qué arriesgamos?** Al explorar menos candidatos podemos tardar menos, pero podemos dejar fuera un vecino que habríamos encontrado revisándolos todos. Es la diferencia entre una búsqueda **exacta** y una **aproximada**. Incluso la búsqueda exacta puede colocar en primer lugar una opinión que no sirve a Calidad. La exactitud se refiere al cálculo de los vecinos según la métrica elegida.

??? info "Dos tipos de índice que puede utilizar Qdrant"
    Un **índice vectorial** ayuda a encontrar vectores cercanos. Qdrant puede utilizar **HNSW**, un grafo de varios niveles. Un grafo es un conjunto de puntos unidos mediante conexiones. En los niveles superiores hay menos puntos y se avanza a grandes pasos. Al bajar a los niveles más detallados se exploran candidatos próximos.

    Un **índice de campos del payload** ayuda a localizar los registros que cumplen una condición, como `hotel = Laredo`. El laboratorio puede aplicar ese filtro aunque no hayamos creado un índice específico para el campo.

    Cada índice requiere trabajo de construcción, espacio y mantenimiento. El servidor decide cómo ejecutar la búsqueda según la colección y el filtro. Con pocos puntos puede convenir recorrerlos todos. No podemos deducir que se haya usado HNSW simplemente porque la consulta haya funcionado.

## Ahora os toca practicar en Google Colab { #practica-colab }

!!! example "Buscad las reseñas de Laredo en Qdrant · Celdas 20–34"
    En **2.11** guardaréis 24 opiniones en Qdrant, inspeccionaréis el punto 1 y comprobaréis qué ocurre al repetir un identificador. Después, comparad filtrar por Laredo antes y después de elegir tres fichas.

**1. Retomad vuestra copia de la UT2**

[Abrir en Colab](https://colab.research.google.com/github/iesataulfoargentasor/bda_2026_2027/blob/main/docs/ut2/UT2_Buscador_hotelero.ipynb){ .md-button .md-button--primary target="_blank" rel="noopener" } [Descargar el cuaderno](UT2_Buscador_hotelero.ipynb){ .md-button download="UT2_Buscador_hotelero.ipynb" }

Si ya tenéis una copia en Drive, abridla desde allí. El botón abre el original. Usad CPU con Internet y Qdrant en memoria, sin Docker.

**2. Seguid la explicación y ejecutad las celdas 20–34 en orden.** Podéis repetir cualquier explicación desde el índice. Si acabáis de iniciar una sesión, ejecutad también las celdas anteriores para recuperar los datos en memoria.

### Vídeo del cuaderno de Google Colab

**Buscador hotelero · 21:57**. El vídeo empieza en **07:55** (celda 20) y se pausa en **14:17**, antes de evaluar el buscador. Con los vectores de la práctica anterior, crearéis la colección de Qdrant y probaréis el filtro de Laredo.

<video controls playsinline preload="none" poster="../UT2_Colab.jpg" aria-label="Cuaderno de Google Colab de la UT2. Buscador hotelero, celda a celda" style="width: 100%; max-width: 960px; height: auto; aspect-ratio: 16/9; border-radius: 12px;">
  <source src="../UT2_Colab.mp4#t=474.691,856.535" type="video/mp4">
  <a href="../UT2_Colab.mp4#t=474.691,856.535">Abrir el vídeo del cuaderno</a>
</video>

<section class="indice-colab" aria-label="Índice de las 51 celdas del vídeo">
<style>
.md-typeset .indice-colab{max-width:960px;margin:.45rem 0 1rem;border:1px solid var(--md-default-fg-color--lightest);border-radius:.5rem;padding:.7rem;font-size:.74rem}
.indice-colab header{display:flex;align-items:center;justify-content:space-between;gap:.45rem;flex-wrap:wrap}
.indice-colab header strong{font-size:.87rem}
.indice-colab input{max-width:100%;width:11rem;padding:.4rem .55rem;border-radius:.28rem;border:1px solid var(--md-default-fg-color--lighter);background:var(--md-default-bg-color);color:var(--md-default-fg-color);font:inherit}
.indice-colab [hidden]{display:none!important}
.indice-colab output:not(:empty){display:block;font-weight:600;margin:.35rem 0}
.md-typeset .indice-colab details{margin:.4rem 0 0;padding:0;border:1px solid var(--md-default-fg-color--lightest);box-shadow:none;overflow:hidden;font-size:inherit}
.md-typeset .indice-colab summary{margin:0!important;padding:.54rem 1.65rem .54rem .5rem;background:var(--md-default-fg-color--lightest);cursor:pointer}
.md-typeset .indice-colab summary:before{display:none}
.md-typeset .indice-colab a{display:grid;grid-template-columns:2em 1fr auto;align-items:center;gap:.48rem;padding:.46rem .4rem;line-height:1.35;border-top:1px solid var(--md-default-fg-color--lightest);color:var(--md-default-fg-color)}
.indice-colab a b,.indice-colab time{font-variant-numeric:tabular-nums;font-weight:650}
.indice-colab a b{text-align:center;background:#126e70;color:white;border-radius:.22rem;padding:.12rem 0}
.md-typeset .indice-colab a:is(:hover,:focus-visible,[aria-current]){background:rgba(25,150,145,.14);box-shadow:inset 3px 0 #199691}
.indice-colab :focus-visible{outline:2px solid var(--md-accent-fg-color);outline-offset:-2px}
</style>
<header><strong>Índice del vídeo · 51 celdas</strong><label hidden><input type="search" aria-label="Buscar por número o título de celda" placeholder="Número o título de celda"></label></header>
<p>Seleccionad una celda para reproducir su explicación en el vídeo de arriba.</p>
<output aria-live="polite"></output>
<details><summary>2.10 · Preparación y embeddings · Celdas 1–19</summary>
<a href="../UT2_Colab.mp4#t=0.000,474.640" data-ms="0" target="_blank" rel="noopener"><b>01</b> <span>Diez minutos para elegir tres reseñas</span> <time datetime="PT0S">00:00</time></a>
<a href="../UT2_Colab.mp4#t=26.069,474.640" data-ms="26069" target="_blank" rel="noopener"><b>02</b> <span>Vuestra primera hipótesis</span> <time datetime="PT26S">00:26</time></a>
<a href="../UT2_Colab.mp4#t=47.219,474.640" data-ms="47219" target="_blank" rel="noopener"><b>03</b> <span>Una copia para cada pareja</span> <time datetime="PT47S">00:47</time></a>
<a href="../UT2_Colab.mp4#t=72.592,474.640" data-ms="72592" target="_blank" rel="noopener"><b>04</b> <span>Instalar las herramientas</span> <time datetime="PT73S">01:13</time></a>
<a href="../UT2_Colab.mp4#t=100.428,474.640" data-ms="100428" target="_blank" rel="noopener"><b>05</b> <span>¿Está todo preparado?</span> <time datetime="PT100S">01:40</time></a>
<a href="../UT2_Colab.mp4#t=128.515,474.640" data-ms="128515" target="_blank" rel="noopener"><b>06</b> <span>Primero, solo seis opiniones</span> <time datetime="PT129S">02:09</time></a>
<a href="../UT2_Colab.mp4#t=146.256,474.640" data-ms="146256" target="_blank" rel="noopener"><b>07</b> <span>Del listado a la tabla</span> <time datetime="PT146S">02:26</time></a>
<a href="../UT2_Colab.mp4#t=171.302,474.640" data-ms="171302" target="_blank" rel="noopener"><b>08</b> <span>¿Ruido equivale a mal descanso?</span> <time datetime="PT171S">02:51</time></a>
<a href="../UT2_Colab.mp4#t=196.996,474.640" data-ms="196996" target="_blank" rel="noopener"><b>09</b> <span>Lo que encuentra una palabra</span> <time datetime="PT197S">03:17</time></a>
<a href="../UT2_Colab.mp4#t=226.426,474.640" data-ms="226426" target="_blank" rel="noopener"><b>10</b> <span>Cuando las palabras cambian</span> <time datetime="PT226S">03:46</time></a>
<a href="../UT2_Colab.mp4#t=248.393,474.640" data-ms="248393" target="_blank" rel="noopener"><b>11</b> <span>El ángulo entre dos flechas</span> <time datetime="PT248S">04:08</time></a>
<a href="../UT2_Colab.mp4#t=277.318,474.640" data-ms="277318" target="_blank" rel="noopener"><b>12</b> <span>Cómo leer el coseno</span> <time datetime="PT277S">04:37</time></a>
<a href="../UT2_Colab.mp4#t=299.746,474.640" data-ms="299746" target="_blank" rel="noopener"><b>13</b> <span>Del ejemplo al modelo real</span> <time datetime="PT300S">05:00</time></a>
<a href="../UT2_Colab.mp4#t=330.238,474.640" data-ms="330238" target="_blank" rel="noopener"><b>14</b> <span>Una fila, una reseña</span> <time datetime="PT330S">05:30</time></a>
<a href="../UT2_Colab.mp4#t=357.532,474.640" data-ms="357532" target="_blank" rel="noopener"><b>15</b> <span>Nuestra primera clasificación</span> <time datetime="PT358S">05:58</time></a>
<a href="../UT2_Colab.mp4#t=389.806,474.640" data-ms="389806" target="_blank" rel="noopener"><b>16</b> <span>Cambiad una sola cosa</span> <time datetime="PT390S">06:30</time></a>
<a href="../UT2_Colab.mp4#t=407.817,474.640" data-ms="407817" target="_blank" rel="noopener"><b>17</b> <span>Dos preguntas frente a frente</span> <time datetime="PT408S">06:48</time></a>
<a href="../UT2_Colab.mp4#t=433.948,474.640" data-ms="433948" target="_blank" rel="noopener"><b>18</b> <span>Una decisión con evidencia</span> <time datetime="PT434S">07:14</time></a>
<a href="../UT2_Colab.mp4#t=449.082,474.640" data-ms="449082" target="_blank" rel="noopener"><b>19</b> <span>Ahora preguntáis vosotros</span> <time datetime="PT449S">07:29</time></a>
</details>
<details open><summary>2.11 · Almacenamiento en Qdrant · Celdas 20–34</summary>
<a href="../UT2_Colab.mp4#t=474.691,856.535" data-ms="474691" target="_blank" rel="noopener"><b>20</b> <span>Del ensayo a la colección</span> <time datetime="PT475S">07:55</time></a>
<a href="../UT2_Colab.mp4#t=500.878,856.535" data-ms="500878" target="_blank" rel="noopener"><b>21</b> <span>Volvemos a las 24 reseñas</span> <time datetime="PT501S">08:21</time></a>
<a href="../UT2_Colab.mp4#t=527.942,856.535" data-ms="527942" target="_blank" rel="noopener"><b>22</b> <span>¿Cuánto ocupa un vector?</span> <time datetime="PT528S">08:48</time></a>
<a href="../UT2_Colab.mp4#t=554.548,856.535" data-ms="554548" target="_blank" rel="noopener"><b>23</b> <span>Creamos una colección vacía</span> <time datetime="PT555S">09:15</time></a>
<a href="../UT2_Colab.mp4#t=583.748,856.535" data-ms="583748" target="_blank" rel="noopener"><b>24</b> <span>Una fila y su vector, juntos</span> <time datetime="PT584S">09:44</time></a>
<a href="../UT2_Colab.mp4#t=613.283,856.535" data-ms="613283" target="_blank" rel="noopener"><b>25</b> <span>Pedir una ficha por su número</span> <time datetime="PT613S">10:13</time></a>
<a href="../UT2_Colab.mp4#t=630.418,856.535" data-ms="630418" target="_blank" rel="noopener"><b>26</b> <span>Leemos el punto completo</span> <time datetime="PT630S">10:30</time></a>
<a href="../UT2_Colab.mp4#t=655.111,856.535" data-ms="655111" target="_blank" rel="noopener"><b>27</b> <span>Antes de volver a escribir</span> <time datetime="PT655S">10:55</time></a>
<a href="../UT2_Colab.mp4#t=672.980,856.535" data-ms="672980" target="_blank" rel="noopener"><b>28</b> <span>La segunda escritura</span> <time datetime="PT673S">11:13</time></a>
<a href="../UT2_Colab.mp4#t=705.412,856.535" data-ms="705412" target="_blank" rel="noopener"><b>29</b> <span>Un número único en toda la cadena</span> <time datetime="PT705S">11:45</time></a>
<a href="../UT2_Colab.mp4#t=728.949,856.535" data-ms="728949" target="_blank" rel="noopener"><b>30</b> <span>Buscar sin conocer el ID</span> <time datetime="PT729S">12:09</time></a>
<a href="../UT2_Colab.mp4#t=761.034,856.535" data-ms="761034" target="_blank" rel="noopener"><b>31</b> <span>Dos caminos para la misma pregunta</span> <time datetime="PT761S">12:41</time></a>
<a href="../UT2_Colab.mp4#t=782.005,856.535" data-ms="782005" target="_blank" rel="noopener"><b>32</b> <span>Contrastamos con NumPy</span> <time datetime="PT782S">13:02</time></a>
<a href="../UT2_Colab.mp4#t=811.412,856.535" data-ms="811412" target="_blank" rel="noopener"><b>33</b> <span>Cambio de planes en recepción</span> <time datetime="PT811S">13:31</time></a>
<a href="../UT2_Colab.mp4#t=830.269,856.535" data-ms="830269" target="_blank" rel="noopener"><b>34</b> <span>¿Filtrar antes o después?</span> <time datetime="PT830S">13:50</time></a>
</details>
<details><summary>2.12 · Recuperación y evaluación · Celdas 35–45</summary>
<a href="../UT2_Colab.mp4#t=856.583" data-ms="856583" target="_blank" rel="noopener"><b>35</b> <span>¿Qué considera útil el hotel?</span> <time datetime="PT857S">14:17</time></a>
<a href="../UT2_Colab.mp4#t=881.908" data-ms="881908" target="_blank" rel="noopener"><b>36</b> <span>Leemos el archivo completo</span> <time datetime="PT882S">14:42</time></a>
<a href="../UT2_Colab.mp4#t=907.217" data-ms="907217" target="_blank" rel="noopener"><b>37</b> <span>Acordad el criterio</span> <time datetime="PT907S">15:07</time></a>
<a href="../UT2_Colab.mp4#t=926.102" data-ms="926102" target="_blank" rel="noopener"><b>38</b> <span>Construimos la referencia</span> <time datetime="PT926S">15:26</time></a>
<a href="../UT2_Colab.mp4#t=952.220" data-ms="952220" target="_blank" rel="noopener"><b>39</b> <span>Dos preguntas sobre los mismos aciertos</span> <time datetime="PT952S">15:52</time></a>
<a href="../UT2_Colab.mp4#t=979.055" data-ms="979055" target="_blank" rel="noopener"><b>40</b> <span>Leemos la función de evaluación</span> <time datetime="PT979S">16:19</time></a>
<a href="../UT2_Colab.mp4#t=1008.934" data-ms="1008934" target="_blank" rel="noopener"><b>41</b> <span>Interpretad los porcentajes</span> <time datetime="PT1009S">16:49</time></a>
<a href="../UT2_Colab.mp4#t=1031.521" data-ms="1031521" target="_blank" rel="noopener"><b>42</b> <span>Seis búsquedas en una tabla</span> <time datetime="PT1032S">17:12</time></a>
<a href="../UT2_Colab.mp4#t=1065.569" data-ms="1065569" target="_blank" rel="noopener"><b>43</b> <span>El precio era razonable</span> <time datetime="PT1066S">17:46</time></a>
<a href="../UT2_Colab.mp4#t=1088.910" data-ms="1088910" target="_blank" rel="noopener"><b>44</b> <span>¿Cuántas plazas necesitamos?</span> <time datetime="PT1089S">18:09</time></a>
<a href="../UT2_Colab.mp4#t=1120.579" data-ms="1120579" target="_blank" rel="noopener"><b>45</b> <span>Elegid la consulta para la reunión</span> <time datetime="PT1121S">18:41</time></a>
</details>
<details><summary>Laboratorio de consultas y entrega · Celdas 46–51</summary>
<a href="../UT2_Colab.mp4#t=1143.565" data-ms="1143565" target="_blank" rel="noopener"><b>46</b> <span>El laboratorio de consultas</span> <time datetime="PT1144S">19:04</time></a>
<a href="../UT2_Colab.mp4#t=1179.177" data-ms="1179177" target="_blank" rel="noopener"><b>47</b> <span>No perdáis el ensayo anterior</span> <time datetime="PT1179S">19:39</time></a>
<a href="../UT2_Colab.mp4#t=1198.658" data-ms="1198658" target="_blank" rel="noopener"><b>48</b> <span>Guardamos el parte de Calidad</span> <time datetime="PT1199S">19:59</time></a>
<a href="../UT2_Colab.mp4#t=1228.074" data-ms="1228074" target="_blank" rel="noopener"><b>49</b> <span>Dos comprobaciones distintas</span> <time datetime="PT1228S">20:28</time></a>
<a href="../UT2_Colab.mp4#t=1249.326" data-ms="1249326" target="_blank" rel="noopener"><b>50</b> <span>Las pruebas automáticas</span> <time datetime="PT1249S">20:49</time></a>
<a href="../UT2_Colab.mp4#t=1279.320" data-ms="1279320" target="_blank" rel="noopener"><b>51</b> <span>Devolved la llamada a Laredo</span> <time datetime="PT1279S">21:19</time></a>
</details>
</section>
<script src="../../javascripts/indice-colab.js"></script>

[Transcripción con los tiempos de las 51 celdas](UT2_Colab.txt) · [Descargar el vídeo](UT2_Colab.mp4){ download="UT2_Colab.mp4" }

**3. Experimentad por vuestra cuenta**

En las celdas 33 y 34, mantened la misma pregunta y reservad tres plazas para la reunión. Comparad los ID que obtenéis al filtrar por Laredo antes de elegir las tres reseñas y al descartar los demás hoteles después.

### Autoevaluación

Si solo una de las tres primeras reseñas de toda la cadena es de Laredo, ¿significa que el hotel solo tiene una reseña?

??? success "Comprobad vuestra respuesta"
    Al filtrar después queda una ficha porque solo habéis examinado las tres primeras de la cadena. Puede haber más opiniones de Laredo en otras posiciones. Si aplicáis el filtro en la consulta, Qdrant elegirá hasta tres entre las de ese hotel.

## Inspeccionad el servicio del laboratorio

A partir de aquí trabajaréis en el laboratorio con Docker. Este entorno es independiente de la sesión de Colab.

!!! tip "Preparad el cuaderno de la UT2"
    [Abrir la videoguía y las instrucciones de arranque](https://iesataulfoargentasor.github.io/bda-laboratorios/vectorial/) · [Preparar el equipo](https://iesataulfoargentasor.github.io/bda-laboratorios/empezar/)

    Si venís de 2.10 y ya habéis iniciado y probado `ut2-vectorial`, podéis continuar en el mismo JupyterLab. En otro caso seguid la guía hasta ver `Comprobación correcta ut2-vectorial`. Abrid `bda-vectorial.ipynb` y añadid celdas al final, o cread un cuaderno nuevo de Python 3. Ejecutad las celdas siguientes en orden con **Mayús + Intro**.

Vamos a trabajar en dos lugares diferentes. Primero escribiremos en una **colección temporal en memoria**. Después leeremos las **24 opiniones del servidor de Docker**. Los ejemplos de sustitución se quedan en la parte temporal.

### Paso 1. Cread el pequeño ensayo en memoria

`QdrantClient` es el cliente, la herramienta que permite a Python hablar con Qdrant. Con `":memory:"` le pedimos que haga el ensayo en la memoria del propio programa. Cerrarlo descartará esos dos puntos de prueba.

```python
from qdrant_client import QdrantClient, models

demo = QdrantClient(":memory:")
demo.create_collection(
    collection_name="turno",
    vectors_config=models.VectorParams(size=2, distance=models.Distance.COSINE),
)

def guardar(identificador, coordenadas, hotel):
    # Construimos una ficha con sus tres partes.
    punto = models.PointStruct(
        id=identificador, vector=coordenadas, payload={"hotel": hotel}
    )
    # Esperamos a que termine la escritura antes de contar.
    demo.upsert(collection_name="turno", points=[punto], wait=True)
    total = demo.count(collection_name="turno", exact=True).count
    print("Puntos guardados", total)
```

El `2` de `size=2` significa que cada vector tendrá dos números. Hemos escogido este tamaño para que se vean completos. La siguiente celda reproduce las tres primeras pestañas del ensayo.

```python
guardar(1, [1.0, 0.0], "Laredo")
guardar(2, [0.0, 1.0], "Santander")
guardar(1, [1.0, 0.0], "Laredo")
```

Deberíais ver los recuentos **1, 2 y 2**. Ahora simulad la confusión de Potes. En la lectura pedimos expresamente tanto los datos asociados como el vector.

```python
guardar(1, [0.0, 1.0], "Potes")
ficha = demo.retrieve(
    collection_name="turno", ids=[1], with_payload=True, with_vectors=True
)[0]
print(ficha.id, ficha.payload, ficha.vector)
demo.close()
```

??? success "Comprobad el cuarto resultado"
    Vuelve a haber **2 puntos**. Al abrir el ID 1 aparece `Potes` con el vector `[0.0, 1.0]`. La etiqueta del hotel y las coordenadas han cambiado. Para repetir el ensayo, empezad de nuevo en el paso 1.

### Paso 2. Abrid la colección de las 24 opiniones

Ahora usamos el cliente para conectarnos al servidor de Qdrant del laboratorio. `qdrant` y `mongo` son los nombres de los servicios dentro de Docker. Estas direcciones se utilizan desde el cuaderno, que se ejecuta en el servicio `vectores`.

```python
q = QdrantClient(url="http://qdrant:6333")
coleccion = "bda_opiniones"

config = q.get_collection(collection_name=coleccion).config.params.vectors
total = q.count(collection_name=coleccion, exact=True).count
print("Puntos", total)
print("Componentes de cada vector", config.size)
print("Comparación", config.distance)
```

Esperamos **24 puntos**, **384 componentes** y **Cosine**. Si falta la colección, comprobad que habéis ejecutado la prueba del perfil indicado en la guía. Crear una colección vacía con ese nombre no recuperaría las opiniones.

### Paso 3. Seguid el ID 1 hasta MongoDB

Primero pedimos la ficha por su identificador. No necesitamos calcular el vector de una pregunta para saber qué registro queremos.

```python
hallados = q.retrieve(
    collection_name=coleccion, ids=[1], with_vectors=True, with_payload=True
)
assert len(hallados) == 1, "Revisad la carga de las opiniones"
punto = hallados[0]

print(punto.id, punto.payload["hotel"], punto.payload["texto"])
print("Tres primeras componentes", punto.vector[:3])
print("Modelo", punto.payload["modelo"])
print("Versión", punto.payload["revision"])
```

Usamos ahora el ID que nos ha devuelto Qdrant para localizar la fuente. En Python, `assert` detiene la celda si la condición que le pedimos comprobar es falsa.

```python
from pymongo import MongoClient

with MongoClient("mongodb://mongo:27017") as mongo:
    origen = mongo.hotel.opiniones_vectoriales.find_one({"id": punto.id})

assert origen is not None, "No se encontró la opinión original"
assert len(punto.vector) == config.size == 384
for campo in ("id", "hotel", "fecha", "canal", "texto"):
    assert punto.payload[campo] == origen[campo], campo
print("Coinciden los cinco campos de la opinión", punto.id)
```

**¿Hasta dónde llega esta prueba?** Habéis comprobado cinco campos y el tamaño del vector de una opinión. Aún podría ocurrir que alguien hubiera copiado el texto correcto junto al vector de otra reseña.

??? example "Comprobación opcional · Volved a calcular el vector del texto original"
    Usad el mismo modelo y la misma preparación de 2.10. Admitimos diferencias pequeñas de redondeo entre los números calculados y los almacenados.

    ```python
    import numpy as np
    from motor_vectorial import codificar, MODELO, REVISION

    assert punto.payload["modelo"] == MODELO
    assert punto.payload["revision"] == REVISION
    esperado = codificar([origen["texto"]])[0]
    print("Coincide el vector", np.allclose(punto.vector, esperado, atol=1e-5))
    ```

    En el conjunto inicial esperamos `True`. Aun así, solo habéis revisado el punto 1. ¿Cómo extenderíais la comprobación a los demás?

### Paso 4. Reproducid las tres búsquedas del gráfico

Esta vez la responsable conoce el problema y quiere descubrir qué fichas lo describen. El siguiente código convierte la pregunta en un vector y pide hasta tres puntos. Si se indica un hotel, añadimos la condición al enviar la consulta.

```python
from motor_vectorial import codificar

def buscar(pregunta, hotel=None):
    vector_pregunta = codificar([pregunta])[0]
    filtro = None
    if hotel is not None:
        filtro = models.Filter(must=[
            models.FieldCondition(key="hotel", match=models.MatchValue(value=hotel))
        ])

    resultados = q.query_points(
        collection_name=coleccion,
        query=vector_pregunta,
        query_filter=filtro,
        limit=3,
        with_payload=True,
    ).points

    for puesto, p in enumerate(resultados, start=1):
        print(puesto, "ID", p.id, p.payload["hotel"], round(p.score, 4))
        print(p.payload["texto"])
```

Leed por separado `puesto`, `p.id` y `p.score`. El primero cuenta en qué lugar aparece el resultado, el segundo identifica la opinión y el tercero indica su similitud con la pregunta.

```python
descanso = "¿Quién no pudo dormir por la noche?"
parking = "¿Quién se quejó del precio del aparcamiento?"

print("A · Todo el grupo")
buscar(descanso)
print("B · Solo Laredo")
buscar(descanso, hotel="Laredo")
print("C · Aparcamiento en Laredo")
buscar(parking, hotel="Laredo")
```

Comparad los ID con las [tres pestañas](#cambiad-el-filtro-y-despues-la-pregunta). Los últimos decimales pueden variar según el equipo. La función vuelve a codificar la pregunta en cada llamada para que podáis ejecutar los ejemplos por separado. Los vectores de las opiniones se reutilizan en las tres.

**Reto del turno de tarde.** Mantened la pregunta sobre el aparcamiento y quitad el filtro de Laredo. Antes de ejecutar la celda, pensad qué debería ocurrir con la opinión de los ronquidos.

```python
buscar(parking)
print("Puntos después de buscar", q.count(coleccion, exact=True).count)
q.close()
```

??? success "Contrastad el resultado con el encargo de Calidad"
    En la muestra inicial aparecen los ID **10, 8 y 11**. Leed el tercero. «El precio del aparcamiento era muy razonable» habla del precio y expresa satisfacción. El equipo de Calidad debe decidir qué opiniones cuentan como quejas. El recuento sigue en **24** porque consultar no añade puntos.

    `q.close()` cierra la conexión del cliente. El servidor de Docker conserva la colección en el volumen `indice`. Si queréis seguir preguntando tras cerrar la conexión, volved a ejecutar el paso 2 y después las consultas que os interesen.

### Cómo valorar el coste sin confundir las medidas

Volved al gráfico que compara procesar 25 textos con procesar uno solo. Hemos ahorrado cálculos al conservar vectores, pero hemos necesitado espacio para guardarlos. Además, el tiempo de una búsqueda es solo una parte del tiempo que percibe la persona que pregunta.

??? example "Ampliación · Cómo medir cada parte"
    1. Anotad el equipo, el modelo, la cantidad de opiniones y la pregunta. Conservad el mismo límite de resultados y el mismo filtro al comparar.
    2. Medid por separado el tiempo de calcular los vectores de las opiniones y el de escribirlos en Qdrant. Ambos forman parte de la preparación.
    3. Para medir solo la consulta al servicio, calculad el vector de la pregunta una vez. Haced una consulta de calentamiento y cronometrad cinco llamadas al cliente con ese vector. Ordenad los cinco tiempos y tomad el central, la **mediana**.
    4. Para medir la espera de Calidad, incluid también la conversión de la pregunta y la recepción de los resultados.
    5. Si comparáis una búsqueda exacta con una aproximada, anotad tanto los tiempos como los ID recuperados. La [ampliación de rendimiento de 2.12](https://iesataulfoargentasor.github.io/bda-laboratorios/retrieval/) propone comparar 24 y 3.000 puntos. Estas muestras no bastan para predecir el rendimiento con millones de opiniones.

## Qué guardar en el parte

Entregad al siguiente turno una explicación que permita repetir vuestras comprobaciones.

| Evidencia | Pregunta que debéis poder contestar |
|---|---|
| Ficha del ID 1 y documento original | ¿Qué contiene el punto y cómo volvéis a la opinión que escribió el huésped? |
| Los cuatro recuentos del ensayo y la última ficha | ¿Cómo puede desaparecer la ficha de Laredo sin que disminuya el total? |
| Los tres listados A, B y C | ¿Qué cambia al filtrar y por qué tres resultados podrían aportar cero quejas? |
| Una decisión sobre el coste | ¿Qué cálculo ahorráis al guardar los vectores y qué espacio adicional necesitáis? |

En el [RA2](ra2.md) relacionad el almacenamiento y el coste de consultar con el **criterio a**, y la posibilidad de hacer nuevas preguntas sobre las mismas reseñas con el **criterio d**. Este ensayo con un único servidor no permite demostrar tolerancia a fallos ni reparto entre varias máquinas.

**Siguiente turno** · En [2.12 · Recuperación semántica y evaluación](retrieval.md), la responsable de Calidad solo tiene tiempo de leer tres reseñas. ¿Cómo mediremos cuántas le han servido y cuántas quejas se han quedado fuera?

## Fuentes de consulta

- [Qdrant · Colecciones y métricas](https://qdrant.tech/documentation/manage-data/collections/)
- [Qdrant · Puntos e identificadores](https://qdrant.tech/documentation/manage-data/points/)
- [Qdrant · Filtros de búsqueda](https://qdrant.tech/documentation/search/filtering/)
- [Qdrant · Índices vectoriales y de campos](https://qdrant.tech/documentation/manage-data/indexing/)
- [Cliente oficial de Python y modo local](https://github.com/qdrant/qdrant-client)
