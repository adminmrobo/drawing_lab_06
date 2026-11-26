# -*- coding: utf-8 -*-
"""구조 먼저 그리기 연구실 06 · 표정 편 — 페이지 빌드.
python3 build/build.py 로 index.html, 01~08 페이지, practice/index.html, practice/sheet.html 을 다시 만든다.
그림 파일(assets/img/{키}.webp)이 있으면 넣고, 없으면 '그림 준비 중' 자리만 둔다."""
import json, os, html, sys
sys.path.insert(0, os.path.dirname(__file__))
from content_a import P1, P2, P3
from content_b import P4, P5, P6
from content_c import P7, P8
from content_make import MAKE
from content_drill import DRILL
from make_requests import PROMPTS, CONV_OF, ATTACH_OF
from img_notes import ALT, DRILL_RES, MAKE_RES

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VER = "v1.0"
DATE = "2026-11-27"
SITE = "https://adminmrobo.github.io/drawing_lab_06/"
CONTI_SITE = "https://adminmrobo.github.io/drawing_lab_05/"
FACE_SITE = "https://adminmrobo.github.io/drawing_lab_03/"
CLOTH_SITE = "https://adminmrobo.github.io/structure_first_drawing_lab_01/"
FIRST_SITE = "https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/"
REPO = "https://github.com/adminmrobo/drawing_lab_06"
AUTHOR_URL = "https://adminmrobo.github.io/who_am_i/who_am_i.html"
CHARREPO = "https://github.com/adminmrobo/fruitfly-lab-expressions"
SERIES = "구조 먼저 그리기 연구실 06 · 표정 편"
E = html.escape
PARTS = [P1, P2, P3, P4, P5, P6, P7, P8]

CH = {
 "doctor": ("박사", "해설 · 감독 + 모델(4부). 짙은 머리의 흰 줄, 굵은 눈썹, 청록 사각 안경"),
 "haru": ("조수 하루", "모델(2부·6부) + 수식 상자 담당. 정수리 번 2개와 앞머리 가운데 남색 줄"),
 "sia": ("시아", "인턴1 · 모델(3부·6부). 흑발, 머리 장식 없음"),
 "moa": ("모아", "인턴2 · 모델(1부). 흰 프릴 머리띠와 왼쪽 귀 위 흰 리본"),
 "jupanbot": ("주판봇", "화가 A. 감정 낱말 하나로 서두른다 — 흔한 실수 담당"),
 "fruitfly": ("초파리 연구원", "화가 B. 눈썹·눈·입을 하나씩 의심한다. \"이걸 눌러 봐\""),
 "x1": ("X1", "평가단. 감정이 읽히는지 본다"),
 "x2": ("X2", "평가단. 원리를 본다"),
 "x3": ("X3", "평가단. 자연스러움을 본다"),
}
COLOR = {"doctor": "doc", "haru": "asst", "fruitfly": "fly", "jupanbot": "robo", "sia": "sia", "moa": "moa", "x1": "x", "x2": "x", "x3": "x"}

ABBR = [("표정 부품", "표정을 이루는 네 가지 — 눈썹 · 눈(눈꺼풀·검은자·시선) · 입 · 기호(홍조·땀·눈물)"),
        ("눈썹 안쪽·바깥쪽", "콧등 쪽 끝이 안쪽, 귀 쪽 끝이 바깥쪽. 안쪽이 올라가면 八자(걱정·슬픔), 내려가면 치켜뜬 눈썹(화·진지)"),
        ("미간 주름", "두 눈썹 사이에 생기는 세로 주름. 힘을 줄 때 생긴다"), ("위·아래 눈꺼풀", "위 눈꺼풀은 눈을 얼마나 뜨나, 아래 눈꺼풀은 웃을 때 밀려 올라간다"),
        ("검은자·하이라이트", "눈동자의 색 있는 부분과, 그 위의 흰 반짝임"), ("입꼬리", "입의 양 끝. 올라가면 웃음, 내려가면 불만·슬픔"),
        ("기호(만화 부호)", "홍조 빗금, 땀방울, 눈물, 김, 떨림 선처럼 마음을 겉으로 그려 보이는 표시"),
        ("기본 감정 여섯", "기쁨 · 분노 · 슬픔 · 놀람 · 공포 · 혐오. 복합 표정은 이 여섯을 섞어 만든다"),
        ("섞기 비율", "두 감정을 얼마씩 섞나. 0.5면 반반"), ("세기", "같은 감정을 얼마나 강하게 보이나. 0~10 예시값"),
        ("부감·앙각", "위에서 내려다보는 각도와 아래에서 올려다보는 각도. 고개를 들고 내려다보면 깔보는 얼굴이 된다"),
        ("기준 시트", "캐릭터의 얼굴·머리·옷을 모은 기준 그림. 표정을 바꿔도 같은 사람이게 붙인다"),
        ("부분 수정(인페인팅)", "칠한 영역만 다시 그리고 나머지는 그대로 두는 AI 기능")]

KG = [
 ("concept/face-parts", "Concept", "표정 부품 네 가지", "Four expression parts", "01_parts.html", "#s1", "눈썹·눈·입·기호. 조합 수 = 각 부품 가짓수의 곱"),
 ("method/emotion-mix", "Method", "감정 섞기", "Blending emotions", "01_parts.html", "#s2", "섞은 값 = 비율 × A + (1 − 비율) × B"),
 ("concept/brow-slope", "Concept", "눈썹 기울기", "Eyebrow slope", "01_parts.html", "#s3", "안쪽 높이 − 바깥쪽 높이. +면 八자, −면 치켜뜬 눈썹"),
 ("concept/manga-marks", "Concept", "만화 기호", "Manga symbols", "01_parts.html", "#s4", "홍조 빗금·땀·눈물·김. 빗금 개수가 세기를 말한다"),
 ("method/doki", "Method", "두근거림과 철렁함", "Flustered and startled affection", "02_love.html", "#s1", "기쁨+믿음은 두근, 놀람+기쁨은 철렁"),
 ("concept/sad-vs-moved", "Concept", "애틋함과 기뻐 울기", "Bittersweet and happy tears", "02_love.html", "#s2", "눈물은 같아도 입꼬리가 갈라 놓는다"),
 ("method/shy-scale", "Method", "쑥스러움에서 부끄러움까지", "From shy to embarrassed", "02_love.html", "#s3", "세기에 따라 홍조 넓이·빗금·시선·입 물결이 함께 커진다"),
 ("concept/pout", "Concept", "토라짐과 화", "Sulking versus anger", "02_love.html", "#s4", "시선을 피하고 볼을 부풀리면 토라짐, 정면을 노려보면 화"),
 ("concept/smile-key", "Concept", "미소의 열쇠", "What makes a smile", "03_trust.html", "#s1", "눈썹·눈의 곡선. 수평이면 무표정"),
 ("method/sparkle", "Method", "눈을 빛내기", "Sparkling eyes", "03_trust.html", "#s2", "흰자 비율 = (눈 높이 − 검은자 지름) ÷ 눈 높이, 검은자는 줄이지 않는다"),
 ("concept/serious-vs-angry", "Concept", "진지함과 화남", "Serious versus angry", "03_trust.html", "#s3", "미간 주름이 있으면 화, 없으면 진지"),
 ("concept/confidence", "Concept", "자신감과 허세", "Confidence versus bluffing", "03_trust.html", "#s4", "입은 웃고 눈은 덜 웃는다. 미간 주름·땀이 끼면 허세"),
 ("method/thinking", "Method", "고민하는 얼굴", "Thinking face", "04_unease.html", "#s1", "시선을 위나 아래로, 손으로 머리를 받친다"),
 ("concept/panic", "Concept", "당황", "Panic", "04_unease.html", "#s2", "눈썹과 눈 사이가 벌어지고 검은자가 작아진다"),
 ("concept/dodge-doubt", "Concept", "얼버무림과 의심", "Dodging and doubting", "04_unease.html", "#s3", "시선이 흔들리면 얼버무림, 한쪽 눈을 좁혀 정면을 보면 의심"),
 ("concept/head-angle", "Concept", "고개 각도와 마음", "Head angle and attitude", "04_unease.html", "#s4", "고개를 들어 내려다보면 깔봄, 숙여 올려다보면 눈치·꿍꿍이"),
 ("concept/sleepy", "Concept", "졸음과 멍함", "Sleepy and dazed", "05_body.html", "#s1", "위 눈꺼풀이 무게로 내려와 검은자 위쪽을 가린다"),
 ("concept/temperature", "Concept", "더위와 추위", "Heat and cold", "05_body.html", "#s2", "더우면 근육이 풀리고 추우면 움츠러든다"),
 ("concept/pain", "Concept", "아픔과 참기", "Illness and enduring", "05_body.html", "#s3", "눈 밑 그늘·미간 주름·코뿌리 가로 주름"),
 ("concept/eating", "Concept", "먹고 마시는 얼굴", "Eating faces", "05_body.html", "#s4", "맛있으면 눈을 감고 볼이 부풀고, 맛없으면 혐오 쪽 입"),
 ("concept/shout", "Concept", "외치기", "Shouting", "06_drama.html", "#s1", "입을 크게 열면 입꼬리가 입 높이의 가운데로 온다"),
 ("concept/under-light", "Concept", "아래에서 오는 빛", "Light from below", "06_drama.html", "#s2", "빛이 아래에서 오면 눈 위와 이마가 어두워진다"),
 ("concept/impact", "Concept", "충격 받은 얼굴", "Taking a hit", "06_drama.html", "#s3", "좌우 눈 크기가 달라진다. 비대칭 비율로 세기를 조절"),
 ("concept/faint-vs-sleep", "Concept", "쓰러짐과 잠", "Fainting versus sleeping", "06_drama.html", "#s4", "잠은 평온한 눈썹과 아래로 휜 감은 눈, 쓰러짐은 八자 눈썹"),
 ("method/expr-prompt", "Method", "표정 문장", "Expression prompt", "07_ai_faces.html", "#s1", "감정 낱말 + 눈썹·눈·입·기호 네 줄 + 세기"),
 ("method/same-face", "Method", "같은 얼굴, 표정만", "Keeping identity across expressions", "07_ai_faces.html", "#s2", "모두 맞을 확률 = (한 장 맞을 확률)^장수"),
 ("method/style-scale", "Method", "세기와 화풍", "Intensity and art style", "07_ai_faces.html", "#s3", "애니풍은 기호와 크기로, 실사풍은 주름과 근육으로"),
 ("method/expr-sheet", "Method", "표정 시트 12장", "Twelve-expression sheet", "07_ai_faces.html", "#s4", "기준 표정을 먼저 확정하고 한 번에 하나씩 부분 수정"),
 ("method/expr-diagnosis", "Method", "표정 진단 순서", "Expression diagnosis order", "08_failure_lab.html", "#s1", "감정 → 부품 → 세기 → 기호 → 고정값"),
 ("application/expr-failures", "Application", "표정 실패 8종", "Eight expression failures", "08_failure_lab.html", "#fails", "모두 같은 미소·웃는 눈 자신감·화난 진지함·과한 애틋함·없는 홍조·땀 없는 얼버무림·바뀌는 얼굴·짧은 땀"),
 ("open/age-drift", "OpenQuestion", "어려 보이는 쏠림", "Apparent age drift", "08_failure_lab.html", "#drift", "큰 검은자·작은 입·넓은 홍조·짧은 코가 겹치면 어려 보인다. 성인 나이와 비율을 적어 막는다"),
 ("application/practice", "Application", "실전 연습장", "Practice simulator", "practice/index.html", "#assemble", "표정 조립대·감정 믹서·표정 문장 공방·진단 데스크"),
 ("application/sheet", "Application", "빈 표정 시트", "Blank expression sheet", "practice/sheet.html", "#tpl", "12장의 표정과 부품 메모를 적는 인쇄용 시트"),
 ("analogy/paint-mix", "Analogy", "물감 섞기", "Mixing paint", "01_parts.html", "#s2", "빨강과 노랑의 비율로 주황이 달라지듯, 감정의 비율로 표정이 달라진다"),
 ("analogy/volume-knob", "Analogy", "볼륨 손잡이", "Volume knob", "02_love.html", "#s3", "한 손잡이를 돌리면 여러 소리가 함께 커지듯, 세기를 올리면 부품이 함께 바뀐다"),
 ("analogy/poker-face", "Analogy", "포커 페이스", "Poker face", "03_trust.html", "#s4", "입은 숨겨도 눈과 땀이 마음을 들킨다"),
 ("analogy/sleepy-blinds", "Analogy", "무거운 블라인드", "Heavy blinds", "05_body.html", "#s1", "블라인드가 내려오면 창의 위쪽부터 가려진다"),
 ("analogy/stage-flashlight", "Analogy", "손전등 괴담", "Flashlight under the chin", "06_drama.html", "#s2", "턱 아래에서 비추면 같은 얼굴이 무섭게 보인다"),
 ("analogy/id-photo", "Analogy", "증명사진", "ID photo", "07_ai_faces.html", "#s2", "표정이 달라도 같은 사람임을 알아보는 기준이 필요하다"),
]
KG_EDGES = [("concept/face-parts","motivates","method/emotion-mix"),("method/emotion-mix","motivates","concept/brow-slope"),("concept/brow-slope","motivates","concept/manga-marks"),
 ("concept/manga-marks","motivates","method/doki"),("method/doki","motivates","concept/sad-vs-moved"),("concept/sad-vs-moved","motivates","method/shy-scale"),("method/shy-scale","motivates","concept/pout"),
 ("concept/pout","motivates","concept/smile-key"),("concept/smile-key","motivates","method/sparkle"),("method/sparkle","motivates","concept/serious-vs-angry"),("concept/serious-vs-angry","motivates","concept/confidence"),
 ("concept/confidence","motivates","method/thinking"),("method/thinking","motivates","concept/panic"),("concept/panic","motivates","concept/dodge-doubt"),("concept/dodge-doubt","motivates","concept/head-angle"),
 ("concept/head-angle","motivates","concept/sleepy"),("concept/sleepy","motivates","concept/temperature"),("concept/temperature","motivates","concept/pain"),("concept/pain","motivates","concept/eating"),
 ("concept/eating","motivates","concept/shout"),("concept/shout","motivates","concept/under-light"),("concept/under-light","motivates","concept/impact"),("concept/impact","motivates","concept/faint-vs-sleep"),
 ("concept/faint-vs-sleep","motivates","method/expr-prompt"),("method/expr-prompt","motivates","method/same-face"),("method/same-face","motivates","method/style-scale"),("method/style-scale","motivates","method/expr-sheet"),
 ("method/expr-sheet","motivates","method/expr-diagnosis"),("method/expr-diagnosis","usedIn","application/expr-failures"),("method/same-face","explains","open/age-drift"),("concept/manga-marks","explains","open/age-drift"),
 ("method/emotion-mix","explains","method/doki"),("concept/brow-slope","explains","concept/serious-vs-angry"),("concept/face-parts","explains","method/expr-prompt"),("concept/manga-marks","explains","method/shy-scale"),
 ("analogy/paint-mix","explains","method/emotion-mix"),("analogy/volume-knob","explains","method/shy-scale"),("analogy/poker-face","explains","concept/confidence"),("analogy/sleepy-blinds","explains","concept/sleepy"),
 ("analogy/stage-flashlight","explains","concept/under-light"),("analogy/id-photo","explains","method/same-face"),("method/expr-prompt","usedIn","application/practice"),("concept/face-parts","usedIn","application/sheet"),
 ("concept/head-angle","explains","application/expr-failures")]
REFS = [
 dict(id="book_2026_ch3", title="표정 그리기 작법서 3장 응용편 「表情のバリエーション」(p.95~134) — 연애·소통, 일상·몸짓, 식사, 배틀의 표정", author="사용자 제공 자료(일본어 작법서 페이지 이미지)", year=2026, note="복합 표정을 기본 감정의 조합과 눈썹·눈·입·기호로 읽는 원리만 참고. 그림·문장·도식·구성은 옮기지 않고 연구실 캐릭터와 실험으로 새로 구성. 어린 인물·교복 예시는 쓰지 않음"),
 dict(id="ekman_1978_facs", title="Facial Action Coding System: A Technique for the Measurement of Facial Movement", author="Paul Ekman, Wallace V. Friesen", year=1978, note="Consulting Psychologists Press — 얼굴 근육의 움직임 단위로 표정을 나눠 적는 방법(눈썹 안쪽 올림, 입꼬리 당김 등)"),
 dict(id="ekman_1992_basic", title="An argument for basic emotions", author="Paul Ekman", year=1992, note="Cognition and Emotion 6(3-4), 169-200 — 기쁨·분노·슬픔·놀람·공포·혐오 같은 기본 감정"),
 dict(id="plutchik_1980_wheel", title="Emotion: A Psychoevolutionary Synthesis", author="Robert Plutchik", year=1980, note="Harper & Row — 기본 감정을 둥글게 놓고 이웃한 두 감정의 조합으로 복합 감정(사랑=기쁨+믿음 등)을 설명하는 감정 바퀴"),
 dict(id="faigin_1990_expression", title="The Artist's Complete Guide to Facial Expression", author="Gary Faigin", year=1990, note="Watson-Guptill — 화가를 위한 표정 해부. 눈썹·눈꺼풀·입의 조합으로 감정을 그리는 법"),
 dict(id="thomas_1981_illusion", title="The Illusion of Life: Disney Animation", author="Frank Thomas, Ollie Johnston", year=1981, note="Abbeville Press — 과장과 연기, 표정의 명료함"),
 dict(id="rombach_2022_ldm", title="High-Resolution Image Synthesis with Latent Diffusion Models", author="Robin Rombach et al.", year=2022, note="CVPR 2022. arXiv:2112.10752 — 글 지시로 그림을 만드는 확산 모델(부분 수정 포함)"),
 dict(id="lugmayr_2022_repaint", title="RePaint: Inpainting using Denoising Diffusion Probabilistic Models", author="Andreas Lugmayr et al.", year=2022, note="CVPR 2022. arXiv:2201.09865 — 칠한 영역(얼굴)만 다시 그리는 방식"),
 dict(id="ruiz_2023_dreambooth", title="DreamBooth: Fine Tuning Text-to-Image Diffusion Models for Subject-Driven Generation", author="Nataniel Ruiz et al.", year=2023, note="CVPR 2023. arXiv:2208.12242 — 여러 그림에서 같은 대상을 지키는 문제(캐릭터 일관성)"),
 dict(id="prev_05", title="구조 먼저 그리기 연구실 05 · 콘티 편", author="안상선", year=2026, note="앞 편. 콘티와 AI 컷. https://adminmrobo.github.io/drawing_lab_05/"),
 dict(id="prev_03", title="구조 먼저 그리기 연구실 03 · 얼굴 편", author="안상선", year=2026, note="얼굴 기준선과 AI 얼굴 문장. https://adminmrobo.github.io/drawing_lab_03/"),
 dict(id="prev_series", title="구조 먼저 보는 캐릭터 그리기 연구실", author="안상선", year=2026, note="첫 시리즈. 구조·빛·주름 기초와 확산 모델 기초. https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/"),
]
FOOT_LINKS = [("index.html", "목차")] + [(P["file"], f"{P['no']}부") for P in PARTS] + [("practice/index.html", "9부 실전 연습장"), ("practice/sheet.html", "빈 표정 시트")]

def footer(pre=""):
    links = " · ".join(f'<a href="{pre}{h}">{E(t)}</a>' for h, t in FOOT_LINKS) + f' · <a href="{REPO}">저장소</a>'
    refs = "".join(f"<tr><td>[{i+1}]</td><td>{E(r['author'])} ({r['year']}). {E(r['title'])}</td><td>{E(r['note'])}</td></tr>" for i, r in enumerate(REFS))
    return f"""<footer><div class="wrap">
<h3>출처·참고</h3>
<div class="tbl"><table><thead><tr><th>#</th><th>자료</th><th>어디에 썼나</th></tr></thead><tbody>{refs}</tbody></table></div>
<h3>예시값·설명용 숫자</h3>
<p>실험 얼굴의 눈썹 높이·눈 뜬 정도·입꼬리 같은 값(−1~1), 기본 감정 여섯의 값, 섞기 비율, 세기(0~10), 홍조 빗금 개수, 흰자 비율, 비대칭 비율, 한 장 맞을 확률(0.8~0.99), 평가단 점수는 모두 원리를 보이기 위한 예시값입니다. 실제 사람의 표정·작품·도구마다 다릅니다. '평가단이 읽은 표정'은 실험 얼굴의 값과 가장 가까운 견본 표정을 고른 결과이며, 감정을 판정하는 검사가 아닙니다.</p>
<p>등장인물은 모두 성인 연구원입니다(하루·시아·모아는 20대, 박사는 30대 성인 남성). 실험 얼굴도 성인 얼굴로 그리며, 다른 작품의 캐릭터를 닮은 그림은 만들지 않습니다.</p>
<p>캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다. 캐릭터 그림: <a href="{CHARREPO}">fruitfly-lab-expressions</a>.</p>
<p>글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p>
<p>{links}</p>
</div></footer>
<script src="{pre}assets/panels.js"></script>
</body></html>
"""

def face(k, e="e13", pre="", cls=""):
    n = CH[k][0]
    return f'<img src="{pre}assets/chars/{k}_{e}.webp" alt="{E(n)}" width="96" height="96" loading="lazy"{(" class=%s" % cls) if cls else ""}>'

def has_img(key):
    return os.path.exists(os.path.join(ROOT, "assets", "img", key + ".webp"))

def art(key, alt, ar="16/9", cap=None, pre="", cls=""):
    if key in ALT:
        if cap == alt:
            cap = ALT[key]
        alt = ALT[key]
    cap_html = f"<figcaption>{E(cap)}</figcaption>" if cap else ""
    if has_img(key):
        return f'<figure class="art {cls}" data-img="{key}"><img src="{pre}assets/img/{key}.webp" alt="{E(alt)}" loading="lazy" decoding="async">{cap_html}</figure>'
    return (f'<figure class="art {cls}" data-img="{key}"><div class="ph-art" style="--ar:{ar}" role="img" aria-label="{E(alt)}">'
            f'<b>그림 준비 중 · {key}</b><span>{E(alt)}</span></div>{cap_html}</figure>')

def head(title, desc, og, path, pre=""):
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta property="og:type" content="article"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{SITE}assets/og/{og}"><meta property="og:url" content="{SITE}{path}"><meta name="twitter:card" content="summary_large_image">
<meta name="author" content="안상선">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}assets/lab.css">
</head>
<body data-root="{pre}">
<div id="prog"></div>
"""

def nav(links, pre=""):
    a = "".join(f'<a href="{h}">{E(t)}</a>' for h, t in links)
    return f'<nav class="top"><div class="row"><a class="logo" href="{pre}index.html">구조 먼저 그리기 <i>· 표정 편</i></a><div class="links">{a}</div></div></nav>\n'

def cover(key, cap, cast, pre=""):
    if has_img(key):
        return f'<div class="cover"><div class="frame" data-img="{key}"><img class="art" src="{pre}assets/img/{key}.webp" alt="{E(cap)}" width="1600" height="900" fetchpriority="high" decoding="async"></div></div>\n'
    # 그림이 오기 전 픽셀 대체 표지: 네모 격자 + 픽셀 얼굴 표정 카드 + 픽셀 캐릭터
    cells = []
    for x in range(0, 1600, 40):
        for y in range(0, 900, 40):
            if (x // 40 + y // 40) % 2 == 0:
                cells.append(f'<rect x="{x}" y="{y}" width="40" height="40" fill="#f3f6fa"/>')
    px = []
    MOUTH = [(-1, 1), (0, 0), (1, -1), (1, 1), (-1, -1), (0, 1)]
    for i in range(6):
        fx, fy = 880 + (i % 3) * 210, 140 + (i // 3) * 270
        px.append(f'<rect x="{fx}" y="{fy}" width="180" height="200" fill="#ffffff" stroke="#1e2f6e" stroke-width="8"/>')
        px.append(f'<rect x="{fx+40}" y="{fy+70}" width="20" height="20" fill="#1e2f6e"/><rect x="{fx+120}" y="{fy+70}" width="20" height="20" fill="#1e2f6e"/>')
        b, m = MOUTH[i]
        px.append(f'<rect x="{fx+30}" y="{fy+40 - b*8}" width="40" height="10" fill="#3d4250"/><rect x="{fx+110}" y="{fy+40 - b*8}" width="40" height="10" fill="#3d4250"/>')
        px.append(f'<rect x="{fx+60}" y="{fy+140}" width="60" height="10" fill="#8a3442"/><rect x="{fx+50}" y="{fy+140 - m*10}" width="10" height="10" fill="#8a3442"/><rect x="{fx+120}" y="{fy+140 - m*10}" width="10" height="10" fill="#8a3442"/>')
        if i in (0, 3):
            px.append(f'<rect x="{fx+20}" y="{fy+105}" width="30" height="12" fill="#f28c9b"/><rect x="{fx+130}" y="{fy+105}" width="30" height="12" fill="#f28c9b"/>')
    imgs = "".join(face(k, e, pre) for k, e in cast)
    return f"""<div class="cover"><div class="frame" data-img="{key}"><svg class="grid" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true" shape-rendering="crispEdges">{''.join(cells)}{''.join(px)}</svg>
<span class="cap">{E(cap)}</span><span class="badge">표지 그림 준비 중 · {key}</span><div class="cast" style="image-rendering:pixelated">{imgs}</div></div></div>
"""

def three(a, b, c, abbr):
    dl = "".join(f"<dt>{E(x)}</dt><dd>{E(y)}</dd>" for x, y in abbr)
    return f"""<div class="three"><h2>처음 오신 분께 — 세 줄 요약</h2><ul>
<li><b>무엇을</b>: {E(a)}</li><li><b>왜 알아야 하나</b>: {E(b)}</li><li><b>어디에 쓰나</b>: {E(c)}</li></ul>
<p>그림 실력·코드·수식을 몰라도 됩니다. 실험을 눌러 보며 따라오세요.</p>
<details class="abbr"><summary>낱말·약어 풀이 (펼치기)</summary><dl>{dl}</dl></details></div>\n"""

def talk(lines, pre=""):
    out = []
    for k, e, t in lines:
        side = " r" if k in ("moa", "sia", "haru") else ""
        out.append(f'<div class="line{side}">{face(k, e, pre)}<div class="bub"><b style="color:var(--c-{COLOR[k]})">{E(CH[k][0])}</b>{E(t)}</div></div>')
    return '<div class="talk">' + "".join(out) + "</div>"

def quiz(q, opts, ans, ok, no):
    b = "".join(f'<button type="button">{E(o)}</button>' for o in opts)
    return f'<div class="quiz" data-ans="{ans}"><div class="qq">확인 퀴즈 — {E(q)}</div><div class="opts">{b}</div><div class="fb" aria-live="polite"></div><span class="qok" hidden>{E(ok)}</span><span class="qno" hidden>{E(no)}</span></div>'

def panel(no, i, p):
    return (f'<div class="panel"><div class="ph"><b>실험 {no}-{i}</b><small>{E(p["note"])}</small></div>'
            f'<div id="pp-{p["key"]}" data-panel="{p["key"]}"></div><div class="ctrl">{p["ctrl"]}</div><div class="readout" aria-live="polite"></div></div>')

def mathbox(m):
    tries = "".join(f"<div>{E(t)}</div>" for t in m["tries"])
    pcs = "".join(f"<tr><td class='m'>{E(a)}</td><td>{E(b)}</td></tr>" for a, b in m["pieces"])
    return f"""<div class="box mathbox"><h4>수식이 어려운 조수가 대신 묻습니다</h4>
<div class="q">{face('haru','e04')}<div><b>조수</b> {E(m['ask'])}</div></div>
<div class="easy"><b>말로 하면</b> — {E(m['words'])}</div>
<div class="try"><b>숫자로 한 번 해 보기</b>{tries}</div>
<p><b>학교 수학으로 보면</b> — {E(m['school'])}</p>
<div class="fx">{E(m['formula'])}</div>
<table><thead><tr><th>식 조각</th><th>뜻</th></tr></thead><tbody>{pcs}</tbody></table>
<div class="q">{face('haru','e16')}<div><b>조수</b> {E(m['comment'])}</div></div></div>"""

def step(P, i, s):
    no = P["no"]
    labels = ["무엇이 문제인가", "그냥 하면 막히는 곳", "이렇게 푼다"]
    why = "".join(f"<li><b>{labels[k]}</b> — {E(x)}</li>" for k, x in enumerate(s["why"]))
    whybox = f'<div class="box why"><h4>왜 이렇게 하나</h4><ol>{why}</ol><div class="easy"><b>쉽게 말하면</b> — {E(s["easy"])}</div></div>'
    calm = talk([("doctor", "e08", "여기서 한 번 멈춰도 괜찮아요. 식이 낯설면 건너뛰고 아래 실험부터 눌러 보세요. 숫자는 실험이 대신 계산해 줍니다.")])
    duo = f'<div class="duo">{whybox}{mathbox(s["math"])}</div>{calm}' if s.get("math") else f'<div style="margin:16px 0">{whybox}</div>'
    solve = "".join(f"<p>{E(x)}</p>" for x in s["solve"])
    img = art(s["img"][0], s["img"][1], s["img"][2], s["img"][1], cls="tall" if s["img"][2] == "2/3" else "") if s.get("img") else ""
    q = s["quiz"]
    return f"""<section class="room" id="{s['id']}"><div class="wrap">
<div class="roomno">{no}부 · {i}단계</div>
<h2>{E(s['title'])}</h2><p class="muted">{E(s['sub'])}</p>
<div class="tags"><span class="tag how">{E(s['how'])}</span><span class="tag day">{E(s['day'])}</span></div>
{duo}
<div class="pair"><div class="box"><h4>일상으로 치면</h4><p>{E(s['daily'])}</p></div><div class="box ml"><h4>그림·애니메이션 현장에서는</h4><p>{E(s['field'])}</p></div></div>
{talk(s['talk'])}
{panel(no, i, s['panel'])}
<div class="solve"><h4>풀이</h4>{solve}</div>
{img}
<div class="solve"><h4>AI 결과, 그대로 써도 될까?</h4><p>{E(s['ai'][0])}</p><details class="code"><summary>답 보기</summary><p>{E(s['ai'][1])}</p></details></div>
<div class="limit"><b>주의할 점</b> — {E(s['limit'])}</div>
{quiz(q[0], q[1], q[2], q[3], q[4])}
</div></section>
"""

def judge(J):
    rows = ""
    for idx, item in enumerate(J["items"]):
        a, b = J["a"][1][idx], J["b"][1][idx]
        rows += f'<span>{E(item)}</span><span class="bar" title="{J["a"][0]} {a}"><i style="width:{a*10:.0f}%"></i></span><span class="bar" title="{J["b"][0]} {b}"><i style="width:{b*10:.0f}%;background:var(--teal)"></i></span>'
    sa, sb = sum(J["a"][1]), sum(J["b"][1])
    tbl = "".join(f"<tr><td>{E(it)}</td><td>{J['a'][1][k]}</td><td>{J['b'][1][k]}</td></tr>" for k, it in enumerate(J["items"]))
    return f"""<section class="room" id="judge"><div class="wrap"><div class="roomno">평가단 채점</div><h2>{E(J['title'])}</h2>
{talk(J['setup'])}
<div class="judge"><h4>평가단 X1·X2·X3 채점</h4>
<div class="score"><span></span><b>{E(J['a'][0])}</b><b>{E(J['b'][0])}</b>{rows}</div>
<div class="tbl" style="margin-top:10px"><table><thead><tr><th>항목</th><th>{E(J['a'][0])}</th><th>{E(J['b'][0])}</th></tr></thead><tbody>{tbl}<tr><th>합계</th><th>{sa}</th><th>{sb}</th></tr></tbody></table></div>
{talk(J['comments'])}</div>
{talk(J['result'])}
<p class="hint">점수는 이야기 속 예시입니다. 실제 그림을 평가한 값이 아닙니다.</p>
</div></section>
"""

def summary(P):
    rows = "".join(f"<tr><td>{E(a)}</td><td>{E(b)}</td><td>{E(c)}</td></tr>" for a, b, c in P["summary"])
    return f"""<section id="sum"><div class="wrap"><h2>{P['no']}부 정리</h2>
<div class="tbl"><table><thead><tr><th>주제</th><th>한 줄</th><th>작업에서는</th></tr></thead><tbody>{rows}</tbody></table></div></div></section>
"""

def outro(P):
    return f"""<section id="outro"><div class="wrap"><h2>다음으로</h2>{talk(P['outro'])}
<div class="next"><a href="{P['prev'][0]}">{E(P['prev'][1])}</a><a href="{P['next'][0]}">{E(P['next'][1])}</a></div></div></section>
"""

def failcard(f):
    note = f'<p class="hint">{E(f["note"])}</p>' if f.get("note") else ""
    fixed = f'<div class="pair" style="margin-top:10px"><div>{art(f["key"], f["alt"], f["ar"], "실패 그림")}</div><div>{art(f["fix_key"], f["fix_alt"], f["ar"], "고친 그림 — 고치는 조각을 넣어 다시 만든 결과")}</div></div>'
    return f"""<div class="failcard" id="{f['key'].split('_')[0]}"><h3>{E(f['title'])}</h3>
<p><span class="chip">요청</span>{E(f['asked'])}</p>
{fixed}
<p><span class="chip">증상</span>{E(f['symptom'])}</p>
{quiz(f['q'], f['opts'], f['ans'], f['ok'], f['no'])}
<p><span class="chip">연결된 원리</span><a href="{f['link'][0]}">{E(f['link'][1])}</a></p>
<div class="promptbox"><b>고치는 프롬프트 조각</b><pre>{E(f['fix'])}</pre><button type="button" class="btn copy">복사하기</button></div>{note}</div>"""

# ---------------- 지식 색인
def kg_block(page, pages):
    nodes = [dict(id="lab:" + i, type=t, label=dict(ko=ko, en=en), page=p, anchor=a, definition=dict(ko=d), source="lab:work/structure_first_drawing_06")
             for i, t, ko, en, p, a, d in KG if p in pages]
    ids = {n["id"] for n in nodes}
    edges = [dict(s="lab:" + s, p=p, o="lab:" + o) for s, p, o in KG_EDGES if "lab:" + s in ids and "lab:" + o in ids]
    raw = dict(version="1.3", page=page, series=SERIES, nodes=nodes, edges=edges)
    ld = {"@context": {"@vocab": "urn:lab:", "skos": "http://www.w3.org/2004/02/skos/core#", "schema": "https://schema.org/"},
          "@graph": [{"@id": "urn:" + n["id"], "@type": n["type"], "skos:prefLabel": [{"@value": n["label"]["ko"], "@language": "ko"}, {"@value": n["label"]["en"], "@language": "en"}],
                      "skos:definition": n["definition"]["ko"], "schema:url": SITE + n["page"] + n["anchor"]} for n in nodes]}
    meta = dict(title=page, series=SERIES, creator=[dict(name="안상선", role="author", affiliation="(주)M-Robo")], date=DATE, version=VER, license="캐릭터·그림 무단 사용 금지")
    J = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
    return f"""<section id="kg"><div class="wrap"><h2>지식 색인 — 이 페이지의 낱말 찾기</h2>
<p class="muted">이 페이지에 나온 개념·방법·비유·쓰임을 모았습니다. 검색하고, "설명 보러 가기"로 본문에 돌아갑니다.</p><div id="kg-mount"></div></div></section>
<section id="export"><div class="wrap"><h2>온톨로지·서지 꾸러미 내려받기</h2>
<p class="muted">지식 색인을 출처와 함께 파일로 내려받습니다. 서지 관리는 BibTeX·RIS, 온톨로지 편집은 Turtle, 그래프 도구는 CSV, 여러 페이지 합치기는 kg.json입니다.</p><div id="export-mount"></div></div></section>
<script type="application/json" id="kg-raw">{J(raw)}</script>
<script type="application/ld+json" id="kg-ld">{J(ld)}</script>
<script type="application/json" id="refs-csl">{J(REFS)}</script>
<script type="application/json" id="page-meta">{J(meta)}</script>
"""

REFS_DL = ["haru_anime_base.png", "sia_anime_base.png", "moa_anime_base.png", "haru_sheet.png", "sia_sheet.png", "moa_sheet.png", "doctor_sheet.png", "fruitfly_sprites_6.png", "jupanbot_ref_genspark_v0.png", "pixel_style_ref_prev_cover.png"]
def resbox(t):
    return f'<p style="background:#fff7ec;border-left:4px solid var(--orange);padding:8px 12px;border-radius:6px">{E(t)}</p>' if t else ""

def make_section(P):
    tasks = MAKE.get(P["no"])
    if not tasks:
        return ""
    refs = " · ".join(f'<a href="assets/refs/{f}" download>{f.replace(".png", "")}</a>' for f in REFS_DL)
    out = f"""<section class="room" id="make"><div class="wrap"><div class="roomno">{P['no']}부 · 직접 만들기</div><h2>프롬프트로 직접 만들어 보기</h2>
<div class="box"><p>이 부에서 배운 원리를 그림 생성 AI(Genspark 등)로 직접 확인합니다. 실습은 세 가지입니다. <b>A</b>는 이 페이지 그림을 실제로 만든 프롬프트, <b>B</b>는 원리를 하나 빼거나 바꾼 비교용 문장입니다.</p>
<ol style="margin:6px 0 0;padding-left:20px"><li>새 대화를 열고 아래 '첨부'에 적힌 참고 그림을 올립니다.</li><li>A를 붙여 넣어 만들고, 확인표로 결과를 점검합니다.</li><li>B는 <b>새 대화</b>에서 같은 참고 그림을 첨부하고 B 문장 전체를 넣어 만듭니다(05편에서 같은 대화에 한 줄만 이어 붙이면 엉뚱한 그림이 자주 나왔습니다). A 결과와 나란히 비교합니다.</li><li>결과는 매번 다릅니다. 확인표가 맞으면 성공입니다.</li></ol>
<p class="hint" style="margin-top:8px">참고 그림 내려받기: {refs}</p></div>"""
    for i, t in enumerate(tasks, 1):
        A = PROMPTS[t["key"]][4]
        att = ATTACH_OF[CONV_OF[t["key"]]]
        ar = "16/9" if "16:9" in A.split("\n")[0] else "2/3"
        alt = PROMPTS[t["key"]][3]
        B = PROMPTS[t["b_key"]][4]
        balt = PROMPTS[t["b_key"]][3]
        chk = "".join(f'<li>{E(c)}' + (f' <a href="{l}">원리 보기</a>' if l else "") + "</li>" for c, l in t["check"])
        tip = f'<p class="hint">{E(t["tip"])}</p>' if t.get("tip") else ""
        out += f"""<div class="failcard" id="make{i}"><h3>실습 {i} · {E(t['title'])}</h3><p>{E(t['goal'])}</p>
<div class="pair"><div class="promptbox"><b>A — 이 페이지 그림을 실제로 만든 프롬프트</b><p class="hint">첨부: {E(att)}</p><pre>{E(A)}</pre><button type="button" class="btn copy">복사하기</button></div>
<div>{art(t['key'], alt, ar, "A 결과 — Genspark로 만든 그림")}</div></div>
<div class="pair"><div class="promptbox"><b>{E(t['b_title'])}</b><p class="hint">첨부: {E(att)} · 새 대화에서</p><pre>{E(B)}</pre><button type="button" class="btn copy">복사하기</button></div><div>{art(t['b_key'], balt, ar, "B 결과")}</div></div>
<h4>결과에서 확인할 것</h4><ol>{chk}</ol>{resbox(MAKE_RES.get(t['key'], t.get('res')))}{tip}</div>"""
    return out + "</div></section>"

def drill_section(P):
    ds = DRILL.get(P["no"])
    if not ds:
        return ""
    out = f"""<section class="room" id="drill"><div class="wrap"><div class="roomno">{P['no']}부 · 연습 과제</div><h2>프롬프트 연습 과제</h2>
<div class="box"><p>이 부의 원리를 내 손으로 프롬프트에 옮겨 보는 과제 세 개입니다. 과제마다 <b>목표 → 순서 → 넣을 프롬프트 → 확인할 것 → 예상 결과 → 자주 생기는 문제</b> 순서로 적었습니다. 예상 결과 그림은 아래 프롬프트로 Genspark에서 실제로 만든 그림이며, 요청과 다르게 나온 곳은 '실제 결과'에 그대로 적었습니다. 결과는 매번 조금씩 다르니, 그림이 똑같지 않아도 '확인할 것'이 맞으면 성공입니다.</p></div>"""
    for i, d in enumerate(ds, 1):
        steps = "".join(f"<li>{E(x)}</li>" for x in d["steps"])
        prs = ""
        for lab, key in d["prompts"]:
            pr, alt = PROMPTS[key][4], PROMPTS[key][3]
            ar = "16/9" if "16:9" in pr.split("\n")[0] else "2/3"
            prs += f"""<div class="pair"><div class="promptbox"><b>{E(lab)}</b><pre>{E(pr)}</pre><button type="button" class="btn copy">복사하기</button></div><div>{art(key, alt, ar, alt)}</div></div>"""
        chk = "".join(f'<li>{E(c)}' + (f' <a href="{l}">원리 보기</a>' if l else "") + "</li>" for c, l in d["check"])
        tr = "".join(f"<tr><td>{E(a)}</td><td>{E(b)}</td></tr>" for a, b in d["trouble"])
        out += f"""<div class="failcard" id="{d['id']}"><h3>연습 {i} · {E(d['title'])}</h3>
<p><span class="chip">목표</span>{E(d['goal'])}</p><p><span class="chip">왜 이 연습인가</span>{E(d['why'])}</p>
<p class="hint">첨부할 참고 그림: {E(d['attach'])} — 참고 그림은 위 <a href="#make">직접 만들어 보기</a>에서 내려받을 수 있습니다.</p>
<h4>순서</h4><ol>{steps}</ol>
<h4>넣을 프롬프트와 예상 결과</h4>{prs}
<h4>확인할 것</h4><ol>{chk}</ol>
<div class="easy"><b>예상 결과</b> — {E(d['expect'])}</div>{resbox(DRILL_RES.get(f"{P['no']}-{d['id']}"))}
<h4>자주 생기는 문제와 대처</h4><div class="tbl"><table><thead><tr><th>문제</th><th>이렇게 고칩니다</th></tr></thead><tbody>{tr}</tbody></table></div>
<p><span class="chip">더 해 보기</span>{E(d['more'])}</p></div>"""
    return out + "</div></section>"

FLOW = [
 (1, "표정 부품", "감정 낱말 하나로는 표정이 정해지지 않는다", "네 부품·섞기·눈썹 기울기·기호"),
 (2, "애정과 소통", "부품을 알아도 마음이 겹친 표정은 하나로 안 읽힌다", "두근·철렁·애틋·기뻐 울기·쑥스러움·토라짐"),
 (3, "믿음·기대·자신감", "웃는 얼굴이 다 같은 웃음은 아니다", "미소의 곡선·눈 빛내기·진지와 화·자신감과 허세"),
 (4, "흔들리는 마음", "마음을 숨기는 얼굴은 시선과 고개에서 들킨다", "고민·당황·얼버무림·의심·꿍꿍이·깔봄"),
 (5, "몸과 환경", "감정이 없어도 얼굴은 바뀐다 — 몸과 날씨와 밥", "졸음·더위·추위·아픔·참기·먹는 얼굴"),
 (6, "극적인 장면", "큰 장면은 같은 부품을 크게, 빛까지 바꿔 쓴다", "외치기·아래 빛·충격·쓰러짐과 잠"),
 (7, "AI로 표정 만들기", "AI는 감정 낱말만 주면 무난한 미소를 고른다", "표정 문장·같은 얼굴·세기와 화풍·표정 시트"),
 (8, "실패 사례 실험실", "문장을 써도 표정은 틀릴 수 있다", "진단 순서·실패 8종·어려 보이는 쏠림"),
 (9, "실전 연습장", "배운 것을 한 화면에서 함께 다뤄 본다", "표정 조립대·감정 믹서·문장 공방·진단 데스크·빈 표정 시트"),
]
def flow_strip(cur=None, pre=""):
    files = {P["no"]: P["file"] for P in PARTS}
    files[9] = "practice/index.html"
    cells = []
    for n, t, _, _ in FLOW:
        mark = ' style="border-color:var(--orange);background:var(--orange-soft)"' if n == cur else ""
        cells.append(f'<a href="{pre}{files[n]}"{mark}><b>{n}부</b>{E(t)}</a>')
    return '<div class="flowgrid" style="grid-template-columns:repeat(auto-fit,minmax(120px,1fr));margin-top:16px">' + "".join(cells) + "</div>"

def build_part(P):
    t = f"{SERIES} {P['no']}부 — {P['title']}"
    s = head(t, P["desc"], P["og"], P["file"])
    navl = [(f"#{x['id']}", f"{k+1}단계") for k, x in enumerate(P["steps"])]
    if P.get("fails"): navl += [("#fails", "실패 8종")]
    navl += [("#make", "직접 만들기"), ("#drill", "연습 과제"), ("#judge", "평가"), ("#sum", "정리"), (P["next"][0], "다음 →")]
    s += nav(navl)
    s += cover(P["cover_key"], P["cover_cap"], P["cover_cast"])
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">{E(P['kicker'])}</span><h1>{E(P['title'])}</h1><p class="lead">{E(P['lead'])}</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section><div class="wrap">{three(*P['three'], ABBR)}</div></section>
<section><div class="wrap"><h2>오늘의 과제</h2>{talk(P['intro'])}{flow_strip(P['no'])}</div></section>
"""
    for k, st in enumerate(P["steps"]):
        s += step(P, k + 1, st)
    if P.get("fails"):
        s += f'<section class="room" id="fails"><div class="wrap"><div class="roomno">{P["no"]}부 · 2단계</div><h2>표정 실패 8종 진단</h2><p class="muted">요청한 표정과 실제로 나온 표정을 나란히 보고, 처음 걸리는 점검 항목을 고른 뒤 연결된 원리와 고치는 문장 조각을 확인합니다. 오른쪽은 고치는 조각을 넣어 다시 만든 그림입니다.</p>'
        s += "".join(failcard(f) for f in P["fails"])
        d = P["drift"]
        s += f'<div class="failcard" id="drift"><h3>{E(d["title"])}</h3>' + "".join(f"<p>{E(x)}</p>" for x in d["body"]) + f'<div class="panel"><div class="ph"><b>실험 {P["no"]}-3</b><small>{E(d["panel"]["note"])}</small></div><div data-panel="{d["panel"]["key"]}"></div><div class="ctrl">{d["panel"]["ctrl"]}</div><div class="readout" aria-live="polite"></div></div><p><span class="chip">연결된 원리</span><a href="03_trust.html#s2">3부 2단계 눈 빛내기(검은자 크기)</a> · <a href="07_ai_faces.html#s2">7부 2단계 같은 얼굴</a></p></div></div></section>'
    s += make_section(P)
    s += drill_section(P)
    s += judge(P["judge"]) + summary(P) + outro(P)
    s += kg_block(P["file"].replace(".html", ""), [P["file"]])
    s += footer()
    open(os.path.join(ROOT, P["file"]), "w").write(s)

def build_index():
    t = f"{SERIES} — 감정 낱말보다 부품 먼저"
    d = "눈썹·눈·입·기호 네 부품과 기본 감정 섞기로 복합 표정을 읽고 그리는 원리를 실험으로 익히고, 그 원리를 문장으로 옮겨 그림 생성 AI로 같은 캐릭터의 표정 시트를 만드는 방법까지. 애정·믿음·흔들림·몸 상태·극적인 장면의 표정 40여 가지와 실패 8종 진단."
    s = head(t, d, "og_index.jpg", "index.html")
    s += nav([("#howto", "읽는 법"), ("#wheel", "표정 지도"), ("#parts", "편 목록"), ("#map", "전체 흐름"), ("#cast", "등장인물"), ("#source", "원리와 출처")])
    s += cover("cover_index", "연구실 표정 거울 앞 · 여러 표정을 지어 보는 연구원들", [("fruitfly", "e09"), ("haru", "e19"), ("sia", "e14"), ("moa", "e20"), ("doctor", "e16"), ("jupanbot", "e16")])
    cards = [("moa","e01","1부 · 모델 모아","표정 부품","눈썹·눈·입·기호 네 부품, 기본 감정 섞기, 눈썹 기울기, 홍조 빗금."),
             ("haru","e19","2부 · 모델 하루","애정과 소통","두근거림과 철렁함, 애틋함과 기뻐 울기, 쑥스러움의 세기, 토라짐."),
             ("sia","e13","3부 · 모델 시아","믿음·기대·자신감","미소의 곡선, 눈 빛내기, 진지함과 화남, 자신감과 허세."),
             ("doctor","e14","4부 · 모델 박사","흔들리는 마음","고민, 당황, 얼버무림과 의심, 고개 각도(꿍꿍이·깔봄·눈치)."),
             ("moa","e19","5부 · 모델 모두","몸과 환경","졸음·멍함, 더위·추위, 아픔·참기, 먹고 마시는 얼굴."),
             ("sia","e20","6부 · 모델 하루·시아","극적인 장면","연구실 연극의 외치기, 아래에서 오는 빛, 충격, 쓰러짐과 잠."),
             ("haru","e16","7부 · 모델 모두","AI로 표정 만들기","표정 문장, 같은 얼굴 지키기, 세기와 화풍, 표정 시트 12장."),
             ("jupanbot","e20","8부 · 의도적 실패 8종","실패 사례 실험실","요청 → 실제 → 처음 걸린 곳 → 고치는 조각, 어려 보이는 쏠림."),
             ("x2","e16","9부 · 마지막 장","실전 연습장","표정 조립대·감정 믹서·표정 문장 공방·진단 데스크, 빈 표정 시트.")]
    files = [P["file"] for P in PARTS] + ["practice/index.html"]
    cardh = "".join(f'<a class="card" href="{files[i]}">{face(k, e)}<span class="n">{E(n)}</span><h3>{E(h)}</h3><p>{E(p)}</p></a>' for i, (k, e, n, h, p) in enumerate(cards))
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">연구실 특별편 · 그리기와 렌더링 · 여섯 번째 편</span>
<h1>구조 먼저 그리기 연구실 06<br>표정 편 — 감정 낱말보다 부품 먼저</h1>
<p class="lead">콘티 편에서 장면을 짰다면, 이번에는 그 장면 속 <b>얼굴</b>입니다. '부끄럽다', '허세 부린다' 같은 마음은 낱말 하나로 그려지지 않습니다. <b>눈썹·눈·입·기호</b> 네 부품을 어떻게 움직이고, <b>기본 감정 여섯</b>을 어떤 비율로 섞는지 실험으로 익힙니다. 그다음 그 원리를 문장으로 옮겨 <b>그림 생성 AI로 같은 캐릭터의 표정을 한 장씩</b> 만듭니다.</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section><div class="wrap">{three("눈썹·눈·입·기호 네 부품과 기본 감정 여섯을 섞는 비율로 복합 표정을 읽고, 애정·믿음·흔들림·몸 상태·극적인 장면의 표정을 그리는 원리를 익힌 뒤, 그 원리를 문장으로 옮겨 AI로 같은 캐릭터의 표정을 만듭니다.", "감정 낱말 하나로 그리면 모든 표정이 비슷한 미소가 되고, 진지함은 화남으로, 애틋함은 엉엉 우는 얼굴로 넘어갑니다. 부품과 세기를 알아야 의도한 마음이 읽힙니다.", "캐릭터 표정 시트, 웹툰·애니메이션의 감정 연기, 콘티의 감정 줄을 그림으로 옮길 때, AI로 만든 표정 그림의 검수에 씁니다.", ABBR)}</div></section>
<section id="howto"><div class="wrap"><h2>읽는 순서와 시간</h2><div class="box"><ul style="margin:0;padding-left:20px">
<li><b>처음부터 차례로</b>(권장): 부마다 실험을 눌러 보며 25~35분, 전체 5시간 안팎입니다.</li>
<li><b>앞 편을 안 봤다면</b>: 바로 읽어도 됩니다. 낱말은 다시 설명합니다. 얼굴 기준선은 <a href="{FACE_SITE}">03 얼굴 편</a>, 장면과 감정 곡선은 <a href="{CONTI_SITE}">05 콘티 편</a>, 빛·확산 모델 기초는 <a href="{FIRST_SITE}">구조 먼저 보는 캐릭터 그리기 연구실</a>에 있습니다.</li>
<li><b>손으로 그리고 싶다면</b>: 1~6부와 <a href="practice/sheet.html">빈 표정 시트</a>. <b>AI 표정이 급하다면</b>: 1부 1·2단계 → 7부 → 8부 → 9부, 막히는 낱말은 각 단계의 링크로 되짚어 보세요.</li>
<li>부마다 <b>프롬프트로 직접 만들어 보기 3개</b>와 <b>프롬프트 연습 과제 3개</b>가 있습니다. 그림은 Genspark로 만든 것을 싣습니다.</li>
<li>각 부 끝의 <b>평가단 채점</b>은 이야기 속 예시 점수입니다. 확인 퀴즈와 실전 연습장 미션으로 스스로 점검하세요.</li></ul></div></div></section>
<section id="wheel"><div class="wrap"><h2>표정 지도 — 기본 감정 여섯과 이 편의 표정</h2>
<p class="muted">가운데 무표정에서 바깥으로 갈수록 그 감정이 강해집니다. 두 감정 사이에 놓인 표정은 두 감정을 섞어 만듭니다. 이름을 누르면 그 표정의 얼굴이 그려집니다.</p>
<p class="hint">이 지도는 그림 연습을 위해 이 편이 단순하게 다시 놓은 배치입니다. 기본 감정을 여섯으로 볼지 여덟으로 볼지, 감정을 이렇게 나눠 말할 수 있는지는 연구자마다 의견이 다릅니다. 이 편은 표정을 그리는 약속으로만 씁니다.</p>
<div class="panel"><div class="ph"><b>표정 지도</b><small>기본 감정 여섯 + 복합 표정 · 이름을 눌러 보세요</small></div><div data-panel="p0_wheel"></div><div class="ctrl"></div><div class="readout" aria-live="polite"></div></div></div></section>
<section id="parts"><div class="wrap"><h2>편 목록</h2>
<p class="muted">모델은 모아(1부)·하루(2부)·시아(3부)·박사(4부)·모두(5·7부)·하루와 시아(6부), 화가는 주판봇과 초파리, 평가단은 X1·X2·X3, 해설은 박사입니다. 부마다 두 화가가 겨루고 평가단이 점수를 매깁니다.</p>
<div class="cards">{cardh}</div></div></section>
<section id="map"><div class="wrap"><h2>전체 흐름 — 1부부터 9부까지 이어지는 순서</h2>{flow_strip()}
<div class="tbl" style="margin-top:16px"><table><thead><tr><th>부</th><th>제목</th><th>이 부를 배우는 까닭</th><th>핵심</th></tr></thead><tbody>
{''.join(f"<tr><td>{n}</td><td>{E(t)}</td><td>{E(a)}</td><td>{E(b)}</td></tr>" for n, t, a, b in FLOW)}</tbody></table></div>
<h3 style="margin-top:22px">한눈에 보는 표정 기준 (예시값)</h3>
<div class="tbl"><table><thead><tr><th>항목</th><th>기준</th><th>예시</th><th>배우는 곳</th></tr></thead><tbody>
<tr><td>섞기</td><td>섞은 값 = 비율 × A + (1 − 비율) × B</td><td>철렁함 = 놀람 0.5 + 기쁨 0.5</td><td><a href="01_parts.html#s2">1부 2단계</a></td></tr>
<tr><td>눈썹 기울기</td><td>안쪽 높이 − 바깥쪽 높이, +면 八자</td><td>슬픔 +1.35, 분노 −1.35</td><td><a href="01_parts.html#s3">1부 3단계</a></td></tr>
<tr><td>홍조 빗금</td><td>개수가 늘수록 더 쑥스럽게 읽힘</td><td>쑥스러움 2개 · 부끄러움 6개</td><td><a href="02_love.html#s3">2부 3단계</a></td></tr>
<tr><td>미소</td><td>눈썹·아래 눈꺼풀이 곡선이어야 웃음</td><td>입만 웃으면 무표정에 가깝다</td><td><a href="03_trust.html#s1">3부 1단계</a></td></tr>
<tr><td>흰자 비율</td><td>(눈 높이 − 검은자 지름) ÷ 눈 높이</td><td>0.3 설렘 · 0.5 당황</td><td><a href="03_trust.html#s2">3부 2단계</a></td></tr>
<tr><td>진지함과 화</td><td>미간 주름이 있으면 화</td><td>눈썹 안쪽만 내리면 진지</td><td><a href="03_trust.html#s3">3부 3단계</a></td></tr>
<tr><td>고개 각도</td><td>들어서 내려다보면 깔봄, 숙여 올려다보면 눈치</td><td>입은 같은 웃음</td><td><a href="04_unease.html#s4">4부 4단계</a></td></tr>
<tr><td>외치기</td><td>입꼬리는 입 높이의 가운데</td><td>윗입술이 올라가고 아래 이가 보인다</td><td><a href="06_drama.html#s1">6부 1단계</a></td></tr>
<tr><td>같은 얼굴</td><td>모두 맞을 확률 = (한 장 맞을 확률)^장수</td><td>0.9^12 ≈ 0.28 · 0.99^12 ≈ 0.89</td><td><a href="07_ai_faces.html#s2">7부 2단계</a></td></tr>
</tbody></table></div>
<p class="hint">이 편은 얼굴 표정이 중심입니다. 몸 전체의 자세와 연기는 <a href="{CONTI_SITE}04_pose.html">05 콘티 편 4부</a>, 얼굴의 기준선과 비율은 <a href="{FACE_SITE}">03 얼굴 편</a>에서 다룹니다.</p></div></section>
<section id="cast"><div class="wrap"><h2>등장인물</h2><div class="cast-grid">{''.join(f'<div class="who">{face(k, "e01" if k in ("haru","sia","moa") else "e13")}<b>{E(CH[k][0])}</b><span>{E(CH[k][1])}</span></div>' for k in ["doctor","haru","sia","moa","jupanbot","fruitfly","x1","x2","x3"])}</div>
<p class="hint" style="margin-top:10px">하루·시아·모아는 20대 성인 연구원, 박사는 30대 성인 남성입니다. 실험 얼굴과 그림 속 인물도 모두 성인입니다.</p></div></section>
<section id="source"><div class="wrap"><h2>원리와 출처</h2>
<p>사용자가 제공한 표정 작법서 3장 응용편 「表情のバリエーション」(p.95~134)의 페이지 이미지에서 원리만 가져왔습니다. 복합 표정을 기본 감정의 조합으로 보고, 눈썹·눈·입과 홍조·땀·눈물 같은 기호로 읽는다는 원리입니다. 책의 그림·문장·도식·구성 순서는 옮기지 않았고, 연구실 캐릭터와 직접 움직이는 실험으로 새로 구성했습니다. 책에 나오는 어린 인물과 교복 예시는 쓰지 않았고 모든 예시를 성인으로 바꿨습니다. 배틀 장면은 무기·피·상처 없이 연구실 연극과 실험 소동으로 바꿨고, 술자리 표정은 '모임에서 한잔한 얼굴' 정도로만 다룹니다.</p>
<p>기본 감정 여섯과 얼굴 근육 단위는 Ekman·Friesen(1978)과 Ekman(1992), 두 감정의 조합으로 복합 감정을 설명하는 감정 바퀴는 Plutchik(1980), 화가를 위한 표정 해부는 Faigin(1990), 과장과 연기는 Thomas·Johnston(1981)을 참고해 쉽게 풀었습니다. 부분 수정과 캐릭터 일관성은 확산 모델 연구(Rombach 외 2022, Lugmayr 외 2022, Ruiz 외 2023)를 바탕으로 했습니다.</p>
<p>실험 얼굴은 모두 페이지 안에서 직접 계산해 그립니다. 그림 138장(표지 10장은 픽셀풍, 본문 28·실습 A·B 42·연습 42·실패와 고친 그림 16장은 애니풍·반실사·실사풍)은 Genspark로 만들었습니다(2026-11-27). 요청과 다르게 나온 곳 — 빗금 홍조 선이 거의 그려지지 않은 것, 실사 요청이 반실사로 나온 것, 쓰러진 얼굴이 만화식 '><' 눈으로 나온 것, 'no bottles'를 적었는데도 배경에 술병이 나온 것 등 — 은 그림 설명과 '실제 결과'에 있는 그대로 적었습니다. 의도적 실패 8종은 모두 재현됐고, 고치는 조각을 넣은 그림 8장은 모두 고쳐졌습니다. 요청문은 저장소 <code>docs/image_requests/</code>에 있습니다.</p></div></section>
"""
    s += kg_block("index", [P["file"] for P in PARTS] + ["practice/index.html", "practice/sheet.html"])
    s += footer()
    open(os.path.join(ROOT, "index.html"), "w").write(s)

R6 = lambda name, lab, mn, mx, st, v: f'<label>{lab} <input type="range" name="{name}" min="{mn}" max="{mx}" step="{st}" value="{v}"></label>'
def build_practice():
    pre = "../"
    t = f"{SERIES} 9부 — 실전 연습장"
    d = "표정 조립대(부품 맞추기), 감정 믹서(두 감정 섞기), 표정 문장 공방(AI 문장), 진단 데스크(실패 맞히기) 네 곳을 직접 운영하며 1~8부를 함께 연습합니다. 인쇄용 빈 표정 시트도 있습니다."
    s = head(t, d, "og_09.jpg", "practice/index.html", pre)
    s += nav([("#assemble", "표정 조립대"), ("#mixer", "감정 믹서"), ("#workshop", "공방"), ("#desk", "진단 데스크"), ("#wrap", "마무리"), ("sheet.html", "빈 표정 시트")], pre)
    s += cover("cover_09", "연구실 거울 책상 · 실전 연습장", [("haru", "e19"), ("doctor", "e16"), ("fruitfly", "e09"), ("jupanbot", "e16")], pre)
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">9부 · 마지막 장</span><h1>실전 연습장</h1>
<p class="lead">네 곳의 작업대를 직접 운영합니다. <span style="color:var(--green)">초록 조작판</span>은 주어진 목표, <span style="color:var(--blue)">파랑 조작판</span>은 내 결정입니다. 미션은 직접 조작해야 판정됩니다. 다 하고 나면 <a href="sheet.html">빈 표정 시트</a>에 내 캐릭터의 표정 12가지를 그려 보세요.</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section id="practice"><div class="wrap">
<div class="tabs" role="tablist"><button type="button" data-t="assemble">표정 조립대</button><button type="button" data-t="mixer">감정 믹서</button><button type="button" data-t="workshop">표정 문장 공방</button><button type="button" data-t="desk">진단 데스크</button></div>
"""
    def sc(id_, title, situ, env, me, missions, back, extra_g1=""):
        ms = "".join(f"<li>{E(m)}</li>" for m in missions)
        bk = " · ".join(f'<a href="{pre}{h}">{E(t)}</a>' for h, t in back)
        return f"""<div class="scene" id="{id_}"><h2>{E(title)}</h2><div class="box"><b>상황</b> — {E(situ)}</div>
<div class="panel"><div class="ph"><b>조작판</b><small>초록 = 목표 · 파랑 = 내 결정</small></div>
<div class="ctrl ctl-env">{env}</div><div class="ctrl ctl-me">{me}</div>
<div class="board" aria-live="polite"></div>
<div class="pair"><div class="g1">{extra_g1}</div><div class="g2"></div></div>
<div class="talk"></div>
<h4>미션</h4><ol class="missions">{ms}</ol></div>
<p class="muted">배운 곳 다시 보기: {bk}</p></div>
"""
    s += sc("assemble", "표정 조립대 — 부품으로 목표 표정 맞추기", "목표 표정이 주어집니다. 눈썹·눈·입·기호를 움직여 평가단이 목표 표정으로 읽게 만듭니다. 왼쪽은 내 얼굴, 오른쪽은 목표 견본입니다.",
            '<label>목표 표정 <select name="target"><option value="serious" selected>진지함</option><option value="dokit">철렁함</option><option value="dodge">얼버무림</option><option value="sleepy">졸음</option></select></label>',
            R6("bIn", "눈썹 안쪽", -1, 1, 0.05, 0) + R6("bOut", "눈썹 바깥쪽", -1, 1, 0.05, 0) + R6("bGap", "미간 모으기", 0, 1, 0.05, 0) + R6("open", "위 눈꺼풀(뜬 정도)", 0.05, 1.3, 0.05, 1) + R6("gy", "시선 위↔아래", -1, 1, 0.1, 0) + R6("mC", "입꼬리", -1, 1, 0.05, 0) + R6("mO", "입 벌림", 0, 1, 0.05, 0) + R6("lines", "홍조 빗금", 0, 8, 1, 0) + R6("sweat", "땀", 0, 3, 1, 0),
            ["진지함 맞추기 — 미간 주름 없이 눈썹 안쪽만 내리기", "철렁함 맞추기 — 크게 뜬 눈 + 홍조 빗금", "목표 표정 네 가지를 모두 한 번씩 맞추기"],
            [("01_parts.html#s1", "1부 1단계 네 부품"), ("03_trust.html#s3", "3부 3단계 진지함과 화"), ("05_body.html#s1", "5부 1단계 졸음")])
    s += sc("mixer", "감정 믹서 — 기본 감정 두 개를 섞어 복합 표정 만들기", "만들 복합 표정이 주어집니다. 기본 감정 여섯 가운데 두 개를 고르고 섞기 비율을 정합니다.",
            '<label>만들 표정 <select name="target"><option value="dokit" selected>철렁함</option><option value="longing">애틋함</option><option value="panic">당황</option><option value="scorn">깔봄</option></select></label>',
            '<label>감정 A <select name="a"><option value="joy">기쁨</option><option value="anger" selected>분노</option><option value="sad">슬픔</option><option value="surprise">놀람</option><option value="fear">공포</option><option value="disgust">혐오</option></select></label><label>감정 B <select name="b"><option value="joy">기쁨</option><option value="anger">분노</option><option value="sad" selected>슬픔</option><option value="surprise">놀람</option><option value="fear">공포</option><option value="disgust">혐오</option></select></label>' + R6("w", "A의 비율", 0, 1, 0.05, 0.9),
            ["철렁함 만들기 — 놀람과 기쁨을 반반", "당황 만들기 — 놀람과 공포를 반반", "만들 표정 네 가지를 모두 한 번씩 만들기"],
            [("01_parts.html#s2", "1부 2단계 섞기"), ("02_love.html#s1", "2부 1단계 철렁함"), ("04_unease.html#s2", "4부 2단계 당황")])
    s += sc("workshop", "표정 문장 공방 — 표정 하나를 AI 문장으로", "요청 상황에 맞춰 표정 문장을 조립합니다. 여덟 조각을 채우고, 서로 부딪히는 조각을 빼고, 상황에 꼭 필요한 조각을 넣습니다.",
            '<label>요청 상황 <select name="job"><option value="key">기준 표정(같은 얼굴이 중요)</option><option value="edit">얼굴만 바꾸기(부분 수정)</option><option value="sheet">표정 시트 한 장 더(세기 맞추기)</option></select></label>',
            '<div class="ow" style="width:100%"></div>',
            ["점검표 8 / 8을 충돌 경고 없이 채우기", "진지함 문장 만들기 — 눈썹 안쪽 내림, 미간 주름 없음, 정면 응시, 입꼬리 살짝 내림", "쑥스러움 문장 만들기 — 눈썹 八자, 시선 피함, 홍조 빗금 2~3개, 입 물결"],
            [("07_ai_faces.html#s1", "7부 1단계 표정 문장"), ("07_ai_faces.html#s2", "7부 2단계 같은 얼굴"), ("02_love.html#s3", "2부 3단계 쑥스러움")],
            '<div class="promptbox"><b>조립된 표정 문장</b><pre aria-live="polite"></pre><button type="button" class="btn copy">복사하기</button></div>')
    s += sc("desk", "진단 데스크 — 원인 맞히기", "표정 실패의 증상이 하나씩 들어옵니다. 원인을 고르세요. 순서: 감정 → 부품 → 세기 → 기호 → 고정값.",
            '<span class="hint">환경: 증상은 무작위로 들어옵니다.</span>',
            '<div style="width:100%"><p class="sym" style="font-weight:600"></p><div class="opts deskopts"></div></div>',
            ["3개 연속 정답", "8종 원인을 모두 한 번 이상 맞히기", "틀리지 않고 5개 맞히기"],
            [("08_failure_lab.html#s1", "8부 진단 순서"), ("08_failure_lab.html#fails", "8부 실패 8종")])
    s += f"""</div></section>
<section id="wrap"><div class="wrap"><h2>마무리 — 네 작업대를 하나로 묶으면</h2>
<div class="box"><p>표정 조립대에서 움직인 부품은 감정 믹서에서 '왜 그 값이 되는지'로 설명됩니다. 믹서에서 만든 비율은 공방의 '눈썹·눈·입·기호' 조각과 세기가 됩니다. 진단 데스크에서 틀린 원인은 대부분 앞의 세 곳 중 하나가 빠진 경우입니다. AI 표정 그림은 결국 <b>부품의 결정을 문장과 기준 그림으로 옮기는 일</b>입니다.</p>
<p><b>실제 그림으로 이어 가기</b> — ① <a href="sheet.html">빈 표정 시트</a>에 내 캐릭터의 표정 12가지와 부품 메모를 적습니다. ② 표정 문장 공방에서 표정마다 문장을 조립해 그림 생성 AI에 넣습니다. ③ 기준 표정을 먼저 확정하고, 다음 표정은 얼굴만 부분 수정합니다. ④ 결과는 각 부의 '프롬프트로 직접 만들어 보기' 확인표로 점검합니다: {" · ".join(f'<a href="{pre}{P["file"]}#make">{P["no"]}부</a>' for P in PARTS)}</p>
<p class="hint">주의할 점: 이 연습장의 기준값(부품 값, 섞기 비율의 허용 범위, 판정 방식)은 원리를 보이기 위한 예시입니다. 실제 사람의 표정과 도구마다 다릅니다.</p></div>
<div class="next"><a href="{pre}08_failure_lab.html">← 8부 실패 사례 실험실</a><a href="sheet.html">빈 표정 시트 →</a></div></div></section>
"""
    s += kg_block("practice_index", ["practice/index.html"])
    s += footer(pre)
    open(os.path.join(ROOT, "practice", "index.html"), "w").write(s)

def build_sheet():
    pre = "../"
    t = f"{SERIES} — 빈 표정 시트(인쇄용)"
    d = "한 캐릭터의 표정 12가지와 부품 메모(눈썹·눈·입·기호)를 적는 인쇄용 빈 표정 시트. 견본 표정으로 채워 볼 수도 있습니다."
    s = head(t, d, "og_09.jpg", "practice/sheet.html", pre)
    s += nav([("index.html", "실전 연습장"), (pre + "07_ai_faces.html#s4", "7부 표정 시트")], pre)
    s += f"""<header class="hero noprint"><div class="wrap"><span class="kicker">9부 · 부록</span><h1>빈 표정 시트</h1>
<p class="lead">세 줄 네 장, 표정 12가지를 적는 시트입니다. 얼굴 자리에는 같은 캐릭터의 표정을 그리고(1부 1단계), 아래에 눈썹·눈·입·기호를 짧게 적습니다. 가로 A4로 인쇄됩니다.</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section id="tpl"><div class="wrap">
<div class="tbtns"><button type="button" class="btn on" data-mode="blank">빈 시트</button><button type="button" class="btn" data-mode="sample">견본 표정으로 채우기</button><button type="button" class="btn" data-print>인쇄하기</button></div>
<div class="thead"><div><b>캐릭터</b><span data-sample="모아(20대 연구원)"></span></div><div><b>고정값</b><span data-sample="흰 프릴 머리띠 · 왼쪽 귀 위 리본"></span></div><div><b>작성</b><span data-sample="초파리 연구원"></span></div><div><b>날짜</b><span data-sample="{DATE}"></span></div></div>
<div class="tsheet"></div>
<p class="hint noprint" style="margin-top:12px">적는 요령 — 눈썹: 안쪽·바깥쪽 높이, 미간 · 눈: 뜬 정도, 아래 눈꺼풀, 시선 · 입: 입꼬리, 벌림, 물결 · 기호: 홍조 빗금 개수, 땀, 눈물. 다 적었으면 <a href="index.html#workshop">표정 문장 공방</a>에서 표정마다 AI 문장으로 옮겨 보세요.</p>
</div></section>
"""
    s += f"""<footer class="noprint"><div class="wrap"><p>글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER} · 시트는 자유롭게 인쇄해 쓰셔도 됩니다. 캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다.</p>
<p>{" · ".join(f'<a href="{pre}{h}">{E(tt)}</a>' for h, tt in FOOT_LINKS)} · <a href="{REPO}">저장소</a></p></div></footer>
<script src="{pre}assets/panels.js"></script>
</body></html>
"""
    open(os.path.join(ROOT, "practice", "sheet.html"), "w").write(s)

if __name__ == "__main__":
    JS = ["js_base.js", "js_practice_util.js", "js_tools.js", "js_face.js", "js_panels.js", "js_practice.js", "js_tail.js"]
    os.makedirs(os.path.join(ROOT, "practice"), exist_ok=True)
    open(os.path.join(ROOT, "assets", "panels.js"), "w").write("".join(open(os.path.join(ROOT, "build", f)).read() for f in JS))
    build_index()
    for P in PARTS:
        build_part(P)
    build_practice()
    build_sheet()
    print("built", len(PARTS) + 3, "pages")
