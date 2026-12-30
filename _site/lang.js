/* Mansoor Khan Academy: English <-> Urdu switch for the whole site.
   One file, loaded on every page. Uses Google's website translator behind
   a custom button; the choice is remembered on all pages. */
(function () {
  if (window.__mkaLang) return;
  window.__mkaLang = 1;
  var COOKIE = "googtrans";
  var maxAge = 60 * 60 * 24 * 365;

  function cookieVal() {
    var m = document.cookie.match(/(?:^|;\s*)googtrans=([^;]*)/);
    return m ? decodeURIComponent(m[1]) : "";
  }
  function setCookie(v) {
    document.cookie = COOKIE + "=" + v + "; path=/; max-age=" + maxAge + "; SameSite=Lax";
  }
  function clearCookie() {
    document.cookie = COOKIE + "=; path=/; max-age=0";
    document.cookie = COOKIE + "=; path=/; expires=Thu, 01 Jan 1970 00:00:00 GMT";
  }

  var qs = /[?&]lang=(ur|en)\b/.exec(location.search);
  if (qs) {
    if (qs[1] === "ur") setCookie("/en/ur"); else clearCookie();
  }
  var urdu = cookieVal() === "/en/ur";

  // keep code, emails and phone numbers as they are (but translate button labels)
  function protect() {
    var list = document.querySelectorAll("code,pre,[data-notranslate]");
    var i, el;
    for (i = 0; i < list.length; i++) mark(list[i]);
    list = document.querySelectorAll("a[href^='mailto:'],a[href^='https://wa.me'],a[href^='tel:']");
    for (i = 0; i < list.length; i++) {
      el = list[i];
      var tx = el.textContent || "";
      if (tx.indexOf("@") > -1 || /\d{6,}/.test(tx.replace(/[\s+\-]/g, ""))) mark(el);
    }
  }
  function mark(el) {
    el.classList.add("notranslate");
    el.setAttribute("translate", "no");
  }

  var css = document.createElement("style");
  css.textContent =
    "#mka-lang{position:fixed;bottom:max(16px,env(safe-area-inset-bottom));left:14px;z-index:2147483000;" +
    "font:600 14px/1 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;background:#111827;color:#fff;" +
    "border:1px solid rgba(255,255,255,.35);border-radius:999px;padding:9px 14px;cursor:pointer;" +
    "box-shadow:0 2px 10px rgba(0,0,0,.25);direction:ltr}" +
    "#mka-lang:hover{background:#1f2937}" +
    ".goog-te-banner-frame,.skiptranslate iframe,#goog-gt-tt,.goog-tooltip,.goog-te-balloon-frame{display:none!important}" +
    ".goog-text-highlight{background:none!important;box-shadow:none!important}" +
    "body{top:0!important}" +
    "html{overflow-x:hidden}body{overflow-x:clip}";
  document.head.appendChild(css);

  function build() {
    protect();
    var hasMenu = !!(window.__mkaNav || document.getElementById("mka-nav"));
    var b = hasMenu ? null : document.createElement("button");
    if (b) {
    b.id = "mka-lang";
    b.type = "button";
    b.className = "notranslate";
    b.setAttribute("translate", "no");
    b.textContent = urdu ? "English" : "اردو";
    b.setAttribute("aria-label", urdu ? "Switch to English" : "اردو میں دیکھیں");
    b.onclick = function () {
      if (urdu) clearCookie(); else setCookie("/en/ur");
      location.reload();
    };
    document.body.appendChild(b);
    }

    if (!urdu) return;
    document.documentElement.setAttribute("lang", "ur");
    document.documentElement.setAttribute("dir", "rtl");
    var holder = document.createElement("div");
    holder.id = "mka-gt";
    holder.className = "notranslate";
    holder.style.cssText = "position:fixed;left:0;top:0;width:1px;height:1px;overflow:hidden;opacity:0;pointer-events:none";
    document.body.appendChild(holder);
    window.__mkaGtInit = function () {
      new google.translate.TranslateElement(
        { pageLanguage: "en", includedLanguages: "ur,en", autoDisplay: false }, "mka-gt");
    };
    var s = document.createElement("script");
    s.src = "https://translate.google.com/translate_a/element.js?cb=__mkaGtInit";
    s.async = true;
    document.head.appendChild(s);
  }

  if (document.body) build(); else document.addEventListener("DOMContentLoaded", build);
})();
