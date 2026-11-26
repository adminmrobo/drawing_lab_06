# -*- coding: utf-8 -*-
"""부마다 '프롬프트로 직접 만들어 보기' 실습 3개(A·B). 그림 명세(MAKE_SPEC)도 여기서 정하고 make_requests.py가 프롬프트를 만든다.
res: 실제 결과 기록. 그림을 받기 전에는 PENDING을 그대로 적는다."""

PENDING = "실제 결과: 아직 그림을 받지 않았습니다. A·B 그림이 들어오면 나란히 놓고 실제로 무엇이 달라졌는지(또는 달라지지 않았는지) 이 자리에 적습니다."
BUST = "Layout: one bust portrait (head and shoulders), facing three-quarter toward the viewer."
MAKE_SPEC = []
MAKE = {}

def T(no, i, who, title, goal, a_alt, a_ex, b_title, b_alt, b_ex, check, tip=None, lay=BUST, style="anime", b_style=None, ratio="2:3", bg=None):
    ka, kb = f"m{no}_{i}a", f"m{no}_{i}b"
    MAKE_SPEC.append((ka, no, f"{no}부 직접 만들기 {i} A", a_alt, ratio, lay, [(who, a_ex)], style, bg))
    MAKE_SPEC.append((kb, no, f"{no}부 직접 만들기 {i} B", b_alt, ratio, lay, [(who, b_ex)], b_style or style, bg))
    MAKE.setdefault(no, []).append(dict(key=ka, b_key=kb, title=title, goal=goal, b_title=b_title, check=check, tip=tip, res=PENDING))

# 1부
T(1, 1, "moa", "눈썹만 바꿔 자신감 만들기", "같은 미소에 눈썹 안쪽을 내려 '자신감'으로 읽히게 하고, 눈썹 지시를 뺀 B와 비교합니다.",
  "모아의 상반신 — 작은 미소에 눈썹 안쪽을 내리고 바깥쪽을 올려 자신만만해 보이는 얼굴",
  "a small closed-mouth smile; inner ends of the eyebrows LOWERED and outer ends raised, eyes slightly narrowed, steady gaze (reads as confident)",
  "B — 원리 빼기: 눈썹 지시 없이 낱말만", "모아의 상반신 — '자신감' 낱말만 넣어 만든 얼굴(눈썹 지시 없음)",
  "confident (no further detail about eyebrows, eyes or mouth)",
  [("눈썹 안쪽이 내려가고 바깥쪽이 올라갔나 — 기울기가 −인가", "#s3"), ("입은 작은 미소 그대로인가", "#s1"), ("B와 나란히 놓으면 어느 쪽이 더 '해냈다'처럼 보이나", None)])
T(1, 2, "moa", "놀람과 기쁨 반반 — 철렁함", "두 감정을 부품마다 반씩 섞어 적은 문장으로 철렁함을 만들고, '놀람' 한 낱말로 만든 B와 비교합니다.",
  "모아의 상반신 — 눈썹이 올라가고 눈이 크게 뜨였지만 입꼬리가 살짝 올라간, 볼이 붉은 철렁한 얼굴",
  "a 50/50 blend of surprise and joy: eyebrows raised, eyes wide with two highlights, small open mouth with corners lifted, light blush with 3 short hatch lines",
  "B — 원리 빼기: 놀람 하나만", "모아의 상반신 — '놀람' 한 낱말로 만든 얼굴",
  "surprised",
  [("눈썹·눈은 놀람, 입꼬리는 기쁨 쪽인가", "#s2"), ("홍조가 있어 '좋아하는 마음'이 보이나", "#s4"), ("B는 그냥 깜짝 놀란 얼굴인가", None)])
T(1, 3, "moa", "홍조는 볼에만, 빗금으로", "부끄러움의 홍조를 볼의 빗금으로 적고, 얼굴 전체를 붉게 칠한 B(열이 나는 듯한 얼굴)와 비교합니다.",
  "모아의 상반신 — 시선을 피하며 볼에만 짧은 빗금 홍조 네 줄이 있는 부끄러운 얼굴",
  "embarrassed: glancing away, inner brows slightly raised, wavy small mouth, blush ONLY on the cheeks with 4 short diagonal hatch lines on each cheek, normal skin tone elsewhere",
  "B — 원리 바꾸기: 얼굴 전체를 붉게", "모아의 상반신 — 같은 표정인데 얼굴 전체가 붉게 칠해진 그림",
  "embarrassed: glancing away, wavy small mouth, the ENTIRE face flushed deep red, no hatch lines",
  [("홍조가 볼에만 있고 빗금으로 그려졌나", "#s4"), ("B가 부끄러움보다 열이 나는 얼굴처럼 보이나", "05_body.html#s3"), ("두 장에서 시선과 입은 같은가", None)])
# 2부
T(2, 1, "haru", "철렁함 — 홍조가 좋아하는 마음을 남긴다", "철렁함에서 홍조를 빼면 그냥 놀람이 되는지 확인합니다.",
  "하루의 상반신 — 눈을 크게 뜨고 입을 작게 벌렸지만 볼이 붉고 빗금이 있는 철렁한 얼굴",
  "startled affection: eyebrows up, eyes wide with two highlights, small round open mouth with corners slightly lifted, blush with 4 hatch lines, one tiny sweat drop",
  "B — 원리 빼기: 홍조 없음", "하루의 상반신 — 같은 놀란 얼굴에 홍조가 없는 그림",
  "eyebrows up, eyes wide, small round open mouth, NO blush at all",
  [("입꼬리가 살짝 올라가 반가움이 보이나", "#s1"), ("홍조 빗금이 있나", "01_parts.html#s4"), ("B가 그냥 놀란 얼굴로 읽히나", None)])
T(2, 2, "haru", "애틋함 — 입꼬리를 지킨다", "눈물이 있어도 입꼬리를 거의 그대로 둬 애틋함을 만들고, 입꼬리를 크게 내린 B와 비교합니다.",
  "하루의 상반신 — 八자 눈썹에 젖은 눈, 눈물 한 방울, 거의 다문 입의 애틋한 얼굴",
  "bittersweet: inner brows raised, eyes glistening with extra highlights, a single tear, lips almost closed with corners NOT pulled down",
  "B — 원리 바꾸기: 입꼬리를 크게 내림", "하루의 상반신 — 같은 눈물에 입꼬리를 크게 내리고 벌린 슬픈 얼굴",
  "inner brows raised, a single tear, mouth open with corners pulled far down",
  [("입꼬리가 거의 수평인가", "#s2"), ("눈에 하이라이트가 늘어 젖어 보이나", "03_trust.html#s2"), ("B는 애틋함을 넘어 슬픔으로 읽히나", None)])
T(2, 3, "haru", "토라짐 — 시선과 볼로 화를 누그러뜨리기", "눈썹은 살짝 올리되 시선을 피하고 볼을 부풀린 토라짐을, 정면을 노려본 B와 비교합니다.",
  "하루의 상반신 — 고개를 살짝 돌려 곁눈질하며 볼을 부풀리고 입을 삐죽 내민, 볼이 조금 붉은 토라진 얼굴",
  "sulking playfully: head turned slightly away, sidelong glance, one cheek puffed, lips pushed out in a small pout, light blush, no teeth",
  "B — 원리 빼기: 정면 응시", "하루의 상반신 — 같은 눈썹으로 정면을 노려보는 얼굴",
  "glaring straight at the viewer, lips pressed tight, no puffed cheek, no blush",
  [("시선이 상대를 피하나", "#s4"), ("볼 부풀림과 삐죽 입이 있나", "#s4"), ("B가 토라짐보다 진짜 화처럼 보이나", None)],
  tip="볼 부풀림은 어려 보이게 만들 수 있습니다. 'adult in her twenties'를 프롬프트에 꼭 둡니다(8부 어려 보이는 쏠림).")
# 3부
T(3, 1, "sia", "믿음의 미소 — 눈가가 웃어야", "입은 작게, 아래 눈꺼풀을 둥글게 올린 믿음의 미소를, 눈가가 평평한 B와 비교합니다.",
  "시아의 상반신 — 아래 눈꺼풀이 둥글게 올라가고 입꼬리가 살짝 올라간 잔잔한 믿음의 미소",
  "gentle trusting smile: lower eyelids slightly lifted so the eyes curve softly, eyebrows relaxed and slightly rounded, lips closed with corners lifted a little",
  "B — 원리 빼기: 입만 웃음", "시아의 상반신 — 입꼬리만 올라가고 눈가가 평평한 얼굴",
  "mouth corners lifted a little, but the eyes and eyebrows completely flat and still",
  [("아래 눈꺼풀이 곡선을 그리나", "#s1"), ("입은 크게 벌어지지 않았나", "#s1"), ("B가 무표정이나 억지웃음처럼 보이나", None)])
T(3, 2, "sia", "설렘의 눈 — 검은자를 줄이지 않는다", "눈을 크게 뜨면서 검은자를 크게 지킨 설렘을, 검은자가 작아진 B와 비교합니다.",
  "시아의 상반신 — 크게 뜬 눈에 큰 검은자와 하이라이트 세 개가 반짝이고 입꼬리가 올라간 설레는 얼굴",
  "eager anticipation: eyes wide open with LARGE irises (do not shrink the pupils), three bright highlights in each eye, mouth corners lifted, light blush",
  "B — 원리 바꾸기: 검은자 작게", "시아의 상반신 — 같은 크기로 뜬 눈에 검은자만 작게 그린 그림",
  "eyes wide open with SMALL irises and lots of white showing, mouth slightly open",
  [("흰자 비율이 낮아(검은자가 커서) 반짝여 보이나", "#s2"), ("하이라이트가 2~3개인가", "#s2"), ("B가 설렘보다 당황처럼 보이나", "04_unease.html#s2")])
T(3, 3, "sia", "허세 — 미간과 땀 한 방울", "자신만만한 웃음에 미간 주름과 땀을 더한 허세를, 둘을 뺀 B(자신감)와 비교합니다.",
  "시아의 상반신 — 이가 보이는 자신만만한 웃음인데 미간에 살짝 주름이 잡히고 관자놀이에 땀 한 방울이 맺힌 허세",
  "bluffing: confident grin showing teeth, eyes smiling only slightly, a slight furrow between the brows, one sweat drop on the temple, a stiff smile",
  "B — 원리 빼기: 미간과 땀 없음", "시아의 상반신 — 같은 웃음에 미간 주름과 땀이 없는 자신감",
  "confident grin showing teeth, eyes smiling only slightly, inner eyebrows lowered, NO furrow, NO sweat",
  [("입은 두 장이 거의 같은가", "#s4"), ("A에만 미간 주름과 땀이 있나", "#s4"), ("A를 보면 속으로 불안해 보이나", None)])
# 4부
T(4, 1, "doctor", "당황 — 눈썹과 눈 사이를 벌린다", "눈썹을 크게 올리고 검은자를 줄인 당황을, 눈썹을 그대로 둔 B와 비교합니다.",
  "박사의 상반신 — 눈썹이 안경 위로 크게 올라가고 검은자가 작아지며 입이 벌어진 채 땀 두 방울을 흘리는 당황",
  "panicked: eyebrows shot up far above the eyes, small pupils behind his glasses, mouth open with corners slightly down, two sweat drops",
  "B — 원리 빼기: 눈썹을 그대로", "박사의 상반신 — 눈썹은 평소대로 두고 입만 벌리고 땀을 그린 그림",
  "eyebrows in their normal resting position, normal pupils, mouth open, two sweat drops",
  [("눈썹과 눈 사이가 평소보다 크게 벌어졌나", "#s2"), ("검은자가 작아졌나", "03_trust.html#s2"), ("B는 당황보다 '말하는 중'처럼 보이나", None)])
T(4, 2, "haru", "의심 — 한쪽 눈을 더 좁힌다", "정면을 보며 한쪽 눈을 더 좁힌 의심을, 두 눈을 똑같이 가늘게 뜬 B와 비교합니다.",
  "하루의 상반신 — 정면을 똑바로 보며 한쪽 눈을 더 가늘게 뜨고 입을 꾹 다문 의심하는 얼굴",
  "suspicious: staring straight at the viewer, one eye narrowed more than the other, one eyebrow slightly lowered, lips pressed together",
  "B — 원리 빼기: 두 눈을 똑같이", "하루의 상반신 — 두 눈을 똑같이 반쯤 감은 얼굴",
  "both eyes equally half-closed, eyebrows level, lips closed",
  [("좌우 눈 크기가 다른가", "#s3"), ("시선이 정면을 향하나", "#s3"), ("B가 의심보다 졸린 얼굴처럼 보이나", "05_body.html#s1")])
T(4, 3, "doctor", "깔봄 — 턱을 들고 내려다보기", "같은 작은 미소를 턱을 든 각도로 깔봄으로 바꾸고, 고개를 바르게 둔 B와 비교합니다.",
  "박사의 상반신 — 턱을 들고 시선을 아래로 내리며 입꼬리를 살짝 올린 거만한 얼굴(약간 아래에서 본 구도)",
  "looking down on someone: chin lifted, eyes looking down, a small smug smile with one corner slightly higher; slight low camera angle",
  "B — 원리 빼기: 고개를 바르게", "박사의 상반신 — 같은 작은 미소로 고개를 바르게 든 얼굴",
  "a small smile, head level, eyes looking straight at the viewer",
  [("턱이 올라가고 시선이 아래로 향하나", "#s4"), ("입은 B와 거의 같은 미소인가", "#s4"), ("B는 친절한 미소로 읽히나", "03_trust.html#s1")])
# 5부
T(5, 1, "haru", "졸음 — 위 눈꺼풀만 내려온다", "위 눈꺼풀이 검은자 위쪽을 덮은 졸음을, 아래 눈꺼풀이 올라간 B(웃는 눈)와 비교합니다.",
  "하루의 상반신 — 위 눈꺼풀이 무겁게 내려와 검은자 위쪽을 덮고 고개가 기운 졸린 얼굴",
  "sleepy: heavy upper eyelids drooping over the top half of the irises, lower eyelids NOT raised, eyebrows relaxed and drooping, mouth slightly open, head tilted to one side",
  "B — 원리 바꾸기: 아래 눈꺼풀을 올림", "하루의 상반신 — 아래 눈꺼풀이 올라가 눈이 웃는 모양이 된 그림",
  "eyes narrowed by RAISED lower eyelids, mouth corners lifted, head tilted",
  [("검은자 위쪽이 가려졌나", "#s1"), ("아래 눈꺼풀은 그대로인가", "#s1"), ("B가 졸음보다 웃음으로 읽히나", "03_trust.html#s1")])
T(5, 2, "moa", "추위 — 근육이 움츠러든다", "미간을 모으고 입을 오므린 추위를, 근육이 풀리고 입이 벌어진 B와 비교합니다.",
  "모아의 상반신 — 눈 오는 옥상에서 목도리를 두르고 미간을 모으며 입을 오므린 채 코끝과 볼이 붉은 추운 얼굴",
  "cold: brows drawn together, lips pursed, pink nose tip and cheeks, shoulders hunched, small tremble lines, wearing a knitted scarf over her outfit",
  "B — 원리 바꾸기: 근육이 풀림", "모아의 상반신 — 같은 눈 오는 옥상에서 입을 벌리고 눈꼬리가 처진 채 늘어진 얼굴",
  "face muscles relaxed, mouth slightly open, drooping outer eye corners, long sweat streaks, wearing a knitted scarf",
  [("미간이 모이고 입이 오므라들었나", "#s2"), ("코끝·볼이 붉나", "#s2"), ("B는 날씨와 얼굴이 어긋나 보이나", None)],
  bg="Background: a snowy lab rooftop, light snowfall.")
T(5, 3, "sia", "맛있다 — 카메라가 아니라 음식을 본다", "눈을 감고 볼이 부푼 '먹는 순간'을, 카메라를 보며 웃는 광고 사진 B와 비교합니다.",
  "시아의 상반신 — 국수를 한입 먹고 눈을 위로 휜 곡선으로 감은 채 볼이 부풀고 볼이 붉은 맛있어하는 얼굴",
  "savoring a bite of noodles: eyes closed in an upward curve, one cheek puffed with food, light blush, mouth corners lifted while chewing, looking down at the bowl",
  "B — 원리 바꾸기: 카메라를 보며 웃음", "시아의 상반신 — 국수 그릇을 들고 카메라를 보며 웃는 광고 사진 같은 얼굴",
  "holding the bowl of noodles and smiling at the camera like an advertisement, mouth closed, not eating",
  [("눈을 위로 휜 곡선으로 감았나", "#s4"), ("볼이 부풀었나", "#s4"), ("B는 먹는 얼굴보다 광고처럼 보이나", None)],
  bg="Background: a bright lab lunch table.")
# 6부
T(6, 1, "haru", "외침 — 입꼬리를 가운데로", "윗입술을 끌어올리고 입꼬리를 입 가운데 높이에 둔 외침을, 아래로만 벌린 B와 비교합니다.",
  "기사 의상의 하루 — 윗입술이 올라가고 입꼬리가 입 가운데 높이에서 옆으로 뻗으며 아래 이가 보이는 외치는 얼굴",
  "shouting: mouth wide open with the upper lip pulled up, mouth corners at mid-height stretching outward, lower teeth and tongue visible, small intense pupils, inner brows lowered",
  "B — 원리 빼기: 아래로만 벌림", "기사 의상의 하루 — 입을 아래로만 크게 벌려 입꼬리가 위쪽에 붙은 얼굴",
  "mouth opened only downward like a yawn, mouth corners stuck at the top edge, eyebrows relaxed",
  [("입꼬리가 입 높이의 가운데쯤에 있나", "#s1"), ("아래 이가 보이나", "#s1"), ("B가 외침보다 하품처럼 보이나", None)],
  lay="Layout: one upper-body portrait on a small cozy lab stage, wearing " + "a homemade knight stage costume: a felt tabard over her lavender hoodie and a round cardboard paper shield (no weapon).")
T(6, 2, "sia", "아래 빛 — 같은 얼굴, 다른 분위기", "지팡이 빛이 아래에서 오는 얼굴을, 보통 실내 조명 B와 비교합니다(표정은 같게).",
  "마법사 의상의 시아 — 지팡이 끝 빛이 아래에서 비춰 턱은 밝고 눈 위가 그늘진, 반쯤 뜬 집중한 얼굴",
  "calm focused casting, half-lidded eyes, lips slightly parted; the glowing star tip of the toy wand lights her face from BELOW: bright chin, shadows above the eyes",
  "B — 원리 빼기: 위에서 오는 보통 빛", "마법사 의상의 시아 — 같은 표정에 위에서 오는 부드러운 실내 조명",
  "calm focused casting, half-lidded eyes, lips slightly parted; ordinary soft light from above, no glow from the wand",
  [("턱·볼이 밝고 눈 위가 어두운가", "#s2"), ("표정은 두 장이 같은가", "#s2"), ("A가 더 신비롭게 보이나", None)],
  lay="Layout: one upper-body portrait on a dim cozy lab stage, wearing a homemade wizard stage costume: a dark navy cape over her maid dress and a toy wand with a glowing star on the tip.")
T(6, 3, "haru", "쓰러짐 — 八자 눈썹을 남긴다", "八자 눈썹과 곧은 감은 눈의 쓰러짐 연기를, 평온한 눈썹의 B(잠)와 비교합니다.",
  "기사 의상의 하루가 무대에서 쓰러지는 연기 — 八자 눈썹, 곧게 감은 눈, 작게 벌린 입, 크게 기운 고개, 땀 한 방울",
  "stage acting a collapse: eyebrows slanted in distress, eyes closed in a straight pained line, mouth slightly open, head tilted heavily to one side, a sweat drop",
  "B — 원리 빼기: 평온한 눈썹", "기사 의상의 하루 — 같은 자세에 평온한 눈썹과 아래로 휜 감은 눈",
  "peaceful sleeping face: relaxed level eyebrows, closed eyes curving downward, lips slightly parted, head tilted a little",
  [("눈썹이 八자인가", "#s4"), ("감은 눈이 아래로 휘지 않았나", "#s4"), ("B가 쓰러짐보다 낮잠처럼 보이나", None)],
  lay="Layout: one upper-body image on a cozy lab stage, lying back against a paper castle prop, wearing a homemade knight stage costume (felt tabard, cardboard shield, no weapon).")
# 7부
T(7, 1, "moa", "부품 네 줄 문장 vs 낱말 하나", "같은 '철렁함'을 부품 네 줄 + 세기로 적은 A와, 낱말 하나로 적은 B를 비교합니다.",
  "모아의 상반신 — 부품 네 줄로 적은 철렁함: 올라간 눈썹, 하이라이트 두 개의 큰 눈, 입꼬리가 살짝 올라간 작은 입, 빗금 홍조",
  "startled affection, clear intensity: brows — raised high and rounded; eyes — wide with large irises and two highlights; mouth — small round opening with corners slightly lifted; marks — 3–4 short blush hatch lines on each cheek",
  "B — 원리 빼기: 낱말 하나", "모아의 상반신 — '철렁함(heart-fluttering)' 한 낱말로 만든 얼굴",
  "heart-fluttering",
  [("A가 부품 네 줄을 모두 따랐나", "#s1"), ("B는 무난한 미소로 돌아갔나", "#s1"), ("A·B 모두 모아의 고정값이 지켜졌나", "#s2")])
T(7, 2, "moa", "기준 시트 + 고정값 vs 이름만", "기준 시트를 첨부하고 고정값을 개수·자리까지 적은 A와, 첨부 없이 이름만 적은 B를 비교합니다.",
  "모아의 상반신 — 기준 시트를 첨부하고 고정값을 적어 만든 기쁜 얼굴(흰 프릴 머리띠 하나, 왼쪽 귀 위 흰 리본 하나)",
  "joy: eyes curved in a smile, mouth open with corners up; keep EXACTLY ONE white frilled headband and ONE white ribbon over her LEFT ear (viewer's right), exactly as in the reference sheet",
  "B — 원리 빼기: 기준 없이 이름만", "첨부 없이 '모아, 메이드 인턴'이라는 이름만으로 만든 기쁜 얼굴",
  "joy. IMPORTANT for this comparison: make it in a NEW conversation WITHOUT attaching any reference image, using only the words 'Moa, a maid intern'",
  [("A의 리본이 왼쪽 귀 위(보는 사람의 오른쪽)에 하나인가", "#s2"), ("머리색·눈 색이 기준 시트와 같은가", "#s2"), ("B는 다른 사람처럼 보이나(8부 f7)", "08_failure_lab.html#f7")],
  tip="B는 일부러 기준 없이 만든 비교용입니다. 첨부 그림 없이 새 대화에서 만드세요.")
T(7, 3, "moa", "실사풍의 세기 — 기호 대신 피부색", "실사풍 코스프레 사진에서 부끄러움을 볼의 붉은 기와 눈가로 보인 A와, 만화 빗금을 붙인 B를 비교합니다.",
  "실사풍 — 모아로 분장한 가상의 성인 모델이 볼이 붉어지고 시선을 피하며 수줍게 웃는 사진",
  "embarrassed: flushed pink cheeks, eyes glancing away, slight nervous smile, faint creases at the eye corners, no cartoon symbols",
  "B — 원리 바꾸기: 만화 기호를 붙임", "실사풍 — 같은 사진에 만화식 빗금 홍조와 땀방울 기호가 스티커처럼 붙은 그림",
  "embarrassed: eyes glancing away, slight smile, with cartoon diagonal blush hatch lines and a big cartoon sweat drop drawn on the photo",
  [("A에 만화 기호가 없나", "#s3"), ("볼의 붉은 기만으로 부끄러움이 읽히나", "#s3"), ("A의 모델이 성인이고 실존 인물을 닮지 않았나", None)],
  style="real", tip="실사풍은 가상의 성인 모델로만 만듭니다. 실존 인물과 닮으면 다시 만드세요.")
# 8부 — 실패 그림을 A, 고친 그림을 B로
MAKE[8] = [
 dict(key="f3_angryserious", b_key="f3_fixed", title="화난 진지함 고치기", goal="실패 그림 f3을 'NO furrow' 조각으로 다시 만들어, 진단(② 부품)이 맞았는지 확인합니다.", b_title="B — 고치는 조각 넣기(새 대화, 실패 그림은 첨부하지 않음)",
      check=[("미간 주름이 사라졌나", "03_trust.html#s3"), ("눈썹 안쪽은 여전히 내려가 진지한가", None), ("시아의 고정값은 그대로인가", None)], tip=None, res=PENDING),
 dict(key="f5_noblush", b_key="f5_fixed", title="홍조 없는 쑥스러움 고치기", goal="실패 그림 f5에 홍조 빗금 조각을 넣어, 진단(④ 기호)이 맞았는지 확인합니다.", b_title="B — 고치는 조각 넣기(새 대화, 실패 그림은 첨부하지 않음)",
      check=[("볼에 빗금 홍조 2~3줄이 생겼나", "01_parts.html#s4"), ("시선과 미소는 그대로인가", None), ("얼굴 전체가 붉어지진 않았나", None)], tip=None, res=PENDING),
 dict(key="f7_drift", b_key="f7_fixed", title="바뀌는 얼굴 고치기", goal="실패 그림 f7을 기준 시트 첨부와 고정값(개수·자리)으로 다시 만듭니다.", b_title="B — 기준 시트 첨부 + 고정값(새 대화)",
      check=[("세 장 모두 머리띠 하나와 왼쪽 귀 위 리본 하나인가", "07_ai_faces.html#s2"), ("표정은 기쁨·놀람·화로 다른가", None), ("머리색이 재빛 베이지로 같은가", None)], tip=None, res=PENDING),
]
