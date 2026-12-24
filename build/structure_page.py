# -*- coding: utf-8 -*-
"""구조 분해 페이지(structure.html)를 만든다. python3 build/structure_page.py
자료는 build/structure_data.py. 결과 그림 assets/img/st_*_a.webp · _b.webp 가 있으면 넣고, 없으면 '그림 준비 중'으로 둔다.
목차에는 표시(structure:link) 사이만 바꿔 넣는다. build.py로 목차를 다시 만들었으면 이 파일도 다시 실행한다."""
import os, re, html, math, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from structure_data import META, ITEMS
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
WIDE = bool(META.get("wide")); IW, IH = (1200, 675) if WIDE else (600, 900); VB = f"0 0 {IW} {IH}"  # 가로 그림(콘티)이면 1200×675 눈금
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
    im = f'<image href="assets/img/{it["img"]}.webp" x="0" y="0" width="{IW}" height="{IH}"' + (' opacity=".5"' if mode == "over" else "") + "/>" if mode != "st" else ""
    st = DEFS + draw(it["s"]) if mode != "img" else ""
    lab = {"img": "완성 그림", "st": "구조만", "over": "겹쳐 보기"}[mode]
    return f'<figure><svg viewBox="{it.get("vb",VB)}" role="img" aria-label="{E(it["name"])} — {lab}"><rect x="-10" y="-10" width="{IW+100}" height="{IH+100}" fill="#fff"/>{im}{st}</svg><figcaption>{lab}</figcaption></figure>'
END = """Art style: high-quality anime illustration, clean confident lineart, two-tone cel shading. Plain off-white background.
All characters are adults (women in their twenties unless stated) with adult faces and adult proportions of about 7 heads tall (horizontally longer eyes, a defined nose); never childlike.
Broadcast-safe everyday clothing exactly as described; correct hands with five fingers; not resembling any real person or famous character; no text, letters, numbers or logos in the image."""
NOTE = "The guide colors only label the parts: eyebrows, eyes and hair keep the character's own natural colors. Do not add glasses, accessories or hair strands that are not described below.\n"
def prompt(it, guide):
    kept = guide and (META.get("v1") or it.get("frb") in (False, "fr"))  # 이미 만든 B는 그때 쓴 문장 그대로 보여 준다
    g = "The FIRST attached image is a structure guide (colored lines on white). Follow its positions, angles, sizes and framing exactly, but do NOT draw the guide lines, dots or colors in the final picture. " + it.get("guide_en", META["guide_en"]) + "\n" + ("" if kept else NOTE) if guide else ""
    r = "the SECOND attached image" if guide else "the attached image"
    match = "Match only the face and eye color of " + r + "; use the NEW hairstyle written here" if "HAIRSTYLE CHANGE" in it["who"] else "Match the face, hair, colors and accessories of " + r
    if it.get("refs"): match = "Match each character's face, hair, colors and accessories to the " + ("remaining" if guide else "") + " attached character images, in the order written here"; match = match.replace("  ", " ")
    size = "Illustration, wide 16:9 composition; keep the top and bottom 8 percent free of important parts because they will be trimmed." if WIDE else "Illustration, vertical 2:3."
    end = (END if not META.get("art") else re.sub(r"Art style:.*?shading\.", lambda _: "Art style: " + it.get("art", META["art"]), END, count=1)).replace("Plain off-white background.", it.get("bg", "Plain off-white background."))
    return f"{size}\n{g}Character: {it['who']}. {match}; the clothes are as written here.\n" + "\n".join(f"{en}" for _, _, en in it["pr"]) + ("\n" + it["fr"] if it.get("fr") and not (kept and it.get("frb") is False) else "") + f"\n{it['fix'][1]}\n{end}"
def result(it, s):
    k = f'{it["key"]}_{s}'; cap = {"a": "A · 문장만 넣은 결과", "b": "B · 문장과 구조도를 함께 넣은 결과"}[s]
    if os.path.exists(os.path.join(ROOT, "assets", "img", k + ".webp")):
        b = f'<img src="assets/img/{k}.webp" alt="{E(it["name"])} — {cap}" width="{IW}" height="{IH}" loading="lazy">'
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
    return f'<div class="st-old"><img src="assets/img/{o[0]}.webp" alt="{E(it["name"])} — 첫 번째 시도" width="{IW}" height="{IH}" loading="lazy"><div><h3>첫 번째 시도에서 배운 것</h3><p>{E(o[1])}</p></div></div>'
ALL = "https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/structure_all.html"  # 1관 20편 통합 정리
def total():
    R = [i for i in ITEMS if i.get("res")]
    if not R: return ""
    return f'<section id="found"><div class="wrap"><h2>{E(META["found"][0])}</h2>' + "".join(f"<p>{E(x)}</p>" for x in META["found"][1:]) + f'<p><a href="{ALL}"><b>20편 통합 정리 보기 — 구조도를 그릴까, 문장으로 충분할까</b></a></p></div></section>'
WCSS = ".st-tri{grid-template-columns:repeat(2,minmax(0,1fr))}.st-tri figure:last-child{grid-column:1/-1}.st-ab{grid-template-columns:repeat(2,minmax(0,1fr))}.st-ab .wait{aspect-ratio:16/9}@media(max-width:760px){.st-tri figure:last-child{grid-column:auto}}" if WIDE else ""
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
    x, y, w, h = (it.get("vb") or VB).split()
    g = draw(it.get("g", it["s"])); cap = "B에 구조도를 겹쳐 보기"
    if it.get("fit"):  # 구조도의 두 높이와 가로 한 점을 B 그림(600×900 눈금)의 같은 자리에 맞춘다
        g1, g2, gx, b1, b2, bx = it["fit"]; u = float(w) / IW; z = (b2 - b1) * u / (g2 - g1)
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
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet"><link rel="stylesheet" href="assets/lab.css"><style>{CSS}{WCSS}</style></head>
<body><nav class="top"><div class="row"><a class="logo" href="index.html">구조 먼저 그리기 <i>· {E(M['short'])}</i></a><div class="links"><a href="#how">읽는 법</a><a href="#list">그림 목록</a><a href="#make">직접 만들기</a></div></div></nav>
<header class="hero"><div class="wrap"><h1>{E(M['h1'])}</h1><p class="lead">{E(M['lead'])}</p><p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="https://adminmrobo.github.io/who_am_i/who_am_i.html">저자 소개</a> · 2026-12-24 · v1.0</p></div></header>
<section id="how"><div class="wrap"><h2>읽는 법</h2><p>{E(M['how'])}</p><ul class="st-key">{key}</ul><p class="muted" style="margin-top:12px">{E(M['note'])}</p></div></section>
<section id="list"><div class="wrap"><h2>그림 {len(ITEMS)}장</h2><div class="st-toc">{toc}</div></div></section>
{''.join(item(i,it) for i,it in enumerate(ITEMS,1))}
{total()}
<section id="make"><div class="wrap"><h2>직접 만들기</h2><ol><li>마음에 드는 그림의 구조도를 내려받습니다.</li><li>그림 생성 AI에 <b>구조도를 첫 번째</b>, {"<b>캐릭터 기준 그림을 그다음</b>에 첨부합니다. 인물이 여럿이면 프롬프트에 적힌 순서대로 붙입니다." if any(i.get("refs") for i in ITEMS) else "<b>캐릭터 기준 그림을 두 번째</b>로 첨부합니다."} 기준 그림은 이 저장소의 <a href="https://github.com/adminmrobo/{M['repo']}/tree/main/assets/refs">assets/refs</a>에 있습니다.</li><li>B 프롬프트를 붙여 넣습니다. 내 캐릭터로 바꾸려면 Character로 시작하는 줄만 고칩니다.</li><li>나온 그림 위에 구조도를 겹쳐, 어긋난 곳을 하나만 골라 문장을 고칩니다.</li></ol><p>같은 문장도 결과가 매번 다릅니다. A와 B를 나란히 보면 구조도가 무엇을 붙잡아 주는지 확인할 수 있습니다.</p></div></section>
<footer><div class="wrap"><p>{E(M['foot'])}</p><p>등장인물은 모두 성인입니다. 캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다.</p><p><a href="index.html">목차로</a> · <a href="https://adminmrobo.github.io/drawing_lab_18/poses.html">18편 포즈 구조도</a> · <a href="https://github.com/adminmrobo/{M['repo']}">저장소</a></p></div></footer>
<script>document.addEventListener('click',function(e){{var b=e.target.closest('[data-cp]');if(!b)return;var p=document.getElementById(b.dataset.cp),o=b.textContent;function ok(){{b.textContent='복사했습니다';setTimeout(function(){{b.textContent=o}},1500)}}function sel(){{p.parentNode.open=true;var r=document.createRange();r.selectNodeContents(p);var s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent='본문을 선택했습니다. 복사하세요'}}navigator.clipboard?navigator.clipboard.writeText(p.textContent).then(ok,sel):sel()}});</script>
</body></html>"""
def guide_svg(it):
    a = 'width="1536" height="1024" viewBox="0 -62.5 1200 800"' if WIDE else f'width="1024" height="1536" viewBox="{it.get("vb",VB)}"'
    return f'<svg xmlns="http://www.w3.org/2000/svg" {a}><rect x="-10" y="-70" width="{IW+100}" height="{IH+200}" fill="#fff"/>{DEFS}{draw(it.get("g",it["s"]))}</svg>'
DASH_CSS = """.sd{border-top:0;background:linear-gradient(180deg,#f3f8fb,#fff)}.sd-head{display:flex;flex-wrap:wrap;align-items:end;justify-content:space-between;gap:10px 20px;margin-bottom:16px}.sd-head h2{margin:0 0 4px}.sd-head p{margin:0;max-width:640px}
.sd-all{display:inline-flex;align-items:center;min-height:48px;padding:10px 20px;border-radius:10px;background:var(--navy);color:#fff;font-weight:700;text-decoration:none}.sd-all:hover{background:var(--blue)}.sd-go{display:flex;flex-wrap:wrap;gap:10px}.sd-sum{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:10px 18px;border-radius:10px;border:1px solid var(--navy);color:var(--navy);font-weight:700;text-decoration:none;background:#fff}.sd-sum:hover{background:var(--blue-soft)}
.sd-g{display:grid;grid-template-columns:minmax(0,370px) minmax(0,1fr);gap:18px;align-items:start}.sd-w .sd-g{grid-template-columns:1fr}
.sd-st{border:1px solid var(--rule);border-radius:14px;overflow:hidden;background:#fff}.sd-v{position:relative;display:block;aspect-ratio:2/3;background:#fff}.sd-w .sd-v{aspect-ratio:16/9}.sd-v svg{position:absolute;inset:0;width:100%;height:100%;opacity:0;visibility:hidden}.sd-v svg.on{opacity:1;visibility:visible}.sd-v image,.sd-v .ln{transition:opacity .7s}
.sd-c{display:flex;align-items:center;gap:10px;padding:10px 12px;border-top:1px solid var(--rule)}.sd-c b{flex:1;min-width:0;line-height:1.35}.sd-c b span{display:block;font-weight:500;font-size:14px;color:var(--teal)}.sd-p{font:inherit;min-width:76px;min-height:44px;border:1px solid var(--rule);border-radius:9px;background:#fff;color:var(--text);cursor:pointer}
.sd-m{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;list-style:none;margin:0;padding:0}.sd-m li{margin:0}.sd-m a{display:block;height:100%;border:2px solid var(--rule);border-radius:12px;overflow:hidden;background:#fff;color:inherit;text-decoration:none;transition:border-color .2s,transform .2s}.sd-m a:hover,.sd-m a:focus-visible{border-color:var(--blue);transform:translateY(-3px)}.sd-m a.on{border-color:var(--teal)}.sd-m svg{display:block;width:100%;aspect-ratio:1/1;background:var(--panel)}.sd-w .sd-m svg{aspect-ratio:16/9}.sd-m span{display:block;padding:8px 10px;font-size:15px;font-weight:700;line-height:1.4}
nav.top .links a.sd-nav{color:var(--navy);font-weight:700}
@media(max-width:820px){.sd-g{grid-template-columns:1fr}.sd-st{max-width:420px;width:100%;margin:0 auto}.sd-w .sd-st{max-width:none}.sd-m{grid-template-columns:repeat(2,minmax(0,1fr))}.sd-go{width:100%}.sd-all,.sd-sum{flex:1 1 150px;justify-content:center;text-align:center}}@media(prefers-reduced-motion:reduce){.sd-m a,.sd-v image,.sd-v .ln{transition:none}.sd-m a:hover{transform:none}}"""
DASH_JS = """(function(){var R=document.getElementById('structure-link');if(!R)return;var V=[].slice.call(R.querySelectorAll('.sd-v svg')),A=[].slice.call(R.querySelectorAll('.sd-m a')),T=R.querySelector('.sd-c b'),B=R.querySelector('.sd-p'),L=R.querySelector('.sd-v'),still=matchMedia('(prefers-reduced-motion:reduce)').matches,play=!still,seen=false,k=0,tm=[],an=[];
function load(){R.querySelectorAll('image[data-h]').forEach(function(e){e.setAttribute('href',e.dataset.h);e.removeAttribute('data-h')})}
function stop(){tm.forEach(clearTimeout);an.forEach(function(a){a.cancel()});tm=[];an=[]}
function say(i,t){T.innerHTML='';T.appendChild(document.createTextNode(A[i].textContent.trim()));var s=document.createElement('span');s.textContent=t;T.appendChild(s)}
function draw(g){[].forEach.call(g.querySelectorAll('path,polygon,ellipse,circle'),function(e,n){if(!e.animate)return;var d=Math.min(n*90,1500),o={duration:700,delay:d,fill:'backwards',easing:'ease-out'};if(e.tagName=='circle'||e.hasAttribute('stroke-dasharray')||e.hasAttribute('marker-end'))an.push(e.animate([{opacity:0},{opacity:1}],o));else{e.setAttribute('pathLength',1);an.push(e.animate([{strokeDasharray:'1 1',strokeDashoffset:1,fillOpacity:0},{strokeDasharray:'1 1',strokeDashoffset:0}],o))}})}
function show(i){stop();k=i;var s=V[i],o=s.querySelector('.o'),l=s.querySelector('.ln'),b=s.querySelector('.b');V.forEach(function(e){e.classList.toggle('on',e==s)});A.forEach(function(e,n){e.classList.toggle('on',n==i)});L.href=A[i].href;
if(!play){o.style.opacity=.5;l.style.opacity=1;if(b)b.style.opacity=0;say(i,'그림에 구조를 겹친 모습');return}
o.style.opacity=1;l.style.opacity=0;if(b)b.style.opacity=0;say(i,'1. 완성 그림');
tm.push(setTimeout(function(){say(i,'2. 구조를 찾는 중');o.style.opacity=.45;l.style.opacity=1;draw(l)},1500));tm.push(setTimeout(function(){say(i,'3. 구조만 남기기');o.style.opacity=0},4300));
if(b)tm.push(setTimeout(function(){say(i,'4. 다른 인물로 다시 만들기');b.style.opacity=1;l.style.opacity=.0},6000));tm.push(setTimeout(function(){show((i+1)%V.length)},b?8800:6300))}
A.forEach(function(a,i){function f(){load();if(k!=i||!play)show(i)}a.addEventListener('mouseenter',f);a.addEventListener('focus',f)});
B.addEventListener('click',function(){play=!play;B.textContent=play?'멈추기':'움직이기';show(k)});if(still)B.textContent='움직이기';
if(!('IntersectionObserver' in window)){load();show(0);return}
new IntersectionObserver(function(e){if(e[0].isIntersecting){load();if(!seen){seen=true;show(k)}}else if(seen){seen=false;stop()}},{rootMargin:'120px'}).observe(R)})();"""
def dash():
    st, me = "", ""
    for it in ITEMS:
        x, y, w, h = (it.get("vb") or VB).split(); k = it["key"]; box = f'x="{x}" y="{y}" width="{w}" height="{h}"'
        b = f'<image class="b" data-h="assets/img/{k}_b.webp" {box} style="opacity:0"/>' if os.path.exists(os.path.join(ROOT, "assets", "img", k + "_b.webp")) else ""
        st += f'<svg viewBox="{x} {y} {w} {h}" aria-hidden="true"><image class="o" data-h="assets/img/{it["img"]}.webp" x="0" y="0" width="{IW}" height="{IH}"/><g class="ln" id="sdg-{it["id"]}">{draw(it["s"])}</g>{b}</svg>'
        me += f'<li><a href="structure.html#{it["id"]}"><svg viewBox="{x} {y} {w} {h}" preserveAspectRatio="xMidYMin slice" aria-hidden="true"><image data-h="assets/img/{it["img"]}.webp" x="0" y="0" width="{IW}" height="{IH}" opacity=".62"/>{draw(it["s"])}</svg><span>{E(it["name"].split(" — ")[0])}</span></a></li>'
    return f"""<section id="structure-link" class="sd{' sd-w' if WIDE else ''}"><style>{DASH_CSS}</style><div class="wrap"><div class="sd-head"><div><h2>구조 분해 — 완성 그림이 선으로 풀리는 과정</h2><p>{E(META["desc"])}</p></div><div class="sd-go"><a class="sd-all" href="structure.html">그림 {len(ITEMS)}장 모두 보기</a><a class="sd-sum" href="{ALL}">20편 통합 정리</a></div></div>
<svg width="0" height="0" style="position:absolute" aria-hidden="true">{DEFS}</svg>
<div class="sd-g"><div class="sd-st"><a class="sd-v" href="structure.html" aria-label="지금 보이는 그림의 구조 분해로 가기">{st}</a><div class="sd-c"><b>구조 분해</b><button class="sd-p" type="button">멈추기</button></div></div><ul class="sd-m">{me}</ul></div></div><script>{DASH_JS}</script></section>"""
def link():
    """첫 화면: 위쪽 메뉴에 '구조 분해'를 넣고, 머리글 바로 아래에 움직이는 메뉴를 놓는다."""
    p = os.path.join(ROOT, "index.html"); t = open(p, encoding="utf-8").read()
    t = re.sub(r"<!-- structure:link -->.*?<!-- /structure:link -->\n?", "", t, flags=re.S)
    t = re.sub(r"<!-- structure:nav -->.*?<!-- /structure:nav -->", "", t, flags=re.S)
    n = t.index('</header>', t.index('<header class="hero">')) + len('</header>'); m = '<div class="links">'; assert t.count(m) == 1
    t = t[:n] + "\n<!-- structure:link -->" + dash() + "<!-- /structure:link -->\n" + t[n:].lstrip("\n")
    t = t.replace(m, m + '<!-- structure:nav --><a class="sd-nav" href="#structure-link">구조 분해</a><!-- /structure:nav -->')
    open(p, "w", encoding="utf-8").write(t)
if __name__ == "__main__":
    open(os.path.join(ROOT, "structure.html"), "w", encoding="utf-8").write(page()); link(); print(META["repo"], len(ITEMS))
