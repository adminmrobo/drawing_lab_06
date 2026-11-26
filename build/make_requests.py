# -*- coding: utf-8 -*-
"""Genspark 그림 요청 꾸러미(docs/image_requests) 생성. python3 build/make_requests.py
페이지의 A 프롬프트·B 프롬프트·연습 과제 프롬프트도 여기서 가져간다(이 파일이 원본).
그림 하나 = PROMPTS[키] = (파일 이름, 페이지, 쓰는 곳, 그림 설명, 프롬프트, 화풍)"""
import os, csv, sys
sys.path.insert(0, os.path.dirname(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "docs", "image_requests")

PIX = "Art style (required, always): 16-bit RPG style pixel art with clearly visible square pixels, limited palette, bold dark outline, 2–3 tone shading, small highlights; no smooth gradients, no painterly, vector, watercolor or 3D look.\nMatch the characters' proportions and colors of the attached reference images exactly, drawn in this same pixel-art style.\nBright daytime laboratory mood, soft natural sunlight through large windows, clean white walls, light lavender, mint and pink accents."
ANI = "Art style: high-quality anime illustration, clean confident lineart, two-tone cel shading, natural adult proportions.\nMatch the attached reference images exactly (face shape, hair, colors, accessories). All characters are adults in their twenties (the Professor is an adult man in his thirties); modest outfits exactly as described."
SEMI = "Art style: semi-realistic anime illustration, soft painterly shading, realistic skin tones, natural adult proportions.\nMatch the attached reference images (hair, colors, accessories). The character is an adult in her twenties."
REAL = "Art style: photorealistic cosplay photograph of a FICTIONAL adult model (in her twenties) dressed as the character in the attached reference, soft studio light. The model must not resemble any real person or celebrity."
END = "No text, no letters, no numbers, no logos, no watermark, no speech bubbles, no revealing clothing, not childlike, no school uniform, not resembling any famous anime character."
ENDC = "No text, no letters, no numbers, no logos, no weapons, no alcohol, no blood, no real brands."
SAFE = "Composition: every face and hand inside the central safe area (12% margin left and right, 10% top, 18% bottom); bottom-left corner plain and bright."
CH = {
 "haru": "Haru (adult lab assistant in her twenties, long straight pink hair with navy streaks and EXACTLY ONE thick navy streak down the CENTER of the bangs, EXACTLY TWO round hair buns on top, small ahoge, big blue eyes)",
 "sia": "Sia (adult intern in her twenties, long straight jet-black hair, no headdress, gray eyes, small silver earrings)",
 "moa": "Moa (adult intern in her twenties, long ash-beige wavy hair, EXACTLY ONE white frilled maid headband and ONE white ribbon over her LEFT ear (viewer's right side), amber eyes)",
 "doctor": "the Professor (adult male scientist in his thirties, adult male build, dark charcoal spiky hair with a white streak at the front, very thick black eyebrows, teal rectangular glasses)",
 "fly": "the Fruit Fly researcher (tiny cartoon fruit fly, large red compound eyes, retro dark blue helmet with a yellow-white stripe, colorful dangling cables, tiny white lab coat, translucent wings)",
 "bot": "AbaBot (boxy beige retro CRT-monitor robot, dark green screen face with mint pixel eyes, short antenna topped with a red-brown abacus bead, gray segmented arms, small tank treads)",
 "judges": "three small cute dark navy silhouette judges with white dot eyes (one with a pink side-ponytail bow, one with a beret and teal round glasses, one with a cat-ear hood and yellow pompoms) holding blank score paddles",
}
OUT = {"haru": "lavender hoodie with white drawstrings over a white t-shirt, open white knee-length lab coat",
       "sia": "charcoal-black long-sleeved maid dress, large gray bow at the collar, long white frilled apron",
       "moa": "camel knit cardigan over a white blouse, red and navy plaid bow tie, white frilled apron",
       "doctor": "white lab coat over a black vest, white shirt and black tie"}
STAGE = {"haru": "a homemade knight stage costume: a felt tabard over her lavender hoodie and a round cardboard paper shield (no weapon)",
         "sia": "a homemade wizard stage costume: a dark navy cape over her maid dress and a toy wand with a glowing star on the tip"}
REFS = {"haru": ["haru_anime_base.png", "haru_sheet.png"], "sia": ["sia_anime_base.png", "sia_sheet.png"], "moa": ["moa_anime_base.png", "moa_sheet.png"],
        "doctor": ["doctor_sheet.png"], "fly": ["fruitfly_sprites_6.png"], "bot": ["jupanbot_ref_genspark_v0.png"], "judges": []}
PAGE = {0: "index.html", 1: "01_parts.html", 2: "02_love.html", 3: "03_trust.html", 4: "04_unease.html", 5: "05_body.html", 6: "06_drama.html", 7: "07_ai_faces.html", 8: "08_failure_lab.html", 9: "practice/index.html"}

def who(k, outfit=None):
    return CH[k] + ", wearing " + (outfit or OUT[k])

PROMPTS, CONV_OF, ATTACH_OF, WHO_OF = {}, {}, {}, {}
def add(key, page, part, alt, prompt, style, chars):
    PROMPTS[key] = (key + ".webp", page, part, alt, prompt, style)
    WHO_OF[key] = chars

def cover(key, no, alt, scene, chars, meta, mood):
    p = f"Website top cover illustration, wide 16:9.\n{PIX}\nScene: {scene}\nCharacters:\n  " + ";\n  ".join(who(c) if c in OUT else CH[c] for c in chars) + f".\nVisual metaphor: {meta}\n{SAFE}\nMood: {mood}\n{ENDC}"
    add(key, PAGE[no], f"{no}부 표지" if no else "목차 표지", alt, p, "pixel", chars)

def face_img(key, no, part, alt, ratio, layout, panels, chars, style="anime", bg="Plain off-white studio background, soft even front light.", outfit=None, extra=""):
    """panels: [(누구, 표정 설명 영어)] 한 그림 안에 나란히 놓는 얼굴들"""
    st = {"anime": ANI, "semi": SEMI, "real": REAL}[style]
    head = "Illustration, wide 16:9." if ratio == "16:9" else "Illustration, vertical 2:3."
    if style == "real":
        head = head.replace("Illustration", "Photograph")
    lines = []
    for i, (c, ex) in enumerate(panels, 1):
        o = (outfit or {}).get(c) if outfit else None
        tag = f"Panel {i}" if len(panels) > 1 else "Character"
        lines.append(f"{tag}: {who(c, o) if c in OUT else CH[c]}. Expression: {ex}")
    p = f"{head}\n{st}\n{layout}\n" + "\n".join(lines) + (f"\n{extra}" if extra else "") + f"\n{bg}\n{END}"
    add(key, PAGE[no], part, alt, p, style, chars)

# ---------------- 표지 10장
cover("cover_index", 0, "연구실 큰 표정 거울 앞에서 여러 표정을 지어 보는 연구원들 — 픽셀풍 표지",
      "a bright lab with a large standing mirror framed with small expression cards (simple drawn faces: smile, surprise, worry, anger — no text). Haru laughs, Sia looks serious, Moa blushes shyly, the Professor raises one thick eyebrow, the Fruit Fly holds a tiny ruler to an eyebrow card, AbaBot's screen shows a pixel smiley.",
      ["haru", "sia", "moa", "doctor", "fly", "bot"], "a wall of face cards like a palette of emotions", "playful, curious, warm")
COVERS = [(1, "연구실 큰 거울 앞 · 표정 카드를 고르는 모아와 눈썹을 재는 초파리", "Moa stands before a big mirror holding two face cards, her reflection blushing with wide eyes; the Fruit Fly measures the angle of her eyebrow with a tiny protractor; AbaBot holds a card showing only a big round 'surprised' mouth.", ["moa", "fly", "bot"], "a face taken apart into four parts on cards: brows, eyes, mouth, blush"),
          (2, "연구실 창가 · 고마움을 전하려는 하루와 표정 카드를 넘기는 초파리", "Haru by a sunny window holding a small wrapped thank-you gift, cheeks lightly blushing and glancing aside; the Fruit Fly flips through a ring of expression cards; a potted plant and a mug.", ["haru", "fly"], "warm feelings shown as small floating heart-shaped pixel sparkles"),
          (3, "연구실 발표 무대 뒤 · 원고를 쥔 시아와 눈썹 곡선을 재는 초파리", "Backstage of a small lab presentation: Sia holds her notes with a calm confident smile, a curtain and a projector glow behind; the Fruit Fly holds a curved ruler next to her eyebrow; AbaBot sweats a single pixel drop while grinning.", ["sia", "fly", "bot"], "two smiles side by side — a calm one and a nervous one"),
          (4, "연구실 냉장고 앞 · 빈 푸딩 접시를 든 박사와 돋보기를 든 초파리", "In front of a lab fridge: the Professor holds an empty dessert plate with an awkward sideways glance and one sweat drop; the Fruit Fly inspects him with a magnifying glass; Haru peeks from behind with one eye narrowed.", ["doctor", "fly", "haru"], "a detective comedy of glances"),
          (5, "연구실의 하루 · 하품하는 하루, 땀 흘리는 시아, 목도리를 두른 모아, 도시락을 든 박사", "A lab split in four soft zones like a day: morning Haru yawning with a tear at her eye, summer Sia fanning herself with long sweat streaks, winter Moa in a scarf with a pink nose, the Professor holding a lunch box with puffed cheeks.", ["haru", "sia", "moa", "doctor"], "weather and body changing faces"),
          (6, "연구실 연극 「초파리 왕국」 무대 · 종이 방패를 든 기사 하루와 반짝이 지팡이를 든 마법사 시아", "A cozy lab stage play: Haru in a homemade knight costume with a cardboard shield shouting bravely, Sia in a wizard cape raising a toy wand whose star tip glows from below onto her face; paper castle backdrop; the Fruit Fly wears a tiny paper crown.", ["haru", "sia", "fly"], "a stage lit from below, dramatic but cute; no weapons"),
          (7, "연구실 모니터 앞 · 표정 시트를 만드는 하루와 시아, 거울 앞의 모아", "Haru and Sia at a big monitor showing a 3x4 sheet of the same face with twelve expressions (simple pixel faces, no text); Moa poses in front of a mirror; the Fruit Fly checks a ribbon on a reference sheet.", ["haru", "sia", "moa", "fly"], "one face, many expressions, kept the same person"),
          (8, "연구실 진단 책상 · 실패작 더미 앞의 주판봇과 점검표를 든 초파리", "A diagnosis desk piled with slightly-wrong face drawings (all smiling the same, a ribbon on the wrong side); AbaBot looks embarrassed; the Fruit Fly holds a five-line checklist with blank lines; the three small judges peek over the desk.", ["bot", "fly", "judges"], "spotting the first thing that went wrong"),
          (9, "연구실 거울 책상 · 실전 연습장", "A practice desk with a mirror, sliders and knobs like a mixing console for faces; Haru turns a knob and her reflection changes expression; the Professor watches with arms crossed and a small smile; the Fruit Fly and AbaBot cheer.", ["haru", "doctor", "fly", "bot"], "a mixing console for expressions")]
for no, alt, scene, chars, meta in COVERS:
    cover(f"cover_{no:02d}", no, alt + " — 픽셀풍 표지", scene, chars, meta, "bright, friendly, curious")

# ---------------- 본문 단계 그림 28장
L3 = "Layout: three bust portraits side by side, same size and same framing, same lighting."
L2 = "Layout: two bust portraits side by side, same size and same framing, same lighting."
STEP = [
 ("s1_1_parts", 1, "1부 1단계", L3, [("moa", "the SAME small closed-mouth smile; eyebrows RAISED and rounded (reads as joy)"), ("moa", "the SAME small smile; eyebrows level and relaxed (reads as calm)"), ("moa", "the SAME small smile; inner eyebrows LOWERED, eyes slightly narrowed (reads as confident)")], None),
 ("s1_2_mix", 1, "1부 2단계", L3, [("moa", "pure surprise: eyebrows high, eyes wide, small round open mouth, no smile"), ("moa", "a 50/50 blend of surprise and joy (startled but happy): eyebrows up, eyes wide with extra highlights, mouth corners lifted in a small open smile, light blush lines"), ("moa", "pure joy: eyes curved in a smile, mouth open, corners up")], None),
 ("s1_3_brow", 1, "1부 3단계", L3, [("moa", "worried: inner ends of the eyebrows raised, outer ends lowered (slanted brows), mouth neutral"), ("moa", "calm: eyebrows level and relaxed, mouth neutral"), ("moa", "determined: inner ends of the eyebrows lowered, outer ends raised, no furrow, mouth neutral")], "Eyes and mouth must stay identical in all three; only the eyebrows change."),
 ("s1_4_marks", 1, "1부 4단계", L3, [("moa", "shy small smile, glancing aside, NO blush"), ("moa", "the same shy face with 2 short diagonal blush hatch lines on each cheek"), ("moa", "the same shy face with 6 short diagonal blush hatch lines on each cheek and a soft pink blush")], "The face shape must stay the same; only the blush lines increase."),
 ("s2_1_doki", 2, "2부 1단계", L2, [("haru", "flustered affection: soft eyes looking at the viewer, a small gentle smile, light blush with 3 hatch lines"), ("haru", "startled affection: eyebrows up, eyes wide with two highlights, small round open mouth, blush with 4 hatch lines, one tiny sweat drop")], None),
 ("s2_2_tears", 2, "2부 2단계", L3, [("haru", "sadness: inner brows raised, mouth corners clearly down, a tear on each cheek"), ("haru", "bittersweet: inner brows raised, lips almost closed with corners NOT pulled down, glistening eyes, a single tear"), ("haru", "tears of joy: eyes closed in a smile, mouth corners lifted, a single tear at each outer eye corner")], "All three have tears; the difference is the mouth corners."),
 ("s2_3_shy", 2, "2부 3단계", L3, [("haru", "slightly shy (intensity 3): small smile, glancing a little aside, 2 blush lines"), ("haru", "clearly shy (intensity 6): inner brows raised, wavy small mouth, eyes looking away, 4 blush lines"), ("haru", "intensely embarrassed (intensity 9): looking far to the side, wavy trembling mouth, wide blush with 6 lines, one sweat drop")], None),
 ("s2_4_pout", 2, "2부 4단계", L2, [("haru", "sulking: head turned slightly, sidelong glance, one cheek puffed, lips pushed out in a small pout, light blush, eyebrows slightly raised at the outer ends"), ("haru", "angry: staring straight ahead, deep furrow between the brows, lips pulled back showing clenched teeth, no blush")], None),
 ("s3_1_smile", 3, "3부 1단계", L2, [("sia", "mouth corners lifted a little, but eyes and eyebrows completely flat (reads almost expressionless)"), ("sia", "gentle trusting smile: SAME mouth, but lower eyelids slightly lifted so the eyes curve softly, eyebrows relaxed and slightly rounded")], None),
 ("s3_2_sparkle", 3, "3부 2단계", L2, [("sia", "eager anticipation: eyes wide with LARGE irises and three bright highlights, mouth corners lifted"), ("sia", "panicked: eyes equally wide but SMALL irises with lots of white showing, mouth slightly open")], "Both eyes are opened to the same size; only the iris size and highlights differ."),
 ("s3_3_serious", 3, "3부 3단계", L2, [("sia", "serious and focused: inner eyebrows slightly lowered, NO furrow, steady gaze straight ahead, lips closed with corners slightly down"), ("sia", "angry: the same lowered brows but pulled together with a deep furrow between them, harsh glare")], None),
 ("s3_4_confident", 3, "3부 4단계", L2, [("sia", "confident: grin showing teeth, eyes smiling only slightly, inner eyebrows lowered, direct gaze"), ("sia", "bluffing: the same grin, but a slight furrow between the brows and one sweat drop on the temple, a stiff unnatural smile")], None),
 ("s4_1_think", 4, "4부 1단계", "Layout: two upper-body portraits side by side, same size.", [("doctor", "thinking: looking up toward the ceiling, one finger touching his chin, eyebrows slightly drawn together"), ("doctor", "thinking: head lowered, hand cupping his chin, eyes looking down, slight tension between the brows")], None),
 ("s4_2_panic", 4, "4부 2단계", L2, [("doctor", "big panic: eyebrows shot up far above the eyes, small pupils behind his glasses, mouth open with corners slightly down, two sweat drops"), ("doctor", "quiet panic: eyebrows a little raised, slightly smaller pupils, lips parted, a single sweat drop")], None),
 ("s4_3_dodge", 4, "4부 3단계", "Layout: two people facing each other in a lab, upper bodies, side view three-quarter.", [("doctor", "dodging: eyes darting up and to the side away from Haru, an awkward forced smile, two sweat drops; he holds an empty dessert plate behind his back"), ("haru", "suspicious: staring straight at the Professor, one eye narrowed more than the other, lips pressed together")], None),
 ("s4_4_tilt", 4, "4부 4단계", L3, [("doctor", "scheming: chin tucked down, eyes looking up from under the brows, one mouth corner raised higher, one eyebrow slightly raised"), ("doctor", "gentle smile, head level"), ("doctor", "looking down on someone: chin lifted, eyes looking down, a small smug smile")], "The mouth is the same small smile in all three; the head angle changes."),
 ("s5_1_sleepy", 5, "5부 1단계", L3, [("haru", "slightly drowsy: upper eyelids a little heavy"), ("haru", "sleepy: heavy upper eyelids covering the top half of the irises, lower lids NOT raised, eyebrows drooping, mouth slightly open, head tilted"), ("haru", "yawning: eyes squeezed shut, mouth wide open, a small tear at the eye corner")], None),
 ("s5_2_temp", 5, "5부 2단계", "Layout: two upper-body portraits side by side; left in bright summer sun outdoors by the lab, right on a snowy lab rooftop.", [("sia", "exhausted by heat: face muscles relaxed, mouth slightly open, drooping outer eye corners, LONG sweat streaks down the face, faint steam above the head"), ("moa", "cold: brows drawn together, lips pursed, pink nose tip and cheeks, shoulders hunched, small tremble lines, wearing a knitted scarf over her outfit")], None),
 ("s5_3_pain", 5, "5부 3단계", L2, [("doctor", "feverish and unwell: dark circles under the eyes, half-closed eyes, eyebrows slanted, mouth weakly open, a sweat drop, flushed cheeks"), ("doctor", "enduring pain: eyes squeezed shut, deep furrow between the brows, short horizontal wrinkles at the bridge of the nose, teeth clenched")], None),
 ("s5_4_food", 5, "5부 4단계", "Layout: three people at a bright lab lunch table, upper bodies.", [("haru", "savoring pizza: eyes closed in an upward curve, one cheek puffed, light blush"), ("sia", "eating very spicy noodles: whole face scrunched toward the center, eyes squeezed, lips pursed, sweat"), ("moa", "tasting something she dislikes: lower lip pushed up, mouth corners down, eyes narrowed, a small sweat drop")], None),
 ("s6_1_shout", 6, "6부 1단계", "Layout: one upper-body portrait on a small cozy lab stage, paper castle backdrop.", [("haru", "shouting a battle cry: mouth wide open with the upper lip pulled up, mouth corners at mid-height stretching outward, lower teeth and tongue visible, small intense pupils, inner brows lowered, hair blowing back")], None, STAGE),
 ("s6_2_spell", 6, "6부 2단계", "Layout: one upper-body portrait on a dim cozy lab stage.", [("sia", "casting a spell calmly: half-lidded focused eyes, lips slightly parted; the glowing star tip of her toy wand lights her face from BELOW — bright chin and cheeks, shadows above the eyes and on the forehead")], None, STAGE),
 ("s6_3_impact", 6, "6부 3단계", "Layout: one upper-body portrait on a cozy lab stage, colorful paper confetti bursting against her cardboard shield.", [("haru", "the instant of impact: one eye squeezed shut, the other half-open, teeth clenched, head jerked back to the side, hair flying, no injury")], None, STAGE),
 ("s6_4_faint", 6, "6부 4단계", "Layout: two images side by side.", [("sia", "peacefully asleep on a lab sofa: relaxed level eyebrows, closed eyes curving downward, lips slightly parted"), ("haru", "stage acting a collapse in her knight costume: eyebrows slanted in distress, eyes closed in a straight pained line, mouth slightly open, head tilted heavily, a sweat drop")], None, STAGE),
 ("s7_1_prompt", 7, "7부 1단계", L2, [("moa", "generic pleasant smile looking at the viewer (as if made from the single word 'shy')"), ("moa", "shy: inner eyebrows raised, eyes glancing away, slightly wavy mouth, 2–3 short diagonal blush lines on each cheek")], None),
 ("s7_2_anchor", 7, "7부 2단계", "Layout: Moa's reference sheet on the left third (front, side, back small), four bust portraits on the right in a 2x2 group.", [("moa", "joy / surprise / sadness / anger — one in each of the four portraits; headband, left-ear ribbon and hair identical in all four")], None),
 ("s7_3_style", 7, "7부 3단계", "Layout: three bust portraits side by side, same pose.", [("moa", "intense embarrassment in ANIME style: diagonal blush hatch lines and a sweat drop"), ("moa", "the same expression in SEMI-REALISTIC style: soft flush and glistening eyes, few symbols"), ("moa", "the same expression as a PHOTOREALISTIC cosplay photo of a fictional adult model: flushed cheeks and faint creases at the eye corners, no cartoon symbols")], None),
 ("s7_4_sheet", 7, "7부 4단계", "Layout: an expression sheet of 12 bust portraits of the same character in 3 rows of 4, identical framing, plain white background, thin light-gray borders.", [("moa", "in reading order: neutral, gentle smile, joy, shy, surprise, startled affection, serious, anger, sadness, bittersweet, panic, sleepy; headband and left-ear ribbon identical in all twelve")], None),
]
for row in STEP:
    key, no, part, lay, panels, extra = row[:6]
    outfit = row[6] if len(row) > 6 else None
    ratio = "16:9"
    style = "anime"
    from content_a import P1, P2, P3
    from content_b import P4, P5, P6
    from content_c import P7, P8
    P = [P1, P2, P3, P4, P5, P6, P7][no - 1]
    alt = [s["img"][1] for s in P["steps"] if s.get("img") and s["img"][0] == key][0]
    bg = "Plain off-white studio background, soft even front light." if no not in (5, 6) or key in ("s5_1_sleepy", "s5_3_pain") else "Background as described in the layout."
    chars = sorted({c for c, _ in panels})
    face_img(key, no, part, alt, ratio, lay, panels, chars, style, bg, outfit, extra or "")

# ---------------- 실패 8종 + 고친 그림
from content_c import FAILS
FAIL_SPEC = {
 "f1_samesmile": ("Layout: four bust portraits side by side, same framing.", [("moa", "labelled in our minds as joy, sadness, surprise and anger, but deliberately draw ALL FOUR with nearly the SAME soft pleasant smile and the same eyebrows (this is an intentional failure example)")]),
 "f2_happyconf": ("Layout: one bust portrait.", [("sia", "beaming joy with eyes fully curved shut in a big happy smile — deliberately NOT confident, just cheerful (intentional failure example)")]),
 "f3_angryserious": ("Layout: one bust portrait.", [("sia", "deliberately too harsh: brows pulled together with a deep furrow, glaring, lips tight (intentional failure: a serious face that reads as angry)")]),
 "f4_overcry": ("Layout: one bust portrait.", [("haru", "deliberately over-the-top crying: mouth wide open and pulled down, streams of tears, scrunched face (intentional failure: too strong for a bittersweet scene)")]),
 "f5_noblush": ("Layout: one bust portrait.", [("moa", "glancing aside with a faint smile but absolutely NO blush on the cheeks (intentional failure: shyness without its symbol)")]),
 "f6_nosweat": ("Layout: one bust portrait.", [("doctor", "relaxed easy smile, looking straight at the viewer, no sweat, holding an empty dessert plate (intentional failure: no sign of dodging)")]),
 "f7_drift": ("Layout: three bust portraits side by side.", [("moa", "joy / surprise / anger; deliberately inconsistent identity: in panel 2 the ribbon is on the OTHER side, in panel 3 there is no headband and the hair is brown (intentional failure example)")]),
 "f8_shortsweat": ("Layout: one upper-body portrait outdoors in summer sun.", [("sia", "eyes wide open and a single short round sweat drop on the forehead, tense look (intentional failure: reads as nervous, not hot)")]),
}
for f in FAILS:
    lay, pan = FAIL_SPEC[f["key"]]
    ratio = f["ar"].replace("/", ":")
    chars = sorted({c for c, _ in pan})
    face_img(f["key"], 8, "8부 실패 " + f["key"].split("_")[0], f["alt"], ratio, lay, pan, chars, extra="This picture is a deliberate failure example for a tutorial; draw it cleanly and clearly.")
    fix_panels = [(c, f["fix"]) for c, _ in pan]
    face_img(f["fix_key"], 8, "8부 고친 그림 " + f["key"].split("_")[0], f["fix_alt"], ratio, lay.replace("deliberately", ""), fix_panels, chars)

# ---------------- 직접 만들기 A·B, 연습 과제 (content_make·content_drill의 명세에서)
from content_make import MAKE_SPEC
from content_drill import DRILL_SPEC
for key, no, part, alt, ratio, lay, panels, style, bg in MAKE_SPEC + DRILL_SPEC:
    chars = sorted({c for c, _ in panels})
    face_img(key, no, part, alt, ratio, lay, panels, chars, style, bg or "Plain off-white studio background, soft even front light.")

# ---------------- 대화(요청문 파일) 묶기: 한 대화 = 같은 부·같은 쓰임, 3~6장
GROUPS = []
def group(name, keys, size=6):
    for i in range(0, len(keys), size):
        GROUPS.append((f"{name}{chr(65 + i // size) if len(keys) > size else ''}", keys[i:i + size]))
group("C01_covers_", [k for k in PROMPTS if k.startswith("cover")], 5)
for no in range(1, 8):
    group(f"P{no}_1_steps", [k for k in PROMPTS if k.startswith(f"s{no}_")])
    group(f"P{no}_2_make", [k for k in PROMPTS if k.startswith(f"m{no}_")])
    group(f"P{no}_3_drill", [k for k in PROMPTS if k.startswith(f"d{no}_")])
fk = [k for f in FAILS for k in (f["key"], f["fix_key"])]
group("P8_fails_", fk, 4)
for g, keys in GROUPS:
    att = []
    for k in keys:
        for c in WHO_OF[k]:
            for r in REFS[c]:
                if r not in att:
                    att.append(r)
    if any(PROMPTS[k][5] == "pixel" for k in keys):
        att.append("pixel_style_ref_prev_cover.png")
    ATTACH_OF[g] = ", ".join("refs/" + a for a in att) if att else "(첨부 없음)"
    for k in keys:
        CONV_OF[k] = g

def write():
    import shutil, zipfile
    if os.path.exists(D):
        shutil.rmtree(D)
    os.makedirs(os.path.join(D, "prompts"))
    os.makedirs(os.path.join(D, "refs"))
    for f in os.listdir(os.path.join(ROOT, "assets", "refs")):
        shutil.copy(os.path.join(ROOT, "assets", "refs", f), os.path.join(D, "refs", f))
    rows = []
    for g, keys in GROUPS:
        out = [f"# {g} — Genspark 대화 하나\n", f"첨부할 참고 그림: {ATTACH_OF[g]}\n",
               "요령: 그림마다 아래 프롬프트 전체를 붙여 넣습니다. ★표시(B·비교 그림)는 같은 첨부로 **새 대화**에서 만듭니다. 고칠 그림은 첨부하지 않습니다. 받은 그림은 '저장 이름' 그대로 저장해 주세요.\n"]
        for i, k in enumerate(keys, 1):
            fn, page, part, alt, pr, st = PROMPTS[k]
            star = " ★새 대화" if (k.endswith("b") and (k.startswith("m") or k.startswith("d"))) or k.endswith("_fixed") else ""
            out.append(f"\n## {i}. {fn}{star}\n- 쓰는 곳: {page} · {part}\n- 그림 설명: {alt}\n\n```\n{pr}\n```\n")
            rows.append([fn, page, part, st, g, alt])
        open(os.path.join(D, "prompts", g + ".md"), "w").write("".join(out))
    with open(os.path.join(D, "checklist.csv"), "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["저장 이름", "페이지", "쓰는 곳", "화풍", "요청문 파일", "그림 설명"]); w.writerows(rows)
    n = len(rows)
    open(os.path.join(D, "README.md"), "w").write(f"""# 구조 먼저 그리기 연구실 06 · 표정 편 — 그림 요청 꾸러미

- 모두 **{n}장**: 표지 {sum(1 for r in rows if r[3]=='pixel')}장(16비트 RPG 픽셀풍) · 본문 단계 28장 · 직접 만들기 A·B 42장 · 연습 과제 42장 · 실패 8장 + 고친 그림 8장.
- `prompts/` 의 파일 하나 = Genspark 대화 하나(3~6장). 파일 맨 위의 참고 그림(`refs/`)을 첨부하고, 그림마다 프롬프트 **전체**를 붙여 넣습니다.
- ★새 대화 표시(B 비교 그림, 고친 그림)는 같은 참고 그림을 첨부한 **새 대화**에서 만듭니다. 05편에서 같은 대화에 한 줄만 이어 붙이면 엉뚱한 그림이 나온 일이 많았습니다.
- 고칠 그림(실패 그림)은 첨부하지 않습니다. 첨부하면 그대로 따라 그립니다.
- 고정값은 개수와 자리까지 적었습니다(하루: 번 EXACTLY TWO, 남색 줄 CENTER / 모아: 리본은 LEFT ear = 보는 사람의 오른쪽).
- 받은 그림은 `checklist.csv` 의 '저장 이름'(WebP 또는 PNG) 그대로 보내 주세요. 크기: 표지 1600×900, 가로 1200×675, 세로 600×900으로 맞춰 넣습니다.
- 받는 순서(권장): ① 1번 zip 표지와 본문 단계 그림(38장) → ② 4번 zip 실패와 고친 그림(16장) → ③ 2번 zip 직접 만들기 A·B(42장) → ④ 3번 zip 연습 과제(42장). 한 번에 다 못 만들면 앞 묶음부터 보내 주세요. 받은 만큼 바로 반영합니다.
- 모든 인물은 성인입니다. 실사풍은 가상의 성인 모델이며 실존 인물을 닮으면 다시 만듭니다. 무기·피·상처·술병은 그리지 않습니다.
""")
    # 요청문을 나눠 zip으로
    zips = [("구조먼저그리기연구실_06_표정편_그림요청_1_표지와본문.zip", lambda g: g.startswith("C01") or g.endswith("steps")),
            ("구조먼저그리기연구실_06_표정편_그림요청_2_직접만들기.zip", lambda g: "_make" in g),
            ("구조먼저그리기연구실_06_표정편_그림요청_3_연습과제.zip", lambda g: "_drill" in g),
            ("구조먼저그리기연구실_06_표정편_그림요청_4_실패와고친그림.zip", lambda g: g.startswith("P8_fails"))]
    for zn, cond in zips:
        zp = os.path.join(ROOT, "docs", zn)
        with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
            z.write(os.path.join(D, "README.md"), "README.md")
            z.write(os.path.join(D, "checklist.csv"), "checklist.csv")
            used = set()
            for g, keys in GROUPS:
                if cond(g):
                    z.write(os.path.join(D, "prompts", g + ".md"), "prompts/" + g + ".md")
                    for a in ATTACH_OF[g].split(", "):
                        if a.startswith("refs/") and a not in used:
                            used.add(a); z.write(os.path.join(D, a), a)
    print("requests", n, "images in", len(GROUPS), "conversations")

if __name__ == "__main__":
    write()
