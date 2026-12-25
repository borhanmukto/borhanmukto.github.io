// Visitor map, lists and graph on the Bio page
(() => {
  const box = document.getElementById('visitors');
  if (!box) return;
  const version = document.currentScript.src.split('?')[1] || ''; // changes with every new design, set by build.py
  const $ = s => box.querySelector(s), $$ = s => box.querySelectorAll(s);
  const make = (tag, props = {}, ...kids) => { const e = Object.assign(document.createElement(tag), props); e.append(...kids); return e; };
  const num = n => n.toLocaleString('en-US');
  const say = (n, one) => `${num(n)} ${n === 1 ? one : one + 's'}`;
  const date = (id, o) => new Date((id.length === 7 ? id + '-01' : id) + 'T12:00:00').toLocaleDateString('en-US', o);
  const calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
  let data, world, span = 'total', key = 1;

  // One label for the map and one for the graph. A click or tap keeps it open.
  function show(mark, title, text) {
    const panel = mark.closest('.panel'), tip = panel.querySelector('.tip') || panel.appendChild(make('div', { className: 'tip' }));
    tip.replaceChildren(make('b', { textContent: title }), text);
    tip.hidden = false;
    const p = panel.getBoundingClientRect(), m = (mark.querySelector('b') || mark).getBoundingClientRect(), half = tip.offsetWidth / 2 + 8;
    tip.style.left = Math.min(Math.max(m.left + m.width / 2 - p.left, half), p.width - half) + 'px';
    tip.style.top = m.top - p.top + 'px';
  }
  const hide = el => { const tip = el.closest('.panel').querySelector('.tip'); if (tip) tip.hidden = true; };

  /* ---------- Map ---------- */
  const map = $('.map'), names = {};
  const H = 600; // the map is taller than the world, which leaves room when zoomed in
  let svg, dots = [], picked, home = { x: 500, y: 222, z: 1 }, view = home;

  // Natural Earth projection, the same one the country outlines were drawn with
  function place(lat, lon) {
    const l = lon * Math.PI / 180, f = lat * Math.PI / 180, a = f * f, b = a * a;
    return [world.x + world.k * l * (0.8707 - 0.131979 * a + b * (-0.013791 + b * (0.003971 * a - 0.001529 * b))),
      world.y - world.k * f * (1.007226 + a * (0.015085 + b * (-0.044475 + 0.028874 * a - 0.005916 * b)))];
  }
  function look(x, y, z) {
    z = Math.min(Math.max(z, 1), 40);
    const w = world.w / z, h = H / z;
    view = { x: Math.min(Math.max(x, w / 2), world.w - w / 2), y: Math.min(Math.max(y, world.h / 2 - H / 2 + h / 2), world.h / 2 + H / 2 - h / 2), z };
    const left = view.x - w / 2, top = view.y - h / 2;
    svg.setAttribute('viewBox', `${left} ${top} ${w} ${h}`);
    for (const d of dots) {
      const px = (d.x - left) / w * 100, py = (d.y - top) / h * 100;
      d.el.style.left = px + '%'; d.el.style.top = py + '%';
      d.el.hidden = px < 0 || px > 100 || py < 0 || py > 100;
    }
    map.classList.toggle('near', z > 1);
    $('[data-zoom=out]').disabled = $('[data-zoom=all]').disabled = z === 1;
    if (picked && !picked.el.hidden) label(picked); else hide(map);
  }
  let moving;
  function glide(x, y, z) {
    cancelAnimationFrame(moving);
    const from = view, start = performance.now();
    const step = now => {
      const t = calm ? 1 : Math.min((now - start) / 450, 1), e = 1 - (1 - t) ** 3, at = from.z * (z / from.z) ** e;
      // keep the target steady on screen while the scale changes
      const s = z === from.z ? e : (1 / from.z - 1 / at) / (1 / from.z - 1 / z);
      look(from.x + (x - from.x) * s, from.y + (y - from.y) * s, at);
      if (t < 1) moving = requestAnimationFrame(step);
    };
    moving = requestAnimationFrame(step);
  }
  const label = d => show(d.el, d.name, say(d.n, 'visitor'));
  function pick(d, zoom) {
    if (picked) picked.el.classList.remove('on');
    $$('.places button[aria-current]').forEach(b => b.removeAttribute('aria-current'));
    picked = d;
    if (!d) return hide(map);
    d.el.classList.add('on');
    d.row?.setAttribute('aria-current', 'true');
    if (zoom) glide(d.x, d.y, Math.max(view.z, d.id === 'US' ? 5 : 14)); else label(d);
  }
  function toCountry(id) {
    pick();
    const near = dots.filter(d => d.id === id);
    if (!near.length) return;
    const xs = near.map(d => d.x), ys = near.map(d => d.y), a = Math.min(...xs), b = Math.max(...xs), c = Math.min(...ys), d = Math.max(...ys);
    glide((a + b) / 2, (c + d) / 2, Math.min(world.w / Math.max((b - a) * 1.25, 40), H / Math.max((d - c) * 1.5, 18)));
  }
  function drawMap() {
    const now = data[span], seen = new Set(now.countries.map(c => c[0]));
    if (!svg) {
      map.insertAdjacentHTML('afterbegin', `<svg preserveAspectRatio="none" aria-hidden="true"><path d="${world.other}"/>${Object.entries(world.land).map(([id, d]) => `<path data-id="${id}" d="${d}"/>`).join('')}</svg>`);
      svg = map.firstChild;
    }
    svg.querySelectorAll('[data-id]').forEach(p => p.classList.toggle('seen', seen.has(p.dataset.id)));
    dots.forEach(d => d.el.remove());
    picked = null;
    const most = Math.max(...data.total.cities.map(c => c[3])), widest = map.clientWidth < 600 ? 30 : 46;
    dots = now.cities.filter(c => c[4] !== null).map(([name, , id, n, lat, lon]) => {
      const [x, y] = place(lat, lon), el = make('button', { type: 'button', className: 'dot-city', tabIndex: -1 }), size = Math.max(9, widest * Math.sqrt(n / most));
      el.style.width = el.style.height = size + 'px'; // the area of a circle follows the number of visitors
      el.setAttribute('aria-label', `${name}, ${say(n, 'visitor')}`);
      const d = { el, x, y, n, name, id };
      el.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') label(d); });
      el.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') picked ? label(picked) : hide(map); });
      el.addEventListener('click', e => { e.stopPropagation(); pick(picked === d ? null : d); });
      map.append(el);
      return d;
    });
    look(view.x, view.y, view.z);
  }
  map.addEventListener('click', () => { if (!dragged) pick(); });
  let drag, dragged = false;
  map.addEventListener('pointerdown', e => { dragged = false; if (view.z > 1 && !e.target.closest('button')) { drag = { x: e.clientX, y: e.clientY, view }; map.setPointerCapture(e.pointerId); } });
  map.addEventListener('pointermove', e => {
    if (!drag) return;
    const dx = e.clientX - drag.x, dy = e.clientY - drag.y, per = world.w / view.z / map.clientWidth;
    if (Math.abs(dx) + Math.abs(dy) > 4) dragged = true;
    look(drag.view.x - dx * per, drag.view.y - dy * per, view.z);
  });
  ['pointerup', 'pointercancel'].forEach(t => map.addEventListener(t, () => { drag = null; }));
  $$('[data-zoom]').forEach(b => b.addEventListener('click', e => {
    e.stopPropagation();
    if (!svg) return;
    if (b.dataset.zoom === 'all') { pick(); glide(home.x, home.y, 1); } else glide(view.x, view.y, Math.min(Math.max(view.z * (b.dataset.zoom === 'in' ? 2 : 0.5), 1), 40));
  }));

  /* ---------- Lists and totals ---------- */
  function row(name, note, n, go) {
    const text = make('span', { textContent: name });
    if (note) text.append(make('small', { textContent: note }));
    const inside = [text, make('b', { textContent: num(n) })];
    if (!go) return make('li', { className: 'none' }, ...inside);
    const button = make('button', { type: 'button' }, ...inside);
    button.addEventListener('click', go);
    return make('li', {}, button);
  }
  function fill() {
    const now = data[span], set = (k, v) => { $(`[data-n=${k}]`).textContent = v; };
    now.countries.forEach(c => { names[c[0]] = c[1]; });
    set('visitors', num(now.visitors)); set('views', num(now.views)); set('countries', num(now.countries.length)); set('cities', num(now.cities.length));
    set('when', { month: 'Visitors in the last 30 days', year: 'Visitors in the last 12 months', total: 'Visitors since ' + date(data.since, { month: 'long', year: 'numeric' }) }[span]);
    $('.countries').replaceChildren(...now.countries.map(([id, name, n]) => row(name, '', n, () => toCountry(id))));
    const cities = now.cities.map(([name, region, id, n]) => {
      const d = dots.find(d => d.name === name && d.id === id && d.n === n), li = row(name, [region.replace(/ Division$/, ''), names[id]].find(x => x && x !== name) || '', n, d && (() => pick(d, true)));
      if (d) d.row = li.firstChild; else li.className = '';
      return li;
    });
    if (now.unknown) cities.push(row('Not known', '', now.unknown));
    $('.cities').replaceChildren(...cities);
    $('.cities').scrollTop = 0;
    const long = span === 'month' ? { month: 'long', day: 'numeric', year: 'numeric' } : { month: 'long', year: 'numeric' };
    $('thead th').textContent = span === 'month' ? 'Day' : 'Month';
    $('tbody').replaceChildren(...now.graph.map(g => {
      const head = make('th', { textContent: date(g[0], long) }); head.scope = 'row';
      return make('tr', {}, head, make('td', { textContent: num(g[1]) }), make('td', { textContent: num(g[2]) }));
    }));
  }

  /* ---------- Graph ---------- */
  function drawGraph() {
    const graph = $('.graph'), days = span === 'month', list = data[span].graph.slice(-36), most = Math.max(...list.map(g => g[key]), 1);
    const step = [1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 5000, 10000, 50000].find(s => most / s <= 5) || most, top = Math.ceil(most / step) * step;
    const cols = make('div', { className: 'cols' });
    for (let v = 0; v <= top; v += step) {
      const rule = make('div', { className: 'rule' }, make('span', { textContent: num(v) }));
      rule.style.bottom = v / top * 100 + '%';
      cols.append(rule);
    }
    const every = Math.ceil(list.length / (graph.clientWidth < 600 ? 4 : 8));
    list.forEach((g, i) => {
      const bar = make('b'), col = make('div', { className: 'col' }, bar);
      bar.style.height = g[key] / top * 100 + '%';
      if (i % every === 0) col.append(make('span', { textContent: date(g[0], days ? { month: 'short', day: 'numeric' } : { month: 'short', year: 'numeric' }) }));
      cols.append(col);
      const title = date(g[0], days ? { month: 'long', day: 'numeric' } : { month: 'long', year: 'numeric' }) + (!days && g[0] === data.updated.slice(0, 7) ? ' so far' : '');
      col.addEventListener('pointerenter', () => show(col, title, say(g[key], key === 1 ? 'visitor' : 'page view')));
      col.addEventListener('pointerleave', () => hide(col));
    });
    graph.replaceChildren(cols);
    hide(graph);
    $('.bar h3').textContent = days ? 'Day by day' : 'Month by month';
  }

  const draw = () => { drawMap(); fill(); drawGraph(); };
  const choose = (sel, act) => $$(sel + ' button').forEach(b => b.addEventListener('click', () => {
    $$(sel + ' button').forEach(x => x.setAttribute('aria-pressed', x === b));
    act(b);
  }));
  choose('.show', b => { key = +b.dataset.k; if (data) drawGraph(); });
  choose('.span', b => { span = b.dataset.span; view = home; if (data) draw(); });
  let width = innerWidth, timer;
  addEventListener('resize', () => { if (data && innerWidth !== width) { width = innerWidth; clearTimeout(timer); timer = setTimeout(draw, 150); } });

  // Load when the section is close. A GitHub job rewrites visitors.json every day, so always check for a newer copy.
  new IntersectionObserver(async (seen, watch) => {
    if (!seen.some(s => s.isIntersecting)) return;
    watch.disconnect();
    const get = (url, how) => fetch(url, how).then(r => { if (!r.ok) throw r.status; return r.json(); });
    try {
      const got = await Promise.all([get('visitors.json', { cache: 'no-cache' }), get('assets/world.json?' + version)]);
      [data, world] = got;
      draw();
    } catch (e) { console.warn('Visitor numbers could not be loaded', e); }
  }, { rootMargin: '600px' }).observe(box);
})();
