// MkDocs Material vuelve a ejecutar los scripts del artículo al navegar.
(() => {
  const panel = document.querySelector('.indice-colab');
  if (!panel || panel.dataset.ready) return;
  const video = panel.previousElementSibling;
  if (!(video instanceof HTMLVideoElement)) return;
  panel.dataset.ready = 'true';
  const filter = panel.querySelector('input');
  const status = panel.querySelector('output');
  const groups = [...panel.querySelectorAll('details')];
  const links = [...panel.querySelectorAll('a[data-ms]')];
  const normal = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().trim();
  let expanded;
  panel.querySelector('label').hidden = false;
  filter.addEventListener('input', () => {
    const term = normal(filter.value).replace(/^celda\s*/, '');
    if (term && !expanded) expanded = groups.map(g => g.open);
    let count = 0;
    links.forEach((a,i) => {
      const match = /^\d+$/.test(term) ? i+1 === Number(term) : normal(a.textContent).includes(term);
      a.hidden = !match;
      if (match) count++;
    });
    groups.forEach((g,i) => {
      g.hidden = !g.querySelector('a:not([hidden])');
      if (term) g.open = !g.hidden;
      else if (expanded) g.open = expanded[i];
    });
    if (!term) expanded = null;
    status.textContent = !term ? '' : count ? (count === 1 ? '1 celda' : count+' celdas') : 'Sin resultados. Prueba otro título o un número del 1 al 51.';
  });
  // Los enlaces se ordenan como los capítulos, incluso cuando el filtro oculta celdas.
  const ends = new Map();
  links.forEach((link, i) => {
    const next = links[i + 1];
    if (!next) return; // La última celda termina al acabar el vídeo.
    const end = Number(next.dataset.ms) / 1000;
    ends.set(link, end);
    link.hash = 't=' + Number(link.dataset.ms) / 1000 + ',' + end;
  });
  panel.querySelector('p').textContent = 'Seleccionad una celda para ver su explicación. El vídeo se pausará al terminarla.';
  let stopAt = Infinity;
  let active;
  function highlight(a) {
    if (a === active) return;
    if (active) active.removeAttribute('aria-current');
    active = a;
    if (a) a.setAttribute('aria-current','true');
  }
  video.addEventListener('timeupdate', () => {
    if (video.seeking || video.paused) return;
    // Respaldo para reproductores que ignoran el final del fragmento temporal.
    if (video.currentTime >= stopAt) {
      stopAt = Infinity;
      video.pause();
      return;
    }
    const time = video.currentTime * 1000;
    highlight(links.reduce((last,a) => Number(a.dataset.ms) <= time ? a : last, null));
  });
  video.addEventListener('pause', () => {
    if (video.currentTime >= stopAt) stopAt = Infinity;
  });
  panel.addEventListener('click', event => {
    const a = event.target.closest('a[data-ms]');
    if (!a || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey || event.button) return;
    event.preventDefault();
    highlight(a);
    stopAt = ends.get(a) ?? Infinity;
    video.src = a.href;
    video.play().catch(err => {
      if (err.name !== 'AbortError') status.textContent = 'Pulsa Reproducir para ver la celda seleccionada.';
    });
    video.scrollIntoView({block:'center', behavior:'instant'});
    video.focus({preventScroll:true});
  });
})();
