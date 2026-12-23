---
title: "3.7 Integridad y recuperación del índice vectorial"
tags:
  - Big Data
  - BDA
  - RA3
  - Qdrant
---

# 3.7 Integridad y recuperación del índice vectorial

<style>
/* Recursos de la incidencia de Laredo. Estilos limitados a esta lección. */
.md-typeset .bda37v{--marino:#202d3f;--vino:#910f21;--verde:#09665e;--gris:#4b5c72;--linea:#d5dde5;--fondo:#f2f5f8;--menta:#e5f5f2;--rosa:#fff0f2;color:var(--marino);background:#fff;border:1px solid var(--linea);border-radius:.55rem;margin:1.15em 0;overflow:hidden;font-size:.95em;line-height:1.43;box-shadow:0 2px 6px #20304009;font-variant-numeric:tabular-nums}
.bda37v .cab{display:flex;align-items:baseline;gap:.9em;padding:.75em 1em;color:white;background:var(--marino);font-weight:650}
.bda37v .cab span{flex:none;color:#ffddac;font-size:.84em;font-weight:700;letter-spacing:.08em}
.bda37v .pie,.bda37v .guia{background:var(--fondo);padding:.8em 1.1em;font-size:.92em;color:#314158}
.bda37v .guia{font-weight:600}
.bda37v .dos{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,14em),1fr));gap:.9em;padding:1em}
.bda37v .bloque{padding:.86em 1em}
.bda37v .bloque+.bloque,.bda37v .reto+.reto{border-top:1px solid var(--linea)}
.bda37v .ficha{padding:.85em .95em;border-radius:.42em;background:var(--fondo);border-left:4px solid #53667c;overflow-wrap:anywhere}
.bda37v .alDia{background:var(--menta);border-color:var(--verde)}
.bda37v .atras{background:var(--rosa);border-color:var(--vino)}
.bda37v .ficha b,.bda37v .mini{display:block;color:var(--gris);font-size:.91em}
.bda37v .ficha b{margin-bottom:.55em}
.bda37v .alDia b{color:var(--verde)}
.bda37v .atras b{color:var(--vino)}
.bda37v .mini{margin-top:.5em}
.bda37v .dato{display:block;font-family:ui-monospace,Consolas,monospace;font-size:.95em;margin-top:.54em;overflow-wrap:anywhere}
.bda37v .paso{padding:.94em 1em;text-align:center;position:relative}
.bda37v .paso+.paso{border-top:1px solid var(--linea);padding-top:1.28em}
.bda37v .paso+.paso::before{content:"↓";position:absolute;top:-.77em;left:calc(50% - .77em);width:1.54em;line-height:1.54em;border-radius:50%;background:#213247;color:white;font-weight:700}
.bda37v .paso b{display:block;margin-bottom:.3em;color:var(--verde)}
.bda37v .paso .dos{padding:.74em .12em 0;text-align:left}
.bda37v .paso .dos b{color:var(--vino)}
.bda37v .ids{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:.34em;margin:.54em 0 0}
.bda37v .ids span{padding:.4em 0;text-align:center;border-radius:.34em;border:1px solid var(--linea);background:var(--fondo);font-weight:620}
.bda37v input[type=checkbox],.bda37v input[type=radio]{appearance:auto;position:static;width:1.1em;height:1.1em;opacity:1;cursor:pointer;accent-color:var(--verde);margin:.85em .5em .9em 1em;font:inherit;vertical-align:top}
.bda37v input+label{display:inline-block;font-weight:630;cursor:pointer;padding:.76em .12em;max-width:calc(100% - 3.8em);vertical-align:top;color:var(--verde)}
.bda37v input:focus-visible+label{outline:2px solid #2e5f8b;outline-offset:1px}
.bda37v .respuesta{display:none;margin:0 1em .82em;padding:.6em .86em;border-radius:.32em;font-size:.93em}
.bda37v .bien{background:var(--menta);color:#07534c}
.bda37v .ver{background:#fff1df;color:#754216}
.bda37v input:checked+label+.respuesta{display:block}
.bda37v .mapa{border-top:1px solid var(--linea)}
.bda37v .mapa .respuesta{margin-top:.5em}
.bda37v .pista:checked~.mapa .respuesta{display:block}
.bda37v .pista:checked~.mapa .ids .otro{background:var(--rosa);color:var(--vino);border:2px solid var(--vino);padding:calc(.4em - 1px) 0}
.bda37v .pista:checked~.mapa .ids .mismo{background:#ffefd7;color:#714000;border:2px solid #9c610e;padding:calc(.4em - 1px) 0}
.bda37v .reto{padding:.8em 0 .1em}
.bda37v .reto>b{display:block;margin:0 1em .18em}
.bda37v .opcion+.opcion{border-top:1px solid #ebeff3}
.bda37v .opcion label{color:var(--marino);font-weight:500}
.bda37v .rango{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:.22em .75em;align-items:baseline;padding:.64em 0}
.bda37v .rango+.rango{border-top:1px solid var(--linea)}
.bda37v .rango span{color:var(--gris);font-size:.9em}
.bda37v .barra{height:.64em;background:#e6ecf2;grid-column:2/4;border-radius:.16em}
.bda37v .barra i{width:var(--avance);height:100%;display:block;background:var(--verde);border-radius:inherit}
.bda37v .uno b{color:var(--vino)}
.bda37v .uno .barra i{background:var(--vino)}
.bda37v .recuento{display:flex;justify-content:space-between;align-items:baseline;gap:.4em}
.bda37v .recuento strong{color:var(--verde);font-size:1.13em;white-space:nowrap}
.bda37v .unidades{display:grid;grid-template-columns:repeat(24,minmax(0,1fr));gap:.23em;margin:.64em 0}
.bda37v .unidades i{height:1.55em;background:#eaf0f5;border:1px solid var(--linea);border-radius:.15em}
.bda37v .unidades .activo{background:var(--verde);border-color:var(--verde)}
.bda37v .prueba{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:.35em .8em;align-items:center}
.bda37v .prueba span{font-size:.9em;color:var(--gris)}
.bda37v .prueba strong{font-size:1.15em;color:var(--verde)}
@media(max-width:520px){.md-typeset .bda37v{font-size:.92em}.bda37v .dos,.bda37v .bloque{padding:.76em}.bda37v .ids{grid-template-columns:repeat(8,minmax(0,1fr))}.bda37v .unidades{grid-template-columns:repeat(12,minmax(0,1fr))}.bda37v .rango{gap:.2em .42em}.bda37v .rango .barra{grid-column:1/4}.bda37v .dato{font-size:.88em}.bda37v .prueba{grid-template-columns:1fr}}
@media print{.md-typeset .bda37v{box-shadow:none;print-color-adjust:exact}.bda37v .bloque,.bda37v .dos,.bda37v .reto{break-inside:avoid}.bda37v .respuesta{display:block}}
</style>

A las ocho y diez, recepción de Laredo llama al equipo de Calidad. Han revisado la opinión que dejamos pendiente al final de [2.12](../ut2/retrieval.md). El personal del hotel ha corregido la ficha y quiere que la queja llegue a la persona que revisa las tarifas del aparcamiento.

> **Recepción** · «Aquí leo “Dormimos de maravilla, pero el aparcamiento nos salió carísimo”».
>
> **Calidad** · «Pues yo he abierto la opinión 1 en el buscador y todavía pone “No pudimos pegar ojo en toda la noche”».

Abrís las dos aplicaciones. Ambas funcionan. Las dos muestran **24 registros**. Incluso coincide el número de la ficha de Laredo. ¿Cómo puede haber dos versiones de la misma estancia? ¿A quién mandaríais el aviso?

!!! tip "El encargo del turno de mañana"
    Antes de entregar el parte vais a localizar las diferencias, decidir qué conservar y comprobar que el buscador utiliza la corrección. Después tendréis que demostrar que podéis volver a construirlo si se pierde.

    [Ir directamente a la práctica de Google Colab · Celdas 1–51](#practica-colab)

## Vídeo introductorio

Tened a mano dos hojas. En una vais a anotar lo que ve recepción y en la otra, lo que devuelve el buscador de Calidad. **¿Por qué sigue apareciendo la opinión 1 cuando preguntamos quién no pudo dormir, incluso después de reparar el índice?** Guardad las dos versiones para contrastar vuestra explicación al final. El vídeo dura **16 minutos y 49 segundos**.

<video controls playsinline preload="metadata" poster="../../assets/ut3/integridad-vectorial-portada.jpg" aria-label="3.7 Integridad y recuperación del índice vectorial. Dos versiones de la opinión 1 en el hotel de Laredo" style="width: 100%; max-width: 960px; height: auto; border-radius: 12px;">
  <source src="../../assets/ut3/integridad-vectorial.mp4" type="video/mp4">
  Tu navegador no permite reproducir este vídeo. Puedes descargarlo en el enlace siguiente.
</video>

Los subtítulos están visibles en la imagen. La transcripción incluye las marcas de tiempo de las 30 escenas.

[Descargar el vídeo](../assets/ut3/integridad-vectorial.mp4){target="_blank" rel="noopener"} · [Leer la transcripción](../assets/ut3/integridad-vectorial.txt){target="_blank" rel="noopener"} · [Descargar los subtítulos](../assets/ut3/integridad-vectorial.es.srt){target="_blank" rel="noopener"} · [Versión WebVTT](../assets/ut3/integridad-vectorial.es.vtt){target="_blank" rel="noopener"}

??? tip "Cuatro pausas para trabajar en clase"
    | Minuto | Antes de seguir, comentad en parejas |
    |---|---|
    | **04:05** | Rodead el número que solo aparece en recepción y el que solo aparece en el buscador. ¿Por qué coinciden los totales? |
    | **05:40** | Quitad únicamente el punto final de la opinión corregida. ¿Cambiará la huella? ¿Enviaríais la queja a otro equipo por ese cambio? |
    | **09:41** | Contad cuántos vectores se calculan al reparar y al reconstruir. ¿Qué operaciones consumen tiempo aunque no se calcule ningún vector nuevo? |
    | **12:08** | La opinión 1 ya aparecía entre las tres primeras durante el fallo. ¿Qué prueba necesitáis para decidir si la información que recibió Calidad era correcta? |

## ¿Qué es un índice vectorial?

Imaginad que recepción archiva las opiniones por número. Encontrar la ficha 1 es fácil. Ahora pedid que os busquen a quienes se quejan de lo que cuesta dejar el coche. Una familia escribe «parking», otra dice «garaje» y otra habla de pagar treinta euros al día. ¿Cómo encontraríais las tres sin tener que leer todas las opiniones cada vez?

En la UT2 preparamos un segundo conjunto de fichas para buscar por parecido. Para entenderlo, seguid el viaje de una sola opinión.

<div class="bda37v" role="group" aria-label="Del registro de recepción a la búsqueda de Calidad">
<div class="cab"><span>01</span>Del registro de recepción a la búsqueda de Calidad</div>
<div class="paso"><b>1 · MongoDB conserva la opinión</b>ID 1 · Hotel de Laredo<br>«No pudimos pegar ojo en toda la noche.»</div>
<div class="paso"><b>2 · Python prepara dos partes de la ficha</b>
<div class="dos"><div class="ficha"><b>Vector · Para comparar</b>El modelo lee el texto y calcula 384 números. Esa lista es el <i>embedding</i>.<span class="dato">[−0,0198 · 0,0094 · 0,0538 · …]</span></div>
<div class="ficha"><b>Datos asociados · Para comprobar</b>El programa copia el texto, el hotel, la fecha y el canal. Añade el ID, la huella y la versión del modelo. Es el <i>payload</i>.</div></div></div>
<div class="paso"><b>3 · Qdrant guarda el punto 1</b>El identificador reúne el vector y sus datos asociados en una misma ficha.</div>
<div class="paso"><b>4 · Calidad escribe una pregunta</b>El modelo convierte también la pregunta en un vector. Qdrant busca los más parecidos y devuelve sus fichas.</div>
<div class="pie">La pregunta se compara con los números que ya están guardados. Por eso importa saber de qué texto salieron.</div>
</div>

En esta práctica la **fuente** es la colección de MongoDB que recepción ha validado. Ahí consultamos la versión que debemos conservar. En Qdrant mantenemos una **colección derivada** que podemos volver a generar a partir de esa fuente.

Un **índice vectorial** organiza vectores para localizar otros parecidos. Cuando en este taller hablamos de «recuperar el índice», nos referimos a volver a preparar la colección de búsqueda con sus puntos. Qdrant se encarga de las estructuras internas que ayudan a buscarlos.

Decimos que hay **integridad** cuando podemos comprobar que cada opinión tiene el punto que le corresponde, que sus datos están al día y que el vector procede del texto y del modelo previstos. A la tarea de volver a poner de acuerdo ambos sistemas la llamaremos **sincronización**.

??? info "Si hace tiempo que visteis la UT2"
    En [2.10](../ut2/embeddings.md) convertisteis una frase en una lista de números. En [2.11](../ut2/qdrant.md) guardasteis cada lista con su identificador y sus datos. En [2.12](../ut2/retrieval.md) valorasteis si las tres primeras opiniones ayudaban a Calidad. Ahora vamos a comprobar de qué versión de cada frase proceden esos números.

## ¿En qué momento se separan las dos versiones?

Guardar una corrección en MongoDB y escribir en Qdrant son **dos operaciones distintas**. En este laboratorio un programa se encarga de conectarlas. Si se detiene entre las dos, recepción ya puede ver el cambio mientras el buscador sigue trabajando con los valores anteriores.

Recorred las tres pestañas. El número de ficha permanece igual. Fijaos en el texto, en la pequeña etiqueta que llamamos *huella* y en los primeros números del vector.

=== "1 · Al empezar"

    <div class="bda37v" role="group" aria-label="La opinión original">
    <div class="cab"><span>02 A</span>La opinión original</div>
    <div class="guia">Opinión 1 · Laredo · 1 de enero de 2026 · web</div>
    <div class="dos">
    <div class="ficha alDia"><b>MongoDB · Fuente</b>«No pudimos pegar ojo en toda la noche.»<span class="dato">Huella 0f8b6973…</span></div>
    <div class="ficha alDia"><b>Qdrant · Punto 1</b>«No pudimos pegar ojo en toda la noche.»<span class="dato">Huella 0f8b6973…</span></div>
    </div>
    <div class="bloque"><b>Vector guardado en Qdrant</b><span class="dato">[−0,0198 · 0,0094 · 0,0538 · …]</span><span class="mini">Tres de sus 384 componentes, redondeadas. Representa la frase sobre no poder dormir.</span></div>
    <div class="pie">La persona encargada de Calidad puede leer la misma queja en las dos pantallas. El vector se calculó a partir de esa frase.</div>
    </div>

=== "2 · Tras el corte"

    <div class="bda37v" role="group" aria-label="Recepción ha guardado la corrección">
    <div class="cab"><span>02 B</span>Recepción ha guardado la corrección</div>
    <div class="guia">Opinión 1 · Laredo · 1 de enero de 2026 · web</div>
    <div class="dos">
    <div class="ficha alDia"><b>MongoDB · Fuente</b>«Dormimos de maravilla, pero el aparcamiento nos salió carísimo.»<span class="dato">Huella fd82de87…</span></div>
    <div class="ficha atras"><b>Qdrant · Punto 1</b>«No pudimos pegar ojo en toda la noche.»<span class="dato">Huella 0f8b6973…</span></div>
    </div>
    <div class="bloque"><b>Vector guardado en Qdrant</b><span class="dato">[−0,0198 · 0,0094 · 0,0538 · …]</span><span class="mini">Tres de sus 384 componentes, redondeadas. Representa la frase sobre no poder dormir.</span></div>
    <div class="pie">La corrección ha llegado a MongoDB. El proceso se ha interrumpido antes de sustituir el punto de Qdrant. Si preguntáis ahora al buscador, seguirá comparando la pregunta con el vector anterior.</div>
    </div>

=== "3 · Tras reparar"

    <div class="bda37v" role="group" aria-label="El buscador incorpora la nueva versión">
    <div class="cab"><span>02 C</span>El buscador incorpora la nueva versión</div>
    <div class="guia">Opinión 1 · Laredo · 1 de enero de 2026 · web</div>
    <div class="dos">
    <div class="ficha alDia"><b>MongoDB · Fuente</b>«Dormimos de maravilla, pero el aparcamiento nos salió carísimo.»<span class="dato">Huella fd82de87…</span></div>
    <div class="ficha alDia"><b>Qdrant · Punto 1</b>«Dormimos de maravilla, pero el aparcamiento nos salió carísimo.»<span class="dato">Huella fd82de87…</span></div>
    </div>
    <div class="bloque"><b>Vector guardado en Qdrant</b><span class="dato">[0,0884 · 0,0504 · 0,0074 · …]</span><span class="mini">Tres de sus 384 componentes, redondeadas. Representa la nueva opinión sobre el descanso y el precio del aparcamiento.</span></div>
    <div class="pie">Se conservó el ID 1 y se actualizaron tanto el texto asociado como los números. Falta comprobar que el punto guardado coincide con lo que calculamos a partir de la fuente.</div>
    </div>

### Un mismo fallo puede verse de dos maneras

Supongamos que la consulta sobre el descanso devuelve la ficha 1 mientras el índice sigue desactualizado. Lo que vea la responsable dependerá de cómo esté construida su pantalla.

<div class="bda37v" role="group" aria-label="¿De dónde sale la frase que aparece en pantalla?">
<div class="cab"><span>03</span>¿De dónde sale la frase que aparece en pantalla?</div>
<div class="guia">En los dos recorridos, Qdrant ha elegido el ID 1 usando el vector antiguo.</div>
<div class="dos"><div class="ficha atras"><b>La pantalla lee el texto de Qdrant</b>«No pudimos pegar ojo en toda la noche.»<span class="mini">La responsable lee una queja que recepción ya corrigió.</span></div>
<div class="ficha alDia"><b>La pantalla pide el ID 1 a MongoDB</b>«Dormimos de maravilla, pero el aparcamiento nos salió carísimo.»<span class="mini">La frase es la vigente, pero el buscador la seleccionó con los números de la anterior.</span></div></div>
<div class="pie">El cuaderno muestra el texto del punto de Qdrant. Podéis contrastarlo con el original de MongoDB abriendo la ficha del mismo ID.</div>
</div>

**¿Bastaría con actualizar la frase que muestra la pantalla?** Habríamos cambiado lo que se lee, pero las búsquedas seguirían utilizando el vector anterior. Más adelante comprobaremos los números directamente.

## Investigad el descuadre de las 24 opiniones

Para entrenar al equipo, el laboratorio reproduce el corte de Laredo y añade otras dos anomalías en la copia de prácticas. Imaginad que os entregan estos dos inventarios en papel. Rodead cualquier número que aparezca en uno solo de ellos.

<div class="bda37v" role="group" aria-label="Buscad las diferencias entre los dos inventarios">
<div class="cab"><span>04</span>Buscad las diferencias entre los dos inventarios</div>
<div class="guia">Cada casilla muestra un ID. La posición en esta cuadrícula solo sirve para comparar las filas.</div>
<input class="pista" type="checkbox" id="bda37v-pista" aria-controls="bda37v-inventario"><label for="bda37v-pista">Resaltar las fichas que hay que revisar</label>
<div class="mapa" id="bda37v-inventario">
<div class="bloque"><b>MongoDB · 24 documentos</b><div class="ids">
<span class="mismo">1</span><span class="otro">2</span><span>3</span><span>4</span><span>5</span><span>6</span><span>7</span><span>8</span><span>9</span><span>10</span><span>11</span><span>12</span><span>13</span><span>14</span><span>15</span><span>16</span><span>17</span><span>18</span><span>19</span><span>20</span><span>21</span><span>22</span><span>23</span><span>24</span>
</div></div>
<div class="bloque"><b>Qdrant · 24 puntos</b><div class="ids">
<span class="mismo">1</span><span class="otro">99</span><span>3</span><span>4</span><span>5</span><span>6</span><span>7</span><span>8</span><span>9</span><span>10</span><span>11</span><span>12</span><span>13</span><span>14</span><span>15</span><span>16</span><span>17</span><span>18</span><span>19</span><span>20</span><span>21</span><span>22</span><span>23</span><span>24</span>
</div></div>
<div class="respuesta ver"><b>En granate</b> · MongoDB conserva el 2. En Qdrant falta el 2 y aparece el 99. <b>En ámbar</b> · El 1 está en ambos lados. Necesitáis abrir las fichas para saber si dicen lo mismo.</div>
</div>
<div class="pie">Probad primero a contar y después a buscar cada número en el otro grupo. ¿Qué habríais comunicado a recepción si os hubierais detenido al terminar el recuento?</div>
</div>

### La pista de Santander

El huésped de Santander escribió «Las voces del pasillo nos despertaron tres veces de madrugada.». Recepción encuentra esa frase en el documento 2. El buscador también la tiene, pero al abrirla aparece el **ID 99**.

¿Veis el problema? Si Calidad utiliza el 99 para pedir a recepción el original, **no encontrará esa ficha**. El texto se ha conservado y el enlace con su documento se ha perdido. Un punto que carece de documento de origen se llama **huérfano**.

??? success "Reconstruid la cuenta de los 24 puntos"
    De los 24 puntos originales, la simulación quita el 2 y crea el 99 con los datos de la reseña de Santander y el nuevo ID. Por eso obtenemos **24 − 1 + 1 = 24**. La corrección del texto del ID 1 tampoco modifica el total.

    Hay 23 identificadores comunes. Entre ellos, el 1 tiene datos antiguos. Quedan **22 fichas con ID y datos asociados coincidentes**. Todavía no hemos comprobado sus vectores uno a uno.

En [3.1](calidad.md) ya visteis algo parecido con las claves de las reservas. Para repetir la comprobación necesitamos un lote completo, sin identificadores repetidos en el origen y sin otras personas escribiendo en la copia mientras la revisamos. Una lectura incompleta podría hacer que un punto válido pareciera huérfano.

## ¿Cómo comprobamos la versión de un texto?

Aunque el ID 1 exista en los dos sistemas, las frases son diferentes. Leerlas una a una sirve para investigar este caso. Con miles de opiniones conviene que el programa señale cuáles tenemos que abrir.

Una **huella** es un valor que calculamos a partir de los datos. En este ejercicio Python convierte el texto en bytes usando UTF-8 y calcula su huella SHA-256. La guardamos con el punto para recordar qué texto utilizamos al prepararlo. Al revisar el índice volvemos a calcular la huella del texto que hay en MongoDB.

<div class="bda37v" role="group" aria-label="La misma ficha, dos huellas">
<div class="cab"><span>05</span>La misma ficha, dos huellas</div>
<div class="dos"><div class="ficha atras"><b>Guardada en Qdrant al producirse el corte</b>«No pudimos pegar ojo en toda la noche.»<span class="dato">0f8b6973…03e48bc1</span></div>
<div class="ficha alDia"><b>Calculada ahora desde MongoDB</b>«Dormimos de maravilla, pero el aparcamiento nos salió carísimo.»<span class="dato">fd82de87…5e65309c</span></div></div>
<div class="pie">Para leerlas aquí hemos abreviado las huellas. El programa compara los 64 caracteres de cada una. Con el mismo procedimiento, dos huellas distintas demuestran que los bytes no coinciden.</div>
</div>

Podéis probarlo sin iniciar Docker. Conservad las mayúsculas, los espacios, las tildes y el punto final. Probad después a quitar solo el punto y observad qué cambia.

```python
from hashlib import sha256

def huella(texto):
    return sha256(texto.encode("utf-8")).hexdigest()

anterior = "No pudimos pegar ojo en toda la noche."
vigente = "Dormimos de maravilla, pero el aparcamiento nos salió carísimo."
print(huella(anterior))
print(huella(vigente))
print("¿Coinciden?", huella(anterior) == huella(vigente))
```

**La huella y el vector hacen trabajos diferentes.** La huella nos permite detectar un cambio en el texto exacto. El vector nos ayuda a encontrar frases de significado parecido, incluso cuando están escritas de forma distinta. Ninguno nos dice por sí solo si recepción ha escrito correctamente lo que quería comunicar el huésped.

### Qué puede detectar cada comprobación

<div class="bda37v" role="group" aria-label="Elegid una prueba antes de abrir el parte">
<div class="cab"><span>06</span>Elegid una prueba antes de abrir el parte</div>
<div class="guia">Elegid una respuesta en cada caso. Podéis cambiar de opción para leer la explicación.</div>
<div class="reto" role="group" aria-label="1 · El texto de Santander está en los dos sistemas. ¿Qué prueba descubre el problema?"><b>1 · El texto de Santander está en los dos sistemas. ¿Qué prueba descubre el problema?</b>
<div class="opcion"><input type="radio" name="bda37v-id" id="bda37v-id0"><label for="bda37v-id0">Contar cuántas frases hay.</label><div class="respuesta ver">Ambos recuentos dan 24. Que una frase aparezca dos veces en distintas pantallas no demuestra que las fichas compartan ID.</div></div>
<div class="opcion"><input type="radio" name="bda37v-id" id="bda37v-id1"><label for="bda37v-id1">Comparar la lista de identificadores.</label><div class="respuesta bien">Exacto. Al buscar el mismo número a ambos lados descubrís que falta el 2 y sobra el 99.</div></div>
</div>
<div class="reto" role="group" aria-label="2 · Alguien copia el texto nuevo y su huella a Qdrant, pero deja los números antiguos. ¿Cómo lo descubriríais?"><b>2 · Alguien copia el texto nuevo y su huella a Qdrant, pero deja los números antiguos. ¿Cómo lo descubriríais?</b>
<div class="opcion"><input type="radio" name="bda37v-vector" id="bda37v-vector0"><label for="bda37v-vector0">Volver a comparar la huella del texto.</label><div class="respuesta ver">Las huellas coincidirían. El cálculo que habéis hecho solo ha tenido en cuenta los bytes del texto.</div></div>
<div class="opcion"><input type="radio" name="bda37v-vector" id="bda37v-vector1"><label for="bda37v-vector1">Volver a generar el vector y comparar sus 384 componentes.</label><div class="respuesta bien">Exacto. Con el mismo modelo, versión y preparación del texto podéis comprobar si los valores almacenados se corresponden con la frase vigente.</div></div>
</div>
<div class="reto" role="group" aria-label="3 · Solo cambia el hotel de una ficha. ¿Qué conviene comprobar?"><b>3 · Solo cambia el hotel de una ficha. ¿Qué conviene comprobar?</b>
<div class="opcion"><input type="radio" name="bda37v-hotel" id="bda37v-hotel0"><label for="bda37v-hotel0">Que se corrigió el campo hotel y funciona el filtro.</label><div class="respuesta bien">Exacto. Aquí el modelo recibe únicamente el texto. El hotel se utiliza para filtrar los candidatos.</div></div>
<div class="opcion"><input type="radio" name="bda37v-hotel" id="bda37v-hotel1"><label for="bda37v-hotel1">Que ha cambiado la huella del texto.</label><div class="respuesta ver">La frase es idéntica y su huella también. Si el campo hotel sigue mal, la opinión puede aparecer en la reunión equivocada.</div></div>
</div>
<div class="pie">La segunda situación es una posibilidad que investigamos. La simulación de Laredo deja antiguos tanto el texto como la huella y el vector.</div>
</div>

La función `auditar()` revisa los identificadores y los datos asociados al punto. Compara el texto, la huella, el hotel, la fecha, el canal, el ID, el modelo y su revisión. Para examinar los 384 números hay que pedirlos expresamente a Qdrant. Dos modelos distintos pueden producir listas de la misma longitud.

??? info "¿Qué relación tiene esto con las sumas de verificación de HDFS?"
    En [3.3](checksums.md) y [3.4](servidor.md) visteis cómo HDFS comprueba por tramos los bytes que almacena y transmite. Aquí **la aplicación** calcula una huella sobre el texto de una opinión y compara dos sistemas independientes. Un fichero puede superar todas las comprobaciones de HDFS y contener una exportación de ayer. La pregunta «¿es la versión que necesito hoy?» exige otra evidencia.

## Reparar lo afectado o reconstruir el índice

Ahora que conocemos la causa, toca elegir una estrategia. Recepción ha confirmado que su copia está completa y que la corrección de Laredo es válida. Conservaremos esos documentos para poder repetir la operación.

### Opción A. Reparar las diferencias

Una **actualización incremental** modifica los puntos que lo necesitan. El equipo conserva el resto. Para comprender la decisión, pensad qué pasaría si alguien copiara la frase antigua de Qdrant sobre la corrección de recepción. Las dos pantallas coincidirían, pero habríamos perdido la información que queríamos recuperar.

<div class="bda37v" role="group" aria-label="Orden de trabajo en la copia de incidencias">
<div class="cab"><span>07</span>Orden de trabajo en la copia de incidencias</div>
<div class="paso"><b>1 · Recuperad el punto que falta</b>Leed el documento 2 de Santander, calculad el vector y guardad el punto con el ID 2.</div>
<div class="paso"><b>2 · Sustituid el punto desactualizado</b>Leed la opinión 1 de Laredo ya corregida. Volved a calcular el vector y guardadlo junto con los datos actuales usando el mismo ID 1.</div>
<div class="paso"><b>3 · Retirad únicamente el punto simulado</b>Comprobad que el 99 es la copia de prueba sin original. Retiradlo de la colección de incidencias.</div>
<div class="paso"><b>4 · Volved a leer ambas colecciones</b>Revisad los ID y los datos, contrastad el vector 1 y repetid la sincronización sin cambiar la fuente.</div>
<div class="pie">La función reúne los dos primeros encargos en un lote. Por eso el informe de puntos calculados muestra [2, 1]. La retirada del 99 se comprueba por separado.</div>
</div>

En [2.11](../ut2/qdrant.md) llamamos *upsert* a escribir un punto usando su ID. El 2 se incorpora porque faltaba. El 1 se sustituye porque ya estaba. Si el primer intento se interrumpe, volvemos a leer la fuente y el índice antes de decidir qué pasos quedan pendientes.

Cuando repetir una operación con los mismos datos deja el mismo estado final, decimos que es **idempotente**. Aquí lo pondréis a prueba dos veces. Primero se reparan los puntos y después, si nada ha cambiado, la lista de ID que hace falta recalcular debe quedar vacía.

??? question "¿Qué haríamos si hubiera cambiado únicamente el hotel?"
    Si el modelo solo utiliza el texto, podríamos conservar los números y actualizar los metadatos. Habría que comprobar que la reseña sale al filtrar por el hotel correcto y deja de salir en el anterior. El código de aula simplifica el mantenimiento y vuelve a generar el punto completo ante cualquier diferencia en los datos asociados.

### Opción B. Reconstruir en otra colección

Imaginad que perdemos la colección de búsqueda o que dudamos de cómo se calcularon muchos de sus vectores. **Reconstruir** significa leer otra vez los documentos vigentes, generar todos los vectores y guardarlos en una colección separada. Podemos seguir comparando resultados con la que ya hemos reparado.

<div class="bda37v" role="group" aria-label="Una fuente corregida y dos colecciones que podemos contrastar">
<div class="cab"><span>08</span>Una fuente corregida y dos colecciones que podemos contrastar</div>
<div class="paso"><b>MongoDB · Fuente común</b>24 opiniones validadas, incluida la corrección de Laredo.</div>
<div class="dos">
<div class="ficha"><b>Ruta A · Reparación</b>Partimos de la colección que falló. Conservamos 22 fichas y corregimos las diferencias.<span class="dato">bda_opiniones_incidencia</span></div>
<div class="ficha alDia"><b>Ruta B · Reconstrucción</b>Leemos de nuevo las 24 opiniones. Generamos sus 24 puntos en otro destino.<span class="dato">bda_opiniones_reconstruccion</span></div>
</div>
<div class="paso"><b>Prueba común antes de dar el visto bueno</b>¿Coinciden los ID y los datos asociados? ¿Los vectores representan el texto vigente? ¿Devuelven las mismas fichas al hacer las consultas de control?</div>
<div class="pie">Las dos rutas leen la misma copia de MongoDB. Si perdiéramos también esa fuente, necesitaríamos una copia válida de los documentos para repetir la reconstrucción.</div>
</div>

Si decidimos cambiar el **modelo** o su **revisión**, prepararemos la nueva colección con esa versión y también generaremos con ella los vectores de las preguntas. Dos modelos pueden utilizar 384 componentes y organizar los significados de manera distinta. En ese caso evaluaríamos de nuevo los resultados en vez de exigir que el orden fuese idéntico al del modelo anterior.

### ¿Cuánto trabajo supone cada opción?

Antes de cronometrar, contad cuántos textos de reseñas tiene que procesar el modelo durante cada operación. Dejad fuera de esta cuenta las preguntas y los cálculos adicionales que hagamos después para verificar la reparación.

<div class="bda37v" role="group" aria-label="Vectores de opiniones que vuelve a calcular el modelo">
<div class="cab"><span>09</span>Vectores de opiniones que vuelve a calcular el modelo</div>
<div class="bloque"><div class="recuento"><b>Revisar de nuevo sin cambios</b><strong>0 de 24</strong></div><div class="unidades" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>El programa vuelve a leer y comparar. Los puntos se conservan.</div>
<div class="bloque"><div class="recuento"><b>Reparar la incidencia</b><strong>2 de 24</strong></div><div class="unidades" aria-hidden="true"><i class="activo"></i><i class="activo"></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>Se generan los vectores 2 y 1. Retirar el 99 es otra operación y no requiere calcular un vector.</div>
<div class="bloque"><div class="recuento"><b>Reconstruir en otra colección</b><strong>24 de 24</strong></div><div class="unidades" aria-hidden="true"><i class="activo"></i><i class="activo"></i><i class="activo"></i><i class="activo"></i><i class="activo"></i><i class="activo"></i><i class="activo"></i><i class="activo"></i><i class="activo"></i><i class="activo"></i><i class="activo"></i><i class="activo"></i><i class="activo"></i><i class="activo"></i><i class="activo"></i><i class="activo"></i><i class="activo"></i><i class="activo"></i><i class="activo"></i><i class="activo"></i><i class="activo"></i><i class="activo"></i><i class="activo"></i><i class="activo"></i></div>El modelo vuelve a procesar las 24 opiniones de la fuente corregida.</div>
<div class="pie">Cada casilla verde representa un vector calculado durante el mantenimiento. El gráfico mide trabajo realizado. Para saber cuántos segundos tarda cada opción necesitamos un reloj.</div>
</div>

**¿Podemos afirmar que reparar tarda doce veces menos?** Hemos calculado 2 vectores frente a 24. Aun así, para descubrir las diferencias el programa ha tenido que leer las colecciones, comparar las fichas y comunicarse con los servicios. Incluso la revisión que genera cero vectores consume tiempo.

Como en [3.2](volumen.md), anotad el volumen, el tiempo y qué operaciones habéis incluido en la medición. Si la cadena incorpora más hoteles y el proceso tarda más, pueden entrar nuevas correcciones mientras se reconstruye el índice. El periodo entre la edición en recepción y su disponibilidad en el buscador es la **ventana de desactualización**.

??? example "Una decisión de recepción que depende del tiempo"
    Imaginad que se guarda la corrección a las 08:10 y que Calidad comprueba a las 08:18 que ya puede leerla en el buscador. Si la consulta de las 08:14 aún mostraba el dato antiguo, sabemos que en ese momento seguía pendiente. Con estas observaciones no conocemos el segundo exacto en que se actualizó. Anotad tanto la hora de la última lectura antigua como la de la primera lectura correcta.

## ¿Ha mejorado la búsqueda para Calidad?

Volved al encargo de [2.12](../ut2/retrieval.md). Antes de mirar las barras, leed la nueva frase de Laredo y decidid **qué pregunta ayuda a contestar ahora el ID 1**. La lista de opiniones que consideramos relevantes se llama *referencia*. Cuando el texto cambia, también debemos revisar esa lista.

| Encargo | ID relevantes en la UT2 | ID relevantes desde que recepción corrige el texto |
|---|---|---|
| Problemas para descansar | 1, 2, 3, 4 | 2, 3, 4 |
| Precio excesivo del aparcamiento | 7, 8, 9, 10 | 1, 7, 8, 9, 10 |
| Higiene del baño | 13, 14, 15, 16 | 13, 14, 15, 16 |

La referencia nueva empieza a valer en cuanto recepción confirma la corrección, aunque el índice siga atrasado. El ID 2 sigue siendo una queja de Santander. El fallo del buscador dejó esa ficha sin su punto correcto, pero el aviso del huésped permanece en MongoDB.

### Dos consultas en Laredo

Limitad la búsqueda al **hotel de Laredo**. En cada pestaña se comparan los tres primeros resultados durante el fallo y después de reparar. Mantenemos la pregunta, el filtro y el modelo. El granate identifica la opinión 1. Las barras representan la similitud del coseno en una escala de 0 a 1 para estos resultados positivos.

=== "Precio del aparcamiento"

    <div class="bda37v" role="group" aria-label="¿Quién se quejó del precio del aparcamiento?">
    <div class="cab"><span>10</span>¿Quién se quejó del precio del aparcamiento?</div>
    <div class="bloque"><b>Durante el fallo</b>
    <div class="rango"><span>1.ª</span><b>ID 4 · Ronquidos del vecino</b><b>0,2552</b><div class="barra" aria-hidden="true"><i style="--avance:25.52%"></i></div></div>
    <div class="rango uno"><span>2.ª</span><b>ID 1 · No pudimos pegar ojo</b><b>0,0849</b><div class="barra" aria-hidden="true"><i style="--avance:8.49%"></i></div></div>
    <div class="rango"><span>3.ª</span><b>ID 5 · Dormimos de maravilla</b><b>0,0643</b><div class="barra" aria-hidden="true"><i style="--avance:6.43%"></i></div></div>
    <span class="mini">La segunda ficha tiene el ID 1, pero al abrirla en Qdrant seguimos leyendo la queja antigua sobre el sueño.</span></div>
    <div class="bloque"><b>Tras la reparación</b>
    <div class="rango uno"><span>1.ª</span><b>ID 1 · Aparcamiento carísimo</b><b>0,5587</b><div class="barra" aria-hidden="true"><i style="--avance:55.87%"></i></div></div>
    <div class="rango"><span>2.ª</span><b>ID 4 · Ronquidos del vecino</b><b>0,2552</b><div class="barra" aria-hidden="true"><i style="--avance:25.52%"></i></div></div>
    <div class="rango"><span>3.ª</span><b>ID 5 · Dormimos de maravilla</b><b>0,0643</b><div class="barra" aria-hidden="true"><i style="--avance:6.43%"></i></div></div>
    <span class="mini">El ID 1 pasa al primer puesto. Al abrir el punto ya podemos leer «el aparcamiento nos salió carísimo».</span></div>
    <div class="pie">Antes de la corrección, ninguna de las cuatro reseñas de Laredo denunciaba el precio. Ahora hay una queja y podemos documentarla con la frase del huésped.</div>
    </div>

=== "Descanso nocturno"

    <div class="bda37v" role="group" aria-label="¿Quién no pudo dormir por la noche?">
    <div class="cab"><span>11</span>¿Quién no pudo dormir por la noche?</div>
    <div class="bloque"><b>Durante el fallo</b>
    <div class="rango uno"><span>1.ª</span><b>ID 1 · No pudimos pegar ojo</b><b>0,6963</b><div class="barra" aria-hidden="true"><i style="--avance:69.63%"></i></div></div>
    <div class="rango"><span>2.ª</span><b>ID 4 · Ronquidos del vecino</b><b>0,4697</b><div class="barra" aria-hidden="true"><i style="--avance:46.97%"></i></div></div>
    <div class="rango"><span>3.ª</span><b>ID 5 · Dormimos de maravilla</b><b>0,4137</b><div class="barra" aria-hidden="true"><i style="--avance:41.37%"></i></div></div>
    <span class="mini">El primer resultado sigue diciendo que la familia no pudo pegar ojo.</span></div>
    <div class="bloque"><b>Tras la reparación</b>
    <div class="rango"><span>1.ª</span><b>ID 4 · Ronquidos del vecino</b><b>0,4697</b><div class="barra" aria-hidden="true"><i style="--avance:46.97%"></i></div></div>
    <div class="rango"><span>2.ª</span><b>ID 5 · Dormimos de maravilla</b><b>0,4137</b><div class="barra" aria-hidden="true"><i style="--avance:41.37%"></i></div></div>
    <div class="rango uno"><span>3.ª</span><b>ID 1 · Aparcamiento carísimo</b><b>0,3847</b><div class="barra" aria-hidden="true"><i style="--avance:38.47%"></i></div></div>
    <span class="mini">El ID 1 baja al tercer puesto, pero sigue hablando de dormir. Hay que leer que durmieron «de maravilla» para descartarlo como queja.</span></div>
    <div class="pie">Esta es la pregunta reformulada en 2.12. Ver el ID 1 entre los resultados de descanso no basta para decidir que la reparación ha fallado.</div>
    </div>

Fijaos en un detalle de la primera pestaña. **El ID 1 estaba entre los tres primeros incluso durante el fallo.** Una evaluación que mirase únicamente si el número 1 está en la lista podría contarlo como acierto. En ese momento, sin embargo, el texto que devolvía Qdrant todavía no mencionaba el aparcamiento. Hay que abrir la ficha y contrastar la versión.

### La reunión de los seis hoteles

Quitad ahora el filtro de hotel y utilizad las preguntas originales de `CASOS`. En la pregunta sobre el aparcamiento el cambio sí modifica qué tres ID entran en la lista. Mirad los dos resultados con la **misma referencia corregida de cinco quejas**.

<div class="bda37v" role="group" aria-label="¿Quién se quejó del precio del aparcamiento? · Grupo completo">
<div class="cab"><span>12</span>¿Quién se quejó del precio del aparcamiento? · Grupo completo</div>
<div class="bloque"><b>Durante el fallo · ID 10, 8 y 11</b><div class="prueba"><span>Dos de las tres lecturas son útiles. El ID 11 considera razonable el precio.</span><strong>P@3 ≈ 66,7 %</strong><span>Encontramos dos de las cinco quejas existentes.</span><strong>R@3 = 40 %</strong></div></div>
<div class="bloque"><b>Después de reparar · ID 10, 8 y 1</b><div class="prueba"><span>Las tres lecturas sirven. La ficha de Laredo sustituye a la 11.</span><strong>P@3 = 100 %</strong><span>Encontramos tres de las cinco quejas. Faltan la 7 y la 9.</span><strong>R@3 = 60 %</strong></div></div>
<div class="pie">La precisión divide los aciertos entre las tres plazas de lectura. La cobertura divide esos mismos aciertos entre las cinco quejas que debería localizar el grupo.</div>
</div>

??? question "En 2.12 la cobertura de 10, 8 y 11 era del 50 %. ¿Por qué ahora es del 40 %?"
    Los mismos dos aciertos se dividían entonces entre **cuatro** quejas. En la copia corregida hay **cinco**. Dos de cuatro es el 50 % y dos de cinco es el 40 %. La lista que entrega el buscador puede seguir igual mientras cambia lo que necesita el hotel.

??? question "¿Puede quedar bien reparado el índice y seguir fallando la primera respuesta?"
    Sí. Preguntad «¿Qué huéspedes tuvieron problemas para descansar?» sin filtro. En este lote aparecen **5, 3 y 4** tanto durante el fallo como después. La primera familia durmió de maravilla. El índice puede representar correctamente esa reseña y el modelo puede seguir situándola muy arriba por su parecido con la pregunta.

    Conviene separar dos conclusiones en el parte. **Integridad** indica si podemos relacionar cada resultado con la versión vigente. **Relevancia** indica si esa versión ayuda a responder a la pregunta. Una prueba no sustituye a la otra.

## Ahora os toca practicar en Google Colab { #practica-colab }

!!! example "Comprobad si el buscador ya refleja la corrección de Laredo · Celdas 1–51"
    Continuad la [reunión de Calidad de la UT2](../ut2/retrieval.md). Investigaréis por qué dos inventarios con 24 fichas ocultan tres diferencias. Después compararéis el coste de reparar y reconstruir, y pondréis a prueba una ficha con el texto correcto y el vector antiguo.

**1. Abrid el cuaderno y guardad una copia**

[Abrir en Colab](https://colab.research.google.com/github/iesataulfoargentasor/bda_2026_2027/blob/main/docs/ut3/UT3_Integridad_vectorial.ipynb){ .md-button .md-button--primary target="_blank" rel="noopener" } [Descargar el cuaderno](UT3_Integridad_vectorial.ipynb){ .md-button download="UT3_Integridad_vectorial.ipynb" }

Guardad una copia en Drive y ejecutad las celdas en orden. El cuaderno incluye las 24 opiniones originales. Basta una sesión de CPU con Internet. Usaréis Qdrant en memoria y una tabla como fuente, sin necesidad de Docker ni de la entrega anterior. Al terminar, descargad el CSV del parte.

**2. Seguid la explicación y ejecutad las celdas 1–51 en orden.** Podéis repetir cualquier explicación desde el índice. Antes de ejecutar cada bloque, intentad anticipar el resultado.

### Vídeo del cuaderno de Google Colab

**Integridad y recuperación del índice vectorial · 21:53**. Retomad la llamada de Laredo. En **06:12** abriréis la incidencia (celda 16), en **10:16** prepararéis la reparación y en **18:45** empieza el reto de Potes.

<video controls playsinline preload="none" poster="../UT3_Colab.jpg" aria-label="Cuaderno de Google Colab de la UT3. Integridad y recuperación del índice vectorial, celda a celda" style="width: 100%; max-width: 960px; height: auto; aspect-ratio: 16/9; border-radius: 12px;">
  <source src="../UT3_Colab.mp4" type="video/mp4">
  <a href="../UT3_Colab.mp4">Abrir el vídeo del cuaderno</a>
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
<details open><summary>El turno de Laredo · Celdas 1–14</summary>
<a href="../UT3_Colab.mp4#t=0.000" data-ms="0" target="_blank" rel="noopener"><b>01</b> <span>¿Podemos confiar en el buscador?</span> <time datetime="PT0S">00:00</time></a>
<a href="../UT3_Colab.mp4#t=26.869" data-ms="26869" target="_blank" rel="noopener"><b>02</b> <span>Vuestra primera sospecha</span> <time datetime="PT27S">00:27</time></a>
<a href="../UT3_Colab.mp4#t=48.688" data-ms="48688" target="_blank" rel="noopener"><b>03</b> <span>Preparad el turno en parejas</span> <time datetime="PT49S">00:49</time></a>
<a href="../UT3_Colab.mp4#t=73.076" data-ms="73076" target="_blank" rel="noopener"><b>04</b> <span>Instalad las bibliotecas</span> <time datetime="PT73S">01:13</time></a>
<a href="../UT3_Colab.mp4#t=94.633" data-ms="94633" target="_blank" rel="noopener"><b>05</b> <span>Las herramientas del turno</span> <time datetime="PT95S">01:35</time></a>
<a href="../UT3_Colab.mp4#t=118.320" data-ms="118320" target="_blank" rel="noopener"><b>06</b> <span>Volved a leer las fichas</span> <time datetime="PT118S">01:58</time></a>
<a href="../UT3_Colab.mp4#t=141.079" data-ms="141079" target="_blank" rel="noopener"><b>07</b> <span>El archivo de las ocho</span> <time datetime="PT141S">02:21</time></a>
<a href="../UT3_Colab.mp4#t=164.568" data-ms="164568" target="_blank" rel="noopener"><b>08</b> <span>¿Por qué repetir el modelo?</span> <time datetime="PT165S">02:45</time></a>
<a href="../UT3_Colab.mp4#t=185.300" data-ms="185300" target="_blank" rel="noopener"><b>09</b> <span>Cargad el modelo multilingüe</span> <time datetime="PT185S">03:05</time></a>
<a href="../UT3_Colab.mp4#t=210.209" data-ms="210209" target="_blank" rel="noopener"><b>10</b> <span>Dos representaciones de una frase</span> <time datetime="PT210S">03:30</time></a>
<a href="../UT3_Colab.mp4#t=235.694" data-ms="235694" target="_blank" rel="noopener"><b>11</b> <span>Preparamos los puntos</span> <time datetime="PT236S">03:56</time></a>
<a href="../UT3_Colab.mp4#t=265.769" data-ms="265769" target="_blank" rel="noopener"><b>12</b> <span>La consulta de referencia</span> <time datetime="PT266S">04:26</time></a>
<a href="../UT3_Colab.mp4#t=284.251" data-ms="284251" target="_blank" rel="noopener"><b>13</b> <span>Organizamos las colecciones</span> <time datetime="PT284S">04:44</time></a>
<a href="../UT3_Colab.mp4#t=313.946" data-ms="313946" target="_blank" rel="noopener"><b>14</b> <span>Repetimos la búsqueda de la UT2</span> <time datetime="PT314S">05:14</time></a>
</details>
<details><summary>Diagnóstico de la incidencia · Celdas 15–25</summary>
<a href="../UT3_Colab.mp4#t=343.640" data-ms="343640" target="_blank" rel="noopener"><b>15</b> <span>La llamada de recepción</span> <time datetime="PT344S">05:44</time></a>
<a href="../UT3_Colab.mp4#t=372.330" data-ms="372330" target="_blank" rel="noopener"><b>16</b> <span>Abrid la incidencia una sola vez</span> <time datetime="PT372S">06:12</time></a>
<a href="../UT3_Colab.mp4#t=399.489" data-ms="399489" target="_blank" rel="noopener"><b>17</b> <span>Leed el inventario por filas</span> <time datetime="PT399S">06:39</time></a>
<a href="../UT3_Colab.mp4#t=418.489" data-ms="418489" target="_blank" rel="noopener"><b>18</b> <span>Los dos inventarios</span> <time datetime="PT418S">06:58</time></a>
<a href="../UT3_Colab.mp4#t=444.253" data-ms="444253" target="_blank" rel="noopener"><b>19</b> <span>Escribid vuestro diagnóstico</span> <time datetime="PT444S">07:24</time></a>
<a href="../UT3_Colab.mp4#t=464.542" data-ms="464542" target="_blank" rel="noopener"><b>20</b> <span>De los huecos a los conjuntos</span> <time datetime="PT465S">07:45</time></a>
<a href="../UT3_Colab.mp4#t=487.486" data-ms="487486" target="_blank" rel="noopener"><b>21</b> <span>Revelad las diferencias</span> <time datetime="PT487S">08:07</time></a>
<a href="../UT3_Colab.mp4#t=514.889" data-ms="514889" target="_blank" rel="noopener"><b>22</b> <span>Un punto sin documento</span> <time datetime="PT515S">08:35</time></a>
<a href="../UT3_Colab.mp4#t=537.086" data-ms="537086" target="_blank" rel="noopener"><b>23</b> <span>Una diferencia de un solo carácter</span> <time datetime="PT537S">08:57</time></a>
<a href="../UT3_Colab.mp4#t=563.005" data-ms="563005" target="_blank" rel="noopener"><b>24</b> <span>¿Qué versión es válida?</span> <time datetime="PT563S">09:23</time></a>
<a href="../UT3_Colab.mp4#t=588.294" data-ms="588294" target="_blank" rel="noopener"><b>25</b> <span>Fotografía del fallo</span> <time datetime="PT588S">09:48</time></a>
</details>
<details><summary>Reparación y reconstrucción · Celdas 26–33</summary>
<a href="../UT3_Colab.mp4#t=616.140" data-ms="616140" target="_blank" rel="noopener"><b>26</b> <span>Antes de retirar el punto 99</span> <time datetime="PT616S">10:16</time></a>
<a href="../UT3_Colab.mp4#t=639.615" data-ms="639615" target="_blank" rel="noopener"><b>27</b> <span>Comprobad el punto de partida</span> <time datetime="PT640S">10:40</time></a>
<a href="../UT3_Colab.mp4#t=665.586" data-ms="665586" target="_blank" rel="noopener"><b>28</b> <span>¿Qué pasará la segunda vez?</span> <time datetime="PT666S">11:06</time></a>
<a href="../UT3_Colab.mp4#t=694.232" data-ms="694232" target="_blank" rel="noopener"><b>29</b> <span>Reparad y repetid</span> <time datetime="PT694S">11:34</time></a>
<a href="../UT3_Colab.mp4#t=724.632" data-ms="724632" target="_blank" rel="noopener"><b>30</b> <span>Otra vía para recuperar la búsqueda</span> <time datetime="PT725S">12:05</time></a>
<a href="../UT3_Colab.mp4#t=748.407" data-ms="748407" target="_blank" rel="noopener"><b>31</b> <span>Reconstruid en otro destino</span> <time datetime="PT748S">12:28</time></a>
<a href="../UT3_Colab.mp4#t=776.575" data-ms="776575" target="_blank" rel="noopener"><b>32</b> <span>¿Doce veces más tiempo?</span> <time datetime="PT777S">12:57</time></a>
<a href="../UT3_Colab.mp4#t=800.569" data-ms="800569" target="_blank" rel="noopener"><b>33</b> <span>Comparad los dos gráficos</span> <time datetime="PT801S">13:21</time></a>
</details>
<details><summary>Comprobación de los vectores · Celdas 34–39</summary>
<a href="../UT3_Colab.mp4#t=826.620" data-ms="826620" target="_blank" rel="noopener"><b>34</b> <span>Lo que aún no hemos comprobado</span> <time datetime="PT827S">13:47</time></a>
<a href="../UT3_Colab.mp4#t=850.097" data-ms="850097" target="_blank" rel="noopener"><b>35</b> <span>Una referencia numérica por ID</span> <time datetime="PT850S">14:10</time></a>
<a href="../UT3_Colab.mp4#t=881.022" data-ms="881022" target="_blank" rel="noopener"><b>36</b> <span>Preparad una prueba que deba fallar</span> <time datetime="PT881S">14:41</time></a>
<a href="../UT3_Colab.mp4#t=903.110" data-ms="903110" target="_blank" rel="noopener"><b>37</b> <span>La trampa del vector antiguo</span> <time datetime="PT903S">15:03</time></a>
<a href="../UT3_Colab.mp4#t=930.735" data-ms="930735" target="_blank" rel="noopener"><b>38</b> <span>¿Qué hay que reenviar?</span> <time datetime="PT931S">15:31</time></a>
<a href="../UT3_Colab.mp4#t=949.960" data-ms="949960" target="_blank" rel="noopener"><b>39</b> <span>Recuperad la copia de prueba</span> <time datetime="PT950S">15:50</time></a>
</details>
<details><summary>Evaluación de la búsqueda · Celdas 40–45</summary>
<a href="../UT3_Colab.mp4#t=975.367" data-ms="975367" target="_blank" rel="noopener"><b>40</b> <span>Lo que importa en recepción</span> <time datetime="PT975S">16:15</time></a>
<a href="../UT3_Colab.mp4#t=996.493" data-ms="996493" target="_blank" rel="noopener"><b>41</b> <span>Comparad el antes y el después</span> <time datetime="PT996S">16:36</time></a>
<a href="../UT3_Colab.mp4#t=1026.243" data-ms="1026243" target="_blank" rel="noopener"><b>42</b> <span>Actualizad la respuesta esperada</span> <time datetime="PT1026S">17:06</time></a>
<a href="../UT3_Colab.mp4#t=1047.840" data-ms="1047840" target="_blank" rel="noopener"><b>43</b> <span>Volved a calcular las medidas</span> <time datetime="PT1048S">17:28</time></a>
<a href="../UT3_Colab.mp4#t=1075.399" data-ms="1075399" target="_blank" rel="noopener"><b>44</b> <span>¿Por qué antes hablábamos del 50 %?</span> <time datetime="PT1075S">17:55</time></a>
<a href="../UT3_Colab.mp4#t=1100.824" data-ms="1100824" target="_blank" rel="noopener"><b>45</b> <span>Leed las barras de Calidad</span> <time datetime="PT1101S">18:21</time></a>
</details>
<details><summary>Reto de Potes y entrega · Celdas 46–51</summary>
<a href="../UT3_Colab.mp4#t=1124.851" data-ms="1124851" target="_blank" rel="noopener"><b>46</b> <span>Nuevo aviso desde Potes</span> <time datetime="PT1125S">18:45</time></a>
<a href="../UT3_Colab.mp4#t=1150.484" data-ms="1150484" target="_blank" rel="noopener"><b>47</b> <span>Probad los tres estados del formulario</span> <time datetime="PT1150S">19:10</time></a>
<a href="../UT3_Colab.mp4#t=1185.496" data-ms="1185496" target="_blank" rel="noopener"><b>48</b> <span>¿Cuánto duró el desfase?</span> <time datetime="PT1185S">19:45</time></a>
<a href="../UT3_Colab.mp4#t=1216.463" data-ms="1216463" target="_blank" rel="noopener"><b>49</b> <span>Comprobación de cierre</span> <time datetime="PT1216S">20:16</time></a>
<a href="../UT3_Colab.mp4#t=1243.904" data-ms="1243904" target="_blank" rel="noopener"><b>50</b> <span>Exportad las evidencias</span> <time datetime="PT1244S">20:44</time></a>
<a href="../UT3_Colab.mp4#t=1272.379" data-ms="1272379" target="_blank" rel="noopener"><b>51</b> <span>Devolved la llamada a Laredo</span> <time datetime="PT1272S">21:12</time></a>
</details>
</section>
<script src="../../javascripts/indice-colab.js"></script>

[Transcripción con los tiempos de las 51 celdas](UT3_Colab.txt) · [Descargar el vídeo](UT3_Colab.mp4){ download="UT3_Colab.mp4" }

**3. Experimentad por vuestra cuenta**

Antes de ejecutar la celda 37, predecid qué pasará si la ficha muestra el texto corregido y conserva el vector antiguo. Comparad la prueba con el resultado de la celda 39. Guardad una evidencia del fallo y otra de la recuperación.

### Autoevaluación

Los dos inventarios tienen 24 fichas y la recepción ya ve el texto correcto. ¿Podéis cerrar la incidencia?

??? success "Comprobad vuestra respuesta"
    Todavía hay que comparar los ID y los textos con la fuente vigente. Para la ficha corregida, generad el vector de referencia con el mismo modelo y comparadlo con el almacenado, teniendo en cuenta la tolerancia numérica. Repetid la búsqueda y comprobad si la respuesta refleja el aviso sobre el aparcamiento.

## Laboratorio guiado

A partir de aquí trabajaréis en el laboratorio con Docker. Este entorno es independiente de la sesión de Colab.

!!! tip "Ampliación optativa de la UT3 · Grupo hotelero"
    [Abrir la práctica, el vídeo y el cuaderno](https://iesataulfoargentasor.github.io/bda-laboratorios/integridad-vectorial/) · [Preparar el equipo](https://iesataulfoargentasor.github.io/bda-laboratorios/empezar/)

    Si venís de la práctica de HDFS, terminad la recuperación manual y guardad las evidencias antes de cambiar de perfil. Seguid la guía para iniciar y probar `ut3-vectorial`. El mensaje esperado es `Comprobación correcta ut3-vectorial`.

La prueba automática **ya simula y repara** el fallo. Cuando termine, el índice estará al día. Para observar la incidencia hay que reproducirla de nuevo desde el cuaderno.

Podéis seguir los cinco apartados de `bda-integridad-vectorial.ipynb` o reproducir el recorrido ampliado de esta página en un **cuaderno nuevo** del mismo JupyterLab. Estas celdas también guardan las consultas durante el fallo y comprueban los vectores de ambas colecciones. Ejecutadlas en orden, sin intercalar las del otro cuaderno ni volver a lanzar `probar`. Compartirían las mismas copias.

| Dónde trabajamos | Para qué sirve |
|---|---|
| MongoDB · `hotel.opiniones_vectoriales_incidencia` | Guarda el lote de 24 documentos con la corrección. |
| Qdrant · `bda_opiniones_incidencia` | Reproduce los fallos y recibe la reparación. |
| Qdrant · `bda_opiniones_reconstruccion` | Permite repetir el cálculo completo en otro destino. |

Las colecciones originales de la UT2 se conservan aparte. Si queréis repetir el ensayo, guardad antes las salidas y comenzad desde el paso 1. La simulación vuelve a preparar la incidencia en la copia de aula.

### Paso 1. Abrir la incidencia y guardar las pruebas

`simular()` provoca las tres diferencias. En el cuaderno descargable la variable `antes` se refiere al momento **anterior a la reparación**, con el fallo ya presente. Aquí la llamaremos `diagnostico` para recordar qué contiene.

```python
from copy import deepcopy
from time import perf_counter
import numpy as np
from datos_opiniones import CASOS, base
from motor_vectorial import Laboratorio, payload, codificar, CAMBIO, metricas

lab = Laboratorio("incidencia")
diagnostico = lab.simular()
origen = lab.origen()
indice = lab.puntos()

print(lab.docs.full_name, lab.docs.count_documents({}))
print(lab.nombre, lab.q.count(lab.nombre, exact=True).count)
print("Fuente", origen[1]["texto"])
print("Buscador", indice[1]["texto"])
```

`origen` e `indice` guardan lo que hemos leído en ese momento. Aunque después escribamos en Qdrant, estas variables conservarán los datos anteriores. Nos servirán para comparar el antes y el después.

### Paso 2. Averiguar qué falla

La resta entre conjuntos devuelve los elementos que están en el primero y faltan en el segundo. Probad a invertir el orden. Después usad `payload` para preparar, desde el original, los datos que debería contener el punto 1.

```python
print("Faltan", sorted(origen.keys() - indice.keys()))
print("Sobran", sorted(indice.keys() - origen.keys()))
esperado = payload(origen[1])
for campo in ("texto", "huella", "hotel", "modelo", "revision"):
    print(campo, "· fuente", esperado[campo])
    print(campo, "· índice", indice[1][campo])
print("Diagnóstico", diagnostico)
print("Texto de Santander", origen[2]["texto"] == indice[99]["texto"])
```

Deberíais ver `faltan: [2]`, `sobran: [99]` y `desactualizados: [1]`. Comparad las huellas completas. ¿Cuáles de los campos impresos cambian en el punto 1? En este ejercicio el nombre del modelo y su revisión deben coincidir.

Conservad también una prueba de lo que veía Calidad. El siguiente bloque captura la lista completa de los tres primeros resultados con su texto. La pregunta sobre dormir utiliza la reformulación de la UT2.

```python
precio = CASOS[1]["consulta"]
dormir = "¿Quién no pudo dormir por la noche?"

def consultar(servicio, pregunta, hotel=None):
    resultados = servicio.buscar(pregunta, k=3, hotel=hotel)
    filas = [(p.id, round(p.score, 4), p.payload["texto"]) for p in resultados]
    print(pregunta, hotel or "Todos los hoteles")
    for fila in filas:
        print(fila)
    return filas

fallo_precio = consultar(lab, precio)
fallo_local = consultar(lab, precio, "Laredo")
fallo_sueno = consultar(lab, dormir, "Laredo")
```

Antes de seguir, guardad la salida. Buscad el ID 1 en la consulta local sobre el precio y anotad qué decía la reseña. En el paso 5 tendréis que justificar qué cambia aunque se repita su número.

### Paso 3. Reparar y volver a comprobar

La prueba está diseñada para una copia concreta. Antes de retirar nada, contrastamos los documentos con el lote conocido, comprobamos que los 24 ID son únicos y verificamos que el 99 es exactamente la ficha simulada. Si una comprobación falla, **deteneos y conservad el diagnóstico**. Otra diferencia necesita investigación.

```python
lote = {d["id"]: d for d in base()}
lote[1]["texto"] = CAMBIO
assert lab.docs.full_name == "hotel.opiniones_vectoriales_incidencia"
assert lab.nombre == "bda_opiniones_incidencia"
assert lab.docs.count_documents({}) == len(origen) == 24
assert origen == lote == lab.origen()
assert diagnostico == {"faltan": [2], "sobran": [99], "desactualizados": [1]}
assert lab.puntos() == indice
assert indice[99] == payload(dict(origen[2], id=99))
```

Ahora autorizamos la retirada del punto de prueba. En el código del laboratorio, `retirar=True` solo permite quitar el sobrante 99 en la colección de incidencias. El parámetro no debe utilizarse como regla general para borrar lo que falte en una lectura del origen.

```python
def medir_y_revisar(servicio, operacion):
    inicio = perf_counter()
    informe = operacion()
    auditoria = servicio.auditar()
    segundos = perf_counter() - inicio
    print("Operación", informe)
    print("Auditoría posterior", auditoria)
    print("Segundos con revisión", round(segundos, 4))
    assert not any(auditoria.values())
    return informe

parcial = medir_y_revisar(lab, lambda: lab.sincronizar(retirar=True))
assert sorted(parcial["indexados"]) == [1, 2]
repetida = medir_y_revisar(lab, lab.sincronizar)
assert repetida["indexados"] == []
print("Antes", indice[1]["texto"])
print("Ahora", lab.puntos()[1]["texto"])
```

`medir_y_revisar` recibe una operación y la ejecuta después de arrancar el reloj. El pequeño `lambda` aplaza la primera llamada para poder pasarle `retirar=True`. El informe interno muestra el tiempo de la operación. La última cifra incluye además la auditoría posterior. Las tres listas de la auditoría deben quedar vacías.

### Paso 4. Reconstruir y verificar los números

El destino de reconstrucción puede existir desde la prueba automática. `reconstruir()` vuelve a escribir los 24 puntos desde la fuente corregida. Si en el destino hubiera un ID ajeno, seguiría allí y la auditoría tendría que avisar. La operación deja disponible la colección reparada.

```python
copia = Laboratorio("reconstruccion")
assert copia.nombre == "bda_opiniones_reconstruccion"
assert copia.docs.full_name == lab.docs.full_name
total = medir_y_revisar(copia, copia.reconstruir)
assert len(copia.puntos()) == 24
assert lab.puntos() == copia.puntos()
print("Mismos identificadores y datos asociados en las dos colecciones")
```

Todavía falta una prueba. `puntos()` devuelve los datos asociados, pero no descarga los números. Pedidlos con `with_vectors=True`. En el cuaderno se contrasta el punto 1. Aquí ampliamos la comprobación a los 24 puntos de cada colección.

```python
assert lab.origen() == lote
ids = sorted(lote)
vectores = codificar([lote[i]["texto"] for i in ids])
referencia = dict(zip(ids, vectores, strict=True))

for servicio in (lab, copia):
    leidos = servicio.q.retrieve(
        servicio.nombre, ids=ids, with_payload=False, with_vectors=True
    )
    assert {p.id for p in leidos} == set(ids)
    distintos = []
    for p in leidos:
        if len(p.vector) != 384 or not np.allclose(
            p.vector, referencia[p.id], atol=1e-5, rtol=1e-5
        ):
            distintos.append(p.id)
    print(servicio.nombre, "Vectores que revisar", distintos)
    assert not distintos
```

El laboratorio emplea `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`. Conservad la revisión completa que imprime el paso 2, que en la versión de aula empieza por `e8f8c211`. Al repetir el cálculo usamos esa misma revisión y preparamos el texto de la misma manera. Comparamos vectores normalizados. `np.allclose` admite diferencias pequeñas de redondeo en cada componente, con una tolerancia absoluta y otra relativa de `0,00001`. Para cada colección esperamos `Vectores que revisar []`. Estos límites son los del ejercicio. Si hay discrepancias, revisad la configuración y los textos antes de aumentar la tolerancia.

!!! note "Separad el trabajo de comprobar del trabajo de reparar"
    Acabamos de generar 24 vectores de referencia adicionales una sola vez para comprobar ambas colecciones. Este coste queda fuera del gráfico de mantenimiento y de los tres cronómetros anteriores. En un índice grande habría que decidir si merece la pena revisar todos los vectores o una muestra, dejando claro qué se ha verificado.

### Paso 5. Repetir las consultas y revisar las respuestas

Comprobad primero si las dos rutas producen los mismos tres ID en el mismo orden y con puntuaciones próximas. Si aparece una diferencia, leed los textos y revisad si dos puntuaciones están empatadas antes de atribuirla a un fallo.

```python
for caso in CASOS:
    a = lab.buscar(caso["consulta"], k=3)
    b = copia.buscar(caso["consulta"], k=3)
    print(caso["consulta"], [p.id for p in a], [p.id for p in b])
    assert [p.id for p in a] == [p.id for p in b]
    assert np.allclose([p.score for p in a], [p.score for p in b],
                       atol=1e-5, rtol=1e-5)

ahora_precio = consultar(lab, precio)
ahora_local = consultar(lab, precio, "Laredo")
ahora_sueno = consultar(lab, dormir, "Laredo")
```

Por último, preparad una copia de las respuestas correctas con `deepcopy`. Así, las listas de `CASOS` de la UT2 siguen intactas. Medid el efecto de la reparación usando el mismo encargo y la misma referencia corregida en los dos momentos.

```python
actuales = deepcopy(CASOS)
actuales[0]["relevantes"].remove(1)
actuales[1]["relevantes"].append(1)
quejas = actuales[1]["relevantes"]

for momento, filas in (("Durante", fallo_precio), ("Después", ahora_precio)):
    valores = metricas([fila[0] for fila in filas], quejas, k=3)
    print(momento, f"P@3={valores['P@k']:.1%}", f"R@3={valores['R@k']:.1%}")

for fila in lab.evaluar(actuales):
    print(fila["consulta"], fila["metodo"], fila["ids"],
          f"P@3={fila['P@k']:.1%}", f"R@3={fila['R@k']:.1%}")
```

Contrastad las seis filas del método literal y el vectorial con las de 2.12. Para valorar el servicio de Laredo, conservad además la frase que visteis en pantalla antes y después. Que dos búsquedas tengan el mismo ID entre sus resultados no prueba que hayan servido la misma información.

## ¿Cuándo podemos volver a utilizar el buscador?

En el laboratorio hemos ensayado una reparación y una reconstrucción. Para proponer el regreso al servicio aplicad la misma precaución que en [3.6](migracion.md), cuando se verificaba una segunda ruta antes de utilizarla.

1. **Conservad la fuente y el procedimiento.** Guardad una copia válida de MongoDB, los identificadores, las reglas de preparación del texto, el modelo y su revisión. Anotad la configuración del índice, con 384 componentes y distancia coseno.
2. **Revisad lo ocurrido durante el trabajo.** Si entraron opiniones o correcciones mientras se construía la colección nueva, incorporadlas y repetid los controles sobre un corte común.
3. **Comprobad el destino.** Abrid las consultas desde la aplicación que usa Calidad. Verificad qué colección consulta y qué versión presenta al pedir el ID 1.
4. **Preparad una vuelta atrás.** Conservad una colección anterior validada mientras comprobáis la nueva. Si la única copia disponible contiene el error de Laredo, avisad de la incidencia y consultad directamente la fuente hasta disponer de una versión fiable.

??? info "¿Qué diferencia hay entre reconstruir, restaurar y cambiar de colección?"
    **Reconstruir** vuelve a calcular los puntos desde los documentos conservados. Es lo que acabáis de probar.

    **Restaurar** recupera una copia guardada en un momento determinado, por ejemplo una instantánea o *snapshot* de Qdrant. Si la instantánea es anterior a la corrección, habrá que incorporar después los cambios de recepción. Guardad la copia fuera del equipo cuya pérdida queréis cubrir y ensayad la restauración en un destino compatible y aislado.

    **Cambiar de colección** dirige las consultas a otro destino. Un *alias* es un nombre estable que puede apuntar a la colección validada. Cambiarlo solo afectará a las aplicaciones que consulten ese nombre. El laboratorio usa nombres de colección directos y no ejecuta el cambio de servicio.

    Como visteis en [3.5](mantenimiento.md), replicar datos incorrectos también puede extender el error a las réplicas.

## El parte para la responsable de Calidad

Entregad el cuaderno con sus salidas y un parte de una página. Empezad por la decisión que necesita tomar el hotel. Después justificadla con los datos de vuestra ejecución.

!!! example "Ejemplo de comunicación para el turno de tarde"
    En la opinión 1 de Laredo, la familia valora bien el descanso y se queja del precio del aparcamiento. Recomendamos pasar el aviso al equipo de tarifas. El buscador conservaba la frase anterior. También faltaba la ficha 2 de Santander y su texto figuraba con el número 99.

    Tras reparar la copia, comprobamos que los datos y los vectores coinciden con la fuente corregida. En la búsqueda de aparcamiento de Laredo, la opinión 1 aparece en primer lugar. Si preguntamos por el descanso, todavía puede aparecer por su parecido con el tema. Hay que leerla antes de contabilizarla como queja.

Completad esta tabla con las cifras que habéis medido. Usad en los tres casos el tiempo con revisión posterior. Registrad si el modelo estaba ya cargado en memoria. Para comparar repeticiones, volved siempre al mismo estado inicial de cada ensayo y anotad si la colección de reconstrucción ya existía.

| Ensayo | Vectores generados al mantener | Segundos con revisión | Evidencia final |
|---|---:|---|---|
| Reparar | 2 | | ID corregidos y retirada comprobada |
| Revisar sin cambios | 0 | | Segunda lista de indexados vacía |
| Reconstruir | 24 | | Datos asociados y consultas contrastados |

Relacionad el parte con el [RA3](ra3.md). Para el **criterio a** explicad qué decisión equivocada habría tomado el hotel. Para el **b**, razonad qué cambiaría con más volumen, más actualizaciones y una interrupción más larga. Para el **c**, distinguid la huella de la aplicación de la suma por tramos de HDFS.

Esta ampliación es optativa. Conservad las evidencias de la [práctica integradora de HDFS](practica-integradora.md) y el recorrido del cliente y los servidores de [3.4](servidor.md) para demostrar el papel del servidor del **criterio d**. Descargad el cuaderno antes de parar el perfil.

??? question "De Laredo a DocIA+ · ¿Y si la ficha fuera un artículo del reglamento del centro?"
    Guardaríais el documento de origen, la página, el identificador de cada fragmento y la versión vigente. Si cambia un artículo, localizaríais los fragmentos afectados, actualizaríais sus vectores y comprobaríais que una consulta devuelve la nueva redacción con su fuente. Un párrafo antiguo puede parecerse mucho a la pregunta y haber dejado de ser válido.

## Fuentes para profundizar

- [Modelo multilingüe y dimensión de los vectores del aula](https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2)
- [Código de la simulación, la auditoría y la reparación](https://github.com/iesataulfoargentasor/bda-laboratorios/blob/main/practicas/motor_vectorial.py)
- [Python · Cálculo de la huella con hashlib](https://docs.python.org/3/library/hashlib.html)
- [NumPy · Comparación de valores con tolerancia](https://numpy.org/doc/stable/reference/generated/numpy.allclose.html)
- [Qdrant · Puntos y actualizaciones](https://qdrant.tech/documentation/manage-data/points/)
- [Qdrant · Colecciones y alias](https://qdrant.tech/documentation/manage-data/collections/)
- [Qdrant · Instantáneas y recuperación](https://qdrant.tech/documentation/snapshots/)
