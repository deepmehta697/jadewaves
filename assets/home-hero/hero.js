/* No animation framework. One annotation, one timeout, no continuous layout loop. */
(() => {
  'use strict';
  const root = document.querySelector('[data-material-hero]');
  if (!root) return;
  let config;
  try { config = JSON.parse(root.querySelector('.mh-config').textContent); } catch (_) { return; }
  const items = config.materials;
  if (!Array.isArray(items) || !items.length) return;
  const svg = root.querySelector('.mh-overlay');
  const annotation = root.querySelector('.mh-annotation');
  const trace = root.querySelector('.mh-trace');
  const label = root.querySelector('.mh-label');
  const circles = root.querySelectorAll('.mh-marker,.mh-marker-ring');
  const controls = root.querySelector('.mh-controls');
  const toggle = root.querySelector('.mh-toggle');
  const next = root.querySelector('.mh-next');
  const counter = root.querySelector('.mh-counter');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const narrow = matchMedia(`(max-width:${config.mobileBreakpoint}px)`);
  const duration = Math.max(2500, Number(config.durationMs) || 3800);
  const restartPause = Math.max(0, Number(config.restartPauseMs) || 1100);
  let index = 0, userPaused = reduce.matches, inView = false;
  let timer = null, deadline = 0, remaining = duration, phase = 'material';
  annotation.style.setProperty('--mh-duration', `${duration}ms`);

  function position() {
    const item = items[index];
    const layout = narrow.matches && item.mobile ? item.mobile : item;
    svg.setAttribute('viewBox', (narrow.matches ? config.mobileViewBox : config.viewBox).join(' '));
    circles.forEach(circle => { circle.setAttribute('cx', item.point[0]); circle.setAttribute('cy', item.point[1]); });
    trace.setAttribute('d', layout.path.map((p, i) => `${i ? 'L' : 'M'}${p[0]} ${p[1]}`).join(' '));
    label.setAttribute('x', layout.label[0]); label.setAttribute('y', layout.label[1]);
    label.textContent = item.name;
    counter.textContent = `${String(index + 1).padStart(2, '0')} / ${String(items.length).padStart(2, '0')}`;
    root.dataset.mhMaterial = item.name;
  }
  function stopClock() {
    if (timer !== null) { clearTimeout(timer); timer = null; remaining = Math.max(0, deadline - performance.now()); }
  }
  function canRun() { return !userPaused && inView && !document.hidden; }
  function sync() {
    stopClock();
    const running = canRun();
    root.dataset.mhState = running ? 'running' : 'paused';
    toggle.setAttribute('aria-pressed', String(userPaused));
    toggle.setAttribute('aria-label', userPaused ? 'Play material animation' : 'Pause material animation');
    root.querySelector('.mh-toggle-text').textContent = userPaused ? 'Play' : 'Pause';
    if (running) { deadline = performance.now() + remaining; timer = setTimeout(advance, remaining); }
  }
  function show(n, manual = false) {
    stopClock();
    index = (n + items.length) % items.length;
    phase = 'material'; remaining = duration;
    root.removeAttribute('data-mh-show');
    root.toggleAttribute('data-mh-manual', manual);
    position();
    // Flush once per material so the CSS draw/fade restarts without a frame loop.
    void annotation.getBoundingClientRect();
    root.setAttribute('data-mh-show', '');
    sync();
  }
  function advance() {
    timer = null;
    if (phase === 'rest') { show(0); return; }
    if (index === items.length - 1 && restartPause) {
      root.removeAttribute('data-mh-show');
      phase = 'rest'; remaining = restartPause; sync();
    } else show(index + 1);
  }
  toggle.addEventListener('click', () => {
    userPaused = !userPaused;
    if (!userPaused && root.hasAttribute('data-mh-manual')) show(index);
    else sync();
  });
  next.addEventListener('click', () => show(index + 1, userPaused));
  document.addEventListener('visibilitychange', sync);
  narrow.addEventListener('change', position);
  reduce.addEventListener('change', () => { userPaused = reduce.matches; show(index, reduce.matches); });
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(entries => { inView = entries[0].isIntersecting; sync(); }, { threshold: 0.05 }).observe(root);
  } else inView = true;
  controls.hidden = false;
  show(0, reduce.matches);
})();
