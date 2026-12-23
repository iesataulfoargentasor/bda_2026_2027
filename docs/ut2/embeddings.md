---
title: "2.10 Embeddings y similitud semántica"
tags:
  - Big Data
  - BDA
  - RA2
---

# 2.10. Embeddings y similitud semántica

<style>
/* Recursos del caso de Laredo. Mantienen su propio contraste en los dos temas. */
.md-typeset .bda210{--vino:#910f21;--tinta:#202d3f;--verde:#09665e;--gris:#516075;--linea:#d5dde5;color:var(--tinta);background:#fff;border:1px solid var(--linea);border-radius:.55rem;margin:1.15em 0;overflow:hidden;font-size:.95em;line-height:1.43;box-shadow:0 2px 6px #20304009;font-variant-numeric:tabular-nums}
.bda210 .cab{padding:.75em 1em;color:white;background:#202d3f;font-weight:650;letter-spacing:.01em}
.bda210 .cab span{display:inline-block;margin-right:.65em;color:#ffddac;font-size:.84em;font-weight:700;letter-spacing:.08em}
.bda210 .pie{padding:.8em 1.1em;background:#f2f5f8;font-size:.91em;color:#314158}
.bda210 .dos{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,14em),1fr));gap:.9em;padding:1em}
.bda210 .opinion{display:flex;flex-direction:column;background:#fff9f5;padding:1em;border-left:4px solid var(--vino);border-radius:0 .45em .45em 0}
.bda210 .opinion:nth-child(2){background:#eff8f6;border-color:var(--verde)}
.bda210 .opinion b,.bda210 .paso b,.bda210 .item b{font-size:.87em;color:var(--vino);letter-spacing:.025em}
.bda210 .opinion:nth-child(2) b,.bda210 .item:nth-child(2) b{color:var(--verde)}
.bda210 .cita{font-size:1.13em;line-height:1.45;margin:.45em 0 .25em;font-weight:500}
.bda210 .pares{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;padding:1.15em .4em;gap:.45em}
.bda210 .pos{flex:0 1 36%;min-width:5.7em;font-weight:600;text-align:center;padding:.5em .2em;background:#fceff1;border-radius:.42em;color:var(--vino)}
.bda210 .pos:nth-of-type(2){background:#e5f5f2;color:var(--verde)}
.bda210 .gran{font-size:1.7em;font-weight:700;display:block;line-height:1.25}
.bda210 .pares>span{font-size:2em;color:var(--gris)}
.bda210 .paso{padding:.85em 1.15em;text-align:center;position:relative}
.bda210 .paso+.paso{border-top:1px solid var(--linea);padding-top:1.22em}
.bda210 .paso+.paso:before{content:"↓";position:absolute;top:-.77em;left:calc(50% - .77em);width:1.54em;line-height:1.54em;border-radius:50%;background:#213247;color:white;font-weight:700}
.bda210 .paso b,.bda210 .item b{display:block;margin-bottom:.35em}
.bda210 .tokens,.bda210 .vector{display:flex;flex-wrap:wrap;gap:.25em;justify-content:center;margin:.45em auto .15em}
.bda210 .tokens span,.bda210 .vector span{background:#e4f3f1;color:#07534c;padding:.15em .44em;font-weight:600;border-radius:.25em}
.bda210 .tokens span:nth-child(2),.bda210 .tokens span:nth-child(3),.bda210 .tokens span:nth-child(5),.bda210 .tokens span:nth-child(6){background:#fce5cc;color:#773500}
.bda210 .vector span{background:#eef1f7;color:#233a59;font-family:ui-monospace,Consolas,monospace;font-size:.94em}
.bda210 .nota{display:block;font-size:.88em;color:var(--gris);margin-top:.45em}
.bda210 .item{border-radius:.4em;background:#f9f1f1;padding:.8em .95em}
.bda210 .item:nth-child(2){background:#e9f6f4}
.bda210 .item div{padding:.56em 0;border-bottom:1px solid #29334626}
.bda210 .item div:last-child{border:0;padding-bottom:0}
.bda210 .item div+div:before{content:"↓  ";font-weight:bold;color:#4a586b}
.bda210 .lista{padding:.2em 1em .45em}
.bda210 .fila{padding:.58em 0;display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:.3em .65em;align-items:center}
.bda210 .fila+.fila{border-top:1px solid #edf0f4}
.bda210 .fila:nth-child(4){border-top:2px dashed #9ba8b5}
.bda210 .orden{font-size:.85em;color:var(--gris)}
.bda210 .pista{height:.62em;background:#edf1f6;border-radius:.17em;grid-column:2/4}
.bda210 .pista i{width:var(--avance);height:100%;display:block;background:var(--verde);border-radius:inherit}
.bda210 .fila.destaca{color:var(--vino);font-weight:650}
.bda210 .destaca .pista i{background:var(--vino)}
.bda210 .valor{font-size:.92em;font-weight:650}
.bda210 .dibujo{display:block;width:100%;max-width:37em;margin:0 auto}
.bda210 .dibujo text{font-family:inherit}
@media(max-width:480px){.md-typeset .bda210{font-size:.94em}.bda210 .lista{padding:0 .65em .3em}.bda210 .fila{gap:.23em .4em}.bda210 .pares{gap:.25em}.bda210 .pares>span{font-size:1.5em}.bda210 .dos{padding:.7em}}
@media print{.md-typeset .bda210{break-inside:avoid;box-shadow:none}.bda210 .cab,.bda210 .cab span{color:#222}.bda210 .pista i{print-color-adjust:exact}}
</style>

En [2.9](pymongo.md), recepción nos pidió el número de noches reservadas en Laredo. Bastaba con buscar el hotel y sumar el campo `noches`. Hoy, antes de la reunión de las ocho, nos llega una petición distinta.

> «Quiero leer las opiniones de quienes tuvieron problemas para descansar. ¿Podéis localizar las quejas y decirme qué ocurrió?»

Tenemos el hotel, la fecha y el texto de cada opinión. **¿En qué campo miraríais para saber si alguien durmió mal?** Empezad leyendo estas dos reseñas. Todavía no hace falta abrir Python.

<div class="bda210" role="group" aria-label="Dos opiniones del hotel de Laredo">
<div class="cab"><span>01</span> ¿Qué mensaje enviaríais a Calidad?</div>
<div class="dos">
<div class="opinion"><b>Opinión 1 · Laredo</b><div class="cita">«No pudimos pegar ojo en toda la noche.»</div></div>
<div class="opinion"><b>Opinión 5 · Laredo</b><div class="cita">«Vinimos a descansar y dormimos de maravilla.»</div></div>
</div>
<div class="pie">Primero localizad la palabra «descansar». Después elegid a la familia que no pudo dormir.</div>
</div>

??? success "Comprobad vuestra elección"
    La palabra aparece en la **5**, pero enviaríamos la **1**. Entendemos que «no pegar ojo» significa que les costó dormir. La familia de la opinión 5 habla del descanso y, precisamente, está satisfecha.

    Hay un límite a lo que podemos contar en la reunión. La opinión 1 nos dice qué ocurrió, pero ¿dice que la causa fuese el ruido? Aún tendríamos que averiguarlo.

!!! tip "Qué sabréis hacer al terminar"
    Podréis explicar cómo se convierte una reseña en números, probar dos preguntas sobre los mismos textos y justificar qué resultados enseñaríais a Calidad.

    [Ir directamente a la práctica de Google Colab · Celdas 1–19](#practica-colab)

## Vídeo introductorio

Son las 7:50 en Laredo. Una familia escribe «No pudimos pegar ojo en toda la noche». ¿Cómo encontraríais su mensaje si desde Calidad os preguntan por los problemas para **descansar**? Empezaremos con una reserva de hotel para entender qué es un vector y acabaremos probando dos preguntas con las mismas seis reseñas. **Duración de 13 minutos y 29 segundos.**

<video controls playsinline preload="metadata" poster="../../assets/ut2/embeddings-similitud-portada.jpg" aria-label="Embeddings y similitud semántica. De una reseña de Laredo al parte de Calidad" style="width: 100%; max-width: 960px; height: auto; border-radius: 12px;">
  <source src="../../assets/ut2/embeddings-similitud.mp4" type="video/mp4">
  Tu navegador no permite reproducir este vídeo. Puedes descargarlo en el enlace siguiente.
</video>

Los subtítulos están visibles en la imagen. La transcripción incluye las marcas de tiempo de las 24 escenas.

[Descargar el vídeo](../assets/ut2/embeddings-similitud.mp4){target="_blank" rel="noopener"} · [Leer la transcripción](../assets/ut2/embeddings-similitud.txt){target="_blank" rel="noopener"} · [Descargar los subtítulos](../assets/ut2/embeddings-similitud.es.srt){target="_blank" rel="noopener"}

??? tip "Cuatro pausas para trabajar en clase"
    | Minuto | Antes de seguir, comentad en parejas |
    |---|---|
    | **03:43** | ¿Qué dos números pondríais a la familia que durmió de maravilla? ¿Y a la que se quejó del comedor? |
    | **07:40** | Dibujad las flechas A y B. Si miráis hacia la derecha, ¿hacia cuál tendríais que girar menos? |
    | **09:15** | Leed las seis fichas y elegid las que llevaríais a la reunión de Calidad. ¿Qué os hace dudar en la cuarta? |
    | **10:25** | Al cambiar la pregunta, ¿dónde creéis que aparecerá la opinión 1? Anotad vuestra predicción y seguid la barra granate. |

## La palabra que falta

Una búsqueda **literal** comprueba si aparece una cadena de caracteres. Si buscamos `descansar`, encontramos la opinión 5. Podríamos añadir «dormir», «insomnio» o «pegar ojo». Funcionaría para más casos, aunque nos tocaría anticipar cómo se expresará cada huésped.

La **semántica** es la parte del lenguaje que tiene que ver con el significado. Una **búsqueda semántica** intenta encontrar textos relacionados con lo que preguntamos, incluso cuando emplean palabras diferentes. Por ejemplo, nos gustaría relacionar «Me despertaron tres veces» con «Tuve problemas para descansar».

Fijaos en que en el hotel tenemos que resolver tres tareas distintas.

| Lo que pide Calidad | Qué podemos comprobar |
|---|---|
| «Solo quiero las de Laredo». | Comparamos el campo `hotel` con el valor `Laredo`. |
| «Localizad las que dicen “descansar”». | Buscamos esa cadena en el texto. |
| «Buscad personas que no consiguieron dormir». | Buscamos textos de significado parecido y leemos los candidatos para comprobar si describen el problema. |

Podemos combinar estas formas de buscar. Si la responsable solo quiere quejas de Laredo, conservamos el filtro exacto del hotel y aplicamos la búsqueda por significado a las opiniones de ese establecimiento.

## De la frase al vector

Ya sabéis interpretar «no pegar ojo». Ahora tenemos que conseguir que un programa pueda **comparar lo que dice una frase con lo que preguntamos**. Empecemos por dos números que conocemos.

### 1. ¿Qué es un vector?

Imaginad que apuntamos una reserva de **tres noches para dos personas**. Acordamos escribir primero las noches y después el número de personas. En el ordenador podemos representar esa información con la lista `[3, 2]`.

<div class="bda210" role="group" aria-label="El vector de una reserva tiene en primer lugar las noches y en segundo lugar las personas">
<div class="cab"><span>02</span> Cada número ocupa un lugar</div>
<div class="pares"><span>[</span><div class="pos"><span class="gran">3</span>noches</div><span>,</span><div class="pos"><span class="gran">2</span>personas</div><span>]</span></div>
<div class="pie">Primera posición → duración de la estancia. Segunda posición → cuántas personas vienen.</div>
</div>

En esta unidad llamaremos **vector** a una lista ordenada de números. Cada número es una **componente**. Como en esta lista hay dos posiciones, decimos que el vector tiene **dos dimensiones**.

Probad a invertir el orden. `[2, 3]` describe dos noches para tres personas. Los números son los mismos, pero la reserva ha cambiado. Por eso, al comparar dos listas, importa que se haya usado el mismo criterio para construirlas.

### 2. ¿Cómo pondríais números a una frase?

Con la reserva era fácil. Los datos ya eran números. ¿Qué haríais con «No pudimos pegar ojo»? Para empezar, imaginad que Calidad prepara una ficha con dos casillas y nos pide escribir un `1` cuando la respuesta sea sí y un `0` cuando sea no.

| Opinión abreviada | ¿Habla de dormir? | ¿Expresa una queja? | Vector manual |
|---|:---:|:---:|:---:|
| 1 · No pudimos pegar ojo. | 1 | 1 | `[1, 1]` |
| 5 · Dormimos de maravilla. | 1 | 0 | `[1, 0]` |
| 6 · El ruido del comedor era molesto durante el almuerzo. | 0 | 1 | `[0, 1]` |

Nuestra ficha separa el **tema** de la **valoración**. La 1 y la 5 comparten tema. La 1 y la 6 comparten el hecho de ser quejas. Para la reunión necesitamos las dos condiciones a la vez.

Ahora imaginad que mañana nos preguntan por el precio del aparcamiento. Con esas dos casillas, ¿podríamos distinguir una queja sobre el comedor de una queja sobre el garaje? Habría que volver a los textos y diseñar otras preguntas. Con miles de opiniones, leerlas y rellenar fichas a mano cada vez resultaría muy costoso.

### 3. ¿Qué aporta un *embedding*?

Un **modelo de lenguaje** es un programa que ha aprendido patrones a partir de muchos ejemplos de texto. En esta práctica utilizamos un tipo concreto, un **modelo de embeddings**. Le damos una frase y calcula un vector que representa aspectos de su significado. A ese vector calculado por el modelo lo llamamos **embedding de la frase**.

**¿De dónde salen esos números?** Imaginad que durante el aprendizaje le presentamos dos maneras de decir lo mismo, «El aparcamiento cuesta demasiado» y «Dejar el coche allí sale carísimo». Queremos que produzca vectores parecidos para las dos. Si los resultados se parecen poco, el proceso de entrenamiento ajusta los cálculos del modelo. Al repetir ese proceso con muchos ejemplos, el modelo puede reconocer relaciones también en frases que nunca ha visto.

Esta es una forma sencilla de entender el aprendizaje. En el laboratorio usamos un modelo que ya está entrenado. Nuestra tarea consiste en darle las opiniones y comprobar si reconoce las relaciones que nos interesan.

<div class="bda210" role="group" aria-label="Recorrido de la opinión 1 desde el texto original hasta un vector de 384 componentes">
<div class="cab"><span>03</span> Seguid el viaje de una sola opinión</div>
<div class="paso"><b>Entrada · el texto de la opinión 1</b>«No pudimos pegar ojo en toda la noche.»</div>
<div class="paso"><b>El modelo divide el texto en piezas</b><div class="tokens"><span>No</span><span>pudi</span><span>mos</span><span>pegar</span><span>o</span><span>jo</span><span>en</span><span>toda</span><span>la</span><span>noche</span><span>.</span></div><span class="nota">Una pieza, llamada <em>token</em>, puede ser solo parte de una palabra.</span></div>
<div class="paso"><b>El modelo tiene en cuenta el contexto</b>Calcula números para cada pieza teniendo en cuenta las demás.<br>Después combina esos valores para representar la frase completa.</div>
<div class="paso"><b>Salida del laboratorio · un vector de 384 números</b><div class="vector"><span>−0,0198</span><span>0,0094</span><span>0,0538</span><span>…</span><span>−0,0505</span></div><span class="nota">Se muestran las tres primeras componentes y la última, redondeadas.</span></div>
<div class="pie">El texto es el que leerá Calidad. El vector es lo que usará el programa para comparar esta reseña con otras frases.</div>
</div>

Fijaos en la palabra «ojo». En «me duele el ojo» hablamos de una parte del cuerpo. En «no pudimos pegar ojo» hablamos de dormir. **Las palabras que rodean a «ojo» ayudan a interpretar la expresión.** En el esquema hemos ocultado las marcas internas que señalan espacios, inicio y final del texto para que podáis leer las piezas.

### 4. ¿Por qué 384 números? ¿Qué significa cada uno?

El tamaño lo fija el modelo que hemos elegido. Tanto «Dormí fatal» como la reseña completa de Laredo producen **un vector de 384 componentes por texto**. Si codificamos seis opiniones obtenemos seis vectores. La pregunta también tendrá el suyo.

En la ficha manual habíamos decidido qué significaba cada casilla. En el *embedding* la información se reparte entre muchas posiciones. Leer el primer valor, `−0,0198`, no nos permite concluir que el cliente esté descontento. Tampoco hay una casilla reservada a «dormir». Lo útil es **comparar el conjunto de números** de un texto con el de otro.

### 5. ¿Para qué nos sirve guardar esos vectores?

Imaginad que los seis hoteles nos envían todas las opiniones del mes. Podemos aprovechar los mismos vectores de varias maneras.

| Si comparamos… | Podemos… | Ejemplo en el hotel |
|---|---|---|
| Una pregunta con las opiniones | Buscar por significado. | Localizar quejas de huéspedes que no pudieron dormir. |
| Una opinión con las demás | Encontrar casos parecidos. | Partir de la queja de Laredo y buscar experiencias similares en otros hoteles. |
| Las opiniones entre sí | Formar grupos de textos relacionados. | Explorar qué temas se repiten y leer ejemplos de cada grupo para ponerle un nombre. |

En esta práctica vamos a probar el primer uso. Los otros dos nos servirían para investigar lo que ocurre después de la reunión.

??? question "¿Podemos recuperar la frase original leyendo sus 384 números?"
    El vector resume información para comparar textos. No conserva una transcripción que podamos descomprimir y leer palabra por palabra. Por eso guardamos también el texto original y su identificador. Cuando Calidad nos pida pruebas, podremos mostrar la reseña exacta.

??? info "¿Qué modelo utiliza el laboratorio y qué ocurre si la reseña es muy larga?"
    Usamos [paraphrase-multilingual-MiniLM-L12-v2](https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2) en CPU. Este modelo promedia las representaciones de las piezas del texto, excluyendo el relleno. La función `codificar` del laboratorio ajusta después la longitud del vector a uno. Veremos el motivo al comparar las flechas.

    El límite de entrada configurado es de 128 *tokens*. Si la queja aparece al final de una reseña muy larga, podría quedar fuera del texto procesado. Para documentos largos estudiaríamos cómo dividirlos en fragmentos y relacionar cada uno con el original.

## Cómo comparar dos direcciones

Nos falta la mitad de la búsqueda. Ya tenemos un vector por opinión, pero la responsable ha escrito su pregunta con palabras. **Pasamos la pregunta por el mismo modelo**. Así obtenemos otra lista de 384 números y podemos compararla con cada reseña.

Para ver cómo se hace, dejemos por un momento los 384 números y dibujemos solo dos. Imaginad que cada vector es una flecha que sale del mismo punto. La pregunta apunta a la derecha. Para dibujar `A = (3, 4)`, avanzad tres cuadros hacia la derecha y subid cuatro. Ahora mirad la dirección de B y C.

<div class="bda210">
<div class="cab"><span>04</span> ¿Qué flechas se desvían menos de la pregunta?</div>
<svg class="dibujo" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 448 316" role="img" aria-labelledby="bda210tit bda210desc"><title id="bda210tit">Comparación de la dirección de tres vectores con la horizontal</title><desc id="bda210desc">Desde un mismo origen, la pregunta apunta a la derecha. A llega a tres, cuatro. B llega a cuatro, tres y C a ocho, seis. B y C comparten dirección y forman un ángulo menor con la pregunta que A.</desc><defs><pattern id="bda210red" width="36" height="36" patternUnits="userSpaceOnUse" x="42" y="12"><path d="M36 0H0V36" fill="none" stroke="#d4dee8" stroke-width="1.4"/></pattern></defs><rect x="42" y="12" width="360" height="252" fill="url(#bda210red)"/><path d="M42 12V264H403" fill="none" stroke="#91a2b3" stroke-width="1.4"/><path d="M42 264H403" stroke="#33465d" stroke-width="2.2" stroke-dasharray="6 5"/><path d="M42 264H78" stroke="#203247" stroke-width="5"/><path d="M78 264l-10 -6v12Z" fill="#203247"/><path d="M42 264L150 120" stroke="#970f27" stroke-width="3.6"/><path d="M150 120l-13 6 11 8Z" fill="#970f27"/><path d="M42 264L330 48" stroke="#066960" stroke-width="3.6"/><path d="M330 48l-15 2 9 11Z" fill="#066960"/><circle cx="186" cy="156" r="7" stroke="#fff" stroke-width="2.4" fill="#066960"/><path d="M115 264 A73 73 0 0 0 100.4 220.2" stroke="#066960" stroke-width="2.6" fill="none"/><path d="M90 264 A48 48 0 0 0 70.8 225.6" stroke="#970f27" stroke-width="2.6" fill="none"/><circle cx="42" cy="264" r="4.3" fill="#203247"/><g font-size="16" fill="#465a70" text-anchor="middle"><text x="26" y="270">0</text><text x="78" y="287">1</text><text x="150" y="287">3</text><text x="186" y="287">4</text><text x="330" y="287">8</text><text x="24" y="162">3</text><text x="24" y="126">4</text><text x="24" y="54">6</text></g><g font-size="18" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="5" stroke-linejoin="round"><text x="104" y="106" fill="#970f27">A (3, 4)</text><text x="199" y="172" fill="#066960">B (4, 3)</text><text x="337" y="52" fill="#066960">C (8, 6)</text><text x="251" y="251" fill="#203247">Pregunta (1, 0)</text></g></svg>
<div class="pie">Ejemplo inventado con dos dimensiones. El primer número indica los pasos hacia la derecha y el segundo, los pasos hacia arriba. La línea discontinua prolonga la dirección de la pregunta.</div>
</div>

Aunque C llega más lejos, **B y C apuntan en la misma dirección**. Para llegar a C recorremos el doble de camino que para llegar a B. Si os situáis en el origen mirando hacia la derecha, tendréis que girar lo mismo para mirar a B que a C. Para mirar a A tendréis que girar un poco más.

La **similitud coseno** convierte ese giro en una puntuación. Cuanto menor es el ángulo entre las dos flechas, mayor es la puntuación. Si apuntan en la misma dirección vale 1, si forman un ángulo recto vale 0 y, si apuntan en sentidos opuestos, vale −1. En nuestro ejemplo, B y C empatan con **0,8** y A obtiene **0,6**.

??? example "Haced la cuenta a mano, paso a paso"
    Tomemos la pregunta `(1, 0)` y la flecha B `(4, 3)`.

    1. Multiplicad los números que ocupan la misma posición y sumad los productos. Obtenemos `1 × 4 + 0 × 3 = 4`. Es el **producto escalar**.
    2. Calculad la longitud de cada flecha con el teorema de Pitágoras. La pregunta mide `√(1² + 0²) = 1`. B mide `√(4² + 3²) = 5`.
    3. Dividid el producto escalar entre el producto de las longitudes. El coseno es `4 ÷ (1 × 5) = 0,8`.

    | Flecha | Producto escalar con la pregunta | Longitud | Coseno |
    |---|---:|---:|---:|
    | A = (3, 4) | 3 | 5 | 0,6 |
    | B = (4, 3) | 4 | 5 | 0,8 |
    | C = (8, 6) | 8 | 10 | 0,8 |

    **Normalizar** consiste en dividir cada componente de una flecha de longitud distinta de cero por su longitud. Tanto B como C se convierten en `(0.8, 0.6)`. Siguen apuntando en la misma dirección y ahora miden uno. Por eso en el laboratorio, con los vectores ya normalizados, basta con calcular el producto escalar.

La misma cuenta funciona con 384 componentes aunque ya no podamos dibujarlas todas. El ordenador repite la comparación para cada opinión y nos las muestra de mayor a menor puntuación.

!!! warning "Una puntuación de 0,8 no significa un 80 % de acierto"
    La cifra mide cuánto se parecen las direcciones. Dos frases pueden tratar sobre el sueño y contar experiencias contrarias. Para saber si hay una queja tendremos que leer la opinión.

## Probad dos preguntas sin programar

Utilizaremos seis de las **24 opiniones ficticias** de la práctica. El identificador o **ID** es el número que permite reconocer una opinión aunque su posición en la lista cambie. Las reservas de [2.9](pymongo.md) se conservan aparte.

| ID | Hotel | Texto |
|---|---|---|
| 1 | Laredo | No pudimos pegar ojo en toda la noche. |
| 2 | Santander | Las voces del pasillo nos despertaron tres veces de madrugada. |
| 3 | Comillas | La música del bar de enfrente no me dejó dormir hasta las tres. |
| 4 | Laredo | ¡Qué maravilla de aislamiento! Oímos cada ronquido del vecino y amanecimos agotados. |
| 5 | Laredo | Vinimos a descansar y dormimos de maravilla. |
| 6 | Noja | El ruido del comedor era molesto durante el almuerzo. |

**Antes de mirar el gráfico**, elegid las opiniones que describen dificultades para dormir. ¿Incluiríais la del comedor? ¿Y la que empieza felicitando al hotel por su aislamiento?

??? success "Comparad las dos listas"
    Para Calidad seleccionaríamos **1, 2, 3 y 4**. Leed hasta el final de la 4 para detectar la ironía. La 5 describe una buena experiencia y la 6 se refiere al almuerzo. Si buscamos literalmente `descansar`, solo aparece la 5.

Ahora cambiad de pestaña. **Las seis opiniones y sus vectores se mantienen**. Solo cambia la frase que enviamos al modelo como pregunta. Buscad la barra granate de la opinión 1 y observad si queda entre las tres primeras.

=== "A · Problemas para descansar"

    <div class="bda210" role="group" aria-label="Opiniones ordenadas por similitud con la pregunta 1">
    <div class="cab"><span>A</span>¿Qué huéspedes tuvieron problemas para descansar?</div>
    <div class="lista">
    <div class="fila"><span class="orden">1.ª</span><span><b>ID 5</b> · Dormimos de maravilla</span><span class="valor">0,4089</span><span class="pista" aria-hidden="true"><i style="--avance:40.89%"></i></span></div>
    <div class="fila"><span class="orden">2.ª</span><span><b>ID 3</b> · Música del bar</span><span class="valor">0,3880</span><span class="pista" aria-hidden="true"><i style="--avance:38.80%"></i></span></div>
    <div class="fila"><span class="orden">3.ª</span><span><b>ID 4</b> · Ronquidos del vecino</span><span class="valor">0,3842</span><span class="pista" aria-hidden="true"><i style="--avance:38.42%"></i></span></div>
    <div class="fila"><span class="orden">4.ª</span><span><b>ID 6</b> · Ruido en el comedor</span><span class="valor">0,3450</span><span class="pista" aria-hidden="true"><i style="--avance:34.50%"></i></span></div>
    <div class="fila destaca"><span class="orden">5.ª</span><span><b>ID 1</b> · No pudimos pegar ojo</span><span class="valor">0,3081</span><span class="pista" aria-hidden="true"><i style="--avance:30.81%"></i></span></div>
    <div class="fila"><span class="orden">6.ª</span><span><b>ID 2</b> · Voces en el pasillo</span><span class="valor">0,2454</span><span class="pista" aria-hidden="true"><i style="--avance:24.54%"></i></span></div>
    </div>
    <div class="pie">Similitud coseno · Las barras van de 0 a 1 porque todos estos valores son positivos. La línea discontinua separa los tres primeros resultados.</div>
    </div>

    **La opinión 1 queda quinta.** El primer resultado habla de descansar, pero es una familia satisfecha. Si leemos solo los tres primeros, nos sirven el segundo y el tercero.

=== "B · Dormir por la noche"

    <div class="bda210" role="group" aria-label="Opiniones ordenadas por similitud con la pregunta 2">
    <div class="cab"><span>B</span>¿Quién no pudo dormir por la noche?</div>
    <div class="lista">
    <div class="fila destaca"><span class="orden">1.ª</span><span><b>ID 1</b> · No pudimos pegar ojo</span><span class="valor">0,6963</span><span class="pista" aria-hidden="true"><i style="--avance:69.63%"></i></span></div>
    <div class="fila"><span class="orden">2.ª</span><span><b>ID 3</b> · Música del bar</span><span class="valor">0,5587</span><span class="pista" aria-hidden="true"><i style="--avance:55.87%"></i></span></div>
    <div class="fila"><span class="orden">3.ª</span><span><b>ID 4</b> · Ronquidos del vecino</span><span class="valor">0,4697</span><span class="pista" aria-hidden="true"><i style="--avance:46.97%"></i></span></div>
    <div class="fila"><span class="orden">4.ª</span><span><b>ID 5</b> · Dormimos de maravilla</span><span class="valor">0,4137</span><span class="pista" aria-hidden="true"><i style="--avance:41.37%"></i></span></div>
    <div class="fila"><span class="orden">5.ª</span><span><b>ID 2</b> · Voces en el pasillo</span><span class="valor">0,3947</span><span class="pista" aria-hidden="true"><i style="--avance:39.47%"></i></span></div>
    <div class="fila"><span class="orden">6.ª</span><span><b>ID 6</b> · Ruido en el comedor</span><span class="valor">0,3116</span><span class="pista" aria-hidden="true"><i style="--avance:31.16%"></i></span></div>
    </div>
    <div class="pie">Similitud coseno · Las barras van de 0 a 1 porque todos estos valores son positivos. La línea discontinua separa los tres primeros resultados.</div>
    </div>

    **La opinión 1 sube al primer puesto.** La nueva pregunta ni siquiera incluye «pegar ojo». Las opiniones 1, 3 y 4 describen problemas de descanso. La 2 también sería útil y queda fuera de las tres primeras.

Estos valores se han calculado con el modelo del laboratorio sobre las seis frases de la tabla. Las pestañas muestran dos consultas ya calculadas. Podéis reproducirlas y escribir otras preguntas en Jupyter. Los últimos decimales pueden variar según el entorno.

**¿Qué le contaríais a Calidad?** Con la primera pregunta hay dos quejas útiles entre los tres primeros resultados. Con la segunda hay tres. En ambos casos se escapa alguna queja. En [2.12](retrieval.md) aprenderemos a medir esas dos cosas por separado.

## ¿Qué es una base de datos semántica?

Acabamos de hacer una búsqueda por significado. Con seis opiniones podemos comparar los vectores uno a uno en nuestro programa. Imaginad ahora que los seis hoteles envían nuevas reseñas todos los días y que varios departamentos quieren consultar el histórico. Nos interesa **guardar el trabajo ya hecho** para reutilizarlo.

Una **base de datos** organiza información para que podamos guardarla y consultarla después. Si alguien os pide «una base de datos semántica para las opiniones», preguntadle qué quiere encontrar. En nuestro caso, quiere escribir una pregunta y recuperar textos relacionados por su significado.

Para ofrecer esa **búsqueda semántica** usaremos una **base de datos vectorial**, Qdrant. Se llama así porque guarda vectores y permite localizar los que más se parecen al vector de una consulta. La palabra *semántica* describe aquí la manera de buscar. La palabra *vectorial* explica qué tipo de datos comparamos. La relación con el significado procede del modelo que ha calculado esos vectores.

<div class="bda210" role="group" aria-label="Preparación de las opiniones y consulta posterior del buscador">
<div class="cab"><span>05</span> ¿Qué se hace una vez y qué se repite?</div>
<div class="dos">
<div class="item"><b>Al incorporar una reseña</b><div><strong>MongoDB</strong> conserva el original. ID 1, Laredo, «No pudimos pegar ojo…».</div><div>El <strong>modelo</strong> convierte el texto en 384 números.</div><div><strong>Qdrant</strong> guarda el vector, el ID 1 y datos como el hotel y el texto.</div></div>
<div class="item"><b>Al recibir una pregunta</b><div><strong>Calidad</strong> pregunta «¿Quién no pudo dormir por la noche?».</div><div>El <strong>mismo modelo</strong> convierte la pregunta en otros 384 números.</div><div><strong>Qdrant</strong> compara y devuelve los ID, las puntuaciones y los datos solicitados.</div></div>
</div>
<div class="pie"><strong>Volvemos al texto.</strong> Con el ID 1 podemos abrir la opinión de Laredo en MongoDB y comprobar exactamente qué escribió el huésped.</div>
</div>

Pensad en tres preguntas que nos podría hacer una compañera de recepción.

- **¿Quién calcula los números?** En nuestro laboratorio, el modelo que ejecutamos desde Python. Le pasamos el texto de la reseña. El hotel y la fecha se conservan aparte para poder filtrar.
- **¿Quién busca entre los vectores guardados?** Qdrant. En [2.11](qdrant.md) veremos cómo guarda cada opinión y cómo localizarla por su ID.
- **¿Quién decide si hay una queja?** El equipo de Calidad, después de leer los resultados. El buscador propone textos candidatos y podemos comprobar su procedencia.

??? question "Mañana preguntan por el precio del aparcamiento. ¿Qué hay que volver a calcular?"
    Si los textos, la forma de prepararlos y el modelo siguen siendo los mismos, reutilizamos los vectores de las opiniones y calculamos solo el de la nueva pregunta. Si recepción corrige una frase, hay que actualizar el vector de esa opinión. Si cambiamos a otro modelo, puede cambiar el significado de las posiciones aunque también devuelva 384 números. Habría que volver a representar las opiniones con el nuevo modelo antes de compararlas con las preguntas.

## Ahora os toca practicar en Google Colab { #practica-colab }

!!! example "Comparad dos preguntas sobre el descanso · Celdas 1–19"
    Empezad en **2.10** con seis reseñas. Antes de ejecutar la búsqueda, decidid si «No pudimos pegar ojo» y «Dormimos de maravilla» deberían llegar juntas a la reunión de Calidad.

**1. Abrid el cuaderno y guardad una copia**

[Abrir en Colab](https://colab.research.google.com/github/iesataulfoargentasor/bda_2026_2027/blob/main/docs/ut2/UT2_Buscador_hotelero.ipynb){ .md-button .md-button--primary target="_blank" rel="noopener" } [Descargar el cuaderno](UT2_Buscador_hotelero.ipynb){ .md-button download="UT2_Buscador_hotelero.ipynb" }

Es el mismo cuaderno para **2.10, 2.11 y 2.12**. Guardad una copia en Drive y continuad en ella. Si estrenáis sesión, ejecutad desde el principio. Usad CPU con Internet. Los datos están incluidos y Qdrant funciona en memoria, sin Docker.

**2. Seguid la explicación y ejecutad las celdas 1–19 en orden.** Podéis repetir cualquier explicación desde el índice. Antes de ejecutar cada bloque, intentad anticipar el resultado.

### Vídeo del cuaderno de Google Colab

**Buscador hotelero · 21:57**. El vídeo empieza en **00:00**. Primero prepararéis el entorno de Google Colab y, a partir de **02:09** (celda 6), compararéis la búsqueda literal con los embeddings. La reproducción se pausa automáticamente en **07:55**, antes de pasar a Qdrant.

<video controls playsinline preload="none" poster="../UT2_Colab.jpg" aria-label="Cuaderno de Google Colab de la UT2. Buscador hotelero, celda a celda" style="width: 100%; max-width: 960px; height: auto; aspect-ratio: 16/9; border-radius: 12px;">
  <source src="../UT2_Colab.mp4#t=0,474.640" type="video/mp4">
  <a href="../UT2_Colab.mp4#t=0,474.640">Abrir el vídeo del cuaderno</a>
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
<details open><summary>2.10 · Preparación y embeddings · Celdas 1–19</summary>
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

En la celda 16, antes de cambiar la consulta, anotad qué reseña esperáis que suba de posición. En la 17, comparad las dos listas. Copiad un ID y una frase del huésped que os ayude a explicar el resultado.

### Autoevaluación

Si solo cambiáis la pregunta, ¿tenéis que volver a calcular los seis vectores de las reseñas? ¿Basta con elegir la frase más parecida?

??? success "Comprobad vuestra respuesta"
    Podéis reutilizar los seis vectores si conserváis los textos y el modelo. Solo tenéis que generar el vector de la nueva pregunta y repetir la comparación. «Dormimos de maravilla» habla del descanso, pero no describe una queja. Leed la reseña antes de llevarla a la reunión.

## Primera búsqueda sin índice

A partir de aquí trabajaréis en el laboratorio con Docker. Este entorno es independiente de la sesión de Colab.

!!! tip "Laboratorio del grupo hotelero · UT2"
    [Abrir la videoguía y preparar el perfil](https://iesataulfoargentasor.github.io/bda-laboratorios/vectorial/) · [Primeros pasos](https://iesataulfoargentasor.github.io/bda-laboratorios/empezar/)

    Iniciad y probad `ut2-vectorial` siguiendo la guía. Cuando la prueba haya cargado las 24 opiniones, abrid JupyterLab en el servicio `vectores`. Cread un cuaderno de Python 3 para estas celdas y ejecutadlas en orden con **Mayús + Intro**. El cuaderno de la guía incluye además la comprobación en Qdrant.

En este ejercicio calcularemos las puntuaciones directamente en Python. Así podréis ver qué operación repetirá el buscador sobre los vectores almacenados. Usaremos MongoDB para leer las opiniones y haremos las comparaciones de estas seis filas sin consultar el índice de Qdrant.

### Paso 1. ¿Qué encuentra la palabra exacta?

Recuperamos los seis documentos de la tabla, ordenados por ID. Comprobad que la última línea devuelve `[5]`.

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

`casefold()` permite ignorar diferencias de mayúsculas y minúsculas. Aquí comprobamos si aparece una cadena dentro de otra. Un buscador que incorporase sinónimos podría obtener otros resultados.

### Paso 2. Mirad el vector de la opinión 1

La función `codificar` aplica el modelo y devuelve un vector normalizado por cada texto que recibe. La primera llamada puede tardar unos segundos mientras carga el modelo.

```python
import numpy as np
from motor_vectorial import codificar

textos = [opinion["texto"] for opinion in seis]
matriz = np.asarray(codificar(textos))

print(matriz.shape)             # Seis filas y 384 números por fila
print(seis[0]["texto"])         # Primera opinión de la lista
print(matriz[0, :3].round(4))   # Sus tres primeros números
print(matriz[0, -1].round(4))   # Su último número
```

Una **matriz** es una tabla de números. Aquí cada fila representa una opinión y cada columna corresponde a una posición de su vector. La primera salida debería ser `(6, 384)`. Comparad los valores de la primera fila con el esquema de [la frase al vector](#de-la-frase-al-vector). Python usa el punto como separador decimal.

### Paso 3. Cambiad la pregunta y conservad las seis filas

```python
def buscar(pregunta):
    # Codificamos una sola pregunta y tomamos su vector.
    consulta = np.asarray(codificar([pregunta])[0])

    # Cada fila se compara con el mismo vector de consulta.
    puntuaciones = matriz @ consulta

    # Mostramos los seis resultados de mayor a menor puntuación.
    for i in np.argsort(-puntuaciones):
        print(seis[i]["id"], round(float(puntuaciones[i]), 4), seis[i]["texto"])

buscar("¿Qué huéspedes tuvieron problemas para descansar?")
```

La operación `matriz @ consulta` da seis puntuaciones. Como los vectores tienen longitud uno, cada producto escalar coincide con la similitud coseno. `argsort` devuelve las posiciones ordenadas y el signo menos permite empezar por la puntuación mayor.

Antes de ejecutar la siguiente celda, predecid dónde aparecerá la opinión 1.

```python
buscar("¿Quién no pudo dormir por la noche?")
```

Ahora proponed otra forma de preguntar por el descanso. Anotad qué frase habéis usado y qué tres opiniones os ha devuelto. Para comprobar si vuestro código responde también a un **cambio de tema**, probad «¿A quién le molestó el ruido mientras comía?». ¿Qué ID esperaríais ver primero?

??? success "Comprobad la consulta sobre el comedor"
    En nuestra prueba apareció primero el **ID 6**. Antes lo habíamos descartado al investigar el descanso. La opinión es la misma, lo que cambia es la necesidad de información.

??? info "Comprobación técnica de las dimensiones y la normalización"
    Podéis añadir esta celda para verificar el tamaño y la longitud de los vectores. `allclose` admite pequeñas diferencias de redondeo.

    ```python
    consulta = np.asarray(codificar(["¿Quién no pudo dormir por la noche?"])[0])
    assert matriz.shape == (6, 384) and consulta.shape == (384,)
    assert np.allclose(np.linalg.norm(matriz, axis=1), 1, atol=1e-5)
    assert np.isclose(np.linalg.norm(consulta), 1, atol=1e-5)
    ```

### ¿Qué conviene guardar?

Al guardar los vectores evitamos calcular de nuevo el de cada reseña en cada consulta. A cambio ocupan espacio. Imaginad 100.000 opiniones y un vector por opinión. Si cada una de las 384 componentes ocupa cuatro bytes en formato `float32`, ¿cuánto espacio necesitaremos solo para esos números?

??? success "Comprobad las unidades"
    Un vector requiere 384 × 4 = 1.536 bytes. Para 100.000 opiniones son 153.600.000 bytes. Al dividir dos veces entre 1.024 obtenemos unos 146,48 MiB. Es una estimación del contenido numérico sin comprimir. Para conocer la ocupación real hay que añadir los textos, los identificadores, los índices y las copias.

## Qué guardar en el parte

Para la reunión de Calidad, preparad una explicación breve que pueda seguir alguien que nunca haya utilizado Qdrant.

1. Elegid una frase que el método literal haya dejado fuera y explicad con vuestras palabras qué es su *embedding*.
2. Anotad los tres primeros ID que devuelve cada una de las dos preguntas sobre el descanso. Citad una opinión que os sirva y otra que os obligue a revisar el resultado.
3. Explicad qué reutilizáis al cambiar la pregunta y qué habría que actualizar si cambia el texto de una opinión.

Con estas evidencias trabajaréis el [RA2](ra2.md). Relacionad el espacio y el cálculo que ahorráis o añadís con el **criterio a** y la reutilización de opiniones para otras preguntas con el **criterio d**. Con seis filas podemos entender el procedimiento. Para estudiar el rendimiento habrá que medirlo con más datos.

**Siguiente paso** · [2.11. Almacenamiento vectorial con Qdrant](qdrant.md). Guardaremos un vector por opinión y comprobaremos si podemos volver desde ese vector hasta el texto original.

## Fuentes de consulta

- [Ficha del modelo, arquitectura y ejemplos de uso](https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2)
- [Sentence Transformers · Similitud semántica entre textos](https://sbert.net/docs/sentence_transformer/usage/semantic_textual_similarity.html)
- [Scikit-learn · Definición del coseno](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html)
- [Qdrant · Vectores y datos asociados a un punto](https://qdrant.tech/documentation/manage-data/points/)
