/* Takt Labs site script: runs the scenes only while visible, scales tile thumbnails, handles the pause button and the audit form.
   Without scripting every scene shows its finished state. Under prefers-reduced-motion nothing moves. */
(() => {
  const RM = matchMedia('(prefers-reduced-motion: reduce)');
  const live = new Set();
  const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => {
    es.forEach(e => {
      const el = e.target;
      if (e.isIntersecting) { if (!RM.matches && el.classList.contains('scene')) el.setAttribute('data-anim', ''); el.removeAttribute('data-paused'); }
      else el.setAttribute('data-paused', '');
    });
  }, { threshold: 0.12 }) : null;
  document.querySelectorAll('.swrap .scene, .belt').forEach(el => { if (io) io.observe(el); });
  RM.addEventListener && RM.addEventListener('change', () => { if (RM.matches) document.querySelectorAll('.scene[data-anim]').forEach(s => s.removeAttribute('data-anim')); });
  document.querySelectorAll('.pz').forEach(b => b.addEventListener('click', () => {
    const w = b.closest('[data-scene-wrap]'); if (!w) return;
    const on = w.toggleAttribute('data-userpause');
    b.setAttribute('aria-pressed', on ? 'true' : 'false');
    b.textContent = on ? 'Play motion' : 'Pause motion';
  }));
  document.querySelectorAll('.tt').forEach(btn => btn.addEventListener('click', () => {
    const d = document.documentElement, dark = d.getAttribute('data-theme') !== 'dark';
    d.setAttribute('data-theme', dark ? 'dark' : 'light');
    btn.setAttribute('aria-label', dark ? 'Switch to light mode' : 'Switch to dark mode');
    try { localStorage.setItem('takt-theme', dark ? 'dark' : 'light'); } catch (e) {}
  }));
  const fit = () => document.querySelectorAll('.thumb').forEach(t => {
    const w = t.clientWidth, narrow = innerWidth < 620, sw = narrow ? 420 : (w < 460 ? 440 : (w < 720 ? 700 : 1000)), s = w / sw;
    t.style.setProperty('--sw', sw + 'px'); t.style.setProperty('--s', s.toFixed(4));
    const sc = t.querySelector('.scene'); if (!sc) return;
    const h = sc.offsetHeight * s;
    if (narrow) { t.style.height = '208px'; t.style.aspectRatio = 'auto'; t.style.setProperty('--ty', '0px'); }
    else { t.style.height = ''; t.style.aspectRatio = ''; t.style.setProperty('--ty', Math.max(0, (t.clientHeight - h) / 2).toFixed(1) + 'px'); }
  });
  fit(); addEventListener('resize', fit);
  if ('ResizeObserver' in window) document.querySelectorAll('.thumb').forEach(t => new ResizeObserver(fit).observe(t));
  const f = document.getElementById('audit-form');
  if (f) {
    const msg = document.getElementById('audit-msg');
    f.addEventListener('submit', e => {
      e.preventDefault();
      msg.hidden = false;
      if (!f.checkValidity()) {
        const bad = f.querySelector(':invalid');
        msg.textContent = 'Fill in every field, with a working email, and try again.';
        if (bad) bad.focus();
        return;
      }
      msg.textContent = "This form isn't connected yet, so nothing was sent. Nothing you typed was stored.";
    });
  }
})();
