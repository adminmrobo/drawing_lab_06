# -*- coding: utf-8 -*-
"""구조 분해 페이지(structure.html)를 만든다. python3 build/structure_page.py
자료는 build/structure_data.py. 결과 그림 assets/img/st_*_a.webp · _b.webp 가 있으면 넣고, 없으면 '그림 준비 중'으로 둔다.
목차에는 표시(structure:link) 사이만 바꿔 넣는다. build.py로 목차를 다시 만들었으면 이 파일도 다시 실행한다."""
import os, re, html, math, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from structure_data import META, ITEMS
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
COL = {"LA": "#e5484d", "RA": "#e0a100", "LL": "#2458d6", "RL": "#8b46c9", "T": "#1f9d55", "N": "#7b8794", "con": "#d92d20", "ten": "#e8731a", "fold": "#2458d6", "add": "#c026a3", "out": "#8b98a5", "ln": "#0f8f84", "eye": "#2458d6", "sun": "#d99a00", "sh": "#5b6874"}
def line(p, c, w=5, dash="", arrow=False):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    m = ' marker-end="url(#ah)"' if arrow else ""
    return f'<path d="M' + " L".join(f"{x:g},{y:g}" for x, y in p) + f'" fill="none" stroke="{COL.get(c,c)}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{d}{m}/>'
def path(d, c, w=4, dash="", fill="none"):
    return f'<path d="{d}" fill="{fill}" stroke="{COL.get(c,c)}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"
def ell(cx, cy, rx, ry): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#7b8794" fill-opacity=".1" stroke="#8b98a5" stroke-width="3"/>'
def dot(p, c, r=7): return f'<circle cx="{p[0]:g}" cy="{p[1]:g}" r="{r}" fill="{COL.get(c,c)}" stroke="#fff" stroke-width="2"/>'
def poly(p, c, op=.35): return '<polygon points="' + " ".join(f"{x:g},{y:g}" for x, y in p) + f'" fill="{COL.get(c,c)}" fill-opacity="{op}" stroke="{COL.get(c,c)}" stroke-width="2"/>'
def body(J, head, ground):
    s = f'<ellipse cx="{head[0]}" cy="{head[1]}" rx="{head[2]}" ry="{head[3]}" fill="#7b8794" fill-opacity=".18" stroke="#7b8794" stroke-width="4"/>'
    if "Lh" in J: s += poly([J["Rs"], J["Ls"], J["Lh"], J["Rh"]], "T", .14)
    for a, b, c in [("nose", "neck", "N"), ("Rs", "Ls", "T"), ("Rh", "Lh", "T"), ("Rs", "Re", "RA"), ("Re", "Rw", "RA"), ("Ls", "Le", "LA"), ("Le", "Lw", "LA"), ("Rh", "Rk", "RL"), ("Rk", "Ra", "RL"), ("Lh", "Lk", "LL"), ("Lk", "La", "LL")]: s += line([J[a], J[b]], c, 8) if a in J and b in J else ""
    if ground: s += line([J["neck"], (J["neck"][0], ground)], "#16212b", 2.5, "7 6")
    return s + "".join(dot(J[k], {"n": "N"}.get(k[0], ("L" if k[0] == "L" else "R") + ("A" if k[1] in "sew" else "L"))) for k in J)
def face(top, chin, cx, hw, eye, L, R, brow, nose, mouth, tilt=0, hair=None, fl=0):
    x0, x1 = cx - hw - 34, cx + hw + 34; j = chin - eye
    s = path(f"M{cx-hw},{eye} C{cx-hw-6},{top+(eye-top)*.35:g} {cx-hw*.62:g},{top} {cx},{top} C{cx+hw*.62:g},{top} {cx+hw+6},{top+(eye-top)*.35:g} {cx+hw},{eye} C{cx+hw-2},{eye+j*.42:g} {cx+hw*.72:g},{eye+j*.72:g} {cx+fl},{chin} L{cx-fl},{chin} C{cx-hw*.72:g},{eye+j*.72:g} {cx-hw+2},{eye+j*.42:g} {cx-hw},{eye}Z", "out", 3)
    s += line([(cx, top - 8), (cx, chin + 10)], "ln", 2.5)
    for y in [top, brow, nose, chin] + ([hair] if hair else []): s += line([(x0, y), (x1, y)], "ln", 2)
    s += line([(x0, eye), (x1, eye)], "eye", 3.5) + line([(cx - hw * .3, mouth), (cx + hw * .3, mouth)], "ten", 3.5)
    for a, b in (L, R):
        h = (b - a) * .42; s += f'<ellipse cx="{(a+b)/2:g}" cy="{eye}" rx="{(b-a)/2:g}" ry="{h:g}" fill="#2458d6" fill-opacity=".16" stroke="#2458d6" stroke-width="3"/>'
    s += line([(L[1], eye), (R[0], eye)], "con", 6)
    return f'<g transform="rotate({tilt} {cx} {eye})">{s}</g>' if tilt else s
def draw(sp):
    """그림 자료 → SVG 조각"""
    out = ""
    for t, *a in sp: out += {"body": body, "face": face, "line": line, "path": path, "dot": dot, "poly": poly, "ell": ell}[t](*a)
    return out
DEFS = '<defs><marker id="ah" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0,0L10,5L0,10z" fill="#d99a00"/></marker></defs>'
def svg(it, mode):
    im = f'<image href="assets/img/{it["img"]}.webp" x="0" y="0" width="600" height="900"' + (' opacity=".5"' if mode == "over" else "") + "/>" if mode != "st" else ""
    st = DEFS + draw(it["s"]) if mode != "img" else ""
    lab = {"img": "완성 그림", "st": "구조만", "over": "겹쳐 보기"}[mode]
    return f'<figure><svg viewBox="{it.get("vb","0 0 600 900")}" role="img" aria-label="{E(it["name"])} — {lab}"><rect x="-10" y="-10" width="700" height="1000" fill="#fff"/>{im}{st}</svg><figcaption>{lab}</figcaption></figure>'
END = """Art style: high-quality anime illustration, clean confident lineart, two-tone cel shading. Plain off-white background.
All characters are adults (women in their twenties unless stated) with adult faces and adult proportions of about 7 heads tall (horizontally longer eyes, a defined nose); never childlike.
Broadcast-safe everyday clothing exactly as described; correct hands with five fingers; not resembling any real person or famous character; no text, letters, numbers or logos in the image."""
NOTE = "The guide colors only label the parts: eyebrows, eyes and hair keep the character's own natural colors. Do not add glasses, accessories or hair strands that are not described below.\n"
def prompt(it, guide):
    kept = guide and (META.get("v1") or it.get("frb") is False)  # 이미 만든 B는 그때 쓴 문장 그대로 보여 준다
    g = "The FIRST attached image is a structure guide (colored lines on white). Follow its positions, angles, sizes and framing exactly, but do NOT draw the guide lines, dots or colors in the final picture. " + it.get("guide_en", META["guide_en"]) + "\n" + ("" if kept else NOTE) if guide else ""
    r = "the SECOND attached image" if guide else "the attached image"
    return f"Illustration, vertical 2:3.\n{g}Character: {it['who']}. {"Match only the face and eye color of "+r+"; use the NEW hairstyle written here" if "HAIRSTYLE CHANGE" in it["who"] else "Match the face, hair, colors and accessories of "+r}; the clothes are as written here.\n" + "\n".join(f"{en}" for _, _, en in it["pr"]) + ("\n" + it["fr"] if it.get("fr") and not (kept and it.get("frb") is False) else "") + f"\n{it['fix'][1]}\n{END}"
def result(it, s):
    k = f'{it["key"]}_{s}'; cap = {"a": "A · 문장만 넣은 결과", "b": "B · 문장과 구조도를 함께 넣은 결과"}[s]
    if os.path.exists(os.path.join(ROOT, "assets", "img", k + ".webp")):
        b = f'<img src="assets/img/{k}.webp" alt="{E(it["name"])} — {cap}" width="600" height="900" loading="lazy">'
    else: b = '<div class="wait">그림 준비 중</div>'
    return f"<figure>{b}<figcaption>{cap}</figcaption></figure>"
def seen(it):
    r = it.get("res")
    if not r: return ""
    w = {"B": "B가 구조도에 더 가까움", "=": "A와 B가 비슷함", "A": "A가 나은 점이 있음"}[r[0]]
    return f'<div class="st-res"><p><b>{w}</b></p><p>{E(r[1])}</p></div>'
def first(it):
    o = it.get("old")
    if not o: return ""
    return f'<div class="st-old"><img src="assets/img/{o[0]}.webp" alt="{E(it["name"])} — 첫 번째 시도" width="600" height="900" loading="lazy"><div><h3>첫 번째 시도에서 배운 것</h3><p>{E(o[1])}</p></div></div>'
def total():
    R = [i for i in ITEMS if i.get("res")]
    if not R: return ""
    return f'<section id="found"><div class="wrap"><h2>{E(META["found"][0])}</h2>' + "".join(f"<p>{E(x)}</p>" for x in META["found"][1:]) + "</div></section>"
CSS = """.st-old{display:grid;grid-template-columns:200px minmax(0,1fr);gap:18px;align-items:center;margin-top:18px;max-width:760px;border:1px dashed var(--rule);border-radius:12px;padding:12px}.st-old img{width:100%;height:auto;border-radius:8px;display:block}.st-old h3{margin:0 0 6px}.st-old p{margin:0}@media(max-width:560px){.st-old{grid-template-columns:110px minmax(0,1fr)}}.st-res{border-left:4px solid var(--teal);background:var(--teal-soft);border-radius:0 10px 10px 0;padding:12px 16px;margin:14px 0 0;max-width:760px}.st-res p{margin:0}.st-tri{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:14px 0}.st-tri figure,.st-ab figure{margin:0;border:1px solid var(--rule);border-radius:12px;overflow:hidden;background:#fff}.st-tri svg{display:block;width:100%;height:auto}.st-tri figcaption,.st-ab figcaption{padding:7px 12px;font-size:14px;font-weight:700;border-top:1px solid var(--rule);color:var(--navy)}
.st-it{border-top:2px solid var(--rule);padding:34px 0 26px}.st-it h2{margin-bottom:4px}.st-go{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:22px;margin-top:8px}.st-go h3{margin-top:10px}.st-n{list-style:none;margin:0;padding:0}.st-n li{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 14px;border-bottom:1px dashed var(--rule);padding:7px 0}.st-n b{font-variant-numeric:tabular-nums;color:var(--teal);white-space:nowrap}.st-n small{grid-column:1/-1;color:var(--muted)}
.st-fix{background:var(--orange-soft);border-radius:12px;padding:14px 16px;margin:14px 0}.st-fix p{margin:0 0 6px}.st-fix code,.st-pr code{font-size:14px;line-height:1.6;overflow-wrap:anywhere;background:none;padding:0}.st-pr{margin:0}.st-pr div{display:grid;grid-template-columns:92px minmax(0,1fr);gap:10px;border-bottom:1px dashed var(--rule);padding:8px 0}.st-pr dt{font-weight:700;color:var(--navy)}.st-pr dd{margin:0}.st-pr dd code{display:block;color:var(--muted)}
.st-ab{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}.st-ab svg{display:block;width:100%;height:auto}.st-ab figure:has(.wait){align-self:start}.st-ab img{display:block;width:100%;height:auto}.st-ab .wait{aspect-ratio:2/1;display:grid;place-items:center;color:var(--muted);background:var(--panel)}.st-key{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:15px;margin:8px 0 0;padding:0;list-style:none}.st-key i{display:inline-block;width:24px;height:6px;border-radius:3px;margin-right:7px;vertical-align:middle}
.st-btn{font:inherit;font-weight:700;border:1px solid var(--navy);background:#fff;color:var(--navy);border-radius:9px;padding:9px 16px;min-height:44px;cursor:pointer}.st-btn:hover{background:var(--blue-soft)}details.st-full summary{cursor:pointer;color:var(--blue);padding:8px 0}details.st-full pre{white-space:pre-wrap;overflow-wrap:anywhere;font-size:13.5px;line-height:1.6;background:var(--panel);border-radius:10px;padding:12px 14px;color:var(--text)}
.st-toc{display:flex;flex-wrap:wrap;gap:8px}.st-toc a{border:1px solid var(--rule);border-radius:9px;padding:8px 13px;text-decoration:none;color:inherit;background:#fff}
@media(max-width:760px){.st-tri,.st-ab{display:flex;overflow-x:auto;scroll-snap-type:x mandatory}.st-tri figure,.st-ab figure{flex:0 0 80%;scroll-snap-align:start}.st-go{grid-template-columns:1fr;gap:6px}.st-pr div{grid-template-columns:1fr;gap:2px}}"""
def check(it):
    k = f'{it["key"]}_b'
    if not os.path.exists(os.path.join(ROOT, "assets", "img", k + ".webp")): return ""
    x, y, w, h = (it.get("vb") or "0 0 600 900").split()
    g = draw(it.get("g", it["s"])); cap = "B에 구조도를 겹쳐 보기"
    if it.get("fit"):  # 구조도의 두 높이와 가로 한 점을 B 그림(600×900 눈금)의 같은 자리에 맞춘다
        g1, g2, gx, b1, b2, bx = it["fit"]; u = float(w) / 600; z = (b2 - b1) * u / (g2 - g1)
        g = f'<g transform="translate({float(x)+bx*u-gx*z:.1f} {float(y)+b1*u-g1*z:.1f}) scale({z:.3f})">{g}</g>'; cap = "크기를 맞춰 구조도를 겹쳐 보기"
    return f'<figure><svg viewBox="{x} {y} {w} {h}" role="img" aria-label="{E(it["name"])} — B 위에 구조도를 겹친 그림"><image href="assets/img/{k}.webp" x="{x}" y="{y}" width="{w}" height="{h}" opacity=".55"/>{DEFS}{g}</svg><figcaption>{cap}</figcaption></figure>'
def item(n, it):
    nums = "".join(f"<li><span>{E(a)}</span><b>{E(b)}</b>" + (f"<small>{E(c)}</small>" if c else "") + "</li>" for a, b, c in it["n"])
    pr = "".join(f"<div><dt>{E(a)}</dt><dd>{E(k)}<code lang='en'>{E(en)}</code></dd></div>" for a, k, en in it["pr"])
    return f"""<section class="st-it" id="{it['id']}"><div class="wrap"><h2>{n}. {E(it['name'])}</h2><p>{E(it['lead'])} <a href="{it['from'][0]}">{E(it['from'][1])}에서 온 그림</a></p>
<div class="st-tri">{svg(it,'img')}{svg(it,'st')}{svg(it,'over')}</div>
<div class="st-go"><div><h3>그림에서 잰 값</h3><ul class="st-n">{nums}</ul></div><div><h3>구조를 문장으로</h3><dl class="st-pr">{pr}</dl></div></div>
<div class="st-fix"><p><b>더 또렷하게 만들 곳</b> {E(it['fix'][0])}</p><p><b>더한 문장</b> <code lang="en">{E(it['fix'][1])}</code></p></div>
<h3>다시 만들기 — {E(it['to'])}</h3><p>{E(it['why'])}</p>
<p><button class="st-btn" type="button" data-cp="{it['id']}-p">B 프롬프트 복사</button> &nbsp;<a href="assets/structure/{it['key']}_guide.png" download>구조도 내려받기</a></p>
<details class="st-full"><summary>B 프롬프트 전체 보기</summary><pre id="{it['id']}-p" lang="en">{E(prompt(it,1))}</pre></details>
<div class="st-ab">{result(it,'a')}{result(it,'b')}{check(it)}</div>{seen(it)}{first(it)}</div></section>"""
def page():
    M = META; url = f"https://adminmrobo.github.io/{M['repo']}/"
    toc = "".join(f'<a href="#{it["id"]}">{i}. {E(it["name"])}</a>' for i, it in enumerate(ITEMS, 1))
    key = "".join(f'<li><i style="background:{COL[c]}"></i>{E(t)}</li>' for c, t in M["key"])
    t = f"{M['series']} — 구조 분해"
    return f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(t)}</title><meta name="description" content="{E(M['desc'])}">
<meta property="og:type" content="article"><meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(M['desc'])}"><meta property="og:image" content="{url}assets/og/og_index.jpg"><meta property="og:url" content="{url}structure.html"><meta name="twitter:card" content="summary_large_image"><meta name="author" content="안상선">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet"><link rel="stylesheet" href="assets/lab.css"><style>{CSS}</style></head>
<body><nav class="top"><div class="row"><a class="logo" href="index.html">구조 먼저 그리기 <i>· {E(M['short'])}</i></a><div class="links"><a href="#how">읽는 법</a><a href="#list">그림 목록</a><a href="#make">직접 만들기</a></div></div></nav>
<header class="hero"><div class="wrap"><h1>{E(M['h1'])}</h1><p class="lead">{E(M['lead'])}</p><p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="https://adminmrobo.github.io/who_am_i/who_am_i.html">저자 소개</a> · 2026-12-24 · v1.0</p></div></header>
<section id="how"><div class="wrap"><h2>읽는 법</h2><p>{E(M['how'])}</p><ul class="st-key">{key}</ul><p class="muted" style="margin-top:12px">{E(M['note'])}</p></div></section>
<section id="list"><div class="wrap"><h2>그림 {len(ITEMS)}장</h2><div class="st-toc">{toc}</div></div></section>
{''.join(item(i,it) for i,it in enumerate(ITEMS,1))}
{total()}
<section id="make"><div class="wrap"><h2>직접 만들기</h2><ol><li>마음에 드는 그림의 구조도를 내려받습니다.</li><li>그림 생성 AI에 <b>구조도를 첫 번째</b>, <b>캐릭터 기준 그림을 두 번째</b>로 첨부합니다. 기준 그림은 이 저장소의 <a href="https://github.com/adminmrobo/{M['repo']}/tree/main/assets/refs">assets/refs</a>에 있습니다.</li><li>B 프롬프트를 붙여 넣습니다. 내 캐릭터로 바꾸려면 Character로 시작하는 줄만 고칩니다.</li><li>나온 그림 위에 구조도를 겹쳐, 어긋난 곳을 하나만 골라 문장을 고칩니다.</li></ol><p>같은 문장도 결과가 매번 다릅니다. A와 B를 나란히 보면 구조도가 무엇을 붙잡아 주는지 확인할 수 있습니다.</p></div></section>
<footer><div class="wrap"><p>{E(M['foot'])}</p><p>등장인물은 모두 성인입니다. 캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다.</p><p><a href="index.html">목차로</a> · <a href="https://adminmrobo.github.io/drawing_lab_18/poses.html">18편 포즈 구조도</a> · <a href="https://github.com/adminmrobo/{M['repo']}">저장소</a></p></div></footer>
<script>document.addEventListener('click',function(e){{var b=e.target.closest('[data-cp]');if(!b)return;var p=document.getElementById(b.dataset.cp),o=b.textContent;function ok(){{b.textContent='복사했습니다';setTimeout(function(){{b.textContent=o}},1500)}}function sel(){{p.parentNode.open=true;var r=document.createRange();r.selectNodeContents(p);var s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent='본문을 선택했습니다. 복사하세요'}}navigator.clipboard?navigator.clipboard.writeText(p.textContent).then(ok,sel):sel()}});</script>
</body></html>"""
def guide_svg(it):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1536" viewBox="{it.get("vb","0 0 600 900")}"><rect x="-10" y="-10" width="700" height="1000" fill="#fff"/>{DEFS}{draw(it.get("g",it["s"]))}</svg>'
def link():
    p = os.path.join(ROOT, "index.html"); t = open(p, encoding="utf-8").read()
    t = re.sub(r"<!-- structure:link -->.*?<!-- /structure:link -->\n?", "", t, flags=re.S)
    b = f'<!-- structure:link --><section id="structure-link"><div class="wrap"><h2>구조 분해 — 그림 {len(ITEMS)}장을 뜯어보고 다시 만들기</h2><p>{E(META["desc"])}</p><p><a class="btn" href="structure.html"><b>구조 분해 페이지 열기</b></a></p></div></section><!-- /structure:link -->\n'
    assert t.count('<section id="map">') == 1
    open(p, "w", encoding="utf-8").write(t.replace('<section id="map">', b + '<section id="map">'))
if __name__ == "__main__":
    open(os.path.join(ROOT, "structure.html"), "w", encoding="utf-8").write(page()); link(); print(META["repo"], len(ITEMS))
