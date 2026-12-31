/* Mansoor Khan Academy: shared site menu.
   The menu is built from /pages.json, which is generated automatically on every publish,
   so a new page shows up here by itself. The list below is only a fallback. */
(function () {
  if (window.__mkaNav || document.getElementById('mka-nav') || window.parent !== window) return;
  window.__mkaNav = 1;
  var self = document.currentScript;
  var hideHeader = !!(self && self.hasAttribute('data-hide-header'));
  var path = decodeURIComponent(location.pathname).toLowerCase().replace(/index\.html$/, '');
  var en = /\/courses\/en\//.test(path);
  var urdu = !en && (path === '/ur' || path.indexOf('/ur/') === 0 || /^ur(?:-|$)/i.test(document.documentElement.lang || ''));
  var UR = { 'Mansoor Khan Academy': 'منصور خان اکیڈمی', 'Home': 'ہوم', 'Tools': 'ٹولز', 'All tools': 'تمام ٹولز', 'On this page': 'اس صفحے پر', 'More': 'مزید', 'Menu': 'مینیو' };
  function tr(s) { return urdu && UR[s] ? UR[s] : s; }
  function toggleLang() {
    if (window.mkaPageLang) { window.mkaPageLang(); return; }
    var to = urdu ? 'en' : 'ur';
    document.cookie = 'googtrans=; path=/; max-age=0';
    /* PAIR-v1: pages whose real twin differs from the hreflang alternate */
    var PAIR = { '/personalized-printables/': '/ur/personalized-printables/editor/' };
    if (!urdu && PAIR[path]) { location.href = PAIR[path]; return; }
    var alt = document.querySelector('link[rel="alternate"][hreflang="' + to + '"]');
    if (alt && alt.getAttribute('href')) { location.href = new URL(alt.href, location.href).pathname; return; }
    var home = urdu ? '/' : '/ur/';
    var other = urdu ? location.pathname.replace(/^\/ur(?=\/)/, '') : '/ur' + location.pathname;
    fetch(other, { method: 'HEAD' }).then(function (r) { location.href = r.ok ? other : home; }).catch(function () { location.href = home; });
  }
  /* [English label, English url, Urdu label, Urdu url] */
  var TOOLS = [
    ['All tools', '/Tools/', 'تمام ٹولز', '/ur/Tools/'],
    ['AI Video Editor', '/Tools/video-editor/', 'اے آئی ویڈیو ایڈیٹر', '/ur/Tools/video-editor/'],
    ['Video to Audio', '/Tools/Video-to-Audio-Converter/', 'ویڈیو سے آڈیو', '/ur/Tools/Video-to-Audio-Converter/'],
    ['Video & Audio to Text', '/Tools/Video-%26-Audio-to-Text/', 'ویڈیو اور آڈیو سے متن', '/ur/Tools/Video-%26-Audio-to-Text/'],
    ['Image Compressor', '/Tools/image-compressor/', 'تصویر کمپریسر', '/ur/Tools/image-compressor/']
  ];
  var MAIN = [
    ['Courses', '/courses/en/', 'کورسز', '/courses/'],
    ['Apps', '/apps/', 'ایپس', '/ur/apps/'],
    ['Printables', '/personalized-printables/', 'پرنٹ ایبلز', '/ur/personalized-printables/'],
    ['Websites', '/Websites/', 'ویب سائٹس', '/ur/Websites/'],
    ['Blog', '/blog/', 'بلاگ', '/ur/blog/']
  ];
  var MORE = [
    ['Quran Tilawat', '/tilawat/', 'قرآن تلاوت', '/ur/tilawat/'],
    ['About', '/about/', 'تعارف', '/ur/about/'],
    ['Contact', '/contact/', 'رابطہ', '/ur/contact/'],
    ['Privacy Policy', '/privacy-policy/', 'رازداری کی پالیسی', '/ur/privacy-policy/'],
    ['Terms', '/terms/', 'شرائط', '/ur/terms/']
  ];
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;'); }
  function on(h) { try { return decodeURIComponent(h).toLowerCase() === path; } catch (e) { return false; } }
  function a(label, href) {
    return '<a ' + (on(href) ? 'class="on" ' : '') + 'href="' + esc(href) + '"' + (/^https?:/.test(href) ? ' target="_blank" rel="noopener"' : '') + '>' + esc(label) + '</a>';
  }
  var CSS = '<style>' +
    ':host{display:block;position:fixed;top:0;left:0;right:0;width:100%;z-index:2147483000;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}' +
    '*{box-sizing:border-box}' +
    '.bar{background:rgba(8,12,26,.94);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border-bottom:1px solid rgba(255,255,255,.14);color:#f4f6ff}' +
    '.in{max-width:1180px;margin:0 auto;padding:0 14px;height:52px;display:flex;align-items:center;justify-content:space-between;gap:10px}' +
    '.logo{display:flex;align-items:center;gap:9px;color:#fff;text-decoration:none;font-weight:800;font-size:.95rem;white-space:nowrap}' +
    '.logo .avatar{width:38px;height:38px;flex:0 0 38px;display:block;overflow:hidden;border-radius:50%;background:#fff;border:1px solid rgba(255,255,255,.55)}' +
    '.logo .avatar img{display:block;width:100%;height:100%;max-width:none;object-fit:cover;transform:scale(1.62)}' +
    'nav{display:flex;align-items:center;gap:4px}' +
    'nav a,.dd>button{color:#c3cbe3;text-decoration:none;font:600 .9rem inherit;font-family:inherit;padding:8px 12px;border-radius:10px;background:none;border:0;cursor:pointer;white-space:nowrap}' +
    'nav a:hover,.dd>button:hover,nav a.on,.dd>button.on{color:#fff;background:rgba(255,255,255,.1)}' +
    '.dd{position:relative}' +
    '.menu{display:none;position:absolute;top:100%;left:0;min-width:240px;margin-top:6px;padding:6px;background:#0d1428;border:1px solid rgba(255,255,255,.16);border-radius:14px;box-shadow:0 18px 40px rgba(0,0,0,.5)}' +
    '.dd.open .menu{display:block}.menu a{display:block;padding:10px 12px}' +
    '.burger{display:none;width:42px;height:38px;border-radius:10px;border:1px solid rgba(255,255,255,.2);background:rgba(255,255,255,.07);color:#fff;font-size:1.2rem;cursor:pointer}' +
    '@media(max-width:1020px){.burger{display:block}nav{display:none;position:absolute;left:0;right:0;top:52px;max-height:calc(100vh - 52px);overflow:auto;flex-direction:column;align-items:stretch;gap:2px;padding:10px 14px 14px;background:#0a0f20;border-bottom:1px solid rgba(255,255,255,.14)}' +
    '.bar.open nav{display:flex}nav a,.dd>button{padding:12px;text-align:left;width:100%}.dd .menu{display:block;position:static;margin:0 0 0 10px;padding:0;background:none;border:0;box-shadow:none}}' +
    '@media(min-width:1021px){.dd>button::after{content:" \\25BE"}}' +
    '.lg{order:3;padding:7px 14px;border-radius:999px;border:1px solid rgba(255,255,255,.3);background:rgba(255,255,255,.08);color:#fff;font-size:.85rem;font-weight:700;font-family:inherit;cursor:pointer;white-space:nowrap}.lg:hover{background:rgba(255,255,255,.18)}' +
    'nav{order:2;margin-inline-start:auto}.burger{order:4}' +
    '.bar[dir=rtl] .menu{left:auto;right:0}' +
    '.bar[dir=rtl]{font-family:"Noto Sans Arabic",Tahoma,system-ui,sans-serif}' +
    '@media(max-width:400px){.logo{font-size:.82rem}.lg{padding:6px 10px}}' +
    '@media(max-width:1020px){.lg{margin-inline-start:auto}nav{margin:0}.bar[dir=rtl] nav a,.bar[dir=rtl] .dd>button{text-align:right}.bar[dir=rtl] .dd .menu{margin:0 10px 0 0}}' +
    '.bar .th{margin-inline-start:0}' +
    '.tile{display:flex;align-items:center;gap:5px}.tile i{font-style:normal}.small{display:none}' +
    '@media(max-width:1020px){.bar.open nav{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;padding:12px}' +
    '.bar nav a.tile,.bar[dir] nav a.tile{flex-direction:column;justify-content:center;text-align:center;padding:12px 4px;white-space:normal;font-size:.82rem;background:#151d36;border:1px solid rgba(255,255,255,.1);border-radius:14px}' +
    '.tile i{font-size:1.5rem}.small{display:flex;grid-column:1/-1;justify-content:center;border-top:1px solid rgba(255,255,255,.12);padding-top:6px}.bar[dir] .small a{width:auto;padding:6px 10px;font-size:.78rem}}' +
    '@media(min-width:1021px){.tile i{display:none}}' +
    '</style>';

  var favicon = document.createElement('link');
  favicon.rel = 'icon'; favicon.type = 'image/svg+xml'; favicon.href = '/favicon.svg';
  document.head.appendChild(favicon);

  var host = document.createElement('div');
  host.id = 'mka-nav';
  host.style.cssText = 'display:block;position:fixed;top:0;left:0;right:0;width:100%;z-index:2147483000;margin:0';
  var root = host.attachShadow ? host.attachShadow({ mode: 'open' }) : host;

  function links(list) { return list.map(function (i) { return a(urdu ? i[2] : i[0], urdu ? i[3] : i[1]); }).join(''); }
  function drop(id, label, html) {
    return '<div class="dd" id="' + id + '"><button type="button" aria-haspopup="true" aria-expanded="false">' + tr(label) + '</button><div class="menu">' + html + '</div></div>';
  }
  /* Light / dark switch: follows the device until the visitor picks one */
  var saved = null;
  try { saved = localStorage.getItem('mka-theme'); } catch (e) {}
  if (saved !== 'light' && saved !== 'dark') saved = null;
  function isDark() { return saved ? saved === 'dark' : window.matchMedia('(prefers-color-scheme: dark)').matches; }
  function walk(rules) {
    [].slice.call(rules).forEach(function (r) {
      if (r.media) {
        var orig = r.mkaMedia || r.media.mediaText;
        if (/prefers-color-scheme/.test(orig)) {
          r.mkaMedia = orig;
          r.media.mediaText = orig.replace(/\(\s*prefers-color-scheme\s*:\s*(dark|light)\s*\)/g, function (m, mode) {
            return mode === saved ? '(min-width: 0px)' : '(max-width: 0px)';
          });
        }
      }
      if (r.cssRules) walk(r.cssRules);
    });
  }
  /* Tool pages were written dark-only: these are their light colors */
  var L = 'html.mka-tool[data-theme="light"]';
  var LIGHT = L + '{--bg:#f7f8fc;--card:#ffffff;--line:rgba(15,23,42,.14);--ink:#111827;--muted:#4b5563;color-scheme:light}' +
    L + ' a{color:#6d28d9}' + L + ' .b{color:#fff}' + L + ' .b.alt{color:#111827;background:#eef0f6}' +
    L + ' header{background:rgba(255,255,255,.85)}' + L + ' nav a:hover,' + L + ' .chipnav a:hover{color:#111827}' +
    L + ' .crumb a,' + L + ' .chipnav a,' + L + ' footer a{color:#4b5563}' + L + ' .logo,' + L + ' .rel a{color:#111827}' +
    L + ' .glow{opacity:.35}' + L + ' .grad{background-image:linear-gradient(90deg,#6d28d9,#be185d,#0e7490)}' +
    L + ' input[type=text],' + L + ' input[type=number],' + L + ' input[type=date],' + L + ' select,' + L + ' textarea,' + L + ' .res{background:#f1f3f9}' +
    L + ' .chips button{background:#eef0f6}' + L + ' .msg.ok{color:#15803d}' + L + ' .msg.bad{color:#b91c1c}';
  function applyTheme() {
    var html = document.documentElement;
    if (getComputedStyle(html).getPropertyValue('--bg').trim() === '#070b18') {
      html.classList.add('mka-tool');
      if (!document.getElementById('mka-light')) {
        var st = document.createElement('style');
        st.id = 'mka-light';
        st.textContent = LIGHT;
        document.head.appendChild(st);
      }
    }
    html.setAttribute('data-theme', isDark() ? 'dark' : 'light');
    if (!saved) return;
    html.style.colorScheme = saved;
    [].slice.call(document.styleSheets).forEach(function (sh) { try { walk(sh.cssRules); } catch (e) {} });
  }
  applyTheme();
  document.addEventListener('DOMContentLoaded', applyTheme);
  window.addEventListener('load', applyTheme);

  function render() {
    var secs = hideHeader ? [].slice.call(document.querySelectorAll('body section[id]')).map(function (s) { var h = s.querySelector('h2'); return h ? [h.textContent.trim(), '#' + s.id] : null; }).filter(Boolean) : [];
    var home = urdu ? '/ur/' : '/';
    root.innerHTML = CSS +
      '<div class="bar" id="bar" dir="' + (urdu ? 'rtl' : 'ltr') + '"><div class="in">' +
      '<a class="logo" href="' + home + '"><span class="avatar"><img src="/logo-mansoor.png" alt="" width="38" height="38"></span><span>' + tr('Mansoor Khan Academy') + '</span></a>' +
      '<button class="lg notranslate" id="lg" translate="no" type="button">\uD83C\uDF10 ' + (urdu ? 'English' : 'اردو') + '</button>' +
      '<button class="lg th notranslate" id="th" translate="no" type="button" aria-label="Light / dark">' + (isDark() ? '\u2600\uFE0F' : '\uD83C\uDF19') + '</button>' +
      '<button class="burger" id="bg" aria-label="' + tr('Menu') + '" aria-expanded="false">&#9776;</button>' +
      '<nav aria-label="' + tr('Menu') + '">' + [
        ['🏠', ['Home', '/', 'ہوم', '/ur/']], ['🛠️', ['Tools', '/Tools/', 'ٹولز', '/ur/Tools/']], ['🎓', MAIN[0]],
        ['📱', MAIN[1]], ['🖨️', MAIN[2]], ['🌐', MAIN[3]], ['📝', MAIN[4]], ['📖', ['Tilawat', '/tilawat/', 'تلاوت', '/ur/tilawat/']], ['👤', MORE[1]]
      ].map(function (t) { return '<a class="tile" href="' + (urdu ? t[1][3] : t[1][1]) + '"><i aria-hidden="true">' + t[0] + '</i>' + (urdu ? t[1][2] : t[1][0]) + '</a>'; }).join('') +
      '<div class="small">' + links(MORE.slice(2)) + '</div>' +
      '</nav></div></div>';
    var bar = root.querySelector('#bar');
    root.querySelector('#lg').addEventListener('click', toggleLang);
    root.querySelector('#th').addEventListener('click', function () {
      saved = isDark() ? 'light' : 'dark';
      try { localStorage.setItem('mka-theme', saved); } catch (e) {}
      applyTheme();
      this.textContent = saved === 'dark' ? '\u2600\uFE0F' : '\uD83C\uDF19';
    });
    root.querySelector('#bg').addEventListener('click', function () { var o = bar.classList.toggle('open'); this.setAttribute('aria-expanded', o); });
    [].slice.call(root.querySelectorAll('.dd')).forEach(function (d) {
      d.querySelector('button').addEventListener('click', function (e) {
        e.stopPropagation(); var o = !d.classList.contains('open'); closeAll(); d.classList.toggle('open', o); this.setAttribute('aria-expanded', o);
      });
    });
  }
  function closeAll() { [].slice.call(root.querySelectorAll('.dd')).forEach(function (d) { d.classList.remove('open'); }); }
  document.addEventListener('click', closeAll);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { closeAll(); var b = root.querySelector('#bar'); if (b) b.classList.remove('open'); } });

  function mount() {
    document.body.insertBefore(host, document.body.firstChild);
    var mkaOneLang = function () {
      if (!host.getClientRects().length || document.getElementById('mka-one-lang')) return;
      var course = /^\/(ur\/)?courses\/(affiliate-marketing|ecommerce|freelancing)\//.test(location.pathname);
      var st = document.createElement('style');
      st.id = 'mka-one-lang';
      st.textContent = '#mka-lang' + (course ? ',#lang' : '') + '{display:none!important}';
      document.head.appendChild(st);
    };
    mkaOneLang();
    window.addEventListener('load', mkaOneLang);
    var cs = getComputedStyle(document.body);
    document.body.style.boxSizing = 'border-box';
    document.body.style.paddingTop = (parseFloat(cs.paddingTop) || 0) + 52 + 'px';
    if (hideHeader) { var st = document.createElement('style'); st.textContent = 'body>header{display:none!important}'; document.head.appendChild(st); }
    shift(); setTimeout(shift, 1200);
  }
  /* Pages with their own sticky/fixed top bar: move it below the menu so nothing is hidden */
  function shift() {
    var all = document.body.querySelectorAll('*'), vh = window.innerHeight;
    for (var i = 0; i < all.length; i++) {
      var el = all[i]; if (el === host) continue;
      var c = getComputedStyle(el);
      if ((c.position === 'sticky' || c.position === 'fixed') && c.top === '0px' && c.display !== 'none') {
        if (c.position === 'fixed' && el.getBoundingClientRect().height > vh * 0.4) continue;
        el.style.top = '52px';
      }
    }
  }
  render();
  if (document.body) mount(); else document.addEventListener('DOMContentLoaded', mount);
})();
