---
title: "2.12 Recuperación semántica y evaluación"
tags:
  - Big Data
  - BDA
  - RA2
---

# 2.12. Recuperación semántica y evaluación

<style>
/* Recursos del turno de Calidad. Estilos limitados a esta lección. */
.md-typeset .bda212{--marino:#202d3f;--vino:#910f21;--verde:#09665e;--gris:#4b5c72;--linea:#d5dde5;--fondo:#f2f5f8;--menta:#e5f5f2;--rosa:#fff0f2;color:var(--marino);background:#fff;border:1px solid var(--linea);border-radius:.55rem;margin:1.15em 0;overflow:hidden;font-size:.95em;line-height:1.43;box-shadow:0 2px 6px #20304009;font-variant-numeric:tabular-nums}
.bda212 .cab{display:flex;align-items:baseline;gap:.9em;padding:.75em 1em;color:white;background:var(--marino);font-weight:650}
.bda212 .cab span{flex:none;color:#ffddac;font-size:.84em;font-weight:700;letter-spacing:.08em}
.bda212 .pie,.bda212 .guia{background:var(--fondo);padding:.8em 1.1em;font-size:.92em;color:#314158}
.bda212 .guia{font-weight:600}
.bda212 .dos{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,14em),1fr));gap:.9em;padding:1em}
.bda212 .via{padding:.85em .95em;border-radius:.42em;background:var(--fondo)}
.bda212 .via b,.bda212 .tramo b{display:block;color:var(--vino);margin-bottom:.28em}
.bda212 .via:nth-child(2){background:var(--menta)}
.bda212 .via:nth-child(2) b,.bda212 .tramo b{color:var(--verde)}
.bda212 .via div{padding:.6em 0}
.bda212 .via div+div{border-top:1px solid #29334626}
.bda212 .via div+div::before{content:"↓  ";font-weight:bold;color:var(--gris)}
.bda212 .tramo{padding:.8em 1em;text-align:center;border-top:1px solid var(--linea)}
.bda212 .opinion{padding:.82em 1em;display:grid;grid-template-columns:1.4em minmax(0,1fr);gap:.35em;align-items:start;cursor:pointer}
.bda212 .opinion+.opinion,.bda212 .calculo+.calculo,.bda212 .puesto+.puesto{border-top:1px solid var(--linea)}
.bda212 input[type=checkbox]{appearance:auto;position:static;width:1.18em;height:1.18em;opacity:1;cursor:pointer;accent-color:var(--verde);margin:.16em 0 0;font:inherit;vertical-align:top}
.bda212 .opinion b{display:block;font-size:.9em;color:var(--gris);margin-bottom:.18em}
.bda212 .opinion:has(input:checked){background:#f1f8fe}
.bda212 .opinion:focus-within,.bda212 .corregir:focus-visible+label{outline:2px solid #2e5f8b;outline-offset:-3px}
.bda212 .justifica{display:none;margin-top:.45em;padding:.45em .7em;background:var(--menta);color:#07534c;border-left:3px solid var(--verde);font-size:.92em}
.bda212 .fuera{color:var(--vino);background:var(--rosa);border-color:var(--vino)}
.bda212 .corregir:checked~.muestra .justifica{display:block}
.bda212 input.corregir{margin:1em .45em 1em 1em}
.bda212 .corregir+label{display:inline-block;font-weight:650;cursor:pointer;padding:.92em .25em;max-width:calc(100% - 3.6em);vertical-align:top;color:var(--verde)}
.bda212 .muestra{border-top:1px solid var(--linea)}
.bda212 .puesto{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:.32em .7em;align-items:baseline;padding:.78em 1em}
.bda212 .puesto .cita{grid-column:2/4}
.bda212 .puesto .barra{grid-column:2/4;background:#e8eef3;height:.66em;border-radius:.17em}
.bda212 .barra i{width:var(--avance);height:100%;display:block;background:var(--verde);border-radius:inherit}
.bda212 .err .barra i{background:var(--vino)}
.bda212 .puesto .juicio{grid-column:2/4;color:var(--verde);font-size:.9em;font-weight:600}
.bda212 .err .juicio,.bda212 .err b{color:var(--vino)}
.bda212 .calculo{padding:1em}
.bda212 .banda{display:flex;gap:.48em;padding:.64em 0;align-items:stretch}
.bda212 .casilla{flex:1;min-width:0;text-align:center;padding:.59em .1em;color:#07534c;background:var(--menta);border-radius:.36em;border-bottom:.25em solid var(--verde);font-weight:650}
.bda212 .casilla span{display:block;font-size:.83em;font-weight:500;line-height:1.35;margin-top:.2em}
.bda212 .error{background:var(--rosa);border-color:var(--vino);color:var(--vino)}
.bda212 .pend{background:var(--fondo);border-color:var(--gris);color:#405269}
.bda212 .vacia{background:white;border:1px dashed #7b8b9b;color:var(--gris)}
.bda212 .resultado{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:.24em .6em}
.bda212 .resultado strong{font-size:1.13em;color:var(--verde)}
.bda212 .indice{padding:.8em 1em 0}
.bda212 .indice+.calculo{padding-top:.4em}
.bda212 .puntos{display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:.34em;margin:.45em 0}
.bda212 .puntos span{background:var(--fondo);padding:.54em .08em;font-weight:650;text-align:center;border-radius:.33em;color:var(--gris);border:1px solid var(--linea)}
.bda212 .puntos .acierto{background:var(--menta);color:var(--verde);border:2px solid var(--verde)}
.bda212 .puntos .fallo{background:var(--rosa);color:var(--vino);border:2px solid var(--vino)}
.bda212 .puntos .oculto{background:white;color:#6b798b;border:1px dashed #9daabb}
.bda212 .porcentajes{display:grid;grid-template-columns:auto minmax(0,1fr) 4.7em;align-items:center;gap:.42em .6em;padding:.5em 0}
.bda212 .porcentajes b{text-align:right}
.bda212 .porcentajes .barra{height:.95em;background:#edf1f6;border-radius:.16em}
.bda212 .porcentajes .cobertura i{background:#365479}
.bda212 .mini{display:block;font-size:.88em;color:var(--gris);margin-top:.45em}
@media(max-width:520px){.md-typeset .bda212{font-size:.94em}.bda212 .banda{gap:.3em}.bda212 .puesto,.bda212 .calculo,.bda212 .dos{padding:.74em}.bda212 .puesto{gap:.3em .44em}.bda212 .puesto .cita,.bda212 .puesto .barra,.bda212 .puesto .juicio{grid-column:1/4}.bda212 .casilla span{font-size:.78em}.bda212 .porcentajes{font-size:.93em}.bda212 .puntos{gap:.18em}.bda212 .opinion{padding:.8em}.bda212 .casilla{font-size:.94em}}
@media print{.md-typeset .bda212{box-shadow:none;print-color-adjust:exact}.bda212 .calculo,.bda212 .puesto,.bda212 .opinion{break-inside:avoid}.bda212 .justifica{display:block}}
</style>

Faltan diez minutos para la reunión de Calidad del grupo hotelero. La responsable abre la primera opinión que ha encontrado el buscador y os la lee en voz alta.

> «Vinimos a descansar y dormimos de maravilla.»

Levanta la vista. «Me alegro por la familia, pero yo quería saber **quién tuvo problemas para dormir**. Solo me da tiempo a leer tres opiniones. ¿Cuántas de esas tres me servirán? ¿Cuántas quejas se me escaparán?»

Son dos preguntas distintas. Para responder a la primera basta con revisar lo que hay sobre la mesa. Para la segunda necesitamos saber qué se ha quedado en el archivo.

!!! tip "El encargo de vuestro turno"
    Vais a elegir reseñas, comparar dos maneras de buscarlas y preparar una recomendación para Calidad.

    [Ir directamente a la práctica de Google Colab · Celdas 35–51](#practica-colab)

## Vídeo introductorio

Tened a mano papel y lápiz. Dibujaremos **tres plazas para las reseñas que leerá Calidad** y compararemos las fichas que llegan a la mesa con las quejas que había en el archivo. Después probaremos qué cambia al leer una opinión más, reformular la pregunta o limitar la reunión a Laredo. **Duración de 16 minutos y 8 segundos.**

<video controls playsinline preload="metadata" poster="../../assets/ut2/retrieval-evaluacion-portada.jpg" aria-label="Recuperación semántica y evaluación. Tres reseñas para la reunión de Calidad del grupo hotelero" style="width: 100%; max-width: 960px; height: auto; border-radius: 12px;">
  <source src="../../assets/ut2/retrieval-evaluacion.mp4" type="video/mp4">
  Tu navegador no permite reproducir este vídeo. Puedes descargarlo en el enlace siguiente.
</video>

Los subtítulos están visibles en la imagen. La transcripción incluye las marcas de tiempo de las 28 escenas.

[Descargar el vídeo](../assets/ut2/retrieval-evaluacion.mp4){target="_blank" rel="noopener"} · [Leer la transcripción](../assets/ut2/retrieval-evaluacion.txt){target="_blank" rel="noopener"} · [Descargar los subtítulos](../assets/ut2/retrieval-evaluacion.es.srt){target="_blank" rel="noopener"}

??? tip "Cuatro pausas para trabajar en clase"
    | Minuto | Antes de seguir, comentad en parejas |
    |---|---|
    | **05:39** | Escribid los ID del buscador en una fila y los de referencia en otra. Rodead las coincidencias. ¿Qué ficha sobra y cuáles faltan? |
    | **07:30** | Si las tres fichas son útiles, ¿hemos recuperado todas las quejas? Calculad la precisión y la cobertura por separado. |
    | **08:05** | La cuarta opinión habla del ruido durante el almuerzo. ¿Qué barra cambiará si añadimos esa lectura? |
    | **11:02** | La reunión pasa a ser solo de Laredo. ¿Qué ocurre con la tercera plaza si descartamos Comillas después de buscar? ¿Y si filtramos en la consulta? |

## ¿Qué significa recuperar una opinión?

Imaginad que tenemos las **24 opiniones** impresas en tarjetas. Cada una lleva un número, el hotel y lo que escribió el huésped. Si os piden la tarjeta 1, la localizáis por su identificador, el **ID**. Pero hoy os piden encontrar quejas sobre el descanso. Nadie os ha dado sus números.

**Recuperar información** (*retrieval*) consiste en localizar en una colección los documentos que podrían responder a una necesidad y devolverlos para que podamos examinarlos. Aquí cada documento es una opinión. Llamaremos **consulta** a la pregunta que escribimos en el buscador y **resultado** a cada ficha que nos devuelve.

<div class="bda212" role="group" aria-label="Dos formas de buscar en el mismo archivo">
<div class="cab"><span>01</span>Dos formas de buscar en el mismo archivo</div>
<div class="guia">Encargo de Calidad · Localizad problemas de descanso en los seis hoteles.</div>
<div class="dos">
<div class="via"><b>Por palabras · Literal</b><div>Elegimos la palabra «descansar».</div><div>Buscamos esas letras seguidas en cada reseña, sin distinguir mayúsculas.</div><div>«No pudimos pegar ojo» queda fuera porque esa palabra no aparece.</div></div>
<div class="via"><b>Por significado · Semántica</b><div>Escribimos la pregunta completa.</div><div>El modelo convierte la pregunta en una lista de números. Qdrant la compara con las listas de las reseñas.</div><div>«No pudimos pegar ojo» puede aparecer aunque utilice otras palabras.</div></div>
</div>
<div class="tramo"><b>En ambos casos, abrimos las fichas</b>Leemos qué pasó, en qué hotel y qué frase lo demuestra.</div>
<div class="pie">La búsqueda nos entrega textos que ya existían. Si después quisiéramos redactar un resumen con un modelo de lenguaje, tendríamos que darle las reseñas seleccionadas.</div>
</div>

Recordad la lista de 384 números de [2.10](embeddings.md). Es el *embedding* o vector del texto. Utilizamos el mismo modelo para la pregunta y las reseñas, así sus números se pueden comparar. En [2.11](qdrant.md) guardamos en **Qdrant** los vectores, los ID y los datos asociados, incluido el texto. MongoDB conserva los originales. Ahora basta con calcular el vector de la pregunta nueva.

El parecido entre dos textos nos da una pista. Para decidir si una opinión es **relevante** tenemos que preguntarnos si aporta la información que ha pedido Calidad. La familia que durmió de maravilla sería muy útil para una reunión sobre experiencias positivas. Hoy buscamos problemas.

## Antes de buscar, decidid qué cuenta como queja

Si solo leemos lo que nos entrega el buscador, ¿cómo vamos a descubrir que se ha dejado alguna queja? Para ponerlo a prueba, una pareja de clase hará de equipo de Calidad. Revisará las opiniones por su cuenta y preparará una lista con los ID que deberían encontrarse. Llamaremos a esa lista **referencia**.

Acordamos una regla para la pregunta «¿Qué huéspedes tuvieron problemas para descansar?». Incluiremos las opiniones que describan dificultad para dormir o un despertar involuntario. Puede haber pistas indirectas. Leed hasta el final, especialmente en la ficha 4.

<div class="bda212" role="group" aria-label="Preparad la lista de quejas por descanso">
<div class="cab"><span>02</span>Preparad la lista de quejas por descanso</div>
<div class="guia">Marcad las opiniones que llevaríais a la reunión. Después activad la casilla de corrección para contrastar cada decisión.</div>
<input class="corregir" type="checkbox" id="bda212-soluciones" aria-controls="bda212-revision"><label for="bda212-soluciones">Mostrar el criterio de Calidad</label>
<div class="muestra" id="bda212-revision">
<label class="opinion"><input type="checkbox" aria-label="Incluir la opinión 1 en el parte de descanso"><span><b>ID 1 · Laredo</b>«No pudimos pegar ojo en toda la noche.»<span class="justifica">Sí. «No pudimos pegar ojo» expresa que les costó dormir.</span></span></label>
<label class="opinion"><input type="checkbox" aria-label="Incluir la opinión 5 en el parte de descanso"><span><b>ID 5 · Laredo</b>«Vinimos a descansar y dormimos de maravilla.»<span class="justifica fuera">Fuera. La palabra «descansar» aparece en una experiencia satisfactoria.</span></span></label>
<label class="opinion"><input type="checkbox" aria-label="Incluir la opinión 6 en el parte de descanso"><span><b>ID 6 · Noja</b>«El ruido del comedor era molesto durante el almuerzo.»<span class="justifica fuera">Fuera. Sabemos que el ruido molestó durante el almuerzo. Desconocemos cómo durmieron.</span></span></label>
<label class="opinion"><input type="checkbox" aria-label="Incluir la opinión 2 en el parte de descanso"><span><b>ID 2 · Santander</b>«Las voces del pasillo nos despertaron tres veces de madrugada.»<span class="justifica">Sí. Las voces interrumpieron el sueño tres veces.</span></span></label>
<label class="opinion"><input type="checkbox" aria-label="Incluir la opinión 4 en el parte de descanso"><span><b>ID 4 · Laredo</b>«¡Qué maravilla de aislamiento! Oímos cada ronquido del vecino y amanecimos agotados.»<span class="justifica">Sí. El elogio es irónico. Oyeron los ronquidos y se levantaron agotados.</span></span></label>
<label class="opinion"><input type="checkbox" aria-label="Incluir la opinión 3 en el parte de descanso"><span><b>ID 3 · Comillas</b>«La música del bar de enfrente no me dejó dormir hasta las tres.»<span class="justifica">Sí. La música impidió dormir hasta las tres.</span></span></label>
</div>
<div class="pie">Las casillas son para practicar. Solo vosotros veis vuestra selección. Podéis volver a ocultar los comentarios y revisar la respuesta con otra pareja.</div>
</div>

??? example "Abrid el resto del archivo · Opiniones 7 a 24"
    Revisad si añadiríais alguna a la lista de descanso. Guardad estas fichas para los otros dos encargos de Calidad.

    | ID | Hotel | Opinión |
    |---|---|---|
    | 7 | Santander | Me pareció excesivo pagar treinta euros al día por dejar el coche. |
    | 8 | Noja | El parking nos salió carísimo para lo poco que lo usamos. |
    | 9 | Potes | Cobran demasiado por guardar la moto en el garaje. |
    | 10 | Comillas | El precio del aparcamiento me pareció un abuso. |
    | 11 | Santander | El precio del aparcamiento era muy razonable. |
    | 12 | Potes | Tuvimos que dar muchas vueltas para encontrar una plaza libre. |
    | 13 | Reinosa | Había pelos de otros huéspedes en el plato de ducha. |
    | 14 | Comillas | El lavabo tenía restos de pasta de dientes cuando llegamos. |
    | 15 | Noja | La limpieza del baño dejó mucho que desear. |
    | 16 | Potes | Encontramos moho en las juntas de la bañera. |
    | 17 | Laredo | El baño estaba impecable, hasta los grifos brillaban. |
    | 18 | Reinosa | En el baño tardaba mucho en salir el agua caliente. |
    | 19 | Santander | Había migas bajo la mesa del restaurante al llegar a desayunar. |
    | 20 | Comillas | La excursión en barco fue lo mejor de la estancia. |
    | 21 | Noja | La cena me pareció cara para el tamaño de las raciones. |
    | 22 | Potes | Nos prepararon un desayuno para llevar de ruta por la montaña. |
    | 23 | Reinosa | El autobús de la estación nos dejó en la puerta. |
    | 24 | Reinosa | La conexión a internet se cortaba en la segunda planta. |

??? success "Comprobad la referencia de descanso antes de seguir"
    De las 24 opiniones, las que cumplen el criterio son **1, 2, 3 y 4**. Son cuatro quejas en total. Podéis escribirlos en cualquier orden porque aún no estamos clasificando por parecido.

    Si discrepáis sobre la ironía de la opinión 4, subrayad las palabras que os han llevado a decidir. Acordad el criterio y conservadlo mientras comparáis los métodos.

Los ID de referencia se guardan aparte, en `CASOS`. El modelo recibe los textos y el buscador desconoce qué respuestas ha elegido la clase. Al final compararemos las dos listas, igual que cuando corregimos un ejercicio con una plantilla.

??? question "Si ya hemos leído las 24 opiniones, ¿para qué necesitamos un buscador?"
    Hoy estamos probando el buscador. Leemos una muestra pequeña para poder detectar sus errores. Cuando llegue el siguiente lote con miles de reseñas, la responsable tendrá que decidir en pocos minutos cuáles leer primero. La prueba de hoy le ayuda a decidir qué estrategia utilizar y qué podría pasar por alto.

## ¿Qué devuelve el buscador?

Llamamos **posición** al lugar que ocupa una reseña en la lista de resultados. La primera puede tener el ID 5 y la quinta, el ID 15. El número de la ficha se conserva aunque cambie su posición.

**K** es el número máximo de resultados que pedimos. Al decir *Top-K* nos referimos a las primeras K posiciones. Si Calidad puede leer tres opiniones, fijamos **K = 3** para ambos métodos.

### La búsqueda por una palabra

En el laboratorio recorremos los textos por orden de ID. Anotamos los que contienen `descansar` y nos detenemos al reunir tres o al agotar el archivo. Probadlo en las fichas de arriba.

<div class="bda212" role="group" aria-label="La bandeja de Calidad al buscar «descansar»">
<div class="cab"><span>03</span>La bandeja de Calidad al buscar «descansar»</div>
<div class="calculo"><b>Una coincidencia en las 24 opiniones</b>
<div class="banda">
<div class="casilla error">ID 5<span>Satisfecha</span></div>
<div class="casilla vacia">—<span>Vacía</span></div>
<div class="casilla vacia">—<span>Vacía</span></div>
</div>
<div>La única reseña que contiene esa palabra describe una estancia satisfactoria.</div></div>
<div class="pie">Tenemos una coincidencia literal, dos plazas sin cubrir y cero quejas. Si eligiéramos otras palabras, el resultado podría cambiar.</div>
</div>

### La búsqueda por significado

Esta vez escribimos la pregunta del laboratorio tal como la ha formulado Calidad. Qdrant devuelve primero los vectores más parecidos al de la consulta. La **puntuación** (*score*) es aquí la similitud del coseno que vimos en 2.10. Cuanto mayor es el valor, más se parecen los vectores según el modelo.

<div class="bda212" role="group" aria-label="¿Qué huéspedes tuvieron problemas para descansar?">
<div class="cab"><span>04</span>¿Qué huéspedes tuvieron problemas para descansar?</div>
<div class="guia">Los tres primeros resultados · 24 opiniones · Todos los hoteles</div>
<div class="puesto err"><span>1.ª</span><b>ID 5 · Laredo</b><b>0,4089</b>
<div class="barra" aria-hidden="true"><i style="--avance:40.89%"></i></div>
<div class="cita">«Vinimos a descansar y dormimos de maravilla.»</div><div class="juicio">Fuera · Expresa satisfacción.</div></div>
<div class="puesto"><span>2.ª</span><b>ID 3 · Comillas</b><b>0,3880</b>
<div class="barra" aria-hidden="true"><i style="--avance:38.80%"></i></div>
<div class="cita">«La música del bar de enfrente no me dejó dormir hasta las tres.»</div><div class="juicio">Acierto · Identifica qué le impidió dormir.</div></div>
<div class="puesto"><span>3.ª</span><b>ID 4 · Laredo</b><b>0,3842</b>
<div class="barra" aria-hidden="true"><i style="--avance:38.42%"></i></div>
<div class="cita">«¡Qué maravilla de aislamiento! Oímos cada ronquido del vecino y amanecimos agotados.»</div><div class="juicio">Acierto · Describe el efecto de los ronquidos.</div></div>
<div class="pie">La longitud de las barras representa la similitud de estos tres resultados positivos en una escala de 0 a 1. El texto bajo cada reseña indica la decisión de Calidad.</div>
</div>

**¿Por qué aparece la opinión 5 en primer lugar?** La pregunta y la reseña tratan del descanso. En esta búsqueda el modelo les ha asignado más parecido que a los otros textos. Al leer «de maravilla» entendemos que la experiencia fue buena. El valor **0,4089** mide parecido entre vectores. Interpretarlo como un 40,89 % de probabilidad de que haya una queja sería un error.

Si la responsable se detuviera en el primer resultado, se iría sin ninguna queja. Con dos lecturas más descubre la música de un bar en Comillas y los ronquidos de un vecino en Laredo.

## Dos preguntas para medir la calidad

Colocad sobre la mesa la lista del buscador, **5, 3 y 4**. Al lado, poned la referencia de Calidad, **1, 2, 3 y 4**. Rodead los números que aparecen en las dos listas. ¿Cuáles habéis rodeado?

- Los ID **3 y 4** son **aciertos**. Había que encontrarlos y los hemos encontrado.
- El ID **5** es un **falso positivo**. Ocupa una plaza aunque no cumple el encargo.
- Los ID **1 y 2** son **falsos negativos** u **omisiones**. Cumplen el encargo y se han quedado fuera de las tres primeras posiciones.

### Precisión y exhaustividad paso a paso

La responsable nos hace la primera pregunta. «De las tres plazas que os di, ¿cuántas habéis aprovechado?». Miramos las **tres plazas**. Dos contienen quejas. Esa proporción se llama **precisión en tres** o `Precision@3`.

Después pregunta «Y de todas las quejas que había, ¿cuántas me habéis traído?». Ahora miramos las **cuatro quejas de la referencia**. Hemos localizado dos. Esa proporción se llama **exhaustividad**, **cobertura** o `Recall@3`. En el vídeo del laboratorio oiréis «cobertura».

<div class="bda212" role="group" aria-label="Los mismos dos aciertos, vistos desde dos listas">
<div class="cab"><span>05</span>Los mismos dos aciertos, vistos desde dos listas</div>
<div class="calculo"><b>Precisión · Empezad por la bandeja de Calidad</b>
<div class="banda">
<div class="casilla error">ID 5<span>Sobra</span></div>
<div class="casilla">ID 3<span>Acierto</span></div>
<div class="casilla">ID 4<span>Acierto</span></div>
</div>
<div class="resultado"><span>2 aciertos entre 3 plazas</span><strong>2 ÷ 3 ≈ 66,7 %</strong></div></div>
<div class="calculo"><b>Cobertura · Empezad por las quejas del archivo</b>
<div class="banda">
<div class="casilla pend">ID 1<span>Falta</span></div>
<div class="casilla pend">ID 2<span>Falta</span></div>
<div class="casilla">ID 3<span>Acierto</span></div>
<div class="casilla">ID 4<span>Acierto</span></div>
</div>
<div class="resultado"><span>2 encontradas de 4 quejas</span><strong>2 ÷ 4 = 50 %</strong></div></div>
<div class="pie">Los ID 3 y 4 se repiten en verde. Arriba se ve qué ha ocupado una plaza sin servir. Abajo se ve qué falta por encontrar.</div>
</div>

En las dos divisiones, el número de arriba, o **numerador**, cuenta los mismos aciertos. Lo que cambia es el número por el que dividimos, el **denominador**.

| Para calcular… | Dividid los aciertos entre… | Si os da un valor bajo, revisad… |
|---|---|---|
| Precisión `P@K` | Las K plazas reservadas | Qué resultados sobran o qué plazas quedaron vacías. |
| Cobertura `R@K` | Todas las reseñas relevantes para ese encargo | Qué quejas siguen fuera de la lista. |

En estas medidas, la arroba indica el límite de lectura. En `R@3`, el 3 nos indica **hasta dónde miramos** para contar aciertos. El divisor sigue siendo el total de quejas relevantes. Cada ID cuenta una sola vez.

??? question "Si acertamos las tres, ¿podemos recuperar el 100 % de las quejas?"
    Con tres aciertos la precisión llega al 100 %. Como hay cuatro quejas, la cobertura máxima es 3 ÷ 4 = **75 %**. Para recuperar las cuatro necesitamos al menos cuatro plazas y que las cuatro quejas aparezcan en ellas.

    Si Calidad quiere investigar todas las incidencias, sigue quedando trabajo por hacer incluso con una primera página perfecta.

## ¿Ayuda leer más o preguntar de otra manera?

Podemos cambiar dos cosas. En la primera prueba dejaremos la pregunta tal cual y ampliaremos el tiempo de lectura. En la segunda volveremos a tres plazas y cambiaremos solo las palabras de la consulta. Así sabremos a qué se debe cada diferencia.

### Prueba 1. Ampliad el número de lecturas

Partimos de «¿Qué huéspedes tuvieron problemas para descansar?». Antes de abrir la cuarta plaza, intentad predecir qué pasará si la siguiente opinión habla del ruido durante el almuerzo. Usad las pestañas para comparar distintos cortes de **la misma lista ordenada**.

=== "Solo leo la primera"

    <div class="bda212" role="group" aria-label="0 aciertos en 1 posición">
    <div class="cab"><span>K = 1</span>0 aciertos en 1 posición</div>
    <div class="calculo"><b>Orden de lectura · ID de las opiniones</b>
    <div class="puntos"><span class="fallo">5</span></div>
    <span class="mini">Ninguna queja recuperada. Faltan los ID 1, 2, 3, 4.</span>
    <div class="porcentajes">
    <span>P@1 · 0/1</span><div class="barra" aria-hidden="true"><i style="--avance:0.0000%"></i></div><b>0 %</b>
    <span>R@1 · 0/4</span><div class="barra cobertura" aria-hidden="true"><i style="--avance:0.0000%"></i></div><b>0 %</b>
    </div></div>
    <div class="pie">Calidad recibe una felicitación. Las cuatro quejas siguen fuera.</div>
    </div>

=== "Leo tres"

    <div class="bda212" role="group" aria-label="2 aciertos en 3 posiciones">
    <div class="cab"><span>K = 3</span>2 aciertos en 3 posiciones</div>
    <div class="calculo"><b>Orden de lectura · ID de las opiniones</b>
    <div class="puntos"><span class="fallo">5</span><span class="acierto">3</span><span class="acierto">4</span></div>
    <span class="mini">Aciertos en verde · ID 3, 4. Faltan los ID 1, 2.</span>
    <div class="porcentajes">
    <span>P@3 · 2/3</span><div class="barra" aria-hidden="true"><i style="--avance:66.6667%"></i></div><b>66,7 %</b>
    <span>R@3 · 2/4</span><div class="barra cobertura" aria-hidden="true"><i style="--avance:50.0000%"></i></div><b>50 %</b>
    </div></div>
    <div class="pie">Al llegar a los puestos segundo y tercero encontramos dos quejas.</div>
    </div>

=== "Leo cuatro"

    <div class="bda212" role="group" aria-label="2 aciertos en 4 posiciones">
    <div class="cab"><span>K = 4</span>2 aciertos en 4 posiciones</div>
    <div class="calculo"><b>Orden de lectura · ID de las opiniones</b>
    <div class="puntos"><span class="fallo">5</span><span class="acierto">3</span><span class="acierto">4</span><span class="fallo">6</span></div>
    <span class="mini">Aciertos en verde · ID 3, 4. Faltan los ID 1, 2.</span>
    <div class="porcentajes">
    <span>P@4 · 2/4</span><div class="barra" aria-hidden="true"><i style="--avance:50.0000%"></i></div><b>50 %</b>
    <span>R@4 · 2/4</span><div class="barra cobertura" aria-hidden="true"><i style="--avance:50.0000%"></i></div><b>50 %</b>
    </div></div>
    <div class="pie">El ruido del comedor durante el almuerzo ocupa la nueva plaza. Siguen faltando las mismas dos quejas y hemos dedicado más tiempo a leer.</div>
    </div>

=== "Leo ocho"

    <div class="bda212" role="group" aria-label="3 aciertos en 8 posiciones">
    <div class="cab"><span>K = 8</span>3 aciertos en 8 posiciones</div>
    <div class="calculo"><b>Orden de lectura · ID de las opiniones</b>
    <div class="puntos"><span class="fallo">5</span><span class="acierto">3</span><span class="acierto">4</span><span class="fallo">6</span><span class="fallo">15</span><span class="fallo">19</span><span class="fallo">18</span><span class="acierto">1</span></div>
    <span class="mini">Aciertos en verde · ID 3, 4, 1. Falta el ID 2.</span>
    <div class="porcentajes">
    <span>P@8 · 3/8</span><div class="barra" aria-hidden="true"><i style="--avance:37.5000%"></i></div><b>37,5 %</b>
    <span>R@8 · 3/4</span><div class="barra cobertura" aria-hidden="true"><i style="--avance:75.0000%"></i></div><b>75 %</b>
    </div></div>
    <div class="pie">En el octavo lugar aparece por fin el ID 1. El ID 2 sigue fuera, en el puesto 14. Tenemos más quejas, aunque una proporción menor de lo leído resulta útil.</div>
    </div>

Al avanzar por esa lista conservamos todos los aciertos anteriores. La cobertura puede subir o quedarse igual. En cambio, la precisión puede bajar si dedicamos más plazas a opiniones que no sirven. El paso de tres a cuatro lecturas es un ejemplo.

### Prueba 2. Volved a las tres plazas

En [2.11](qdrant.md#cambiad-el-filtro-y-despues-la-pregunta) utilizamos otra forma de preguntar por el descanso. Vamos a recuperarla. Mantenemos las 24 opiniones, el mismo modelo, las tres plazas y la referencia **1, 2, 3 y 4**.

<div class="bda212" role="group" aria-label="¿Qué cambia al reformular la consulta?">
<div class="cab"><span>06</span>¿Qué cambia al reformular la consulta?</div>
<div class="calculo"><b>¿Qué huéspedes tuvieron problemas para descansar?</b>
<div class="banda">
<div class="casilla error">ID 5<span>Sobra</span></div>
<div class="casilla">ID 3<span>Acierto</span></div>
<div class="casilla">ID 4<span>Acierto</span></div>
</div>
<div class="porcentajes">
<span>P@3 · 2/3</span><div class="barra" aria-hidden="true"><i style="--avance:66.6667%"></i></div><b>66,7 %</b>
<span>R@3 · 2/4</span><div class="barra cobertura" aria-hidden="true"><i style="--avance:50.0000%"></i></div><b>50 %</b>
</div><div class="mini">Quedan fuera las quejas 1 y 2.</div></div>
<div class="calculo"><b>¿Quién no pudo dormir por la noche?</b>
<div class="banda">
<div class="casilla">ID 1<span>Acierto</span></div>
<div class="casilla">ID 3<span>Acierto</span></div>
<div class="casilla">ID 4<span>Acierto</span></div>
</div>
<div class="porcentajes">
<span>P@3 · 3/3</span><div class="barra" aria-hidden="true"><i style="--avance:100.0000%"></i></div><b>100 %</b>
<span>R@3 · 3/4</span><div class="barra cobertura" aria-hidden="true"><i style="--avance:75.0000%"></i></div><b>75 %</b>
</div><div class="mini">Entra la opinión 1, sale la 5 y siguen dentro la 3 y la 4. Falta la 2.</div></div>
<div class="pie">En ambos casos pedimos tres lecturas. El modelo calcula un nuevo vector para la segunda pregunta y el orden cambia.</div>
</div>

¿Os acordáis de la familia que no pudo pegar ojo? Con la primera redacción su opinión ocupa el puesto **8 de 24**. Con la segunda pasa al **primero**. En [2.10](embeddings.md) figuraba quinta con la primera pregunta porque allí solo comparábamos **seis** reseñas. Cuando entran más candidatas, puede cambiar el puesto aunque la puntuación siga siendo 0,3081.

La segunda pregunta aprovecha mejor los diez minutos de esta reunión. Aun así, al equipo de Santander le interesa que se conozca la opinión 2, la de los despertares por las voces del pasillo. Decid cómo avisaríais de esa limitación antes de entregar el parte.

??? question "¿Daría igual recibir primero una felicitación o una queja?"
    Si intercambiamos las posiciones de los ID 5 y 3 en la primera lista, siguen dentro los mismos tres ID. Por tanto, `P@3` y `R@3` se mantienen. Pero si la responsable solo llega a leer la primera ficha, en un caso recibe una felicitación y en el otro una queja. En ese escenario conviene mirar también `P@1`.

## La reunión pasa a ser solo de Laredo

Llama la directora de Laredo. También tiene tres plazas, pero solo le interesan las incidencias de su hotel. Volved a la pregunta inicial «¿Qué huéspedes tuvieron problemas para descansar?» y mantened esa redacción en las dos pruebas.

En el archivo hay cuatro opiniones de Laredo, **1, 4, 5 y 17**. La 5 celebra lo bien que durmieron y la 17 habla de un baño impecable. Por tanto, la **referencia local** de descanso se reduce a **1 y 4**. Esa es la lista que debemos usar en las dos comparaciones.

<div class="bda212" role="group" aria-label="¿En qué momento elegimos el hotel?">
<div class="cab"><span>07</span>¿En qué momento elegimos el hotel?</div>
<div class="calculo"><b>A · Pedimos tres resultados del grupo y después descartamos</b>
<div class="mini">Recibimos 5, 3 y 4. El ID 3 es de Comillas. Al retirarlo nadie ocupa la plaza libre.</div>
<div class="banda">
<div class="casilla error">ID 5<span>Satisfecha</span></div>
<div class="casilla">ID 4<span>Queja</span></div>
<div class="casilla vacia">—<span>Vacía</span></div>
</div>
<div class="porcentajes">
<span>P@3 · 1/3</span><div class="barra" aria-hidden="true"><i style="--avance:33.3333%"></i></div><b>33,3 %</b>
<span>R@3 · 1/2</span><div class="barra cobertura" aria-hidden="true"><i style="--avance:50.0000%"></i></div><b>50 %</b>
</div><div>Encontramos la queja de los ronquidos. Falta la del ID 1.</div></div>
<div class="calculo"><b>B · Pedimos a Qdrant tres resultados del hotel de Laredo</b>
<div class="mini">Las cuatro candidatas del hotel compiten por las tres plazas. El ID 1 ocupa la tercera.</div>
<div class="banda">
<div class="casilla error">ID 5<span>Satisfecha</span></div>
<div class="casilla">ID 4<span>Queja</span></div>
<div class="casilla">ID 1<span>Queja</span></div>
</div>
<div class="porcentajes">
<span>P@3 · 2/3</span><div class="barra" aria-hidden="true"><i style="--avance:66.6667%"></i></div><b>66,7 %</b>
<span>R@3 · 2/2</span><div class="barra cobertura" aria-hidden="true"><i style="--avance:100.0000%"></i></div><b>100 %</b>
</div><div>Recuperamos las dos quejas locales, aunque la primera ficha sigue siendo una felicitación.</div></div>
<div class="pie">En las dos pruebas hay tres plazas y dos quejas locales. La condición «hotel = Laredo» se aplica al campo hotel. El huésped puede omitir el nombre del hotel en su texto.</div>
</div>

**¿Por qué puede ser del 100 % la cobertura con una precisión del 66,7 %?** Porque han llegado todas las quejas del hotel y, además, ha llegado una opinión que sobra. Localizar todo lo que buscábamos y aprovechar todas las plazas son objetivos diferentes.

??? question "Y si nos preguntan por el precio del aparcamiento en Laredo, ¿qué ponemos en el parte?"
    Al final de 2.11 aparecieron los ID 4, 1 y 5. Ninguno describe una queja por el precio. Al revisar las cuatro reseñas del hotel comprobamos que tampoco la 17 trata ese problema.

    Hay **cero aciertos** en tres plazas y la precisión es 0 %. La referencia está vacía. Para calcular la cobertura tendríamos que dividir 0 entre 0, así que anotamos **«no aplicable»**. En este laboratorio, `metricas` rechaza una referencia vacía.

    Para Dirección escribiríamos «En las cuatro opiniones revisadas de Laredo no consta ninguna queja por el precio del aparcamiento». Las cuatro opiniones no permiten afirmar que nadie se haya quejado nunca.

## Vuestro turno en recepción

Ahora llegan dos encargos. Volved al [archivo de opiniones](#antes-de-buscar-decidid-que-cuenta-como-queja) y anotad qué ID incluiríais en cada reunión. Recordad que dar vueltas por falta de plazas es distinto de pagar demasiado, y que un baño puede estar limpio aunque tarde en salir agua caliente.

Comparad cada lista con las tres plazas de las fichas. Para cada método, calculad a mano los aciertos, la precisión y la cobertura antes de desplegar la solución.

=== "Aparcamiento"

    <div class="bda212" role="group" aria-label="¿Quién se quejó del precio del aparcamiento?">
    <div class="cab"><span>08</span>¿Quién se quejó del precio del aparcamiento?</div>
    <div class="guia">Cuenta como queja · Un coste excesivo por estacionar un vehículo.</div>
    <div class="calculo"><b>Literal · «aparcamiento»</b>
    <div class="banda">
    <div class="casilla">ID 10<span>Queja</span></div>
    <div class="casilla error">ID 11<span>Elogio</span></div>
    <div class="casilla vacia">—<span>Vacía</span></div>
    </div>
    </div>
    <div class="calculo"><b>Semántica · Pregunta completa</b>
    <div class="banda">
    <div class="casilla">ID 10<span>Queja</span></div>
    <div class="casilla">ID 8<span>Queja</span></div>
    <div class="casilla error">ID 11<span>Elogio</span></div>
    </div>
    </div>
    <div class="pie">La 8 utiliza «parking» y «carísimo». La 11 considera el precio razonable. ¿Qué tienen en común la 7 y la 9 que las hace relevantes aunque ninguna use «aparcamiento»?</div>
    </div>

=== "Baño"

    <div class="bda212" role="group" aria-label="¿En qué estancias hubo problemas de limpieza en el baño?">
    <div class="cab"><span>09</span>¿En qué estancias hubo problemas de limpieza en el baño?</div>
    <div class="guia">Cuenta como queja · Suciedad o falta de higiene en el baño.</div>
    <div class="calculo"><b>Literal · «limpieza»</b>
    <div class="banda">
    <div class="casilla">ID 15<span>Queja</span></div>
    <div class="casilla vacia">—<span>Vacía</span></div>
    <div class="casilla vacia">—<span>Vacía</span></div>
    </div>
    </div>
    <div class="calculo"><b>Semántica · Pregunta completa</b>
    <div class="banda">
    <div class="casilla">ID 15<span>Queja</span></div>
    <div class="casilla">ID 16<span>Queja</span></div>
    <div class="casilla">ID 14<span>Queja</span></div>
    </div>
    </div>
    <div class="pie">El ID 13 describe pelos en el plato de ducha. Está en cuarto lugar. ¿Qué ganaríamos si Calidad pudiera leer una opinión más?</div>
    </div>

??? success "Comprobad los seis resultados del grupo hotelero"
    Las quejas sobre el precio del aparcamiento son **7, 8, 9 y 10**. En las opiniones 10 y 8, las primeras de la búsqueda semántica, los clientes consideran excesivo el precio. También se quejan quienes pagan treinta euros al día por el coche y quienes guardan la moto en el garaje.

    Las de higiene del baño son **13, 14, 15 y 16**. La opinión 18 menciona el baño, pero solo habla de la espera para tener agua caliente. Con cuatro lecturas, la búsqueda semántica de limpieza incluye también la 13 y recupera las cuatro quejas.

    | Encargo | Método | ID en orden | Aciertos | P@3 | R@3 |
    |---|---|---|---:|---:|---:|
    | Descanso | Literal | 5, —, — | 0 | 0 % | 0 % |
    | Descanso | Semántica | 5, 3, 4 | 2 | 66,7 % | 50 % |
    | Aparcamiento | Literal | 10, 11, — | 1 | 33,3 % | 25 % |
    | Aparcamiento | Semántica | 10, 8, 11 | 2 | 66,7 % | 50 % |
    | Baño | Literal | 15, —, — | 1 | 33,3 % | 25 % |
    | Baño | Semántica | 15, 16, 14 | 3 | 100 % | 75 % |

    El guion representa una plaza vacía. La pregunta de descanso de esta tabla es la primera, la que contiene «descansar». Los ID y las métricas corresponden a una [ejecución del laboratorio en Docker](https://github.com/iesataulfoargentasor/bda-laboratorios/actions/runs/50904827382/job/157134209987).

??? question "Si «limpieza» devuelve una sola reseña y es buena, ¿por qué la precisión en tres es del 33,3 %?"
    Porque en este laboratorio reservamos **tres plazas fijas**. Tenemos un acierto y dos plazas vacías. La cuenta es 1 ÷ 3. Si nos preguntaran qué proporción de las opiniones **efectivamente devueltas** ha servido, responderíamos 1 ÷ 1 = 100 %. Para entender el informe, necesitamos saber qué se ha contado.

    El buscador literal sigue siendo útil si la responsable quiere encontrar exactamente quién escribió «limpieza». En ese nuevo encargo tendríamos que revisar la regla de relevancia.

## Ahora os toca practicar en Google Colab { #practica-colab }

!!! example "Elegid qué tres reseñas llevar a Calidad · Celdas 35–51"
    En **2.12** compararéis la búsqueda literal y la semántica. Cambiad la pregunta, el hotel y el número de plazas de lectura. Guardad los resultados en un CSV y justificad vuestra recomendación a Calidad.

**1. Retomad vuestra copia de la UT2**

[Abrir en Colab](https://colab.research.google.com/github/iesataulfoargentasor/bda_2026_2027/blob/main/docs/ut2/UT2_Buscador_hotelero.ipynb){ .md-button .md-button--primary target="_blank" rel="noopener" } [Descargar el cuaderno](UT2_Buscador_hotelero.ipynb){ .md-button download="UT2_Buscador_hotelero.ipynb" }

Si ya tenéis una copia en Drive, abridla desde allí. El botón abre el original. Usad CPU con Internet y Qdrant en memoria, sin Docker.

**2. Seguid la explicación y ejecutad las celdas 35–51 en orden.** Podéis repetir cualquier explicación desde el índice. Si acabáis de iniciar una sesión, ejecutad también las celdas anteriores para recuperar los datos en memoria.

### Vídeo del cuaderno de Google Colab

**Buscador hotelero · 21:57**. La reproducción comienza en **14:17** (celda 35). Mediréis la precisión y la cobertura del buscador. El formulario de consultas empieza en **19:04**.

<video controls playsinline preload="none" poster="../UT2_Colab.jpg" aria-label="Cuaderno de Google Colab de la UT2. Buscador hotelero, celda a celda" style="width: 100%; max-width: 960px; height: auto; aspect-ratio: 16/9; border-radius: 12px;">
  <source src="../UT2_Colab.mp4#t=856.583" type="video/mp4">
  <a href="../UT2_Colab.mp4#t=856.583">Abrir el vídeo del cuaderno</a>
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
<details><summary>2.11 · Almacenamiento en Qdrant · Celdas 20–34</summary>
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
<details open><summary>2.12 · Recuperación y evaluación · Celdas 35–45</summary>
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

En el formulario de la celda 46, probad primero con tres plazas y después con cinco. Mantened la pregunta y el hotel. Guardad ambos resultados y anotad si las dos nuevas lecturas aportan alguna queja que faltaba.

### Autoevaluación

Imaginad que hay cuatro quejas relevantes. Las tres primeras fichas son quejas y las dos siguientes no lo son. ¿Qué cambia al pasar de tres a cinco lecturas?

??? success "Comprobad vuestra respuesta"
    La precisión baja del 100 % (3 de 3) al 60 % (3 de 5). La exhaustividad sigue en el 75 % (3 de 4). Leéis dos fichas más y aún falta la misma queja. Probad a reformular la pregunta y comparad el resultado con tres plazas.

## Comprobadlo en el laboratorio

A partir de aquí trabajaréis en el laboratorio con Docker. Este entorno es independiente de la sesión de Colab.

!!! tip "Laboratorio del grupo hotelero · UT2"
    [Abrir la práctica y el vídeo de 2.12](https://iesataulfoargentasor.github.io/bda-laboratorios/retrieval/) · [Preparar el equipo](https://iesataulfoargentasor.github.io/bda-laboratorios/empezar/)

    Guardad el trabajo anterior. Seguid la guía para iniciar el perfil `ut2-retrieval` y abrir `bda-retrieval.ipynb` en JupyterLab. El cuaderno ya contiene la práctica principal. Si queréis obtener también las cifras de los gráficos de esta página, ejecutad las siguientes celdas **en orden** en un cuaderno nuevo del mismo servicio `vectores`.

### 1. Comprobad el archivo de partida

`Laboratorio` reúne las operaciones de MongoDB y Qdrant que ya conocéis. `preparar()` carga las opiniones iniciales que faltan y sincroniza los puntos. Conserva los textos que ya se habían editado. Por eso comparamos también los documentos con la muestra original antes de utilizar sus etiquetas.

```python
from datos_opiniones import base, CASOS
from motor_vectorial import Laboratorio, metricas, TERMINOS, MODELO, REVISION

lab = Laboratorio()
lab.preparar()
datos = lab.origen()
originales = {d["id"]: d for d in base()}

assert datos == originales, "Revisad la muestra de partida antes de evaluar."
assert not any(lab.auditar().values()), "Revisad la sincronización del índice."
print(len(datos), "opiniones", MODELO, REVISION)
for i, d in datos.items():
    print(i, d["hotel"], d["texto"])
```

Deben aparecer **24 opiniones**. Si falla una comprobación, deteneos y revisad la colección con el profesor antes de continuar. Contar 24 fichas por sí solo no garantiza que contengan los mismos textos.

### 2. Leed la primera lista de resultados

`CASOS[0]` es el primer encargo de Calidad. Enviamos a `buscar` su pregunta y el límite de tres. La función convierte la pregunta en un vector y pide a Qdrant los puntos más parecidos. `p.id` identifica la reseña, `p.score` es su similitud y `p.payload` contiene los datos que permiten interpretarla.

```python
caso = CASOS[0]
pregunta = caso["consulta"]
k = 3
print(pregunta)

literales = [i for i in sorted(datos)
             if TERMINOS[0] in datos[i]["texto"].casefold()][:k]
print("Con la palabra", TERMINOS[0], literales)

puntos = lab.buscar(pregunta, k=k)
for puesto, p in enumerate(puntos, start=1):
    print(puesto, "ID", p.id, round(p.score, 4),
          p.payload["hotel"], p.payload["texto"])
```

Comparad la salida con el [gráfico de similitud](#la-busqueda-por-significado). Al leer el primer número de cada línea recordad que `enumerate` numera los puestos. El número que sigue a «ID» es el que necesitamos para corregir. Puede haber pequeñas diferencias en los últimos decimales según el equipo.

### 3. Corregid la búsqueda y comparad las seis filas

En Python, un **conjunto** (`set`) permite comparar los ID sin contarlos dos veces. El símbolo `&` conserva los que están en ambas listas. Con `-` nos quedamos con los que están en la primera y faltan en la segunda.

```python
ids = [p.id for p in puntos]
referencia = set(caso["relevantes"])
recuperados = set(ids)
aciertos = recuperados & referencia

print("En orden", ids)
print("Aciertos", sorted(aciertos))
print("Sobran", sorted(recuperados - referencia))
print("Faltan", sorted(referencia - recuperados))
print("Precisión", f"{len(aciertos) / k:.1%}")
print("Cobertura", f"{len(aciertos) / len(referencia):.1%}")
```

Acabáis de hacer a mano lo que calcula `metricas`. La función `lab.evaluar()` repite las tres consultas con los dos métodos. El cuaderno llama `vectorial` a la búsqueda semántica. En sus columnas `P@k` y `R@k`, k vale tres.

```python
for fila in lab.evaluar():
    print(fila["consulta"], fila["metodo"], fila["ids"],
          f"P@3={fila['P@k']:.1%}", f"R@3={fila['R@k']:.1%}")
```

Si veis `0.67` en el cuaderno y **66,7 %** en el gráfico, ambos valores proceden de 2 ÷ 3. El primero se ha redondeado a dos decimales. Para obtener el porcentaje con más precisión, utilizad el cociente original y redondead al final.

### 4. Cambiad una sola cosa en cada prueba

Esta función imprime los ID en orden, sus puntuaciones y las dos medidas. Si en un hotel no hay quejas de referencia, evita la división entre cero y lo indica en la salida.

```python
def mostrar(lista, relevantes, plazas):
    orden = [p.id for p in lista[:plazas]]
    print("Resultados", [(p.id, round(p.score, 4)) for p in lista[:plazas]])
    if not relevantes:
        print("Precisión 0 % · Cobertura no aplicable")
        return
    m = metricas(orden, relevantes, k=plazas)
    print(f"P@{plazas}={m['P@k']:.1%}", f"R@{plazas}={m['R@k']:.1%}")

ocho = lab.buscar(pregunta, k=8)
for plazas in (1, 3, 4, 8):
    mostrar(ocho, referencia, plazas)

otra_pregunta = "¿Quién no pudo dormir por la noche?"
mostrar(lab.buscar(otra_pregunta, k=3), referencia, 3)
```

Para comparar las lecturas, pedimos ocho resultados una sola vez. `lista[:plazas]` toma los primeros de esa lista hasta el límite elegido. Al final volvemos a consultar con la otra redacción. ¿En qué momento aparece el ID 1 en cada caso?

### 5. Haced la comprobación de Laredo

Volved a utilizar `puntos`, los tres resultados globales de la pregunta original. Fijaos en que en el segundo recorrido enviamos el hotel dentro de la búsqueda. La función `lab.buscar` prepara el filtro sobre el campo `hotel` que vimos en 2.11.

```python
hotel = "Laredo"
del_hotel = {i for i, d in datos.items() if d["hotel"] == hotel}
locales = referencia & del_hotel
print("Quejas de descanso en Laredo", sorted(locales))

despues = [p for p in puntos if p.payload["hotel"] == hotel]
dentro = lab.buscar(pregunta, k=3, hotel=hotel)
print("Descartar después")
mostrar(despues, locales, 3)
print("Filtrar dentro de la consulta")
mostrar(dentro, locales, 3)

parking = CASOS[1]
quejas_parking = set(parking["relevantes"]) & del_hotel
print("Aparcamiento en Laredo")
mostrar(lab.buscar(parking["consulta"], k=3, hotel=hotel), quejas_parking, 3)
```

En la primera salida de descanso deben quedar dos ID. En la segunda, tres. Justificad con las reseñas por qué la cobertura mejora y explicad por qué en aparcamiento la cobertura se queda sin valor.

## Qué entregar a Calidad

Preparad una tabla con las **seis filas** de la comparación. Guardad la pregunta exacta, el método, el filtro si lo hay, los ID en orden, los aciertos, la precisión y la cobertura. Conservad las puntuaciones de similitud de las consultas vectoriales que habéis inspeccionado y una frase que justifique un acierto o una omisión. Anotad el tamaño de la muestra, la fecha, el modelo y su revisión.

!!! example "Así podría empezar vuestro parte"
    Para la reunión de hoy recomendamos preguntar «¿Quién no pudo dormir por la noche?». En las 24 opiniones analizadas, las tres primeras fichas describen problemas de descanso. Falta la queja de Santander por las voces del pasillo. Si queremos investigar las cuatro incidencias, conviene incluir también la opinión 2.

    Para la reunión de Laredo aplicaremos el filtro de hotel al realizar la consulta. Así recuperaremos la queja de la familia que no pudo pegar ojo.

**¿Cambiaríais el buscador de todos los hoteles con estos datos?** Solo hemos probado tres encargos, una palabra literal por encargo y una muestra pequeña de opiniones ficticias. Antes de decidir, repetid la comparación con nuevas preguntas, distintos hoteles y otras formas de expresarse. Acordad las respuestas de referencia antes de ver los resultados. Como utilizamos estas 24 opiniones para mejorar la pregunta, conviene comprobar en un lote distinto si la nueva redacción sigue ayudando.

- **[RA2, criterio d](ra2.md)**. Explicad cómo habéis reutilizado las mismas reseñas para investigar tres problemas sin tener que clasificar cada documento de MongoDB por temas.
- **[RA2, criterio a](ra2.md)**. Relacionad el almacenamiento de los vectores de [2.11](qdrant.md) con el tiempo de consulta. La [ampliación del laboratorio](https://iesataulfoargentasor.github.io/bda-laboratorios/retrieval/#6-opcional-compara-la-latencia-con-3000-opiniones) permite comparar la mediana de cinco consultas con 24 y 3.000 opiniones. La medición empieza con la pregunta ya convertida en vector. Para las 3.000 opiniones faltan juicios de relevancia, así que reservad esa muestra para medir tiempos.

**Siguiente turno** · En la copia de trabajo de Laredo se corrige la opinión 1. Ahora dice «Dormimos de maravilla, pero el aparcamiento nos salió carísimo». ¿Cómo sabríais si el buscador sigue utilizando el texto antiguo? En [3.7 · Integridad y recuperación del índice vectorial](../ut3/integridad-vectorial.md) investigaréis esa incidencia.

## Fuentes de consulta

- [Stanford · Precisión y exhaustividad en la recuperación de información](https://www-nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html)
- [Stanford · Evaluación de listas ordenadas de resultados](https://www-nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-ranked-retrieval-results-1.html)
- [Qdrant · Búsqueda por similitud](https://qdrant.tech/documentation/search/search/)
- [Qdrant · Condiciones y filtros](https://qdrant.tech/documentation/search/filtering/)
- [Opiniones y criterios de referencia del laboratorio](https://github.com/iesataulfoargentasor/bda-laboratorios/blob/main/practicas/datos_opiniones.py) · [Código de búsqueda y evaluación](https://github.com/iesataulfoargentasor/bda-laboratorios/blob/main/practicas/motor_vectorial.py)
