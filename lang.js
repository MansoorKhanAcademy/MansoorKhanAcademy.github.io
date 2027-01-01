/* Mansoor Khan Academy: English <-> Urdu switch.
   Koi machine translation nahi: har zaban ka apna asal page khulta hai. */
(function () {
  if (window.__mkaLang) return;
  window.__mkaLang = 1;

  /* purani Google Translate cookie har domain se mitayen */
  function clearOld() {
    var host = location.hostname, past = "googtrans=; path=/; expires=Thu, 01 Jan 1970 00:00:00 GMT";
    document.cookie = past;
    document.cookie = past + "; domain=" + host;
    document.cookie = past + "; domain=." + host;
  }
  clearOld();

  function isUrdu() {
    if (/\/courses\/en\//.test(location.pathname)) return false;
    return /^\/ur(\/|$)/.test(location.pathname) || /^ur/i.test(document.documentElement.lang || "");
  }

  function go(to) {
    var alt = document.querySelector('link[rel="alternate"][hreflang="' + to + '"]');
    if (alt) { location.href = new URL(alt.href, location.href).pathname; return; }
    var p = location.pathname;
    var other = to === "ur" ? "/ur" + p : p.replace(/^\/ur(?=\/)/, "");
    var home = to === "ur" ? "/ur/" : "/";
    fetch(other, { method: "HEAD" })
      .then(function (r) { location.href = r.ok ? other : home; })
      .catch(function () { location.href = home; });
  }

  function build() {
    /* menu ho to us ka button kaam karta hai */
    if (window.__mkaNav || document.getElementById("mka-nav")) return;
    var urdu = isUrdu();
    var b = document.createElement("button");
    b.id = "mka-lang";
    b.type = "button";
    b.textContent = urdu ? "English" : "اردو";
    b.style.cssText = "position:fixed;bottom:16px;left:14px;z-index:2147483000;font:600 14px/1 system-ui,sans-serif;" +
      "background:#111827;color:#fff;border:1px solid rgba(255,255,255,.35);border-radius:999px;padding:9px 14px;direction:ltr";
    b.onclick = function () {
      if (window.mkaPageLang) { window.mkaPageLang(); return; }
      go(isUrdu() ? "en" : "ur");
    };
    document.body.appendChild(b);
  }

  var asked = /[?&]lang=(ur|en)\b/.exec(location.search);
  function start() {
    if (asked && (asked[1] === "ur") !== isUrdu()) { go(asked[1]); return; }
    build();
  }
  if (document.readyState === "complete") start(); else window.addEventListener("load", start);
})();
