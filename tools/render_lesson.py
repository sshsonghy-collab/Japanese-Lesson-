#!/usr/bin/env python3
"""Render an SGH Japanese lesson JSON into a colourful study image (JPEG).

Usage: python3 tools/render_lesson.py lesson.json images/L5.jpg

lesson.json:
{
  "n": 5,
  "theme_kh": "...", "theme_jp": "...", "theme_en": "...",
  "words": [ {"jp": "お疲れ様です", "reading": "おつかれさまです", "romaji": "...", "kh": "...", "en": "..."}, ... 10 ],
  "grammar": {"pattern": "N1 は N2 です", "level": "N5",
              "when": "...", "why": "...", "caution": "...",
              "examples": [ {"jp": "...", "romaji": "...", "kh": "...", "en": "..."}, ... ] }
}
"""
import asyncio, html, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PALETTES = [
    ("#E63946", "#F4A261", "#264653", "#2A9D8F"),
    ("#3A0CA3", "#4CC9F0", "#7209B7", "#F72585"),
    ("#2D6A4F", "#95D5B2", "#1B4332", "#40916C"),
    ("#D62828", "#FCBF49", "#003049", "#F77F00"),
    ("#5F0F40", "#FB8B24", "#0F4C5C", "#9A031E"),
    ("#0077B6", "#90E0EF", "#03045E", "#00B4D8"),
]
CARD = ["#E63946", "#F4A261", "#2A9D8F", "#457B9D", "#9B5DE5"]
e = lambda s: html.escape(str(s or ""))


def build(d):
    h1, h2, g1, g2 = PALETTES[(int(d.get("n", 1)) - 1) % len(PALETTES)]
    f = lambda w: f"file://{HERE}/fonts/kantumruy-pro-khmer-{w}-normal.woff2"
    cards = []
    for i, w in enumerate(d["words"][:10]):
        rd = w.get("reading") or ""
        rd_html = f'<div class="rd">{e(rd)}</div>' if rd and rd != w["jp"] else ""
        cards.append(f'''<div class="card" style="--c:{CARD[i % 5]}"><span class="num">{i+1}</span><span class="jp">{e(w["jp"])}</span>{rd_html}
<div class="ro">{e(w.get("romaji"))}</div><div class="mean kh">{e(w.get("kh"))}</div><div class="en">{e(w.get("en"))}</div></div>''')
    g = d["grammar"]
    exs = "".join(f'<div class="ex"><div class="j">{e(x["jp"])}</div><div class="t kh">{e(x.get("romaji"))} → {e(x.get("kh"))} / {e(x.get("en"))}</div></div>'
                  for x in g.get("examples", [])[:3])
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:KP;src:url({f(400)});font-weight:400}}
@font-face{{font-family:KP;src:url({f(600)});font-weight:600}}
@font-face{{font-family:KP;src:url({f(700)});font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;font-family:"Noto Sans CJK JP",KP,sans-serif;background:#FFF8F0;color:#2B2233}}
.kh{{font-family:KP,"Noto Sans CJK JP",sans-serif}}
header{{background:linear-gradient(135deg,{h1} 0%,{h2} 100%);padding:46px 60px 40px;color:#fff;position:relative;overflow:hidden}}
.sun{{position:absolute;right:-60px;top:-60px;width:360px;height:360px;border-radius:50%;background:rgba(255,255,255,.16)}}
.sun2{{position:absolute;right:90px;top:150px;width:150px;height:150px;border-radius:50%;background:rgba(255,255,255,.12)}}
.brand{{font-size:26px;letter-spacing:4px;font-weight:700}}
.title{{font-size:62px;font-weight:700;margin-top:14px;line-height:1.25;max-width:760px}}
.sub{{font-size:30px;margin-top:10px}}
.badge{{position:absolute;right:60px;bottom:40px;background:#fff;color:{h1};border-radius:40px;padding:12px 30px;font-size:30px;font-weight:700}}
.sec{{margin:34px 50px 0;font-size:34px;font-weight:700;color:{h1};display:flex;align-items:center;gap:14px}}
.sec:after{{content:"";flex:1;height:3px;background:{h2};opacity:.45;border-radius:2px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin:20px 50px 0}}
.card{{background:#fff;border-radius:22px;padding:18px 22px;box-shadow:0 6px 18px rgba(0,0,0,.07);border-left:12px solid var(--c)}}
.num{{display:inline-block;width:40px;height:40px;border-radius:50%;background:var(--c);color:#fff;text-align:center;line-height:40px;font-size:22px;font-weight:700;margin-right:10px;vertical-align:middle}}
.jp{{font-size:32px;font-weight:700;vertical-align:middle}}
.rd{{font-size:22px;color:var(--c);margin-top:4px;font-weight:700}}
.ro{{font-size:21px;color:#8A7F94;margin-top:4px;font-style:italic}}
.mean{{font-size:24px;margin-top:6px;font-weight:600}}
.en{{font-size:20px;color:#6B6178}}
.gram{{margin:20px 50px 0;background:linear-gradient(135deg,{g1},{g2});border-radius:26px;padding:28px 34px;color:#fff}}
.formula{{background:#fff;color:{g1};border-radius:16px;padding:14px 22px;font-size:36px;font-weight:700;text-align:center;margin:6px 0 18px}}
.g-row{{font-size:24px;line-height:1.55;margin-bottom:8px}}
.ex{{margin-top:14px;background:rgba(255,255,255,.15);border-radius:14px;padding:12px 20px}}
.ex .j{{font-size:30px;font-weight:700}}
.ex .t{{font-size:22px}}
footer{{margin-top:34px;height:96px;background:#2B2233;color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 50px;font-size:24px}}
footer .jp2{{font-size:30px;font-weight:700;color:{h2}}}
</style></head><body>
<header><div class="sun"></div><div class="sun2"></div>
<div class="brand">🇯🇵 SGH JAPANESE LESSON</div>
<div class="title kh">{e(d.get("theme_kh"))}</div>
<div class="sub">{e(d.get("theme_jp"))} · {e(d.get("theme_en"))}</div>
<div class="badge kh">មេរៀនទី {e(d.get("n"))}</div></header>
<div class="sec kh">📝 ពាក្យប្រចាំថ្ងៃ ១០ ពាក្យ</div>
<div class="grid">{"".join(cards)}</div>
<div class="sec kh">📖 វេយ្យាករណ៍ ({e(g.get("level"))})</div>
<div class="gram"><div class="formula">{e(g.get("pattern"))}</div>
<div class="g-row kh">🎯 <b>ប្រើពេលណា៖</b> {e(g.get("when"))}</div>
<div class="g-row kh">❓ <b>ហេតុអ្វី៖</b> {e(g.get("why"))}</div>
<div class="g-row kh">⚠️ <b>ប្រយ័ត្ន៖</b> {e(g.get("caution"))}</div>{exs}</div>
<footer><span class="kh">👑 SGH Smart Gold Hunter</span><span class="jp2">がんばりましょう！</span></footer>
</body></html>'''


async def render(src_html, out):
    from playwright.async_api import async_playwright
    tmp = os.path.join(HERE, "_tmp_lesson.html")
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(src_html)
    async with async_playwright() as p:
        exe = "/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None
        b = await p.chromium.launch(executable_path=exe) if exe else await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        await pg.goto("file://" + tmp)
        await pg.evaluate("document.fonts.ready")
        await pg.wait_for_timeout(500)
        await pg.screenshot(path=out, type="jpeg", quality=88, full_page=True)
        await b.close()
    os.remove(tmp)


if __name__ == "__main__":
    data = json.load(open(sys.argv[1], encoding="utf-8"))
    os.makedirs(os.path.dirname(os.path.abspath(sys.argv[2])), exist_ok=True)
    asyncio.run(render(build(data), sys.argv[2]))
    print("ok", sys.argv[2])
