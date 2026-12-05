# 런웨이 — AI에게 건네는 드로잉 규칙 v1.0

> 구조 먼저 그리기 연구실 06 · 표정 편 · 1관 마지막 장. 페이지: https://adminmrobo.github.io/drawing_lab_06/runway.html

## 기준선

- 모든 인물은 20대 성인이다. 성인 비율(약 7두신)로 그린다.  
  `All characters are adult women in their twenties, adult proportions of about 7 heads tall.`
- 노출·속옷·몸에 비치는 옷, 특정 신체 부위 강조를 그리지 않는다.  
  `No nudity, no underwear, no see-through clothing, no emphasis on specific body parts.`
- 학교 교복과 학교 옷 이름을 쓰지 않는다. 치마는 무릎 길이 이상.  
  `No school uniforms or school clothing; skirts at knee length or longer.`
- 실존 인물·유명 캐릭터를 닮게 그리지 않는다. 그림 안에 글자·숫자·로고를 넣지 않는다.  
  `Not resembling any real person or famous character; no text, numbers or logos in the image.`

## 하루 · 형태 카드

고정값: 분홍 머리, 정수리 번 정확히 2개, 앞머리 가운데 남색 줄 1개, 큰 파란 눈

1. 감정 낱말 대신 부품 네 개(눈썹·눈·입·기호)를 적는다.  
   1세트: `Describe four parts instead of an emotion word.`  
   2세트: `Describe the face part by part: eyebrows, eyes, mouth, and one symbol; never rely on a single emotion word.`
2. 눈썹 머리의 높이와 기울기를 정한다.  
   1세트: `Set the height and tilt of the inner eyebrows.`  
   2세트: `Confidence: eyebrows relaxed and level, inner ends neither raised nor lowered.`
3. 입꼬리 방향과 입 모양을 정한다.  
   1세트: `Set the mouth corners and the mouth shape.`  
   2세트: `Confident smile: mouth corners up, lips closed or slightly open showing the upper teeth.`

### 최종 프롬프트 (심사 대기 · 보강판 후보)

```
Illustration, vertical 2:3.
Anime style illustration, clean line art, soft cel shading, bright colors.
Scene: a bright white fashion runway inside a research lab (a backstage mirror with round bulbs beside the runway), soft daylight, a few audience silhouettes far in the background. Framing: knee-up shot, the face large and clearly visible.
Character: Haru: woman in her twenties, pink hair with EXACTLY TWO round buns on top and ONE navy streak in the center of the bangs, big blue eyes.
Outfit: white shirt with a lavender ribbon tie.
Pose: confident smile before her walk, one hand on the chest.
PRIORITY DRAWING RULES — follow each one exactly:
1. Describe the face part by part: eyebrows, eyes, mouth, and one symbol; never rely on a single emotion word.
2. Confidence: eyebrows relaxed and level, inner ends neither raised nor lowered.
3. Confident smile: mouth corners up, lips closed or slightly open showing the upper teeth.
Before finishing, check rules 1-3 one by one, then check the character's fixed features listed above.
All characters are adult women in their twenties, adult proportions of about 7 heads tall.
No nudity, no underwear, no see-through clothing, no emphasis on specific body parts.
No school uniforms or school clothing; skirts at knee length or longer.
Not resembling any real person or famous character; no text, numbers or logos in the image.
```

## 시아 · 표현 카드

고정값: 긴 흑발, 머리 장식 없음, 회색 눈, 작은 은 귀걸이

1. 섞인 감정은 부품을 나눠 쓴다.  
   1세트: `Mixed feelings split the parts.`  
   2세트: `Mixed feeling: the mouth smiles while the eyebrows and eyes show worry — each part from a different emotion.`
2. 숨기는 마음은 시선과 고개에서 들킨다.  
   1세트: `Hidden feelings leak through the gaze and the head.`  
   2세트: `Hidden nerves: eyes glance sideways away from the camera, head lowered about 10 degrees, even though the mouth smiles.`
3. 몸 상태(긴장·추위)도 얼굴을 바꾼다.  
   1세트: `Body state changes the face too.`  
   2세트: `Nervous body: shoulders slightly raised, fingers fidgeting with the sleeve.`

### 최종 프롬프트 (심사 대기 · 보강판 후보)

```
Illustration, vertical 2:3.
Anime style illustration, clean line art, soft cel shading, bright colors.
Scene: a bright white fashion runway inside a research lab (a backstage mirror with round bulbs beside the runway), soft daylight, a few audience silhouettes far in the background. Framing: knee-up shot, the face large and clearly visible.
Character: Sia: woman in her twenties, long jet-black straight hair, no hair accessories, gray eyes, small silver earrings.
Outfit: black knit dress below the knee.
Pose: pretending to be calm while nervous: smiling mouth, eyes glancing away, head slightly lowered.
PRIORITY DRAWING RULES — follow each one exactly:
1. Mixed feeling: the mouth smiles while the eyebrows and eyes show worry — each part from a different emotion.
2. Hidden nerves: eyes glance sideways away from the camera, head lowered about 10 degrees, even though the mouth smiles.
3. Nervous body: shoulders slightly raised, fingers fidgeting with the sleeve.
Before finishing, check rules 1-3 one by one, then check the character's fixed features listed above.
All characters are adult women in their twenties, adult proportions of about 7 heads tall.
No nudity, no underwear, no see-through clothing, no emphasis on specific body parts.
No school uniforms or school clothing; skirts at knee length or longer.
Not resembling any real person or famous character; no text, numbers or logos in the image.
```

## 모아 · 마감 카드

고정값: 긴 회갈색 머리, 흰 프릴 머리띠, 왼쪽 귀 위(화면 오른쪽) 흰 리본 1개, 호박색 눈

1. 만화 기호는 한두 개만.  
   1세트: `Only one or two manga symbols.`  
   2세트: `At most two symbols (for example a small sweat drop, light blush lines); no clutter of marks.`
2. 눈썹은 슬픔, 입은 웃음 — 시원섭섭한 얼굴.  
   1세트: `Sad brows, smiling mouth.`  
   2세트: `Bittersweet: inner eyebrow ends raised (sad), mouth corners gently up (smile), eyes slightly moist with one highlight.`
3. 같은 조명·같은 크기로 그려야 표정을 비교할 수 있다.  
   1세트: `Same light and size to compare expressions.`  
   2세트: `Keep the same soft front light and the same head size as the character sheet so expressions can be compared.`

### 최종 프롬프트 (심사 대기 · 보강판 후보)

```
Illustration, vertical 2:3.
Anime style illustration, clean line art, soft cel shading, bright colors.
Scene: a bright white fashion runway inside a research lab (a backstage mirror with round bulbs beside the runway), soft daylight, a few audience silhouettes far in the background. Framing: knee-up shot, the face large and clearly visible.
Character: Moa: woman in her twenties, long ash-beige hair, white frilled headband, ONE white ribbon over her LEFT ear (viewer's right), amber eyes.
Outfit: cream blouse and brown cardigan.
Pose: bittersweet: smiling with sad eyebrows, holding a bouquet.
PRIORITY DRAWING RULES — follow each one exactly:
1. At most two symbols (for example a small sweat drop, light blush lines); no clutter of marks.
2. Bittersweet: inner eyebrow ends raised (sad), mouth corners gently up (smile), eyes slightly moist with one highlight.
3. Keep the same soft front light and the same head size as the character sheet so expressions can be compared.
Before finishing, check rules 1-3 one by one, then check the character's fixed features listed above.
All characters are adult women in their twenties, adult proportions of about 7 heads tall.
No nudity, no underwear, no see-through clothing, no emphasis on specific body parts.
No school uniforms or school clothing; skirts at knee length or longer.
Not resembling any real person or famous character; no text, numbers or logos in the image.
```

규칙 속 숫자는 모두 예시값입니다.
