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
COURSES = [
 dict(slug="tajweed", cat="islamic", custom=True,
      path_ur="courses/tajweed/", path_en="courses/en/tajweed/",
      ur=dict(title="تجوید کورس", desc="تجوید کے بنیادی قواعد، چھ اسباق، تلاوت کی مشق اور استاد سے اصلاح۔ مفت۔"),
      en=dict(title="Tajweed Course", desc="The basic rules of Tajweed in six lessons, recitation practice and teacher correction. Free.")),
]

def dayrow(a,b,c,d,e,f): return dict(ur=(a,b,c), en=(d,e,f))
WEEKS = [
 (("ہفتہ ۱: بنیاد","Week 1: Foundation"), [
  dayrow("موضوع چنیں","تین ایسے موضوع لکھیں جن پر آپ 30 ویڈیوز بنا سکیں۔ ان میں سے وہ چنیں جو آپ کو سب سے بہتر آتا ہو یا پسند ہو۔","چنے ہوئے موضوع والے نوٹ کا اسکرین شاٹ۔",
         "Choose your topic","Write down 3 topics you could make 30 videos about. Pick the one you know best or enjoy most.","A screenshot of your note with the chosen topic."),
  dayrow("چینل بنائیں","واضح نام، پروفائل تصویر اور ایک سطر کی تفصیل کے ساتھ یوٹیوب چینل بنائیں، جس میں لکھا ہو کہ دیکھنے والوں کو کیا ملے گا۔","چینل کا لنک۔",
         "Create your channel","Create a YouTube channel with a clear name, a profile picture and a one-line description of what viewers will get.","The link to your channel."),
  dayrow("پانچ شارٹس کا مطالعہ","اپنے موضوع کی پانچ شارٹس دیکھیں۔ ہر ایک کے پہلے 2 سیکنڈ میں کیا ہوتا ہے اور آپ نے دیکھنا کیوں جاری رکھا، لکھیں۔ نقل نہ کریں، انداز سمجھیں۔","پانچوں ویڈیوز پر آپ کے نوٹس۔",
         "Study five Shorts","Watch five Shorts in your topic. For each, write what happens in the first 2 seconds and why you kept watching. Do not copy; learn the pattern.","Your notes on the five videos."),
  dayrow("شارٹس کا فارمیٹ سمجھیں","شارٹس کے بارے میں یوٹیوب کا سرکاری ہیلپ صفحہ پڑھیں۔ پانچ باتیں اپنے الفاظ میں لکھیں، جیسے عمودی فارمیٹ، دورانیہ، اپ لوڈ کا طریقہ۔","آپ کی لکھی پانچ باتیں۔",
         "Learn the Shorts format","Read YouTube's official help page about Shorts. Write five facts in your own words, such as the vertical format, the length limit and how to upload.","Your five facts."),
  dayrow("اے آئی سے آئیڈیاز لیں","اے آئی سے 10 آئیڈیاز مانگیں (نیچے پرامپٹ ہے)۔ ہر آئیڈیا خود جانچیں، غلط یا بور ہٹا دیں اور 3 رکھیں۔","آپ کے 3 آئیڈیاز اور ہر ایک کے چننے کی ایک سطر۔",
         "Get ideas with AI","Ask AI for 10 video ideas (the prompt is below). Check each idea yourself, remove what is wrong or boring and keep three.","Your three ideas and one line on why you chose each."),
  dayrow("پہلی اسکرپٹ لکھیں","تین حصوں کی اسکرپٹ لکھیں: ہُک (پہلے 2 سیکنڈ)، اصل بات، اختتام۔ اے آئی مشورہ دے سکتا ہے، مگر آخری الفاظ آپ کے اپنے ہوں۔","آپ کی اسکرپٹ۔",
         "Write your first script","Write a three-part script: hook (first 2 seconds), main point, ending. AI may suggest, but the final words must be yours.","Your script."),
  dayrow("پہلی ویڈیو تیار کریں","پہلی شارٹ کی ریکارڈنگ کریں۔ فون سیدھا رکھیں، روشنی اچھی ہو اور آواز صاف۔ ابھی شائع نہ کریں۔","کچی ویڈیو کا اسکرین شاٹ یا نجی لنک۔",
         "Prepare your first video","Record the clips for Short #1. Hold the phone steady, use good light and clear sound. Do not publish yet.","A screenshot or private link of the raw video."),
 ]),
 (("ہفتہ ۲: بنانا اور شائع کرنا","Week 2: Make and publish"), [
  dayrow("پہلی شارٹ ایڈٹ کریں","خاموشی کاٹیں، کیپشن لگائیں اور ویڈیو مختصر رکھیں۔ کوئی بھی ایڈیٹر چلے گا، AI ویڈیو سٹوڈیو سمیت۔","ایڈٹ شدہ ویڈیو یا نجی لنک۔",
         "Edit Short #1","Cut the pauses, add captions and keep it short. Any editor works, including AI Video Studio.","The edited video or a private link."),
  dayrow("عنوان اور تفصیل","اہم لفظ کے ساتھ واضح عنوان اور مختصر تفصیل لکھیں۔ ایسا فریم چنیں جو دلچسپ لگے۔","عنوان اور تفصیل کا متن۔",
         "Title and description","Write a clear title with the main keyword and a short description. Pick a frame that looks interesting.","The title and description text."),
  dayrow("پہلی شارٹ شائع کریں","ویڈیو اپ لوڈ کریں۔ صرف وہ مواد استعمال کریں جس کے حقوق آپ کے پاس ہوں (اپنی فوٹیج، اپنی آواز، اجازت شدہ موسیقی)۔","شائع شدہ شارٹ کا لنک۔",
         "Publish Short #1","Upload it. Use only content you have the rights to: your own footage, your own voice and music you may use.","The link of the published Short."),
  dayrow("دوسری شارٹ بنائیں","وہی تین حصوں والی اسکرپٹ کسی دوسرے آئیڈیا پر استعمال کریں۔","ویڈیو کا لنک۔",
         "Make Short #2","Use the same three-part script on another idea.","The video link."),
  dayrow("پہلے اعداد پڑھیں","یوٹیوب اسٹوڈیو کے اینالیٹکس کھولیں۔ ویوز اور دیکھنے کا اوسط وقت لکھیں۔ صرف ویوز سے فیصلہ نہ کریں۔","پہلی شارٹ کے اینالیٹکس کا اسکرین شاٹ۔",
         "Read your first numbers","Open the analytics in YouTube Studio. Write down the views and how long people watched. Do not judge by views alone.","A screenshot of the analytics for Short #1."),
  dayrow("تیسری شارٹ بنائیں","پہلی شارٹ سے صرف ایک چیز بدلیں: ہُک۔","ویڈیو کا لنک۔",
         "Make Short #3","Change only one thing from #1: the hook.","The video link."),
  dayrow("دو ہفتے کا جائزہ","لکھیں کہ کون سی ویڈیو سب سے زیادہ دیکھی گئی اور اس میں کیا مختلف تھا۔","3 سے 5 سطریں۔",
         "Two-week review","Write which video was watched the longest and what was different about it.","Three to five lines."),
 ]),
 (("ہفتہ ۳: بہتری","Week 3: Improve"), [
  dayrow("لوگ کہاں چھوڑتے ہیں","اینالیٹکس میں وہ لمحہ ڈھونڈیں جہاں دیکھنے والے ویڈیو چھوڑ دیتے ہیں (اگر گراف دستیاب ہو)۔ لکھیں کہ اس وقت ویڈیو میں کیا ہو رہا ہے۔","اسکرین شاٹ اور دو سطریں۔",
         "Find where people leave","In the analytics, find the moment when viewers leave (if the graph is available). Write what happens in the video at that moment.","A screenshot and two lines."),
  dayrow("دو ہُک آزمائیں","ایک ہی ویڈیو دو مختلف ہُک کے ساتھ بنائیں اور دونوں شائع کریں (ایک ساتھ یا الگ دنوں میں)۔","دونوں لنک۔",
         "Test two hooks","Make the same video with two different hooks and publish both, together or on different days.","Both links."),
  dayrow("سیریز کا منصوبہ","ایک ہی عنوان یا انداز کے تحت 5 ویڈیوز کا منصوبہ بنائیں، جیسے «ٹپ نمبر 1»۔","پانچ ویڈیوز کی فہرست۔",
         "Plan a series","Plan five videos under one repeating title or format, such as \"Tip #1\".","The list of five videos."),
  dayrow("سیریز کی پہلی ویڈیو","سیریز کی پہلی ویڈیو بنائیں اور شائع کریں۔","ویڈیو کا لنک۔",
         "Series video #1","Make and publish the first video of your series.","The video link."),
  dayrow("کمنٹس کے جواب","اپنی شارٹس کے ہر کمنٹ کا شائستگی سے جواب دیں۔ جو سوال نئی ویڈیو بن سکے اسے نوٹ کریں۔","آپ کے جوابات کا اسکرین شاٹ۔",
         "Reply to comments","Reply politely to every comment on your Shorts. Note any question that could become a new video.","A screenshot of your replies."),
  dayrow("سیریز کی دوسری ویڈیو","سیریز کی دوسری ویڈیو بنائیں اور شائع کریں۔","ویڈیو کا لنک۔",
         "Series video #2","Make and publish the second video of your series.","The video link."),
  dayrow("تین ہفتے کا جائزہ","لکھیں کہ ان تین ہفتوں میں آپ نے کیا سیکھا اور کون سی عادت بنی۔","3 سے 5 سطریں۔",
         "Three-week review","Write what you learned in these three weeks and which habit you have built.","Three to five lines."),
 ]),
 (("ہفتہ ۴: آگے بڑھنا","Week 4: Move forward"), [
  dayrow("ایک نشست میں ریکارڈنگ","ایک ہی نشست میں 3 ویڈیوز ریکارڈ کریں اور ایڈیٹنگ بعد میں کریں۔","تینوں کچی ویڈیوز کی فہرست۔",
         "Batch recording","Record three videos in one session and edit them later.","A list of the three raw clips."),
  dayrow("اختتام پر دعوت","ہر ویڈیو کے آخر میں ایک سادہ جملہ رکھیں، جیسے «اگلا حصہ دیکھنے کے لیے فالو کریں»۔ بھیک نہ مانگیں، وجہ دیں۔","اس جملے والی دو ویڈیوز کے لنک۔",
         "A call to action","End each video with one simple line, such as \"follow for part 2\". Give a reason; do not beg.","Links to two videos with the line."),
  dayrow("پلے لسٹ اور چینل کا صفحہ","اپنی سیریز کی پلے لسٹ بنائیں اور چینل کی تفصیل اور لنک مکمل کریں۔","چینل یا پلے لسٹ کا لنک۔",
         "Playlist and channel page","Create a playlist for your series and complete your channel description and links.","The channel or playlist link."),
  dayrow("قواعد جانیں","دوبارہ استعمال شدہ مواد اور کاپی رائٹ کے بارے میں یوٹیوب کی پالیسی پڑھیں۔ تین قاعدے لکھیں جو آپ کے چینل پر لاگو ہوتے ہیں۔","آپ کے لکھے تین قاعدے۔",
         "Know the rules","Read YouTube's policies on reused content and copyright. Write three rules that apply to your channel.","Your three rules."),
  dayrow("سیریز کی تیسری ویڈیو","سیریز کی تیسری ویڈیو بنائیں اور شائع کریں۔","ویڈیو کا لنک۔",
         "Series video #3","Make and publish the third video of your series.","The video link."),
  dayrow("مواد کا کیلنڈر","اگلے 30 دن کا منصوبہ بنائیں: موضوع، ریکارڈنگ کے دن اور شائع کرنے کے دن۔","کیلنڈر کا اسکرین شاٹ۔",
         "Content calendar","Plan the next 30 days: topics, recording days and publishing days.","A screenshot of your calendar."),
  dayrow("30 دن کا جائزہ","پورے عرصے کے اینالیٹکس کھولیں۔ سب سے اچھی 3 ویڈیوز اور ان میں مشترک بات لکھیں۔","آپ کے نوٹس۔",
         "30-day review","Open the analytics for the whole period. Write down your top three videos and what they have in common.","Your notes."),
  dayrow("مونیٹائزیشن کیسے کام کرتی ہے","آج ہی یوٹیوب پارٹنر پروگرام کا سرکاری صفحہ پڑھیں اور موجودہ شرائط لکھیں۔ اے آئی یا پرانی ویڈیوز پر بھروسا نہ کریں، شرائط بدلتی رہتی ہیں۔","آپ کے نوٹس، تاریخ کے ساتھ۔",
         "How monetization works","Read YouTube's official Partner Program page today and write down the current requirements. Do not rely on AI or old videos; the rules change.","Your notes, with the date."),
  dayrow("بہترین ویڈیو اور اگلے اہداف","ایک بہتر کی ہوئی ویڈیو شائع کریں اور اگلے مہینے کے 3 ہدف لکھیں۔ ہدف ہنر اور عادت کے ہوں، کمائی کے نہیں۔","ویڈیو کا لنک اور آپ کے ہدف۔",
         "Publish your best and set goals","Publish one improved video and write three goals for next month. Goals should be about skills and habits, not income.","The video link and your goals."),
 ]),
]
PROMPTS = [
 ("Ideas", "Act as a YouTube Shorts coach. My channel topic is [your topic]. Give me 10 video ideas that can be explained in under a minute. For each idea, suggest a hook for the first 2 seconds. Do not include facts you are not sure about."),
 ("Hook", "Here is my script: [paste it]. Suggest 3 shorter versions of my hook only. Do not rewrite the whole script. Point out any claim that I should check before I publish."),
 ("Review", "Here are my analytics notes: [paste them]. Suggest 3 things I can test in my next 3 videos. Do not promise any results."),
]
FAQ_UR = [
 ("کیا یہ کورس مفت ہے؟","جی ہاں، یہ کورس مفت ہے۔ آپ کو صرف ایک فون اور انٹرنیٹ چاہیے۔"),
 ("کیا اس کورس سے مجھے کمائی ہوگی؟","کمائی کا کوئی وعدہ نہیں۔ یہ کورس شارٹس بنانے کا ہنر اور عادت بناتا ہے۔ کمائی بہت سی باتوں پر منحصر ہے، اور یوٹیوب کی اپنی شرائط ہیں جو بدلتی رہتی ہیں، اس لیے انہیں خود پڑھیں (دن 29)۔"),
 ("روزانہ کتنا وقت چاہیے؟","منصوبہ بندی کے لیے تقریباً 30 منٹ روزانہ رکھیں۔ کچھ دن ویڈیو بنانے میں زیادہ لگ سکتے ہیں۔"),
 ("کیا ویڈیو مکمل طور پر اے آئی سے بنوا سکتے ہیں؟","آئیڈیاز اور مسودے کے لیے اے آئی استعمال کریں، مگر اس کورس میں اسکرپٹ اور فیصلے آپ خود کرتے ہیں۔ یوٹیوب کے پاس بڑی تعداد میں بنے یا دہرائے جانے والے مواد کے بارے میں قواعد بھی ہیں، انہیں دن 25 میں پڑھیں۔"),
 ("ٹاسک کا ثبوت کسے دکھانا ہے؟","کسی کو نہیں بھیجنا۔ ثبوت آپ کے اپنے لیے ہے: اسکرین شاٹ یا لنک محفوظ رکھیں تاکہ آپ کو اپنی پیش رفت نظر آئے۔"),
]
FAQ_EN = [
 ("Is this course free?","Yes, this course is free. You only need a phone and an internet connection."),
 ("Will this course help me earn money?","There is no promise of earnings. The course builds the skill and habit of making Shorts. Earnings depend on many factors, and YouTube has its own requirements that change, so read them yourself (Day 29)."),
 ("How much time do I need every day?","Plan for about 30 minutes a day. Some days, such as the ones where you record, may take longer."),
 ("Can I make the videos entirely with AI?","Use AI for ideas and drafts, but in this course you write the scripts and make the decisions yourself. YouTube also has rules about mass-produced or repetitive content; read them on Day 25."),
 ("Who do I show the proof to?","Nobody. The proof is for you: keep the screenshots or links so you can see your own progress."),
]
COURSES.append(dict(slug="youtube-shorts-30-days", cat="social-media", custom=False,
  ur=dict(title="یوٹیوب شارٹس: 30 دن کا کورس", desc="30 دن میں یوٹیوب شارٹس بنانا سیکھیں: ہر دن ایک ٹاسک، ثبوت اور اے آئی پرامپٹس کے ساتھ۔ مفت اور عملی۔",
     lead="یہ 30 دن کا مفت عملی کورس ہے۔ ہر دن ایک چھوٹا ٹاسک ہے جو آپ خود کرتے ہیں اور اپنا ثبوت (اسکرین شاٹ یا لنک) محفوظ رکھتے ہیں۔ اے آئی صرف مدد کے لیے ہے، کام آپ کا اپنا ہے۔"),
  en=dict(title="YouTube Shorts: 30-Day Course", desc="Learn to make YouTube Shorts in 30 days: one task a day, with proof and AI prompts. Free and practical.",
     lead="This is a free, practical 30-day course. Each day has one small task that you do yourself and keep your own proof for (a screenshot or a link). AI is only a helper; the work is yours.")))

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
    faq = FAQ_UR if lang == "ur" else FAQ_EN
    titles = [row[lang][0] for _, rows in WEEKS for row in rows]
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
    for (wt, rows) in WEEKS:
        h += '<h2>%s</h2>\n' % E(wt[0] if ur else wt[1])
        for row in rows:
            n += 1
            a, b, p = row[lang]
            h += '<details%s><summary><h3>%s %d: %s</h3></summary><p><b>%s</b> %s</p><p><b>%s</b> %s</p></details>\n' % (
                " open" if n == 1 else "", "دن" if ur else "Day", n, E(a), "ٹاسک:" if ur else "Task:", E(b), "ثبوت:" if ur else "Proof:", E(p))
    h += '<h2>%s</h2>\n<p>%s</p>\n' % ("اے آئی پرامپٹس" if ur else "AI prompts you can use", "یہ پرامپٹس انگریزی میں ہیں۔ [قوسین] کی جگہ اپنی بات لکھیں۔" if ur else "Replace the text in [brackets] with your own.")
    for nm, pr in PROMPTS: h += '<p><b>%s</b></p><pre class="pr" dir="ltr">%s</pre>\n' % (E(nm), E(pr))
    h += '<h2>%s</h2>\n' % ("اکثر پوچھے جانے والے سوال" if ur else "Frequently asked questions")
    for q, a in faq: h += '<details><summary><h3>%s</h3></summary><p>%s</p></details>\n' % (E(q), E(a))
    h += '<p><a href="/apps/">%s</a></p>\n' % ("ویڈیو بنانے کے لیے ہماری ایپس دیکھیں" if ur else "See our apps for making videos")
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
