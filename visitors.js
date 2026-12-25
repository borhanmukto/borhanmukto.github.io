// Visitor map and monthly graph on the Bio page
(() => {
  const box = document.getElementById('visitors');
  if (!box) return;
  const $ = (s, el = box) => el.querySelector(s);
  const make = (tag, props = {}, ...kids) => { const e = Object.assign(document.createElement(tag), props); e.append(...kids); return e; };
  const num = n => n.toLocaleString('en-US');
  const date = (iso, o) => new Date(iso + 'T12:00:00').toLocaleDateString('en-US', o);
  const say = (n, one) => `${num(n)} ${n === 1 ? one : one + 's'}`;
  let data, world, key = 1;

  // One label that follows the pointer or a tap, for both the map and the graph
  function label(panel, mark, title, text) {
    const tip = $('.tip', panel) || panel.appendChild(make('div', { className: 'tip', hidden: true }));
    const show = () => {
      tip.replaceChildren(make('b', { textContent: title }), text);
      tip.hidden = false;
      const p = panel.getBoundingClientRect(), m = (mark.querySelector('b') || mark).getBoundingClientRect(), half = tip.offsetWidth / 2 + 8;
      tip.style.left = Math.min(Math.max(m.left + m.width / 2 - p.left, half), p.width - half) + 'px';
      tip.style.top = m.top - p.top + 'px';
    };
    mark.addEventListener('pointerenter', show);
    mark.addEventListener('pointerleave', () => { tip.hidden = true; });
  }

  function drawMap() {
    const map = $('.map'), seen = new Set(data.countries.map(c => c[0]));
    const path = (d, on) => `<path d="${d}"${on ? ' class="seen"' : ''}/>`;
    map.innerHTML = `<svg viewBox="0 0 ${world.w} ${world.h}" aria-hidden="true">${path(world.other)}${Object.entries(world.land).map(([id, c]) => c.d ? path(c.d, seen.has(id)) : '').join('')}</svg>`;
    const most = Math.max(...data.countries.map(c => c[2])), widest = map.clientWidth < 600 ? 34 : 60;
    for (const [id, name, n] of data.countries) {
      const at = world.land[id];
      if (!at) continue;
      const size = Math.max(11, widest * Math.sqrt(n / most)); // the area of a circle follows the number of visitors
      const dot = make('i');
      dot.style.cssText = `left:${at.x}%;top:${at.y}%;width:${size}px;height:${size}px`;
      map.append(dot);
      label(map.closest('.panel'), dot, name, say(n, 'visitor'));
    }
  }

  function drawGraph() {
    const graph = $('.graph'), months = data.months.slice(-36), most = Math.max(...months.map(m => m[key]), 1);
    const step = [1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 5000, 10000, 50000].find(s => most / s <= 5) || most, top = Math.ceil(most / step) * step;
    const cols = make('div', { className: 'cols' });
    for (let v = 0; v <= top; v += step) {
      const rule = make('div', { className: 'rule' }, make('span', { textContent: num(v) }));
      rule.style.cssText = `bottom:${v / top * 100}%`;
      cols.append(rule);
    }
    const every = Math.ceil(months.length / (graph.clientWidth < 600 ? 4 : 8));
    months.forEach((m, i) => {
      const bar = make('b'), col = make('div', { className: 'col' }, bar);
      bar.style.height = m[key] / top * 100 + '%';
      if (i % every === 0) col.append(make('span', { textContent: date(m[0] + '-01', { month: 'short', year: 'numeric' }) }));
      cols.append(col);
      const now = m[0] === data.updated.slice(0, 7) ? ' so far' : '';
      label(graph.closest('.panel'), col, date(m[0] + '-01', { month: 'long', year: 'numeric' }) + now, say(m[key], key === 1 ? 'visitor' : 'page view'));
    });
    graph.replaceChildren(cols);
  }

  function fill() {
    const set = (k, v) => { $(`[data-n=${k}]`).textContent = v; };
    set('visitors', num(data.visitors)); set('views', num(data.views)); set('countries', num(data.countries.length));
    set('updated', `Updated ${date(data.updated, { month: 'long', day: 'numeric', year: 'numeric' })}.`);
    $('.places').replaceChildren(...data.countries.slice(0, 8).map(([, name, n]) => make('li', {}, make('span', { textContent: name }), make('b', { textContent: num(n) }))));
    if (data.unknown) $('.places').append(make('li', { className: 'none' }, make('span', { textContent: 'Not known' }), make('b', { textContent: num(data.unknown) })));
    $('tbody').replaceChildren(...data.months.map(m => {
      const head = make('th', { textContent: date(m[0] + '-01', { month: 'long', year: 'numeric' }) }); head.scope = 'row';
      return make('tr', {}, head, make('td', { textContent: num(m[1]) }), make('td', { textContent: num(m[2]) }));
    }));
  }
  const draw = () => { if (data && world) { drawMap(); drawGraph(); } };
  const get = (url, wait) => fetch(url, wait ? { signal: AbortSignal.timeout(wait) } : {}).then(r => { if (!r.ok) throw r.status; return r.json(); });

  box.querySelectorAll('.pick button').forEach(b => b.addEventListener('click', () => {
    key = +b.dataset.k;
    box.querySelectorAll('.pick button').forEach(x => x.setAttribute('aria-pressed', x === b));
    if (data) drawGraph();
  }));
  let width = innerWidth, timer;
  addEventListener('resize', () => { if (innerWidth !== width) { width = innerWidth; clearTimeout(timer); timer = setTimeout(draw, 150); } });

  // Load when the section is close: saved numbers first, then fresh ones if they can be reached
  new IntersectionObserver(async (seen, watch) => {
    if (!seen.some(s => s.isIntersecting)) return;
    watch.disconnect();
    try {
      [data, world] = await Promise.all([get('visitors.json'), get('assets/world.json')]);
      draw();
      if (box.dataset.live) {
        const fresh = await get(box.dataset.live, 20000);
        if (fresh.visitors && fresh.months.length && fresh.countries.length) { data = fresh; fill(); draw(); }
      }
    } catch (e) { console.warn('Visitor numbers could not be refreshed', e); }
  }, { rootMargin: '600px' }).observe(box);
})();
