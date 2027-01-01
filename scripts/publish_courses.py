#!/usr/bin/env python3
"""Courses banata hai aur un mein awaz dalta hai. Repo root se: python scripts/publish_courses.py
Tajweed aur doosre custom pages ko nahi chherta."""
import asyncio, glob, hashlib, json, os, re, subprocess, sys
from html.parser import HTMLParser

VOICES = {"ur": "ur-PK-UzmaNeural", "en": "en-US-JennyNeural"}
LANG_JS = '<script src="/lang.js" defer></script>'
VOICE_JS = '<script src="/courses/voice.js" defer></script>'

VOICE_CODE = """/* Course awaz: har details box mein Listen button */
(function(){
var en=(document.documentElement.lang||'').indexOf('en')===0,player=null,active=null;
var play=en?'\\ud83d\\udd0a Listen':'\\ud83d\\udd0a \\u0633\\u0646\\u06cc\\u06ba';
var stop=en?'\\u23f9 Stop':'\\u23f9 \\u0631\\u0648\\u06a9\\u06cc\\u06ba';
var base=location.pathname.replace(/[^\\/]*$/,'')+'audio/';
function halt(){if(player)player.pause();if(active)active.textContent=play;player=active=null;}
fetch(base+'map.json',{cache:'no-cache'}).then(function(r){return r.json();}).then(function(map){
 Array.prototype.forEach.call(document.querySelectorAll('details'),function(d,i){
  if(!map[i])return;
  var b=document.createElement('button');b.type='button';b.className='btn';b.textContent=play;
  b.onclick=function(){
   var same=active===b;halt();if(same)return;
   active=b;b.textContent=stop;player=new Audio(base+map[i]);player.onended=halt;player.play().catch(halt);
  };
  d.insertBefore(b,d.querySelector('summary').nextSibling);
 });
}).catch(function(){});
})();
"""

EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2190-\u21FF\u2300-\u23FF\u25A0-\u27BF\u2B00-\u2BFF\uFE0F\u200D\u20E3]+")

def clean(text):
    return " ".join(EMOJI.sub(" ", text).split())

MOTION_CODE = r"""/* Course motion graphics: halki animation, koi library nahi */
(function(){
 if(matchMedia('(prefers-reduced-motion: reduce)').matches||window.__mkaMotion)return;
 window.__mkaMotion=1;
 var css=document.createElement('style');
 css.textContent=
 '@keyframes mkaFloat{50%{transform:translateY(-10px) rotate(4deg)}}'+
 '@keyframes mkaBob{50%{transform:scale(1.18)}}'+
 '@keyframes mkaDown{50%{transform:translateY(7px)}}'+
 '@keyframes mkaIn{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}'+
 '@keyframes mkaFall{to{transform:translate(var(--x),105vh) rotate(720deg)}}'+
 '#stage .big{animation:mkaFloat 3s ease-in-out infinite}'+
 '#stage .row .i{display:inline-block;animation:mkaBob 2.4s ease-in-out infinite}'+
 '#stage .arrow path{animation:mkaDown 1.2s ease-in-out infinite}'+
 '.mka-in{animation:mkaIn .6s ease both}'+
 'details[open]>p{animation:mkaIn .45s ease both}'+
 '#mka-read{position:fixed;left:0;bottom:0;height:5px;width:100%;background:linear-gradient(90deg,#0f766e,#f4a818);transform-origin:left;transform:scaleX(0);z-index:2147482000}'+
 '.mka-bit{position:fixed;top:-12px;width:9px;height:14px;z-index:2147482500;pointer-events:none;animation:mkaFall 1.8s ease-in forwards}';
 document.head.appendChild(css);

 function party(){
  var colors=['#0f766e','#f4a818','#e11d48','#2563eb','#7c3aed'];
  for(var i=0;i<45;i++){
   var b=document.createElement('i');b.className='mka-bit';
   b.style.left=Math.random()*100+'vw';b.style.background=colors[i%5];
   b.style.setProperty('--x',(Math.random()*160-80)+'px');b.style.animationDelay=Math.random()*.4+'s';
   document.body.appendChild(b);setTimeout(function(x){x.remove();},2400,b);
  }
 }
 /* quiz ka sahi jawab */
 document.addEventListener('click',function(e){
  var o=e.target.closest&&e.target.closest('.opt');
  if(o)setTimeout(function(){if(o.classList.contains('right'))party();},60);
 });

 /* din wale courses: scroll par cards ubharen aur reading bar */
 if(document.getElementById('stage'))return;
 var items=document.querySelectorAll('details,.box,h2');
 if('IntersectionObserver' in window){
  var seen=new IntersectionObserver(function(list){
   list.forEach(function(x){if(x.isIntersecting){x.target.classList.add('mka-in');seen.unobserve(x.target);}});
  });
  Array.prototype.forEach.call(items,function(x){seen.observe(x);});
 }
 var bar=document.createElement('div');bar.id='mka-read';document.body.appendChild(bar);
 addEventListener('scroll',function(){
  var max=document.documentElement.scrollHeight-innerHeight;
  bar.style.transform='scaleX('+(max>0?Math.min(1,scrollY/max):0)+')';
 },{passive:true});
})();

/* Naqsha animation: /courses/anim/<course>.json se */
(function(){
 if(window.__mkaMap)return;window.__mkaMap=1;
 var slug=location.pathname.replace(/index\.html$/,'').split('/').filter(Boolean).pop();
 fetch('/courses/anim/'+slug+'.json',{cache:'no-cache'}).then(function(r){return r.ok?r.json():null;}).then(function(data){
  if(!data)return;
  var css=document.createElement('style');
  css.textContent=
  '.mka-map{max-width:420px;margin:14px auto;padding:12px;border:2px solid #0f766e;border-radius:18px;background:#fff;color:#0f172a;text-align:center}'+
  '.mka-node{border:2px solid #cbd5e1;border-radius:14px;padding:8px;opacity:.5;animation:mkaLit var(--t) infinite;animation-delay:var(--d)}'+
  '.mka-node b{display:block;font-size:30px;line-height:1.4}'+
  '.mka-link{position:relative;height:30px;width:4px;margin:auto;background:#cbd5e1}'+
  '.mka-link i{position:absolute;left:-5px;top:0;width:14px;height:14px;border-radius:50%;background:#f4a818;opacity:0;animation:mkaRun var(--t) linear infinite;animation-delay:var(--d)}'+
  '@keyframes mkaLit{0%,24%{opacity:1;border-color:#f4a818;transform:scale(1.04)}30%,100%{opacity:.5}}'+
  '@keyframes mkaRun{0%{top:0;opacity:1}24%{top:18px;opacity:1}25%,100%{opacity:0}}'+
  '@media (prefers-reduced-motion:reduce){.mka-node{animation:none;opacity:1}.mka-link i{animation:none}}';
  document.head.appendChild(css);
  function make(steps){
   var en=(document.documentElement.lang||'').indexOf('en')===0,box=document.createElement('div');
   box.className='mka-map';box.dir=en?'ltr':'rtl';
   var step=1.6,total=steps.length*step+'s';
   steps.forEach(function(s,i){
    var n=document.createElement('div');n.className='mka-node';
    var icon=document.createElement('b');icon.textContent=s.icon;
    var text=document.createElement('span');text.textContent=en?s.en:s.ur;
    n.appendChild(icon);n.appendChild(text);
    n.style.setProperty('--t',total);n.style.setProperty('--d',i*step+'s');box.appendChild(n);
    if(i<steps.length-1){
     var link=document.createElement('div');link.className='mka-link';
     var dot=document.createElement('i');dot.style.setProperty('--t',total);dot.style.setProperty('--d',(i*step+step*.6)+'s');
     link.appendChild(dot);box.appendChild(link);
    }
   });
   return box;
  }
  var stage=document.getElementById('stage');
  if(stage){
   /* slide course: har sabaq ki pehli slide ke neeche */
   var draw=function(){
    var scene=stage.querySelector('.scene');
    if(scene&&S===0&&data[L+1]&&!scene.querySelector('.mka-map'))scene.appendChild(make(data[L+1]));
   };
   new MutationObserver(draw).observe(stage,{childList:true});draw();
  }else{
   /* din wala course: key = din ka number */
   Array.prototype.forEach.call(document.querySelectorAll('details'),function(d,i){
    if(data[i+1])d.appendChild(make(data[i+1]));
   });
  }
 }).catch(function(){});
})();
"""
MOTION_JS = '<script src="/courses/motion.js" defer></script>'

def add_motion():
    write("courses/motion.js", MOTION_CODE)
    for page in glob.glob("courses/**/index.html", recursive=True):
        html = read(page)
        slide = "const LESSONS=" in html
        day = VOICE_JS in html
        if (slide or day) and MOTION_JS not in html:
            write(page, html.replace("</body>", MOTION_JS + "\n</body>") if "</body>" in html else html + "\n" + MOTION_JS + "\n")

class Boxes(HTMLParser):
    def __init__(self):
        super().__init__()
        self.boxes, self.inside = [], False
    def handle_starttag(self, tag, attrs):
        if tag == "details":
            self.inside = True
            self.boxes.append([])
    def handle_endtag(self, tag):
        if tag == "details":
            self.inside = False
        elif self.inside and tag in ("summary", "p", "h3", "li"):
            self.boxes[-1].append("\n")
    def handle_data(self, data):
        if self.inside:
            self.boxes[-1].append(data)

def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()

def write(p, s):
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)

def add_tag(html, tag):
    return html if tag in html else html.replace("</body>", tag + "\n</body>")

SLIDES_CODE = '''/* Slide courses: recorded MP3 voice; na mile to phone wali awaz */
(function(){
 var map={},player=null;
 fetch('audio/map.json',{cache:'no-cache'}).then(function(r){return r.ok?r.json():{};}).then(function(m){map=m;}).catch(function(){});
 var button=document.getElementById('listen'),oldStop=stopVoice,oldListen=button.onclick;
 stopVoice=function(){if(player){player.onerror=null;player.pause();player=null;}oldStop();};
 button.onclick=function(e){
  var f=map[(lang=='en'?'en-':'')+L+'-'+S];
  if(!f)return oldListen(e);
  stopVoice();
  var a=player=new Audio('audio/'+f),done=false;
  var back=function(){if(done||player!==a)return;done=true;player=null;oldListen(e);};
  a.onerror=back;
  a.play().catch(back);
 };
})();
'''

# JS object ya JSON, dono ko node se parhte hain
EXTRACT = '''
const s=require('fs').readFileSync(process.argv[1],'utf8'),out={};
for(const n of ['LESSONS','EN']){
 const m='const '+n+'=',i=s.indexOf(m);
 if(i<0)continue;
 const a=i+m.length;
 for(let j=s.indexOf(']',a);j>0;j=s.indexOf(']',j+1)){
  try{out[n]=new Function('return ('+s.slice(a,j+1)+')')();break}catch(e){}
 }
}
process.stdout.write(JSON.stringify(out));
'''

def slide_text(s, lang):
    t = [s.get("h", ""), s.get("p", "")]
    if s.get("type") == "counter":
        t.append(f'{s.get("to", "")} {s.get("unit", "")}')
    for x in s.get("items", []):
        t.append(x[1] if isinstance(x, list) else x)
    if "bad" in s:
        t += ["غلط طریقہ" if lang == "ur" else "Wrong way"] + s["bad"] + ["صحیح طریقہ" if lang == "ur" else "Right way"] + s["good"]
    t += [o["t"] for o in s.get("options", [])]
    for key in ("sliders", "profit", "conv"):
        v = s.get(key)
        if isinstance(v, list):
            t += [x for x in v if isinstance(x, str)]
    if "price" in s:
        t.append(f'چیز کی قیمت: {s["price"]} روپے')
    t.append(s.get("note", ""))
    parts = [re.sub(r"<[^>]+>", " ", str(x)).strip() for x in t if x]
    end = "۔" if lang == "ur" else "."
    parts = [clean(x) for x in parts]
    return (end + " ").join(x.rstrip(end) for x in parts if x)

async def slides(edge_tts):
    failed = 0
    for page in sorted(glob.glob("courses/*/index.html")):
        html = read(page)
        if "const LESSONS=" not in html or "const EN=" not in html:
            continue
        folder = os.path.dirname(page) + "/"
        data = json.loads(subprocess.run(["node", "-e", EXTRACT, page], check=True, capture_output=True, text=True).stdout)
        if "LESSONS" not in data or "EN" not in data:
            print("FAIL (data nahi parha)", page)
            failed += 1
            continue
        own = "const base='audio/ai-tools/'" in html
        audio = folder + ("audio/ai-tools/" if own else "audio/")
        os.makedirs(audio, exist_ok=True)
        names = {}
        for lang, const, prefix in (("ur", "LESSONS", ""), ("en", "EN", "en-")):
            if data["LESSONS"] == data["EN"] and lang == "en":
                continue
            for L, lesson in enumerate(data[const]):
                for S, screen in enumerate(lesson["screens"]):
                    text = slide_text(screen, lang)
                    name = hashlib.md5((VOICES[lang] + text).encode()).hexdigest()[:12] + ".mp3"
                    if not os.path.exists(audio + name):
                        try:
                            await edge_tts.Communicate(text, VOICES[lang], rate="-8%").save(audio + name + ".part")
                            os.replace(audio + name + ".part", audio + name)
                        except Exception as e:
                            print("FAIL", page, lang, L + 1, S + 1, e)
                            failed += 1
                            continue
                    names[f"{prefix}{L}-{S}"] = name
        write(audio + "map.json", json.dumps(names))
        tag = '<script src="/courses/slides-voice.js"></script>'
        if not own and tag not in html:
            write(page, html.replace("</body>", tag + "\n</body>") if "</body>" in html else html + "\n" + tag + "\n")
        print("OK", folder, len(names))
    write("courses/slides-voice.js", SLIDES_CODE)
    return failed

async def main():
    import edge_tts
    menu = {l: "/lang.js" in read(p) for l, p in (("ur", "courses/index.html"), ("en", "courses/en/index.html"))}
    # Pehle se bane course pages mehfooz rakhen (un mein haath se ki gayi tabdeeliyan hain)
    sys.path.insert(0, "scripts")
    import gen_courses as before
    keep = {}
    for l in ("ur", "en"):
        for c in before.COURSES:
            p = before.course_path(c, l) + "index.html"
            if not c.get("custom") and os.path.isfile(p):
                keep[p] = read(p)
    subprocess.run([sys.executable, "scripts/gen_courses.py"], check=True)
    for p, old in keep.items():
        write(p, old)
    import gen_courses as g
    write("courses/voice.js", VOICE_CODE)
    failed = 0
    for lang in ("ur", "en"):
        pages = [(g.pth(lang), False)] + [(g.pth(lang, k), False) for k in g.used_cats()]
        pages += [(g.course_path(c, lang), True) for c in g.COURSES if not c.get("custom")]
        for path, is_course in pages:
            html = read(path + "index.html")
            html = html.replace('/courses/cards.js"', '/courses/cards.js?v=20261231"')
            if menu[lang]:
                html = add_tag(html, LANG_JS)
            if is_course:
                html = add_tag(html, VOICE_JS)
            write(path + "index.html", html)
            if not is_course:
                continue
            parser = Boxes()
            parser.feed(html)
            os.makedirs(path + "audio", exist_ok=True)
            names = []
            for i, box in enumerate(parser.boxes):
                text = clean("".join(box))
                name = hashlib.md5((VOICES[lang] + text).encode()).hexdigest()[:12] + ".mp3"
                f = path + "audio/" + name
                if not os.path.exists(f):
                    try:
                        await edge_tts.Communicate(text, VOICES[lang], rate="-8%").save(f + ".part")
                        os.replace(f + ".part", f)
                    except Exception as e:
                        print("FAIL", path, i + 1, e)
                        failed += 1
                        name = None
                names.append(name)
            write(path + "audio/map.json", json.dumps(names))
            print("OK", path, len(names))
    failed += await slides(edge_tts)
    add_motion()
    print("Done,", failed, "failed")

asyncio.run(main())
