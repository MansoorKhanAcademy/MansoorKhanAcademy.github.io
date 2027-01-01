#!/usr/bin/env python3
"""AI Tools course ko list mein add karta hai. Repo root se chalayen. Baqi pages dobara nahi banata."""
import os, sys, re, json, subprocess

if not os.path.isfile("courses/ai-tools/index.html"):
    sys.exit("repo root mein chalayen (courses/ai-tools/ nahi mila)")

data = {
    "slug": "ai-tools", "cat": "ai-tech", "custom": True,
    "path_ur": "courses/ai-tools/", "path_en": "courses/ai-tools/",
    "ur": {"title": "AI Tools: پہلا قدم", "desc": "اے آئی ٹولز کا آسان تعارف، چھ اسباق، آواز اور عملی ٹاسک کے ساتھ۔ مفت۔"},
    "en": {"title": "AI Tools: First Step", "desc": "A simple introduction to AI tools in six lessons with voice and practice tasks. Free."},
    "order": 40,
}
with open("courses/_data/ai-tools.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)

sys.path.insert(0, "scripts")
import gen_courses as g

LANG_JS = '<script src="/lang.js" defer></script>\n'
for lang in ("ur", "en"):
    hub = g.pth(lang) + "index.html"
    old = open(hub, encoding="utf-8").read()
    has_menu = "/lang.js" in old

    path, page = g.page_cat(lang, "ai-tech")
    page = page.replace("/courses/cards.js", "/courses/cards.js?v=20261231")
    if has_menu:
        page = page.replace("</body>", LANG_JS + "</body>")
    os.makedirs(path, exist_ok=True)
    with open(path + "index.html", "w", encoding="utf-8") as f:
        f.write(page)

    href = 'href="/%s"' % g.pth(lang, "ai-tech")
    if href not in old:
        cat = g.CATS["ai-tech"]
        count = "1 کورس" if lang == "ur" else "1 course"
        tile = '<a class="cat" %s><span class="em">%s</span><b>%s</b><span>%s</span><small>%s</small></a>' % (
            href, cat["em"], g.E(cat[lang]), g.E(cat[lang + "_d"]), count)
        mark = '<a class="cat" href="/%s">' % g.pth(lang, "business")
        if mark in old:
            new = old.replace(mark, tile + mark, 1)
        else:
            new = re.sub(r'(<div class="cats">)', lambda m: m.group(1) + tile, old, count=1)
        if new == old:
            sys.exit(hub + ": category list nahi mili")
        with open(hub, "w", encoding="utf-8") as f:
            f.write(new)
    print("OK", lang)

subprocess.run([sys.executable, "scripts/gen_catalog.py"], check=True)
