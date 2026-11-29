// Small runtime for dashboard/index.html, so the page can be
// previewed on localhost. It implements only what the page uses:
// dash.data, dash.calc, dash.draw, dash.params, dash.setParams, dash.colors.
// Also used for the public static copy on GitHub Pages (serve.py --build),
// which anyone can open without signing in.
(() => {
  // dataset id on the page -> file under data/processed/
  const FILES = {
    countries: 'countries.json',
    oos: 'oos_regions.json',
    history: 'history.json',
    lays_income: 'lays_income.json',
    gender_regions: 'gender_regions.json',
    map: 'map.json',
    sensitivity: 'sensitivity.csv',
    spotlight: 'nigeria_spotlight.json',
  };

  const raw = {};   // id -> { status, data }
  const calcs = {}; // id -> { inputs, fn }
  const draws = {}; // name -> fn(el)
  let memo = {};    // calc results for one render pass

  const readParams = () => {
    const p = {};
    new URLSearchParams(location.hash.slice(1)).forEach((v, k) => { p[k] = k === 'rate' ? Number(v) : v; });
    return p;
  };
  let params = readParams();

  function data(id) {
    if (calcs[id]) {
      if (!memo[id]) {
        const ins = calcs[id].inputs.map(data);
        if (ins.some((d) => d.status === 'error')) memo[id] = { status: 'error' };
        else if (ins.some((d) => d.status !== 'ok')) memo[id] = { status: 'loading' };
        else {
          try { memo[id] = { status: 'ok', data: calcs[id].fn(...ins.map((d) => d.data)) }; }
          catch (e) { console.error(`[preview] calc "${id}" failed`, e); memo[id] = { status: 'error' }; }
        }
      }
      return memo[id];
    }
    if (!(id in FILES)) console.warn(`[preview] unknown dataset "${id}"`);
    return raw[id] || { status: 'loading' };
  }

  let queued = false;
  function render() {
    if (queued) return;
    queued = true;
    requestAnimationFrame(() => {
      queued = false;
      memo = {};
      document.querySelectorAll('[data-draw]').forEach((el) => {
        const fn = draws[el.dataset.draw];
        if (!fn) return;
        try { fn(el); } catch (e) { console.error(`[preview] draw "${el.dataset.draw}" failed`, e); }
      });
    });
  }

  window.dash = {
    colors: ['#3b82f6', '#e8692c', '#14b8a6', '#f59e0b', '#ec4899', '#22c55e', '#a78bfa', '#94a3b8'],
    data,
    calc(id, spec) { calcs[id] = spec; render(); },
    draw(name, fn) { draws[name] = fn; render(); },
    params: () => ({ ...params }),
    setParams(next) {
      params = { ...params, ...next };
      Object.keys(params).forEach((k) => { if (params[k] == null || params[k] === '') delete params[k]; });
      history.replaceState(null, '', '#' + new URLSearchParams(params).toString());
      render();
    },
  };

  Object.entries(FILES).forEach(([id, file]) => {
    raw[id] = { status: 'loading' };
    fetch('data/' + file)
      .then((r) => { if (!r.ok) throw new Error(r.status + ' ' + file); return file.endsWith('.csv') ? r.text() : r.json(); })
      .then((body) => {
        const rows = file.endsWith('.csv') ? d3.csvParse(body) : (body.rows || body);
        raw[id] = { status: 'ok', data: rows };
      })
      .catch((e) => { console.error('[preview] failed to load', file, e); raw[id] = { status: 'error' }; })
      .finally(render);
  });

  let resizeTimer;
  addEventListener('resize', () => { clearTimeout(resizeTimer); resizeTimer = setTimeout(render, 150); });
  addEventListener('hashchange', () => { params = readParams(); render(); });

  // Local preview only: reload the page when dashboard/index.html or the data files change.
  if (!document.querySelector('meta[name="preview-live"]')) return;
  let stamp = null;
  setInterval(() => {
    fetch('/__stamp').then((r) => r.text()).then((s) => {
      if (stamp !== null && s !== stamp) location.reload();
      stamp = s;
    }).catch(() => {});
  }, 1000);
})();
