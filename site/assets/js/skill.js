// Keshav AI Skills: page behaviour. No dependencies, no network calls outside this site.
// All text from JSON is set with textContent / attributes, never as HTML.
(function () {
  'use strict';
  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));
  const el = (tag, props = {}, kids = []) => {
    const n = document.createElement(tag);
    for (const [k, v] of Object.entries(props)) {
      if (k === 'text') n.textContent = v;
      else if (k === 'class') n.className = v;
      else n.setAttribute(k, v);
    }
    kids.forEach(k => n.appendChild(k));
    return n;
  };
  const getJSON = url => fetch(url, { credentials: 'same-origin' }).then(r => {
    if (!r.ok) throw new Error(url + ': HTTP ' + r.status);
    return r.json();
  });
  const fmtMB = b => (b / 1e6).toFixed(1) + ' MB';
  const setPressed = (group, btn) => group.forEach(b => b.setAttribute('aria-pressed', String(b === btn)));

  // ---------- preview player ----------
  const video = $('#preview');
  if (video) {
    const clipBtns = $$('[data-clip]');
    const pp = $('#playpause');
    const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (reduce) { video.removeAttribute('autoplay'); video.pause(); if (pp) pp.textContent = 'Play'; }
    clipBtns.forEach(b => b.addEventListener('click', () => {
      setPressed(clipBtns, b);
      const base = b.getAttribute('data-clip');
      video.poster = base + '.jpg';
      video.src = base + '.mp4';
      video.play().catch(() => { });
      if (pp) pp.textContent = 'Pause';
    }));
    if (pp) pp.addEventListener('click', () => {
      if (video.paused) { video.play().catch(() => { }); pp.textContent = 'Pause'; }
      else { video.pause(); pp.textContent = 'Play'; }
    });
  }

  // ---------- lightbox ----------
  const lb = $('#lightbox');
  let lbList = [], lbIdx = 0;
  function lbShow(i) {
    if (!lb || !lbList.length) return;
    lbIdx = (i + lbList.length) % lbList.length;
    const it = lbList[lbIdx];
    const img = $('img', lb);
    img.src = it.full; img.alt = it.caption;
    $('figcaption', lb).textContent = it.caption + (lbList.length > 1 ? '  ·  ' + (lbIdx + 1) + ' / ' + lbList.length : '');
    $$('.lb-nav', lb).forEach(b => { b.hidden = lbList.length < 2; });
    if (!lb.open) lb.showModal();
  }
  function openFrom(btn) {
    const scope = btn.closest('[data-lightbox-group]');
    const btns = scope ? $$('[data-lightbox]', scope).filter(b => !b.hidden) : [btn];
    lbList = btns.map(b => ({ full: b.getAttribute('data-full'), caption: b.getAttribute('data-caption') || '' }));
    lbShow(btns.indexOf(btn));
  }
  if (lb) {
    $('.lb-close', lb).addEventListener('click', () => lb.close());
    $('.lb-prev', lb).addEventListener('click', () => lbShow(lbIdx - 1));
    $('.lb-next', lb).addEventListener('click', () => lbShow(lbIdx + 1));
    lb.addEventListener('click', e => { if (e.target === lb) lb.close(); });
    lb.addEventListener('keydown', e => {
      if (e.key === 'ArrowLeft') lbShow(lbIdx - 1);
      if (e.key === 'ArrowRight') lbShow(lbIdx + 1);
    });
    document.addEventListener('click', e => {
      const b = e.target.closest('[data-lightbox]');
      if (b) openFrom(b);
    });
  }

  // ---------- gallery ----------
  const grid = $('#gallery-grid');
  if (grid) {
    grid.setAttribute('data-lightbox-group', '');
    getJSON(grid.getAttribute('data-src')).then(data => {
      data.items.forEach(it => {
        const img = el('img', { src: it.thumb, alt: it.caption, loading: 'lazy', decoding: 'async' });
        const b = el('button', {
          class: 'tile', type: 'button', 'data-lightbox': '', 'data-full': it.full,
          'data-caption': it.caption, 'data-kind': it.kind
        }, [img, el('span', { class: 'cap', text: it.caption })]);
        grid.appendChild(b);
      });
    }).catch(err => { grid.appendChild(el('p', { text: 'The gallery could not load.' })); console.error(err); });
    const fbtns = $$('[data-filter]');
    fbtns.forEach(b => b.addEventListener('click', () => {
      setPressed(fbtns, b);
      const f = b.getAttribute('data-filter');
      $$('.tile', grid).forEach(t => { t.hidden = f !== 'all' && t.getAttribute('data-kind') !== f; });
    }));
  }

  // ---------- name explorer ----------
  const ex = $('.explorer');
  if (ex) {
    const GROUPS = [
      ['stages', 'Stages'], ['people', 'Cast'], ['animals', 'Animals & mounts'], ['pieces', 'Set pieces'],
      ['actions', 'Actions'], ['skies', 'Skies'], ['camera', 'Camera'], ['transitions', 'Transitions'],
      ['captions', 'Captions'], ['sfx', 'Sound kinds']
    ];
    const tabs = $('#explorer-tabs'), names = $('#explorer-names'), foot = $('#explorer-foot'), search = $('#explorer-search');
    let cat = null, current = 'stages';
    const respect = new Set();
    function list(group) {
      const v = cat[group];
      return Array.isArray(v) ? v : Object.keys(v || {});
    }
    function draw() {
      const q = (search.value || '').trim().toLowerCase().slice(0, 40);
      const all = list(current);
      const shown = q ? all.filter(n => n.toLowerCase().includes(q)) : all;
      names.replaceChildren(...shown.map(n => {
        let label = n;
        if (current === 'stages') {
          const sd = cat.stages[n];
          if (sd && sd.formats) label = n + '  · ' + sd.formats.join(' ');
        }
        return el('span', { class: 'name' + (respect.has(n) ? ' respect' : ''), text: label });
      }));
      if (!shown.length) names.appendChild(el('span', { class: 'explorer-foot', text: 'No name matches.' }));
      foot.textContent = shown.length + ' of ' + all.length + ' shown. Aliases are listed too (e.g. hanuman and hanumaan).';
    }
    getJSON(ex.getAttribute('data-src')).then(data => {
      cat = data;
      ((data.respect || {}).types || []).forEach(t => respect.add(t));
      const btns = GROUPS.filter(([k]) => k in data).map(([k, label]) => {
        const b = el('button', { class: 'chip', type: 'button', role: 'tab', 'aria-selected': String(k === current), text: label + ' ' + list(k).length });
        b.addEventListener('click', () => {
          current = k;
          btns.forEach(x => x.setAttribute('aria-selected', String(x === b)));
          draw();
        });
        return b;
      });
      tabs.replaceChildren(...btns);
      $$('[data-count]').forEach(n => {
        const k = n.getAttribute('data-count');
        if (k in data) n.textContent = String(list(k).length);
      });
      draw();
    }).catch(err => { foot.textContent = 'The name list could not load.'; console.error(err); });
    search.addEventListener('input', () => { if (cat) draw(); });
  }

  // ---------- install tabs ----------
  const itabs = $$('[role="tab"][aria-controls]');
  itabs.forEach(t => t.addEventListener('click', () => {
    itabs.forEach(x => {
      const on = x === t;
      x.setAttribute('aria-selected', String(on));
      const p = document.getElementById(x.getAttribute('aria-controls'));
      if (p) p.classList.toggle('panel-hidden', !on);
    });
  }));

  // ---------- copy buttons ----------
  $$('.copy').forEach(b => b.addEventListener('click', () => {
    const pre = $('pre', b.parentElement);
    const done = ok => { b.textContent = ok ? 'Copied' : 'Select it'; setTimeout(() => { b.textContent = 'Copy'; }, 1600); };
    if (navigator.clipboard) navigator.clipboard.writeText(pre.textContent).then(() => done(true), () => done(false));
    else done(false);
  }));

  // ---------- download facts (from the build's manifest) ----------
  if ($('[data-dl-link]') || $('[data-skill-card]')) {
    getJSON('downloads/manifest.json').then(m => {
      const by = {};
      m.skills.forEach(s => { by[s.name] = s; });
      $$('[data-dl-size]').forEach(n => { const s = by[n.getAttribute('data-dl-size')]; if (s) n.textContent = '.zip · ' + fmtMB(s.bytes); });
      $$('[data-dl-files]').forEach(n => { const s = by[n.getAttribute('data-dl-files')]; if (s) n.textContent = String(s.files); });
      $$('[data-dl-sha]').forEach(n => { const s = by[n.getAttribute('data-dl-sha')]; if (s) n.textContent = s.sha256; });
      $$('[data-dl-built]').forEach(n => { n.textContent = new Date(m.built).toUTCString().replace(' GMT', ' UTC'); });
    }).catch(() => {
      // a local preview of site/ without a build has no zips: say so instead of offering a dead link
      $$('[data-dl-size]').forEach(n => { n.textContent = '(run tools/build_site.py)'; });
      $$('[data-dl-files], [data-dl-sha], [data-dl-built]').forEach(n => { n.textContent = 'not built yet'; });
    });
  }
})();
