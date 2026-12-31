/* Mansoor Khan Academy — Universal Course Progress Engine
 * Local-device progress storage. Shared by interactive and static course pages.
 */
(function (global) {
  'use strict';
  const PREFIX = 'mka-course-progress-v2:';
  function safeRead(key) {
    try { const raw = localStorage.getItem(key); return raw ? JSON.parse(raw) : null; }
    catch (_) { return null; }
  }
  function safeWrite(key, value) {
    try { localStorage.setItem(key, JSON.stringify(value)); return true; }
    catch (_) { return false; }
  }
  function open(options) {
    options = options || {};
    const id = String(options.id || '').trim();
    if (!id) throw new Error('MKAProgress.open requires a stable course id.');
    const key = PREFIX + id;
    const legacyKey = options.legacyKey || null;
    return {
      key,
      load() {
        const current = safeRead(key);
        if (current && current.schema === 2 && current.data && typeof current.data === 'object') return current.data;
        if (legacyKey) {
          const legacy = safeRead(legacyKey);
          if (legacy && typeof legacy === 'object') {
            safeWrite(key, { schema: 2, data: legacy, updatedAt: Date.now() });
            return legacy;
          }
        }
        return null;
      },
      save(data) {
        if (!data || typeof data !== 'object') return false;
        return safeWrite(key, { schema: 2, data, updatedAt: Date.now() });
      },
      clear() {
        try { localStorage.removeItem(key); return true; } catch (_) { return false; }
      }
    };
  }
  function normalizedCourseId() {
    let path = location.pathname.replace(/\/+$/, '') || '/';
    path = path.replace(/^\/courses\/en(?=\/)/, '/courses');
    return path.replace(/^\//, '').replace(/\//g, ':') || 'course';
  }
  function attachStatic(options) {
    options = options || {};
    const id = options.id || normalizedCourseId();
    const legacyPath = location.pathname.replace(/\/+$/, '') || '/';
    const store = open({ id, legacyKey: 'mka-course-progress-v1:' + legacyPath });
    const headings = Array.from(document.querySelectorAll('h3')).filter(h =>
      /^(?:day|lesson|دن|سبق)\s*[0-9۰-۹١-٩]+/i.test((h.textContent || '').trim())
    );
    if (!headings.length) return null;
    const saved = store.load() || {};
    const state = {
      done: Array.isArray(saved.done) ? saved.done.filter(Number.isInteger) : [],
      last: Number.isInteger(saved.last) ? saved.last : 0
    };
    const isUrdu = /^ur/i.test(document.documentElement.lang || '');
    const words = isUrdu
      ? { title: 'آپ کی کورس پراگریس', completed: 'اسباق مکمل', mark: 'سبق مکمل کریں', undo: '✓ مکمل · واپس کریں', resume: 'یہاں سے جاری رکھیں' }
      : { title: 'Your course progress', completed: 'lessons completed', mark: 'Mark lesson complete', undo: '✓ Completed · Undo', resume: 'Continue learning' };
    const panel = document.createElement('section');
    panel.className = 'mka-progress-panel';
    panel.setAttribute('aria-live', 'polite');
    panel.style.cssText = 'margin:1rem 0;padding:1rem;border:1px solid #9ca3af;border-radius:14px;background:var(--card,#f8fafc);color:inherit';
    panel.innerHTML = '<strong class="mka-progress-title"></strong><div style="height:8px;background:#d1d5db;border-radius:8px;margin:.65rem 0;overflow:hidden"><div class="mka-progress-bar" style="height:100%;width:0;background:#16a34a;transition:width .2s"></div></div><p class="mka-progress-summary" style="margin:.25rem 0;font-size:.92em"></p><button class="mka-progress-resume" type="button" style="font:inherit;padding:.45rem .8rem;border:1px solid currentColor;border-radius:8px;background:transparent;color:inherit"></button>';
    panel.querySelector('.mka-progress-title').textContent = words.title;
    panel.querySelector('.mka-progress-resume').textContent = words.resume;
    const first = headings[0], h1 = document.querySelector('h1');
    if (h1) h1.insertAdjacentElement('afterend', panel);
    else first.insertAdjacentElement('beforebegin', panel);
    function persist() { store.save(state); }
    function paint() {
      state.done = state.done.filter((n, i, a) => Number.isInteger(n) && n >= 0 && n < headings.length && a.indexOf(n) === i);
      const count = state.done.length;
      panel.querySelector('.mka-progress-bar').style.width = (count / headings.length * 100) + '%';
      panel.querySelector('.mka-progress-summary').textContent = count + ' / ' + headings.length + ' ' + words.completed;
      headings.forEach((heading, index) => {
        const host = heading.closest('details') || heading;
        let button = host.nextElementSibling;
        if (!button || !button.classList || !button.classList.contains('mka-done') || Number(button.dataset.for) !== index) {
          button = document.createElement('button');
          button.type = 'button';
          button.className = 'mka-done';
          button.dataset.for = String(index);
          button.style.cssText = 'display:inline-block;margin:.35rem .4rem;padding:.25rem .65rem;border:1px solid currentColor;border-radius:8px;background:transparent;color:inherit;font:inherit;font-size:.85em';
          host.insertAdjacentElement('afterend', button);
          button.addEventListener('click', () => {
            state.done = state.done.includes(index) ? state.done.filter(x => x !== index) : state.done.concat(index);
            state.last = index; persist(); paint();
          });
        }
        const complete = state.done.includes(index);
        button.textContent = complete ? words.undo : words.mark;
        button.setAttribute('aria-pressed', String(complete));
      });
    }
    panel.querySelector('.mka-progress-resume').addEventListener('click', () => {
      const target = headings[Math.max(0, Math.min(state.last, headings.length - 1))];
      const details = target.closest('details');
      if (details) details.open = true;
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
    });
    headings.forEach((heading, index) => {
      heading.addEventListener('click', () => { state.last = index; persist(); });
    });
    let ticking = false;
    window.addEventListener('scroll', () => {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(() => {
        let best = 0;
        headings.forEach((heading, index) => {
          if (heading.getBoundingClientRect().top < window.innerHeight * .45) best = index;
        });
        if (best > state.last) { state.last = best; persist(); }
        ticking = false;
      });
    }, { passive: true });
    paint();
    return { store, state, headings };
  }
  let player = null;
  function openPlayer(options) { player = open(options); return player; }
  document.addEventListener('click', () => {
    if (!player || typeof L !== 'number' || typeof S !== 'number') return;
    player.save({ version: 1, L, S,
      solved: typeof solved === 'object' ? solved : {},
      ticked: typeof ticked === 'object' ? ticked : {} });
  });
  global.MKAProgress = Object.freeze({ open: openPlayer, attachStatic, version: 2 });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', () => attachStatic(), { once: true });
  else attachStatic();
})(window);
