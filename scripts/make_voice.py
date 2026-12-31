import asyncio, hashlib, json, re, sys
from pathlib import Path

VOICE = "ur-PK-UzmaNeural"
page = Path(sys.argv[1] if len(sys.argv) > 1 else "ai-tools.html")
src = page.read_text(encoding="utf-8")
start = src.index("const LESSONS=") + len("const LESSONS=")
lessons = json.JSONDecoder().raw_decode(src[start:].lstrip())[0]
out = page.parent / "audio" / "ai-tools"
out.mkdir(parents=True, exist_ok=True)

def text_of(s):
    t = [s.get("h", ""), s.get("p", "")]
    if s["type"] == "counter":
        t.append(f'{s.get("to", "")} {s.get("unit", "")}')
    for x in s.get("items", []):
        t.append(x[1] if isinstance(x, list) else x)
    if "bad" in s:
        t += ["غلط طریقہ"] + s["bad"] + ["صحیح طریقہ"] + s["good"]
    t += [o["t"] for o in s.get("options", [])]
    t += s.get("sliders", [])
    if "price" in s:
        t.append(f'چیز کی قیمت: {s["price"]} روپے')
    t.append(s.get("note", ""))
    parts = [re.sub(r"<[^>]+>", " ", str(x)).strip() for x in t if x]
    return "۔ ".join(p.rstrip("۔") for p in parts if p)

async def main():
    import edge_tts
    files, failed = {}, 0
    for L, lesson in enumerate(lessons):
        for S, screen in enumerate(lesson["screens"]):
            text = text_of(screen)
            name = hashlib.md5((VOICE + text).encode()).hexdigest()[:12] + ".mp3"
            f = out / name
            if not f.exists():
                tmp = out / (name + ".part")
                try:
                    await edge_tts.Communicate(text, VOICE, rate="-8%").save(str(tmp))
                    tmp.replace(f)
                except Exception as e:
                    print("FAIL", L + 1, S + 1, e)
                    failed += 1
                    continue
            files[f"{L}-{S}"] = name
            print("OK", L + 1, S + 1)
    (out / "map.json").write_text(json.dumps(files), encoding="utf-8")
    print(f"Done: {len(files)} audio, {failed} failed")

asyncio.run(main())
