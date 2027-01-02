#!/usr/bin/env python3
"""Builds app-catalog.json for the Android app. Run from the repo root."""
import os, re, json, glob, html, urllib.parse
cfg = json.load(open("site.config.json", encoding="utf-8"))
SITE = cfg["siteUrl"].rstrip("/") + "/"
UR = {"apps/": "ایپس", "Websites/": "ویب سائٹس", "personalized-printables/": "پرنٹ ایبلز", "blog/": "بلاگ"}

def tool_art():
    # folder -> picture, read from the Tools page so the app matches the website
    if not os.path.isfile("Tools/index.html"): return {}
    s = open("Tools/index.html", encoding="utf-8", errors="ignore").read()
    css = dict(re.findall(r"""\.tool\[data-thumb="(\d+)"\]::before\{background-image:url\('/([^']+)'\)""", s))
    art = {}
    for n, card in re.findall(r'<article\b[^>]*data-thumb="(\d+)"[^>]*>(.*?)</article>', s, re.S):
        h = re.search(r'href="(?:https://mansoorkhanacademy\.github\.io)?/(Tools/[^"#?]+/)"', card)
        if h and n in css: art[urllib.parse.unquote(h.group(1))] = css[n]
    return art

def picture(folder, s):
    art = tool_art().get(folder)
    if art: return art
    key = folder.strip("/").replace("/", "-")
    for f in ("img/banners/%s.webp" % key, "img/banners/%s.jpg" % key, "img/banners/%s.png" % key,
              folder + "feature.png"):
        if os.path.isfile(f): return f
    m = re.search(r'<meta[^>]+property="og:image"[^>]+content="([^"]+)"', s)
    if m and m.group(1).startswith(SITE) and not m.group(1).endswith(("/og-image.png", "/tools-og.png", "/icon.png")):
        return m.group(1)[len(SITE):]
    f = "img/banners/%s.svg" % key
    return f if os.path.isfile(f) else ""

def page(path):
    s = open(path, encoding="utf-8", errors="ignore").read()
    if re.search(r'<meta[^>]+name=["\']robots["\'][^>]+noindex', s, re.I): return None
    t = re.search(r"<title[^>]*>(.*?)</title>", s, re.S | re.I)
    d = re.search(r'<meta\s+name=["\']description["\']\s+content=(["\'])(.*?)\1', s, re.S | re.I)
    folder = os.path.dirname(path).replace(os.sep, "/") + "/"
    title = html.unescape(t.group(1)).split("|")[0].strip() if t else folder.rstrip("/").split("/")[-1]
    item = dict(id=folder, title=dict(ur=title, en=title),
                desc=html.unescape(d.group(2)).strip() if d else "", url=SITE + folder)
    img = picture(folder, s)
    if img: item["image"] = SITE + img
    return item

def children(folder):
    out = [page(p) for p in sorted(glob.glob(folder + "*/index.html"))]
    return [x for x in out if x and x["id"] not in cfg.get("excludeFromSitemap", [])]

def read(p): return json.load(open(p, encoding="utf-8"))
cats = read("courses/_data/_categories.json")
courses = [read(p) for p in glob.glob("courses/_data/*.json") if not os.path.basename(p).startswith("_")]
courses.sort(key=lambda c: (c.get("order", 999), c["slug"]))

def course(c):
    def path(l):
        return c["path_" + l] if c.get("custom") else "courses/%s%s/%s/" % ("en/" if l == "en" else "", c["cat"], c["slug"])
    return dict(id=c["slug"], title={l: c[l]["title"] for l in ("ur", "en")},
                desc={l: c[l]["desc"] for l in ("ur", "en")}, url={l: SITE + path(l) for l in ("ur", "en")})

categories = []
for k, v in cats.items():
    cs = [course(c) for c in courses if c["cat"] == k]
    if cs: categories.append(dict(id=k, icon=v["em"], title=dict(ur=v["ur"], en=v["en"]), courses=cs))

sections = [dict(id="courses", title=dict(ur="کورسز", en="Courses"), categories=categories)]
tools = children("Tools/")
if tools: sections.append(dict(id="tools", title=dict(ur="ٹولز", en="Tools"), items=tools))
for folder, label in cfg.get("labels", {}).items():
    if folder in ("courses/", "about/") or folder.startswith("Tools/") or not os.path.isfile(folder + "index.html"): continue
    sections.append(dict(id=folder, title=dict(ur=UR.get(folder, label), en=label), url=SITE + folder, items=children(folder)))

catalog = dict(version=1, site=SITE,
    about=dict(url=SITE + "about/", intro=dict(ur="منصور خان اکیڈمی: درگئی، ملاکنڈ سے مفت کورسز، ٹولز اور ایپس۔",
                                               en="Mansoor Khan Academy: free courses, tools and apps from Dargai, Malakand.")),
    sections=sections)
json.dump(catalog, open("app-catalog.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("app-catalog.json: %d categories, %d courses, %d tools" % (len(categories), sum(len(c["courses"]) for c in categories), len(tools)))
