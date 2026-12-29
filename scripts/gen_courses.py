#!/usr/bin/env python3
"""Courses generator for Mansoor Khan Academy.
Run from the repo root:  python3 scripts/gen_courses.py
Builds /courses/ hub + category pages + generated course pages, Urdu and English.
Only categories that contain at least one course are published.
Hand-made courses (custom=True, e.g. Tajweed) are listed but never overwritten."""
import os, json, html, sys
SITE = "https://mansoorkhanacademy.github.io"
OG = SITE + "/og-image.png"
E = lambda s: html.escape(s, quote=True)
J = lambda d: '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>'

CATS = {
 "islamic": dict(ur="دینی کورسز", en="Islamic Courses", em="🕌",
   ur_d="قرآن اور دینی علم کے مفت کورس، مشق کے ساتھ۔", en_d="Free Quran and Islamic learning courses with practice."),
 "social-media": dict(ur="سوشل میڈیا", en="Social Media", em="📱",
   ur_d="یوٹیوب اور ٹک ٹاک پر مواد بنانا سیکھیں، عملی ٹاسک کے ساتھ۔", en_d="Learn to make content for YouTube and TikTok with hands-on tasks."),
 "online-earning": dict(ur="آن لائن ہنر اور کمائی", en="Online Skills and Earning", em="💼",
   ur_d="ایفلیٹ مارکیٹنگ اور آن لائن کام کے بنیادی ہنر۔", en_d="Affiliate marketing and basic skills for working online."),
 "ai-tech": dict(ur="اے آئی اور ٹیک", en="AI and Tech", em="🤖",
   ur_d="اے آئی ٹولز کو اپنے کام میں استعمال کرنا سیکھیں۔", en_d="Learn to use AI tools in your own work."),
 "business": dict(ur="بزنس", en="Business", em="📈",
   ur_d="سیلز، مارکیٹنگ اور مینجمنٹ کے عملی کورس۔", en_d="Practical courses in sales, marketing and management."),
}

NOEARN_UR = "کمائی کا کوئی وعدہ نہیں۔ یہ کورس ہنر اور عادت بنانے کے لیے ہے۔ نتیجہ آپ کی محنت اور بہت سی دوسری باتوں پر منحصر ہے۔"
NOEARN_EN = "No promise of earnings. This course is about building a skill and a habit. Results depend on your effort and many other factors."

# ---------- course data ----------
# Har course: courses/_data/<slug>.json  ("_" se shuru hone wali file chhor di jati hai)
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "courses", "_data")
def load_courses():
    out = []
    for f in sorted(os.listdir(DATA)):
        if not f.endswith(".json") or f.startswith("_"): continue
        try: c = json.load(open(os.path.join(DATA, f), encoding="utf-8"))
        except ValueError as e: sys.exit("%s mein JSON ghalti: %s" % (f, e))
        need = ["slug", "cat", "ur", "en"] + ([] if c.get("custom") else ["weeks", "prompts", "faq_ur", "faq_en"])
        miss = [k for k in need if k not in c]
        if miss: sys.exit("%s mein ye kam hai: %s" % (f, ", ".join(miss)))
        if c["cat"] not in CATS: sys.exit("%s: category ghalat hai: %s" % (f, c["cat"]))
        out.append(c)
    return sorted(out, key=lambda c: (c.get("order", 999), c["slug"]))
COURSES = load_courses()

# ---------- templates ----------
def pth(lang, *parts):
    p = "courses/" + ("en/" if lang == "en" else "") + "/".join(x for x in parts if x)
    return p if p.endswith("/") else p + "/"
def url(path): return SITE + "/" + path
def course_path(c, lang):
    if c.get("custom"): return c["path_" + lang]
    return pth(lang, c["cat"], c["slug"])
def used_cats(): return [k for k in CATS if any(c["cat"] == k for c in COURSES)]

def head(lang, path, alt_path, title, desc, extra=""):
    ur_u = url(path if lang == "ur" else alt_path); en_u = url(path if lang == "en" else alt_path)
    me = url(path)
    d = "rtl" if lang == "ur" else "ltr"
    return ('<!doctype html>\n<html lang="%s" dir="%s" translate="no" class="notranslate"><head><meta charset="utf-8"><meta name="google" content="notranslate"><meta name="viewport" content="width=device-width,initial-scale=1">\n'
      '<title>%s</title><meta name="description" content="%s"><link rel="canonical" href="%s"><link rel="alternate" hreflang="ur" href="%s"><link rel="alternate" hreflang="en" href="%s"><link rel="alternate" hreflang="x-default" href="%s">'
      '<meta name="robots" content="index,follow,max-image-preview:large"><meta property="og:type" content="website"><meta property="og:site_name" content="Mansoor Khan Academy"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="%s"><meta property="og:locale" content="%s"><meta name="twitter:card" content="summary_large_image">\n'
      '<link href="https://fonts.googleapis.com/css2?family=Noto+Nastaliq+Urdu&display=swap" rel="stylesheet"><link rel="stylesheet" href="/courses/style.css">\n%s</head><body>\n') % (
      lang, d, E(title), E(desc), me, ur_u, en_u, ur_u, E(title), E(desc), me, OG, "ur_PK" if lang == "ur" else "en", extra)
def bcjson(items):
    return J({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]})
def crumbs(lang, items):
    out = []
    for n, u in items[:-1]: out.append('<a href="%s">%s</a>' % (u, E(n)))
    out.append(E(items[-1][0]))
    return '<nav class="bc">' + " / ".join(out) + '</nav>\n'
T = lambda lang: dict(
  home="ہوم" if lang == "ur" else "Home", courses="کورسز" if lang == "ur" else "Courses")

def page_hub(lang):
    t = T(lang); path = pth(lang); alt = pth("en" if lang == "ur" else "ur")
    title = "مفت آن لائن کورسز | Mansoor Khan Academy" if lang == "ur" else "Free Online Courses | Mansoor Khan Academy"
    desc = ("منصور خان اکیڈمی کے مفت کورسز: دینی کورسز، سوشل میڈیا اور مزید۔ ہر کورس میں عملی ٹاسک۔" if lang == "ur"
            else "Free courses from Mansoor Khan Academy: Islamic courses, social media and more. Every course has hands-on tasks.")
    cats = used_cats()
    items = [{"@type": "ListItem", "position": i + 1, "url": url(pth(lang, k)), "name": CATS[k][lang]} for i, k in enumerate(cats)]
    extra = J({"@context": "https://schema.org", "@type": "CollectionPage", "name": t["courses"], "description": desc, "url": url(path), "inLanguage": lang,
               "isPartOf": {"@type": "WebSite", "name": "Mansoor Khan Academy", "url": SITE + "/"}, "mainEntity": {"@type": "ItemList", "itemListElement": items}}) + bcjson([(t["home"], SITE + "/"), (t["courses"], url(path))])
    h = head(lang, path, alt, title, desc, extra)
    h += crumbs(lang, [(t["home"], SITE + "/"), (t["courses"], url(path))])
    h += '<h1>%s</h1>\n<p class="lead">%s</p>\n<div class="cats">' % (t["courses"], "یہاں آپ مفت کورس پڑھ سکتے ہیں اور ساتھ ساتھ مشق کر سکتے ہیں۔ اپنی پسند کی کیٹیگری چنیں۔" if lang == "ur" else "Read free courses here and practise as you go. Choose a category.")
    for k in cats:
        n = sum(1 for c in COURSES if c["cat"] == k)
        h += '<a class="cat" href="/%s"><span class="em">%s</span><b>%s</b><span>%s</span><small>%s</small></a>' % (pth(lang, k), CATS[k]["em"], E(CATS[k][lang]), E(CATS[k][lang + "_d"]), ("%d کورس" % n) if lang == "ur" else ("%d course%s" % (n, "" if n == 1 else "s")))
    h += '</div>\n</body></html>\n'
    return path, h

def page_cat(lang, k):
    t = T(lang); path = pth(lang, k); alt = pth("en" if lang == "ur" else "ur", k)
    name = CATS[k][lang]
    title = ("%s | مفت کورسز | Mansoor Khan Academy" % name) if lang == "ur" else ("%s: Free Courses | Mansoor Khan Academy" % name)
    desc = CATS[k][lang + "_d"]
    cs = [c for c in COURSES if c["cat"] == k]
    items = [{"@type": "ListItem", "position": i + 1, "url": url(course_path(c, lang)), "name": c[lang]["title"]} for i, c in enumerate(cs)]
    extra = J({"@context": "https://schema.org", "@type": "CollectionPage", "name": name, "description": desc, "url": url(path), "inLanguage": lang, "mainEntity": {"@type": "ItemList", "itemListElement": items}}) + bcjson([(t["home"], SITE + "/"), (t["courses"], url(pth(lang))), (name, url(path))])
    h = head(lang, path, alt, title, desc, extra)
    h += crumbs(lang, [(t["home"], SITE + "/"), (t["courses"], url(pth(lang))), (name, url(path))])
    h += '<h1>%s</h1>\n<p class="lead">%s</p>\n' % (E(name), E(desc))
    for c in cs:
        h += '<h2><a href="/%s">%s</a></h2>\n<p>%s</p>\n<p><a class="btn" href="/%s">%s</a></p>\n' % (course_path(c, lang), E(c[lang]["title"]), E(c[lang]["desc"]), course_path(c, lang), "کورس کھولیں" if lang == "ur" else "Open the course")
    h += '</body></html>\n'
    return path, h

def page_course(lang, c):
    t = T(lang); k = c["cat"]; path = course_path(c, lang); alt = course_path(c, "en" if lang == "ur" else "ur")
    d = c[lang]; name = CATS[k][lang]
    title = d["title"] + " | Mansoor Khan Academy"
    faq = c["faq_" + lang]
    titles = [row[lang][0] for w in c["weeks"] for row in w["days"]]
    extra = J({"@context": "https://schema.org", "@type": "Course", "name": d["title"], "description": d["desc"], "url": url(path), "inLanguage": lang, "isAccessibleForFree": True,
               "provider": {"@type": "Organization", "name": "Mansoor Khan Academy", "sameAs": SITE + "/"}, "teaches": titles})
    extra += J({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    extra += bcjson([(t["home"], SITE + "/"), (t["courses"], url(pth(lang))), (name, url(pth(lang, k))), (d["title"], url(path))])
    h = head(lang, path, alt, title, d["desc"], extra)
    h += crumbs(lang, [(t["home"], SITE + "/"), (t["courses"], url(pth(lang))), (name, url(pth(lang, k))), (d["title"], url(path))])
    ur = lang == "ur"
    h += '<h1>%s</h1>\n<p class="lead">%s</p>\n' % (E(d["title"]), E(d["lead"]))
    h += '<div class="box"><b>%s</b><ul><li>%s</li><li>%s</li><li>%s</li></ul><p class="note">%s</p></div>\n' % (
        "کورس کیسے چلتا ہے" if ur else "How the course works",
        "ہر دن ایک ٹاسک اور ایک ثبوت۔" if ur else "One task and one proof every day.",
        "اے آئی سے مدد لیں، مگر کام اور فیصلے آپ کے اپنے ہوں۔" if ur else "Use AI for help, but the work and the decisions are yours.",
        "ثبوت صرف آپ کے اپنے لیے ہے، کسی کو بھیجنا نہیں۔" if ur else "The proof is for you only; you do not have to send it to anyone.",
        NOEARN_UR if ur else NOEARN_EN)
    n = 0
    for w in c["weeks"]:
        h += '<h2>%s</h2>\n' % E(w[lang])
        for row in w["days"]:
            n += 1
            a, b, p = row[lang]
            h += '<details%s><summary><h3>%s %d: %s</h3></summary><p><b>%s</b> %s</p><p><b>%s</b> %s</p></details>\n' % (
                " open" if n == 1 else "", "دن" if ur else "Day", n, E(a), "ٹاسک:" if ur else "Task:", E(b), "ثبوت:" if ur else "Proof:", E(p))
    h += '<h2>%s</h2>\n<p>%s</p>\n' % ("اے آئی پرامپٹس" if ur else "AI prompts you can use", "یہ پرامپٹس انگریزی میں ہیں۔ [قوسین] کی جگہ اپنی بات لکھیں۔" if ur else "Replace the text in [brackets] with your own.")
    for nm, pr in c["prompts"]: h += '<p><b>%s</b></p><pre class="pr" dir="ltr">%s</pre>\n' % (E(nm), E(pr))
    h += '<h2>%s</h2>\n' % ("اکثر پوچھے جانے والے سوال" if ur else "Frequently asked questions")
    for q, a in faq: h += '<details><summary><h3>%s</h3></summary><p>%s</p></details>\n' % (E(q), E(a))
    if c.get("video_apps"): h += '<p><a href="/apps/">%s</a></p>\n' % ("ویڈیو بنانے کے لیے ہماری ایپس دیکھیں" if ur else "See our apps for making videos")
    h += '</body></html>\n'
    return path, h

CSS_ADD = """
/* courses-sys-v1 */
html[lang=en] body{font-family:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;line-height:1.7}
.bc{font-size:.85rem;opacity:.85}.lead{font-size:1.05rem}
summary h3{display:inline;font-size:1.05rem;font-weight:normal;margin:0}
.btn{display:inline-block;background:var(--accent);color:var(--bg);padding:.2rem 1.1rem;border-radius:10px;text-decoration:none}
.note{font-size:.85rem;opacity:.85}
.cats{display:grid;grid-template-columns:repeat(auto-fit,minmax(14rem,1fr));gap:.8rem;margin:1rem 0}
.cat{display:block;border:1px solid var(--line);border-radius:14px;padding:.8rem 1rem;text-decoration:none;color:inherit;line-height:1.8}
.cat .em{font-size:1.6rem;display:block}.cat b{display:block}.cat small{opacity:.75}
.box{border:1px solid var(--line);border-radius:12px;padding:.4rem 1rem;margin:.8rem 0}
pre.pr{white-space:pre-wrap;border:1px solid var(--line);border-radius:10px;padding:.6rem;font-family:ui-monospace,Menlo,monospace;font-size:.85rem;line-height:1.6;text-align:left}
"""

def main():
    if not os.path.isdir("courses"): sys.exit("repo root mein chalaiye (courses/ nahi mila)")
    pages = {}
    for lang in ("ur", "en"):
        p, h = page_hub(lang); pages[p] = h
        for k in used_cats():
            p, h = page_cat(lang, k); pages[p] = h
        for c in COURSES:
            if not c.get("custom"):
                p, h = page_course(lang, c); pages[p] = h
    for p, h in pages.items():
        os.makedirs(p, exist_ok=True)
        open(p + "index.html", "w", encoding="utf-8").write(h)
    css = open("courses/style.css", encoding="utf-8").read()
    if "courses-sys-v1" not in css:
        open("courses/style.css", "w", encoding="utf-8").write(css.rstrip("\n") + "\n" + CSS_ADD)
    print("pages written:", len(pages))
    for p in sorted(pages): print(" ", p)
if __name__ == "__main__": main()
