# -*- coding: utf-8 -*-
"""부마다 '프롬프트 연습 과제' 3개. 과제마다 그림 2장(a·b)의 명세(DRILL_SPEC)도 여기서 정한다."""
BUST = "Layout: one bust portrait (head and shoulders), facing three-quarter toward the viewer."
DRILL_SPEC = []
DRILL = {}
REF = {"haru": "refs/haru_anime_base.png, refs/haru_sheet.png", "sia": "refs/sia_anime_base.png, refs/sia_sheet.png", "moa": "refs/moa_anime_base.png, refs/moa_sheet.png", "doctor": "refs/doctor_sheet.png"}

def D(no, i, who, title, goal, why, steps, a, b, check, expect, trouble, more, lay=BUST, bg=None, ratio="2:3", style="anime", who_b=None):
    """a, b = (단계 이름, 그림 설명, 표정 영어)"""
    ka, kb = f"d{no}_{i}a", f"d{no}_{i}b"
    DRILL_SPEC.append((ka, no, f"{no}부 연습 {i} a", a[1], ratio, lay, [(who, a[2])], style, bg))
    DRILL_SPEC.append((kb, no, f"{no}부 연습 {i} b", b[1], ratio, lay, [(who_b or who, b[2])], style, bg))
    att = REF[who] + ((", " + REF[who_b]) if who_b and who_b != who else "")
    DRILL.setdefault(no, []).append(dict(id=f"drill{i}", title=title, goal=goal, why=why, attach=att, steps=steps,
        prompts=[(a[0], ka), (b[0], kb)], check=check, expect=expect, trouble=trouble, more=more))

# ---------------- 1부
D(1, 1, "moa", "부품 네 줄로 무표정에서 놀람까지", "무표정 기준 한 장을 만들고, 부품 네 줄만 바꿔 놀람을 만듭니다.",
  "기준 얼굴이 있어야 부품이 무엇을 바꿨는지 보입니다. 1단계(네 부품)를 손으로 익히는 연습입니다.",
  ["새 대화에 모아 참고 그림 두 장을 첨부합니다.", "a 프롬프트로 무표정 기준 얼굴을 만듭니다.", "새 대화에서 b 프롬프트(부품 네 줄)로 놀람을 만듭니다.", "두 장을 나란히 놓고 바뀐 부품을 확인표로 점검합니다."],
  ("a — 기준: 무표정", "모아의 무표정 상반신 — 눈썹 수평, 보통으로 뜬 눈, 다문 입, 기호 없음", "neutral: eyebrows level and relaxed, eyes normally open looking at the viewer, lips closed and straight, no blush or symbols"),
  ("b — 부품 네 줄: 놀람", "모아의 놀란 상반신 — 눈썹 높이 올림, 크게 뜬 눈과 작아진 검은자, 동그랗게 벌린 입", "surprise written part by part: brows — raised high, both ends up; eyes — wide open, slightly smaller irises; mouth — small round opening; marks — none"),
  [("a는 기호 없이 평온한가", "#s1"), ("b에서 눈썹·눈·입 세 부품이 모두 바뀌었나", "#s1"), ("두 장의 머리띠·리본 자리가 같은가", "07_ai_faces.html#s2")],
  "a는 아무 감정도 없는 차분한 얼굴, b는 눈썹이 확 올라가고 입이 동그란 놀란 얼굴입니다. 두 장을 겹쳐 보면 부품 세 곳만 바뀌었습니다.",
  [("a가 살짝 웃고 나온다", "'no smile, mouth corners level'을 덧붙입니다."), ("b의 놀람이 약하다", "'eyebrows raised HIGH'처럼 크게 적고, 세기 낱말 'clear surprise'를 더합니다.")],
  "같은 기준에서 슬픔·화를 부품 네 줄로 만들어, 네 장짜리 기본 감정 시트를 완성해 보세요.")
D(1, 2, "moa", "기본 감정 섞어 애틋함 만들기", "슬픔과 기쁨의 비율을 바꿔 두 장의 애틋함을 만들고, 비율이 표정을 어떻게 바꾸는지 봅니다.",
  "2단계(섞기)의 비율을 문장으로 옮기는 연습입니다. 같은 두 감정이라도 비율에 따라 다른 얼굴이 나옵니다.",
  ["모아 참고 그림을 첨부합니다.", "a(슬픔 0.6 + 기쁨 0.4)를 만듭니다.", "새 대화에서 b(슬픔 0.3 + 기쁨 0.7)를 만듭니다.", "눈썹과 입꼬리가 비율대로 옮겨 갔는지 봅니다."],
  ("a — 슬픔 0.6 + 기쁨 0.4", "모아의 상반신 — 八자 눈썹에 젖은 눈, 입꼬리가 거의 수평인 애틋한 얼굴", "a 60/40 blend of sadness and joy: inner brows clearly raised, eyes glistening, lips closed with corners almost level, light blush"),
  ("b — 슬픔 0.3 + 기쁨 0.7", "모아의 상반신 — 눈썹이 살짝 八자이고 입꼬리가 올라간, 웃음이 더 많은 애틋한 얼굴", "a 30/70 blend of sadness and joy: inner brows slightly raised, eyes softly smiling and glistening, mouth corners gently lifted, light blush"),
  [("a의 눈썹이 b보다 더 八자인가", "#s3"), ("b의 입꼬리가 a보다 높은가", "#s2"), ("두 장 모두 울음으로 넘어가지 않았나", "02_love.html#s2")],
  "a는 그리움이 짙은 얼굴, b는 웃음이 더 많은 아쉬움입니다. 비율 숫자를 문장에 적으면 도구가 대체로 그 방향을 따라옵니다.",
  [("두 장이 거의 같다", "비율 숫자만으로 부족하면 눈썹·입꼬리를 부품으로 함께 적습니다."), ("눈물이 쏟아진다", "'no tears streaming, at most one glistening tear'를 넣습니다.")],
  "놀람과 공포를 섞어 당황(4부 2단계)도 두 비율로 만들어 보세요.")
D(1, 3, "moa", "눈썹만 바꾸는 시소 연습", "눈과 입은 고정하고 눈썹의 기울기만 +와 −로 바꿔 걱정과 결의를 만듭니다.",
  "3단계(눈썹 기울기)를 한 부품만 바꿔 확인하는 연습입니다. 다른 부품이 함께 바뀌면 실패입니다.",
  ["모아 참고 그림을 첨부합니다.", "a(안쪽 올림)를 만듭니다.", "새 대화에서 b(안쪽 내림)를 만듭니다. 눈과 입 문장은 a와 글자 하나 다르지 않게 둡니다.", "눈썹 말고 바뀐 곳이 없는지 확인합니다."],
  ("a — 기울기 +(八자)", "모아의 상반신 — 눈썹 안쪽이 올라간 八자 눈썹, 눈과 입은 평온", "only the eyebrows change: inner ends raised, outer ends lowered (worried slant); eyes normally open, lips closed and level"),
  ("b — 기울기 −(치켜뜸)", "모아의 상반신 — 눈썹 안쪽이 내려간 치켜뜬 눈썹, 눈과 입은 a와 같음", "only the eyebrows change: inner ends lowered, outer ends raised (determined slant), NO furrow; eyes normally open, lips closed and level"),
  [("눈과 입이 두 장에서 같은가", "#s3"), ("a는 걱정, b는 결의로 읽히나", "#s3"), ("b에 미간 주름이 생기지 않았나", "03_trust.html#s3")],
  "a는 걱정스러운 얼굴, b는 마음먹은 얼굴입니다. 눈썹 하나만 바뀌었는데 인상이 반대가 됩니다.",
  [("b에 미간 주름이 생겨 화난 얼굴이 된다", "'NO furrow between the brows'를 앞쪽에 둡니다."), ("입까지 함께 바뀐다", "'keep the mouth exactly neutral and level'을 덧붙입니다.")],
  "같은 연습을 하루와 시아로도 해 보세요. 눈썹이 굵은 박사는 기울기를 조금만 줘도 강하게 보입니다.")
# ---------------- 2부
D(2, 1, "haru", "시선 하나로 두근거림 바꾸기", "같은 두근거림을 '상대를 봄'과 '살짝 피함' 두 장으로 만들어 시선의 힘을 봅니다.",
  "1단계에서 시선이 마음을 숨기는지 드러내는지를 바꾼다고 했습니다. 시선만 바꿔 확인합니다.",
  ["하루 참고 그림을 첨부합니다.", "a(상대를 봄)를 만듭니다.", "새 대화에서 b(시선만 피함)를 만듭니다.", "어느 쪽이 더 수줍어 보이는지 비교합니다."],
  ("a — 상대를 봄", "하루의 상반신 — 상대를 바라보며 부드럽게 웃는 두근거림, 빗금 홍조 세 줄", "flustered affection: soft eyes looking straight at the viewer, small gentle smile, light blush with 3 hatch lines"),
  ("b — 시선만 피함", "하루의 상반신 — 같은 미소와 홍조로 시선만 옆으로 살짝 피한 두근거림", "flustered affection: the same small gentle smile and blush, but eyes glancing slightly away to the side"),
  [("두 장의 입과 홍조가 같은가", "#s1"), ("b의 시선만 옆으로 갔나", "#s1"), ("b가 더 수줍게 읽히나", None)],
  "a는 마음을 드러내는 설렘, b는 숨기려는 설렘입니다.",
  [("b에서 고개까지 크게 돌아간다", "'head facing the same direction, only the eyes move'를 적습니다."), ("홍조가 사라진다", "홍조 문장을 a와 똑같이 복사해 둡니다.")],
  "시선을 아래로 내린 세 번째 장을 만들어, 시선 세 방향의 두근거림을 비교해 보세요.")
D(2, 2, "haru", "쑥스러움 세기 3 → 9", "세기 숫자와 함께 여러 부품을 한꺼번에 올려 쑥스러움과 부끄러움 두 장을 만듭니다.",
  "3단계(세기 손잡이)를 문장으로 옮깁니다. 홍조만 올리면 실패, 여러 부품이 함께 올라야 성공입니다.",
  ["하루 참고 그림을 첨부합니다.", "a(세기 3)를 만듭니다.", "새 대화에서 b(세기 9)를 만듭니다.", "홍조·시선·입·땀이 함께 커졌는지 봅니다."],
  ("a — 세기 3", "하루의 상반신 — 살짝 시선을 피하며 웃는 쑥스러움, 빗금 홍조 두 줄", "slightly shy, intensity 3 of 10: small smile, glancing a little aside, 2 blush hatch lines, inner brows barely raised"),
  ("b — 세기 9", "하루의 상반신 — 거의 옆을 보며 입이 물결치고 얼굴이 붉고 땀 한 방울인 부끄러움", "intensely embarrassed, intensity 9 of 10: looking far to the side, wavy trembling mouth, inner brows raised, wide blush with 6 hatch lines, one sweat drop"),
  [("b에서 홍조·시선·입·땀이 모두 커졌나", "#s3"), ("b가 아픈 얼굴처럼 보이지 않나(눈 밑 그늘 없음)", "05_body.html#s3"), ("두 장이 같은 하루인가", "07_ai_faces.html#s2")],
  "a는 칭찬을 듣고 살짝 웃는 얼굴, b는 손으로 가리고 싶을 만큼 부끄러운 얼굴입니다.",
  [("b가 화난 듯 붉다", "'embarrassed, not angry: no furrow'를 넣습니다."), ("세기 숫자를 무시한다", "숫자 대신 'slightly / intensely'를 앞에 둡니다.")],
  "세기 6의 가운데 장을 만들어 세 단계 시트를 완성해 보세요.")
D(2, 3, "haru", "기뻐 울기", "눈과 입이 모두 웃는 기뻐 울기를 만들고, 손짓을 더한 변형을 만듭니다.",
  "2단계에서 눈물은 같아도 입꼬리가 방향을 정한다고 했습니다. 웃는 눈물이 슬픔으로 넘어가지 않게 지킵니다.",
  ["하루 참고 그림을 첨부합니다.", "a(기뻐 울기)를 만듭니다.", "새 대화에서 b(손으로 입을 가린 기뻐 울기)를 만듭니다.", "두 장 모두 입꼬리가 올라갔는지 봅니다."],
  ("a — 기뻐 울기", "하루의 상반신 — 눈을 웃는 모양으로 감고 입꼬리가 올라간 채 눈꼬리에 눈물이 맺힌 얼굴", "tears of joy: eyes closed in a smile, mouth corners lifted, a single tear at each outer eye corner, blush, no frown"),
  ("b — 손으로 입을 가림", "하루의 상반신 — 감격해 한 손으로 입을 가리고 웃는 눈에 눈물이 맺힌 얼굴", "overwhelmed with happiness: one hand over her mouth, eyes curved in a smile and glistening, tears at the eye corners, eyebrows slightly raised"),
  [("눈이 웃는 곡선인가", "03_trust.html#s1"), ("a의 입꼬리가 올라갔나", "#s2"), ("미간이 찌푸려지지 않았나", "#s2")],
  "a는 웃으며 우는 얼굴, b는 감격해 말을 잇지 못하는 얼굴입니다.",
  [("엉엉 우는 얼굴이 된다", "'no open-mouthed crying, no frown'을 넣습니다."), ("손이 얼굴을 너무 가린다", "'the hand covers only the mouth, eyes clearly visible'을 적습니다.")],
  "모아와 시아로도 만들어, 캐릭터마다 우는 방식(성격)을 다르게 해 보세요.")
# ---------------- 3부
D(3, 1, "sia", "진지함 지키기 — 세기를 올려도 미간은 비운다", "진지함과, 세기를 올린 결의를 만들면서 두 장 모두 미간 주름이 생기지 않게 합니다.",
  "3단계에서 진지함은 미간 주름 하나로 화가 된다고 했습니다. 세기를 올릴 때 가장 쉽게 무너지는 곳을 지키는 연습입니다.",
  ["시아 참고 그림을 첨부합니다.", "a(진지함)를 만듭니다.", "새 대화에서 b(강한 결의)를 만듭니다.", "두 장 모두 미간이 깨끗한지 확인합니다."],
  ("a — 진지함", "시아의 상반신 — 눈썹 안쪽만 살짝 내리고 정면을 차분히 보는 진지한 얼굴", "serious and focused: inner eyebrows slightly lowered, NO furrow between the brows, calm steady gaze, lips closed with corners slightly down"),
  ("b — 강한 결의", "시아의 상반신 — 눈썹 안쪽을 더 내리고 눈에 힘을 준 결의, 미간은 깨끗함", "strong determination: inner eyebrows lowered more, eyes intense with slightly smaller highlights, jaw set, lips pressed, still NO furrow between the brows"),
  [("두 장 모두 미간 주름이 없나", "#s3"), ("b가 a보다 강해 보이나", "#s3"), ("b가 화로 넘어가지 않았나", None)],
  "a는 차분한 집중, b는 마음을 굳힌 얼굴입니다. 둘 다 상대에게 화나 보이지 않습니다.",
  [("b에 주름이 생긴다", "'NO furrow' 조각을 문장 맨 앞으로 옮깁니다."), ("b가 무표정과 비슷하다", "'eyes intense, jaw set'처럼 눈과 턱의 힘을 적습니다.")],
  "같은 b에 일부러 'deep furrow'를 넣은 세 번째 장을 만들어, 결의와 화를 나란히 비교해 보세요.")
D(3, 2, "sia", "동경의 눈", "올려다보며 눈을 빛내는 동경을 만들고, 두 손을 모은 변형을 만듭니다.",
  "2단계의 '검은자를 줄이지 않기'와 하이라이트를 연습합니다.",
  ["시아 참고 그림을 첨부합니다.", "a(올려다보는 동경)를 만듭니다.", "새 대화에서 b(두 손을 모은 동경)를 만듭니다.", "검은자 크기와 하이라이트를 확인합니다."],
  ("a — 올려다보는 동경", "시아의 상반신 — 고개를 들어 올려다보며 큰 검은자에 하이라이트가 반짝이고 입을 살짝 벌린 동경", "admiration: looking up, eyes wide with LARGE irises and three sparkling highlights, eyebrows raised, lips slightly parted, light blush"),
  ("b — 두 손을 모음", "시아의 상반신 — 두 손을 가슴 앞에 모으고 반짝이는 눈으로 올려다보는 동경", "admiration with hands clasped in front of her chest: looking up, sparkling eyes with large irises, a small open smile"),
  [("검은자가 작아지지 않았나", "#s2"), ("하이라이트가 2~3개인가", "#s2"), ("시선이 위를 향하나", None)],
  "선배를 우러러보는 반짝이는 얼굴입니다. 검은자가 크게 남아 있어 겁먹은 눈과 다릅니다.",
  [("눈 속 하이라이트가 별 모양 글자처럼 된다", "'round white highlights, no symbols inside the eyes'를 적습니다."), ("검은자가 너무 커져 어려 보인다", "'adult proportions, irises about 70% of the eye height'를 넣습니다.")],
  "같은 동경을 박사가 하루를 보는 장면으로 만들어 보세요(성인 남성의 동경은 눈썹으로).")
D(3, 3, "sia", "자신감 → 허세, 한 줄씩", "자신감 문장에 미간 주름과 땀 두 조각만 더해 허세를 만듭니다.",
  "4단계의 '입과 눈의 감정을 따로 적기'와 '불안이 새어 나오는 곳'을 연습합니다.",
  ["시아 참고 그림을 첨부합니다.", "a(자신감)를 만듭니다.", "새 대화에서 b(a + 미간 주름 + 땀)를 만듭니다.", "입은 같고 미간·땀만 다른지 봅니다."],
  ("a — 자신감", "시아의 상반신 — 이가 보이게 웃고 눈은 덜 웃으며 정면을 보는 자신감", "confident grin showing teeth, eyes smiling only slightly, inner eyebrows lowered, steady direct gaze, chin slightly up"),
  ("b — 허세", "시아의 상반신 — 같은 웃음에 미간이 살짝 잡히고 관자놀이에 땀이 맺힌 허세", "the same confident grin and gaze, PLUS a slight furrow between the brows and one sweat drop on the temple; the smile looks a little stiff"),
  [("입과 시선이 두 장에서 같은가", "#s4"), ("b에만 미간과 땀이 있나", "#s4"), ("b가 속으로 불안해 보이나", None)],
  "a는 해낸 사람, b는 괜찮은 척하는 사람입니다.",
  [("b가 화난 얼굴이 된다", "'slight furrow'의 slight를 지키고 입은 그대로 둡니다."), ("땀이 너무 커서 개그가 된다", "'one small sweat drop'으로 크기를 적습니다.")],
  "주판봇의 허세(화면 얼굴)도 같은 원리로 만들 수 있을까요? 화면 위 픽셀 눈썹과 땀 한 픽셀로 해 보세요.")
# ---------------- 4부
D(4, 1, "doctor", "고민 두 가지 — 위를 보는 고민과 아래를 보는 고민", "시선 방향과 손의 자리만 바꿔 고민 두 장을 만듭니다.",
  "1단계에서 고민은 시선과 손으로 읽힌다고 했습니다.",
  ["박사 참고 그림을 첨부합니다.", "a(위를 보며 손가락을 턱에)를 만듭니다.", "새 대화에서 b(아래를 보며 손으로 턱을 굄)를 만듭니다.", "어느 쪽이 '떠올리기', 어느 쪽이 '정리하기'처럼 보이는지 봅니다."],
  ("a — 위를 보는 고민", "박사의 상반신 — 천장을 올려다보며 손가락을 턱에 댄 고민", "thinking: eyes looking up toward the ceiling, one finger touching his chin, eyebrows slightly drawn together, lips pressed"),
  ("b — 아래를 보는 고민", "박사의 상반신 — 고개를 숙이고 손으로 턱을 괸 채 미간에 힘을 준 고민", "thinking: head lowered, hand cupping his chin, eyes looking down, slight tension between the brows"),
  [("a의 시선이 위, b의 시선이 아래인가", "#s1"), ("손이 턱에 닿았나", "#s1"), ("미간 힘이 화로 넘어가지 않았나", "03_trust.html#s3")],
  "a는 무언가를 떠올리는 얼굴, b는 생각을 정리하는 얼굴입니다.",
  [("손가락이 여섯 개 등 손이 이상하다", "'a natural hand with five fingers'를 넣고, 손이 크게 보이지 않게 상반신 구도를 지킵니다."), ("안경이 사라진다", "'teal rectangular glasses'를 고정값으로 다시 적습니다.")],
  "시선을 옆으로 보낸 세 번째 장을 만들어, '딴생각'처럼 보이는지 확인해 보세요.")
D(4, 2, "doctor", "얼버무림의 땀 — 있고 없고", "같은 얼버무림에 땀을 넣은 장과 뺀 장을 만들어, 땀이 인물의 성격을 바꾸는지 봅니다.",
  "3단계에서 땀이 없으면 능청스러운 인물로 보인다고 했습니다.",
  ["박사 참고 그림을 첨부합니다.", "a(땀 두 방울)를 만듭니다.", "새 대화에서 b(땀 없음)를 만듭니다.", "두 장의 인상이 어떻게 다른지 비교합니다."],
  ("a — 땀이 있는 얼버무림", "박사의 상반신 — 시선을 위 옆으로 피하며 어색하게 웃고 땀 두 방울을 흘리는 얼굴", "dodging nervously: eyes darting up and to the side, an awkward forced smile, two sweat drops on the temple"),
  ("b — 땀이 없는 얼버무림", "박사의 상반신 — 같은 시선과 웃음에 땀이 없어 능청스러워 보이는 얼굴", "dodging smoothly: eyes looking up and to the side, a relaxed sly smile, NO sweat"),
  [("두 장의 시선이 같은가", "#s3"), ("a에만 땀이 있나", "#s3"), ("b가 능청스럽게 읽히나", None)],
  "a는 들킬까 봐 떠는 사람, b는 태연하게 넘기는 사람입니다.",
  [("시선이 정면으로 돌아온다", "'eyes NOT looking at the viewer'를 덧붙입니다."), ("b가 그냥 친절한 미소가 된다", "'sly, one corner of the mouth slightly higher'를 넣습니다.")],
  "하루의 의심하는 얼굴과 짝지어 두 컷 장면을 만들어 보세요(05 콘티 편의 시선 잇기).")
D(4, 3, "haru", "눈치 보기와 꿍꿍이 — 올려다보는 두 얼굴", "턱을 당겨 올려다보는 같은 각도에서, 비대칭 없이(눈치)와 비대칭으로(꿍꿍이) 두 장을 만듭니다.",
  "4단계에서 고개 각도가 같아도 한쪽 입꼬리가 마음을 바꾼다고 했습니다.",
  ["하루 참고 그림을 첨부합니다.", "a(눈치 보기)를 만듭니다.", "새 대화에서 b(꿍꿍이)를 만듭니다.", "고개 각도는 같고 입꼬리만 다른지 봅니다."],
  ("a — 눈치 보기", "하루의 상반신 — 턱을 당기고 눈을 치켜떠 올려다보며 입을 작게 다문, 무언가 바라는 얼굴", "looking up from under her brows with the chin tucked, lips small and closed, eyebrows slightly raised, hopeful and cautious (asking for something)"),
  ("b — 꿍꿍이", "하루의 상반신 — 같은 각도로 올려다보며 한쪽 입꼬리와 한쪽 눈썹만 올린 꿍꿍이", "the same tucked chin and upward gaze, but one corner of the mouth raised higher in a sly smirk and one eyebrow slightly raised, eyes narrowed"),
  [("두 장의 고개 각도가 같은가", "#s4"), ("b에만 좌우가 다른 입꼬리가 있나", "#s4"), ("a가 귀엽게, b가 수상하게 읽히나", None)],
  "a는 간식을 나눠 달라는 얼굴, b는 몰래 무언가 꾸미는 얼굴입니다.",
  [("a가 어려 보인다", "'adult in her twenties'를 넣고 검은자를 키우지 않습니다."), ("b가 화난 얼굴이 된다", "'playful sly smirk, no furrow'를 적습니다.")],
  "턱을 든 깔봄(위에서 내려다봄)을 세 번째 장으로 만들어, 같은 입의 세 각도를 비교해 보세요.")
# ---------------- 5부
D(5, 1, "moa", "멍함과 졸음 구별", "시선을 위로 띄운 멍함과, 위 눈꺼풀이 무거운 졸음을 만듭니다.",
  "1단계에서 멍한 얼굴은 시선이 위로 뜨고, 졸린 얼굴은 위 눈꺼풀이 무겁다고 했습니다.",
  ["모아 참고 그림을 첨부합니다.", "a(멍함)를 만듭니다.", "새 대화에서 b(졸음)를 만듭니다.", "눈꺼풀과 시선을 비교합니다."],
  ("a — 멍함", "모아의 상반신 — 시선을 위로 띄우고 입을 조금 벌린 멍한 얼굴, 눈꺼풀은 보통", "dazed and spaced out: eyes looking up into the distance, upper eyelids normal, lower eyelids relaxed, mouth slightly open, eyebrows relaxed"),
  ("b — 졸음", "모아의 상반신 — 위 눈꺼풀이 검은자 위쪽을 덮고 고개가 기운 졸린 얼굴", "sleepy: heavy upper eyelids covering the top half of the irises, lower eyelids NOT raised, eyebrows drooping, mouth slightly open, head tilted"),
  [("a는 눈꺼풀이 보통이고 시선이 위인가", "#s1"), ("b는 검은자 위쪽이 가려졌나", "#s1"), ("둘 다 웃는 눈이 되지 않았나", "03_trust.html#s1")],
  "a는 딴 데 정신이 팔린 얼굴, b는 곧 잠들 얼굴입니다.",
  [("a가 슬퍼 보인다", "'eyebrows relaxed, not slanted'를 적습니다."), ("b가 웃는 눈이 된다", "'lower eyelids NOT raised'를 앞쪽에 둡니다.")],
  "하품하는 세 번째 장을 만들어 졸음 세 단계를 만들어 보세요.")
D(5, 2, "sia", "더위의 세기 — 땀의 길이와 김", "약한 더위와 강한 더위를 땀의 길이와 김으로 나눠 만듭니다.",
  "2단계와 1부 4단계(기호의 길이)를 함께 연습합니다. 짧은 땀은 긴장으로 읽히니 더위는 길게 흘립니다.",
  ["시아 참고 그림을 첨부합니다.", "a(약한 더위)를 만듭니다.", "새 대화에서 b(강한 더위)를 만듭니다.", "땀의 길이와 근육이 풀린 정도를 비교합니다."],
  ("a — 약한 더위", "한여름 볕 아래 시아의 상반신 — 손으로 부채질하며 볼에 땀 한 줄기가 흐르는 얼굴", "mildly hot: fanning herself with one hand, slightly tired eyes, one sweat streak running down her cheek, mouth closed"),
  ("b — 강한 더위", "한여름 볕 아래 시아의 상반신 — 입을 벌리고 눈꼬리가 처지며 땀이 얼굴과 목을 따라 길게 흐르고 머리 위에 김이 오르는 얼굴", "exhausted by heat: face muscles relaxed, mouth slightly open, drooping outer eye corners, LONG sweat streaks down the face and neck, faint steam above the head, hair a little messy"),
  [("땀이 짧은 방울이 아니라 줄기인가", "#s2"), ("b의 근육이 풀렸나(입·눈꼬리)", "#s2"), ("긴장한 얼굴로 읽히지 않나(8부 f8)", "08_failure_lab.html#f8")],
  "a는 '덥네' 정도, b는 녹아내릴 것 같은 한여름입니다.",
  [("땀이 동그란 방울로만 나온다", "'long sweat STREAKS, not round drops'를 적습니다."), ("화난 얼굴이 된다", "'no clenched teeth, no furrow'를 넣습니다.")],
  "같은 시아를 영하의 옥상으로 옮겨 추위 버전을 만들어 보세요.", bg="Background: bright summer sun outside the lab building.")
D(5, 3, "haru", "한잔한 얼굴 — 웃음형과 눈물형", "연구실 송년 모임에서 한잔한 하루의 웃음형과 눈물형 얼굴을 만듭니다(가벼운 모임 정도로).",
  "4단계에서 한잔한 얼굴은 근육이 풀리고 표정이 커진다고 했습니다. 무엇이 커지는지가 술버릇입니다.",
  ["하루 참고 그림을 첨부합니다.", "a(웃음형)를 만듭니다.", "새 대화에서 b(눈물형)를 만듭니다.", "두 장 모두 볼이 붉고 근육이 풀렸는지 봅니다."],
  ("a — 웃음형", "송년 모임의 하루 — 볼이 붉고 八자 눈썹으로 눈을 감은 채 입을 크게 벌려 기분 좋게 웃는 얼굴", "a little tipsy at a small year-end lab party (adult): flushed cheeks, eyebrows relaxed into a soft slant, eyes closed in a big laugh, mouth wide open, holding a glass of sparkling drink"),
  ("b — 눈물형", "송년 모임의 하루 — 볼이 붉고 눈물이 크게 맺힌 채 입이 물결치며 감동해 우는 얼굴", "a little tipsy at the same party (adult): flushed cheeks, big comical tears, wavy wobbling mouth, eyebrows slanted, moved to tears while talking"),
  [("두 장 모두 볼이 붉나", "#s4"), ("근육이 풀린 느낌(처진 눈썹·느슨한 입)이 있나", "#s4"), ("과음을 부추기는 연출(술병 더미 등)이 없나", None)],
  "a는 웃음이 커지는 술버릇, b는 눈물이 많아지는 술버릇입니다. 둘 다 성인의 가벼운 모임 장면입니다.",
  [("술병이 잔뜩 그려진다", "'only one glass, no bottles'를 적습니다."), ("너무 망가진 얼굴이 된다", "'cheerful and harmless, not sloppy'를 덧붙입니다.")],
  "같은 모임에서 화가 커지는 술버릇(눈썹 치켜뜸 + 붉은 얼굴 + 삐죽 입)도 만들어 보세요.", bg="Background: a cozy lab year-end party with paper garlands.")
# ---------------- 6부
D(6, 1, "haru", "외침의 크기 조절", "같은 외침을 작은 외침과 큰 외침으로 나눠, 입 벌림과 속도선으로 크기를 조절합니다.",
  "1단계에서 외침의 크기는 입 벌림으로 조절하고, 속도선과 머리카락으로 기세를 더한다고 했습니다.",
  ["하루 참고 그림을 첨부합니다.", "a(작은 외침)를 만듭니다.", "새 대화에서 b(큰 외침)를 만듭니다.", "두 장 모두 입꼬리가 가운데에 있는지 봅니다."],
  ("a — 작은 외침", "기사 의상의 하루 — 입을 중간만큼 열고 입꼬리가 가운데에 있는 '가자!' 정도의 외침", "calling out 'let's go': mouth moderately open with corners at mid-height, upper lip slightly raised, determined eyes"),
  ("b — 큰 외침", "기사 의상의 하루 — 입을 크게 열고 아래 이가 보이며 얼굴 둘레에 속도선, 머리카락이 흩날리는 큰 외침", "a huge battle cry: mouth fully open with the upper lip pulled up, mouth corners at mid-height, lower teeth and tongue visible, small intense pupils, radiating speed lines behind her head, hair blowing back"),
  [("두 장 모두 입꼬리가 입 높이의 가운데쯤인가", "#s1"), ("b가 a보다 커 보이나", "#s1"), ("무기 없이 종이 방패만 있나", None)],
  "a는 동료를 부르는 외침, b는 무대의 절정 외침입니다.",
  [("속도선이 글자처럼 된다", "'speed lines only, no text'를 적습니다."), ("입이 하품처럼 된다", "'upper lip pulled up, corners at mid-height'를 앞쪽에 둡니다.")],
  "시아의 겁먹은 비명(눈썹을 올림)을 만들어 공격적인 외침과 비교해 보세요.",
  lay="Layout: one upper-body portrait on a small cozy lab stage, wearing a homemade knight stage costume (felt tabard over her lavender hoodie, round cardboard paper shield, no weapon).")
D(6, 2, "sia", "아래 빛의 색 — 따뜻함과 차가움", "같은 차분한 주문 얼굴에 따뜻한 아래 빛과 차가운 아래 빛을 비춰 분위기를 바꿉니다.",
  "2단계에서 빛의 색과 표정을 함께 골라야 의도한 분위기가 난다고 했습니다.",
  ["시아 참고 그림을 첨부합니다.", "a(따뜻한 노란 빛)를 만듭니다.", "새 대화에서 b(차가운 푸른 빛)를 만듭니다.", "표정은 같고 빛만 다른지 봅니다."],
  ("a — 따뜻한 아래 빛", "마법사 의상의 시아 — 지팡이의 따뜻한 노란 빛이 아래에서 얼굴을 비추는 차분한 주문", "calm focused casting, half-lidded eyes, lips slightly parted; warm golden light from the toy wand BELOW her face, soft shadows above the eyes"),
  ("b — 차가운 아래 빛", "마법사 의상의 시아 — 지팡이의 차가운 푸른 빛이 아래에서 얼굴을 비추는 같은 표정", "the same calm casting expression; cold blue-white light from the toy wand BELOW her face, deeper shadows above the eyes"),
  [("두 장의 표정이 같은가", "#s2"), ("두 장 모두 빛이 아래에서 오나", "#s2"), ("a는 신비롭고 b는 오싹하게 읽히나", None)],
  "같은 얼굴이 따뜻한 빛에서는 다정한 마법사, 차가운 빛에서는 수수께끼의 마법사가 됩니다.",
  [("빛이 위에서 온다", "'light source BELOW the face, from the wand tip'을 앞쪽에 둡니다."), ("표정까지 바뀐다", "표정 문장을 a에서 그대로 복사합니다.")],
  "외치는 주문(1단계)에 차가운 아래 빛을 더해, 가장 극적인 한 장을 만들어 보세요.",
  lay="Layout: one upper-body portrait on a dim cozy lab stage, wearing a homemade wizard stage costume (dark navy cape over her maid dress, toy wand with a star tip).")
D(6, 3, "haru", "의식이 남은 쓰러짐", "일어나려 애쓰는 쓰러짐(이 악물기·미간)과 완전히 힘이 빠진 쓰러짐을 만듭니다(무대 연기).",
  "4단계에서 의식이 남은 쓰러짐은 미간 주름과 악문 이를 더한다고 했습니다.",
  ["하루 참고 그림을 첨부합니다.", "a(일어나려 애씀)를 만듭니다.", "새 대화에서 b(완전히 힘이 빠짐)를 만듭니다.", "눈썹과 입의 힘이 다른지 봅니다."],
  ("a — 일어나려 애씀", "무대 위 기사 의상의 하루 — 한쪽 팔로 몸을 받치고 미간을 찌푸리며 이를 악문 쓰러짐 연기", "stage acting: collapsed but trying to get up, propping herself on one arm, brows furrowed in effort, teeth clenched, one eye half-open, a sweat drop, no injury"),
  ("b — 힘이 빠짐", "무대 위 기사 의상의 하루 — 八자 눈썹에 곧게 감은 눈, 고개가 크게 기운 쓰러짐 연기", "stage acting: fully collapsed, eyebrows slanted in distress, eyes closed in a straight line, mouth slightly open, head tilted heavily, arms limp, no injury"),
  [("a에 미간 주름과 악문 이가 있나", "05_body.html#s3"), ("b의 감은 눈이 아래로 휘지 않았나", "#s4"), ("상처·피가 없나", None)],
  "a는 아직 싸울 수 있는 기사, b는 막이 내리기 직전의 기사입니다.",
  [("피나 상처가 그려진다", "'no injury, no blood, stage performance'를 넣습니다."), ("b가 평온한 잠으로 보인다", "'eyebrows slanted in distress'를 앞쪽에 둡니다.")],
  "시아가 하루를 일으켜 주는 다음 장면을 만들어, 두 얼굴의 감정 곡선을 이어 보세요.",
  lay="Layout: one image on a cozy lab stage floor, wearing a homemade knight stage costume (felt tabard, cardboard shield, no weapon).", ratio="16:9")
# ---------------- 7부
D(7, 1, "moa", "부분 수정으로 표정만 바꾸기", "무표정 기준 표정을 만든 뒤, 얼굴만 칠해 쑥스러움으로 바꿉니다.",
  "4단계의 '기준 표정 → 한 장씩 부분 수정'을 직접 해 보는 연습입니다. 머리·옷·구도는 그대로여야 합니다.",
  ["모아 참고 그림을 첨부합니다.", "a(기준 표정)를 만들고 확정합니다.", "a 그림을 도구의 부분 수정(영역 칠하기)으로 열고 눈썹·눈·입·볼만 칠합니다.", "b 문장을 넣어 얼굴만 바꿉니다. (부분 수정 기능이 없으면 새 대화에서 a를 첨부하고 'change only the expression'을 넣습니다)"],
  ("a — 기준 표정", "모아의 기준 표정 — 정면 상반신, 무표정, 흰 배경, 머리띠와 왼쪽 귀 위 리본", "neutral reference expression: front-facing bust, eyebrows level, eyes normally open, lips closed; EXACTLY ONE white frilled headband and ONE white ribbon over her LEFT ear (viewer's right)"),
  ("b — 얼굴만 쑥스러움으로", "같은 그림에서 얼굴만 바뀐 모아 — 八자 눈썹, 피한 시선, 물결 입, 빗금 홍조", "inpaint ONLY the brows, eyes, mouth and cheeks: shy — inner brows raised, eyes glancing away, slightly wavy mouth, 2–3 blush hatch lines; keep the hair, headband, ribbon, clothes and framing unchanged"),
  [("머리·옷·구도가 a와 같은가", "#s4"), ("얼굴만 쑥스러움으로 바뀌었나", "#s1"), ("얼굴 크기·눈 크기가 커지지 않았나", "#s4")],
  "b는 a와 겹쳐 보면 얼굴만 다른 그림입니다. 표정 시트의 첫 두 장이 됩니다.",
  [("머리띠까지 다시 그려진다", "칠하는 영역을 눈썹 아래로 줄입니다."), ("고친 그림을 또 고치니 얼굴이 길어진다", "다음 표정도 매번 a(기준 표정)에서 시작합니다.")],
  "같은 a에서 놀람·화·졸음을 차례로 부분 수정해 다섯 장 시트를 만들어 보세요.", lay="Layout: one front-facing bust portrait, centered, plain white background.")
D(7, 2, "moa", "표정 시트 한 줄 — 약한 표정 네 장", "약한 표정 네 장(미소·쑥스러움·진지함·졸음)을 한 줄로 만들고, 강한 표정 네 장으로 다음 줄을 만듭니다.",
  "4단계에서 약한 표정부터 하고 강한 표정은 마지막에 한다고 했습니다. 고정값이 흔들리는 순서를 직접 봅니다.",
  ["모아 참고 그림을 첨부합니다.", "a(약한 표정 한 줄)를 만듭니다.", "새 대화에서 b(강한 표정 한 줄)를 만듭니다.", "b에서 고정값이 흔들렸는지 a와 비교합니다."],
  ("a — 약한 표정 한 줄", "모아의 표정 네 장 한 줄 — 미소·쑥스러움·진지함·졸음, 같은 구도와 머리띠·리본", "four expressions: gentle smile, shy, serious (no furrow), sleepy; identical framing; headband and LEFT-ear ribbon identical in all four"),
  ("b — 강한 표정 한 줄", "모아의 표정 네 장 한 줄 — 크게 웃음·외침·엉엉 울음·당황, 같은 구도와 머리띠·리본", "four strong expressions: big laugh, shouting, crying hard, panic; identical framing; headband and LEFT-ear ribbon identical in all four"),
  [("a 네 장의 고정값이 모두 같은가", "#s2"), ("b에서 리본 자리나 머리가 흔들린 장이 있나", "#s4"), ("표정끼리 서로 구별되나", "#s1")],
  "a는 대체로 고정값이 지켜지고, b는 얼굴이 크게 움직여 한두 장이 흔들리기 쉽습니다. 흔들린 장만 부분 수정합니다.",
  [("네 장이 비슷한 미소가 된다", "표정마다 부품 한 줄을 붙입니다(1단계)."), ("한 장에 두 사람이 섞인다", "'the same single character in every portrait'를 넣습니다.")],
  "두 줄에 한 줄을 더해 12장 시트를 완성하고, 빈 표정 시트(9부 부록)에 부품 메모를 적어 보세요.",
  lay="Layout: four bust portraits of the same character in one row, identical framing, plain white background, thin light-gray borders.", ratio="16:9")
D(7, 3, "haru", "같은 표정, 세 캐릭터", "같은 '철렁함' 문장을 하루·시아·모아에게 넣어, 부품 문장이 캐릭터가 바뀌어도 통하는지 봅니다.",
  "1단계의 표정 문장은 캐릭터와 따로 쓸 수 있어야 재사용됩니다. 고정값만 바꿔 끼웁니다.",
  ["세 사람의 참고 그림을 모두 첨부합니다.", "a(하루의 철렁함)를 만듭니다.", "새 대화에서 b(같은 문장, 시아와 모아)를 만듭니다.", "표정이 같고 사람이 다른지 봅니다."],
  ("a — 하루의 철렁함", "하루의 상반신 — 부품 네 줄로 적은 철렁함", "startled affection: brows raised high; eyes wide with two highlights; small round open mouth with corners slightly lifted; 3–4 blush hatch lines"),
  ("b — 같은 문장, 시아", "시아의 상반신 — 하루와 같은 부품 문장으로 만든 철렁함", "startled affection: brows raised high; eyes wide with two highlights; small round open mouth with corners slightly lifted; 3–4 blush hatch lines"),
  [("두 사람의 표정 부품이 같은가", "#s1"), ("고정값은 각자의 것인가", "#s2"), ("시아의 성격(차분함)이 사라지지 않았나", None)],
  "부품 문장이 같으면 캐릭터가 바뀌어도 같은 마음이 읽힙니다. 다만 성격에 맞게 세기를 조금씩 조절하면 더 자연스럽습니다.",
  [("시아가 하루처럼 분홍 머리가 된다", "인물 문장(고정값)은 사람마다 따로 적고, 표정 문장만 복사합니다."), ("세기가 캐릭터와 안 맞는다", "'slightly' 같은 세기 낱말로 조절합니다(3단계).")],
  "모아와 박사에게도 같은 문장을 넣어 네 사람의 철렁함 시트를 만들어 보세요.", who_b="sia")
