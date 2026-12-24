# -*- coding: utf-8 -*-
"""구조 분해 페이지의 자료. 좌표는 600×900 그림에서 눈으로 짚은 위치이고, 비율과 각도는 이 좌표로 계산한다."""
import math
def D(a, b): return math.hypot(a[0]-b[0], a[1]-b[1])
def tilt(a, b):
    t = math.degrees(math.atan2(b[1]-a[1], b[0]-a[0])); return "거의 수평" if abs(t) < 1.5 else f"{abs(t):.0f}°, 화면 {'오른쪽' if t > 0 else '왼쪽'}이 낮음"
HARU = "Haru, an adult woman in her twenties, long straight pink hair with navy streaks, one thick navy streak down the center of the bangs, two round hair buns, blue eyes"
SIA = "Sia, an adult woman in her twenties, long straight jet-black hair, gray eyes, small silver drop earrings"
MOA = "Moa, an adult woman in her twenties, long wavy ash-beige hair, white frilled headband, white ribbon over her LEFT ear (viewer's right), amber eyes"
DOC = "the Professor, an adult man in his thirties, spiky charcoal hair with a white streak at the front, very thick black eyebrows, teal rectangular glasses"
TEA = "the Art Teacher, an adult woman in her late thirties, chin-length dark navy bob, a small yellow pencil-shaped hairpin on the viewer's right, calm narrow eyes"
def P(c,*d,w=5): return [("path",q,c,w) for q in d]
def L(c,*p,w=3): return [("line",list(q),c,w) for q in p]
def dots(c,r,*p): return [("dot",q,c,r) for q in p]
def cir(cx,cy,r,c="T"): return P(c,f"M{cx-r},{cy} a{r},{r} 0 1,0 {2*r},0 a{r},{r} 0 1,0 {-2*r},0")
def ew(p): return max(x for x,_ in p)-min(x for x,_ in p)
def eh(p): return max(y for _,y in p)-min(y for _,y in p)
def face_o(cx,top,eye,hw,chin,cc=None):
    k=cx if cc is None else cc
    return P("out",f"M{cx},{top} C{cx-hw*.8:g},{top} {cx-hw-8},{eye-90} {cx-hw},{eye} C{cx-hw+3},{eye+(chin-eye)*.5:g} {k-hw*.6:g},{chin-28} {k},{chin} C{k+hw*.6:g},{chin-28} {cx+hw-3},{eye+(chin-eye)*.5:g} {cx+hw},{eye} C{cx+hw+8},{eye-90} {cx+hw*.8:g},{top} {cx},{top}Z",w=3)
FT="구조 분해 방식은 18편 포즈 구조도에서 이어졌습니다. 자리는 자동 추출이 아니라 그림을 보고 직접 짚었습니다."
APR=", wearing a black dress with a white frilled apron and a gray bow";HOOD=", wearing a lavender hoodie and a white lab coat";CARD=", wearing a camel cardigan over a white blouse with a plaid bow"
def wig(who,style,eyes): return who.split(", an adult")[0]+", an adult woman in her twenties; HAIRSTYLE CHANGE (a wig, ignore the hairstyle of the reference): "+style+"; "+eyes+" eyes"
META = dict(repo="drawing_lab_06", series="구조 먼저 그리기 연구실 06 · 표정 편", short="표정 편", h1="구조 분해 — 복잡한 표정에서 네 부품을 꺼낸다",
 desc="완성 그림 6장에서 눈썹, 눈, 입, 기호 네 부품을 꺼내 재고, 그 값을 문장으로 옮겨 다시 만듭니다.",
 lead="‘당황한 표정’이라고 쓰면 그림마다 다르게 나옵니다. 완성 그림을 네 부품으로 나누면 무엇을 적어야 할지 분명해집니다.",
 how="그림마다 완성 그림, 구조만, 겹쳐 보기를 나란히 놓았습니다. 빨간 선이 눈썹, 파란 도형이 눈, 주황이 입입니다. 노란 점은 땀, 자주색은 홍조 같은 기호입니다.",
 note="애니풍 표정의 값입니다. 부품의 자리는 앞머리에 가린 부분을 이어서 짐작했습니다.",
 key=[("con","눈썹"),("eye","눈"),("ten","입"),("sun","땀·시선"),("add","홍조"),("T","안경"),("RA","손"),("ln","얼굴 가운데와 눈 높이"),("out","얼굴 겉선")],
 guide_en="It is a facial expression map: red lines = eyebrows, blue shapes = eyes with filled blue irises, orange shape = mouth, golden dots = sweat drops, magenta hatching = blush, golden arrow = gaze direction, yellow = hand, teal = face center and eye level, gray = face outline.",foot=FT)
def br(a,b): return f"{abs(math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))):.0f}°"
def hx(*ps): return [("poly",p,"eye",.16) for p in ps]
A1=[(228,330),(253,305),(290,302),(308,318),(300,350),(253,349)];A2=[(383,332),(395,309),(426,302),(444,318),(426,349),(392,346)]
B1=[(226,275),(243,264),(270,264),(293,281),(275,297),(243,297)];B2=[(367,273),(378,250),(400,244),(434,250),(418,278),(385,286)]
D1=[(191,318),(212,306),(237,302),(236,318),(214,324)];D2=[(284,286),(301,272),(350,268),(331,288),(301,291)]
F1=[(208,222),(222,212),(236,222),(230,236),(212,234)];F2=[(275,228),(292,222),(318,235),(325,248),(305,252),(282,246)]
M3=[(220,405),(280,399),(303,423),(290,428),(223,428)];M5=[(276,322),(321,322),(316,343),(300,355),(284,346)];MB=[(303,356),(364,353),(354,367),(333,372),(311,367)]
s1=face_o(330,77,327,118,473,338)+L("ln",[(334,77),(338,480)],[(210,327),(460,327)])+hx(A1,A2)+dots("eye",13,(293,332),(422,332))+P("con","M242,282 Q290,282 325,264","M378,265 Q410,275 444,271",w=8)+P("ten","M306,424 q8,-12 16,0 q8,12 16,0 q8,-12 16,0 q8,12 17,-2",w=9)+P("add","M235,395 L262,350","M262,400 L292,350","M292,402 L322,350","M322,402 L352,350","M352,402 L382,350","M382,402 L412,350","M412,398 L436,355",w=3)+dots("sun",9,(268,408))
s2=face_o(325,45,270,108,413,338)+P("ln","M330,45 L338,413","M205,285 L445,252",w=3)+hx(B1,B2)+dots("eye",14,(264,281),(388,265))+P("con","M226,238 Q270,228 311,249","M359,241 Q390,218 434,218",w=8)+[("poly",MB,"ten",.3)]
s3=P("out","M255,60 C160,80 128,180 135,300 L160,385 L222,470 L250,479 L330,455 L385,380 L395,300 C400,160 350,60 255,60",w=3)+P("ln","M225,75 L212,345 L250,479","M125,300 L385,285",w=3)+[("poly",[(156,299),(166,281),(186,278),(203,296),(196,318),(172,321)],"eye",.16),("poly",[(265,292),(278,272),(305,267),(329,284),(318,308),(285,312)],"eye",.16)]+dots("eye",6,(190,301),(293,292))+P("con","M140,255 L192,215","M247,203 L350,240",w=14)+[("poly",M3,"ten",.3)]+P("T","M133,297 L140,338 L210,341 L212,300 M247,295 L252,330 L340,328 L345,280 M212,300 L247,295",w=5)+dots("sun",9,(177,381),(340,363))
s4=[("path","M255,102 C160,110 140,210 165,315 Q200,370 290,403 Q340,370 352,300 C375,190 340,100 255,102Z","out",3)]+P("ln","M240,102 L290,403","M175,326 L365,265",w=3)+hx(D1,D2)+dots("eye",11,(225,312),(317,281))+P("con","M196,275 L222,258","M259,242 Q300,245 330,238",w=8)+[("poly",[(270,366),(278,360),(290,362),(292,371),(281,375),(272,373)],"ten",.4)]
s5=face_o(300,81,268,108,382,298)+L("ln",[(300,81),(298,390)],[(190,268),(412,268)])+P("eye","M216,278 Q245,252 268,270","M324,270 Q352,246 388,270",w=9)+P("con","M219,224 Q240,210 259,211","M318,208 Q345,206 369,218",w=8)+[("poly",M5,"ten",.35)]+P("add","M222,300 L230,288","M232,302 L240,290","M242,303 L250,291","M340,303 L348,291","M350,302 L358,290","M360,300 L368,288",w=3)
s6=P("out","M206,166 L202,320 L206,341 L248,376 L335,358 L360,337 Q400,340 410,290 Q395,265 368,285 M206,166 C230,90 330,60 420,120 Q450,200 410,290",w=3)+hx(F1,F2)+dots("eye",9,(225,223),(295,237))+P("con","M210,198 L227,182 L247,200","M269,208 L332,201 L350,222",w=10)+P("ten","M220,313 Q245,316 262,327",w=6)+P("T","M188,211 L241,215 L230,258 L192,250 Z M265,223 L332,240 L321,278 L265,264 Z M241,225 L265,230 M332,245 L388,278",w=5)+P("RA","M115,544 L157,432 L157,376 L199,348 L251,365","M157,432 L205,405 L225,380",w=9)+dots("con",9,(228,354))+[("line",[(205,205),(130,120)],"sun",7,"",True)]
ITEMS=[
dict(id="shy",key="st06_shy",img="d2_2b",vb="120 40 340 510",name="창피한 하루 — 눈은 옆으로, 입은 물결",lead="마주 보지 못하는 눈과 떨리는 입이 함께 나옵니다.",**{"from":("02_love.html","2부")},
 s=s1,n=[("눈썹 기울기",br((242,282),(325,264))+" (안쪽이 높음)",""),("눈동자의 자리","오른쪽 끝으로 쏠림","보는 사람의 오른쪽입니다."),("입 너비 ÷ 눈 너비",f"{65/ew(A1):.1f}배",""),("기호","홍조, 땀 한 방울","")],
 pr=[("눈","눈동자를 한쪽 끝으로 보냅니다.","Eyes: wide, both irises shifted to the viewer's right corner, avoiding eye contact."),("입","물결처럼 떨립니다.","Mouth: a trembling wavy line, slightly open."),("기호","볼에서 코까지 붉은 빗금을 넣습니다.","Marks: strong blush with thin diagonal hatching across both cheeks and the nose, one sweat drop.")],
 fix=("홍조가 코까지 한 덩어리로 이어져 열이 난 것처럼도 보입니다.","The blush is strongest on the two cheeks and fades over the nose."),
 to="시아로 옮기기",who=SIA+APR,ref="sia_anime_base.png",why="홍조를 두 볼로 나누면 부끄러움으로 더 또렷하게 읽히는지 봅니다."),
dict(id="smirk",key="st06_smirk",img="d3_3a",vb="130 30 320 480",name="씩 웃는 시아 — 눈썹은 내려가고 입은 올라간다",lead="웃는 입에 화난 눈썹을 얹으면 자신만만한 얼굴이 됩니다.",**{"from":("03_trust.html","3부")},
 s=s2,n=[("눈썹 기울기",br((359,241),(425,218))+" (안쪽이 낮음)","화면 오른쪽 눈썹으로 쟀습니다."),("입 너비 ÷ 얼굴 너비",f"{ew(MB)/216:.2f}배",""),("고개 기울기",tilt((264,281),(388,265)),"")],
 pr=[("눈썹","안쪽을 내립니다.","Eyebrows: inner ends lowered, outer ends raised, confident."),("눈","곧게 앞을 봅니다.","Eyes: slightly narrowed, looking straight at the viewer."),("입","이를 보이며 한쪽을 더 올립니다.","Mouth: closed-teeth grin, the corner on the viewer's right raised a little higher.")],
 fix=("양쪽 입꼬리가 거의 같이 올라가 평범한 웃음에 가깝습니다.","The grin is clearly lopsided: one corner is much higher than the other."),
 to="하루로 옮기기",who=HARU+HOOD,ref="haru_anime_base.png",why="밝은 인물에게서도 얄미운 자신감이 나오는지 봅니다."),
dict(id="panic",key="st06_panic",img="m4_1a",vb="80 40 400 600",name="당황한 박사 — 콩알만 한 눈동자",lead="눈동자가 작아지고 눈썹이 안경 위로 치솟습니다.",**{"from":("04_unease.html","4부")},
 s=s3,n=[("눈동자 ÷ 눈 너비",f"{11/47:.2f}배","화면 왼쪽 눈으로 쟀습니다."),("눈썹 기울기",br((140,255),(192,215))+" (안쪽이 높음)",""),("입의 높이 ÷ 너비",f"{eh(M3)/ew(M3):.2f}배",""),("기호","땀 두 방울","")],
 pr=[("눈","흰자를 넓게, 눈동자를 점처럼 그립니다.","Eyes: round and wide, tiny pinpoint irises surrounded by white."),("눈썹","안쪽을 높이 올립니다.","Eyebrows: brows raised high above the eyes, inner ends up."),("입과 기호","네모나게 벌리고 땀을 흘립니다.","Mouth and marks: open trembling rectangular mouth, one sweat drop on each side of the face.")],
 fix=("땀이 볼 쪽에 있어 눈물처럼 보일 수 있습니다.","The sweat drops sit on the temples near the hairline, not on the cheeks."),
 to="모아로 옮기기",who=MOA+CARD,ref="moa_anime_base.png",why="눈이 큰 인물에서 작은 눈동자가 얼마나 강하게 보이는지 봅니다."),
dict(id="sleepy",key="st06_sleepy",img="d5_1b",vb="120 40 340 510",name="졸린 모아 — 눈꺼풀이 반을 덮는다",lead="고개가 기울고 눈꺼풀이 내려옵니다.",**{"from":("05_body.html","5부")},
 s=s4,n=[("눈 높이 ÷ 눈 너비",f"{eh(D2)/ew(D2):.2f}배","화면 오른쪽 눈으로 쟀습니다. 작을수록 감긴 눈입니다."),("고개 기울기",tilt((214,312),(317,281)),""),("입 너비 ÷ 눈 너비",f"{22/ew(D2):.2f}배","")],
 pr=[("눈","윗눈꺼풀이 눈동자의 반을 덮습니다.","Eyes: heavy flat upper eyelids covering the top half of the irises, unfocused gaze."),("고개","한쪽으로 툭 기울입니다.","Head: drooping to the viewer's left by about 15 degrees."),("입","조금 벌어져 있습니다.","Mouth: tiny, slightly open, relaxed jaw.")],
 fix=("화면 왼쪽 눈의 끝이 치켜 올라가 살짝 노려보는 듯합니다.","The outer corners of both eyes droop downward, no sharp angle."),
 to="하루로 옮기기",who=HARU+HOOD,ref="haru_anime_base.png",why="눈꼬리를 내리면 졸림만 남는지 봅니다."),
dict(id="beam",key="st06_beam",img="m7_2a",vb="120 40 340 510",name="활짝 웃는 모아 — 눈은 위로 볼록",lead="감은 눈이 위로 볼록하면 웃음, 아래로 볼록하면 잠든 얼굴로 읽힙니다.",**{"from":("07_ai_faces.html","7부")},
 s=s5,n=[("감은 눈의 휜 정도",f"너비의 {15/52:.2f}배","가운데가 양끝보다 올라간 높이입니다."),("입의 높이 ÷ 너비",f"{eh(M5)/ew(M5):.1f}배",""),("눈썹","둥글게 올라감","")],
 pr=[("눈","위로 볼록한 선으로 감습니다.","Eyes: happily closed, drawn as two upward arcs with short lashes at the outer corners."),("입","윗선은 곧고 아래는 둥급니다.","Mouth: open smile, flat upper edge and rounded lower edge."),("기호","볼에 옅은 빗금 세 줄입니다.","Marks: three short light pink hatch lines on each cheek.")],
 fix=("표정은 잘 맞습니다. 다른 인물로 옮겨 확인합니다.","The cheeks are gently raised, touching the lower line of the closed eyes."),
 to="시아로 옮기기",who=SIA+APR,ref="sia_anime_base.png",why="긴 눈매를 가진 인물에서도 위로 볼록한 선이 유지되는지 봅니다."),
dict(id="think",key="st06_think",img="d4_1a",vb="80 40 420 630",name="생각하는 박사 — 손이 턱에 닿을 때",lead="얼굴의 네 부품에 손과 시선이 더해집니다. 빨간 점은 손이 턱에 닿은 자리입니다.",**{"from":("04_unease.html","4부")},
 s=s6,n=[("시선","왼쪽 위","보는 사람 기준입니다."),("손이 닿은 자리","입 바로 아래 턱",""),("눈썹 높이","두 쪽이 다름","먼 쪽 눈썹이 더 꺾여 올라갑니다."),("입","다물고 한쪽으로 당김","")],
 pr=[("손","검지를 구부려 턱을 받칩니다.","Hand: right hand at the chin, bent index finger under the lower lip, thumb below the jaw."),("시선","먼 위쪽을 봅니다.","Gaze: both eyes looking up to the viewer's left, away from the viewer."),("얼굴","입을 다물고 한쪽 눈썹을 올립니다.","Face: closed mouth pulled slightly to one side, one eyebrow raised higher.")],
 fix=("시선은 위인데 고개는 거의 그대로라 눈만 움직인 것처럼 보입니다.","The head is tilted slightly upward in the same direction as the gaze."),
 to="하루로 옮기기",who=HARU+HOOD,ref="haru_anime_base.png",why="손과 턱이 떨어지거나 겹치지 않고 자연스럽게 닿는지 봅니다."),
]
FR = {}
for _i in ITEMS: _i["fr"] = FR.get(_i["id"], "Framing: close-up portrait, the head fills most of the picture, cropped at the upper chest; not a full-body picture.")
# 결과
for _i in ITEMS:
    if _i["id"] in ("panic", "think"): _i["g"] = [x for x in _i["s"] if not (x[0] == "path" and x[2] == "T")]  # 안경 없는 인물로 옮기므로 안경 선을 뺀다
RES = {
  'sleepy': ('B', '눈꺼풀이 눈동자의 위쪽을 덮고 바깥쪽 눈꼬리가 처져, 노려보는 느낌 없이 졸음만 남았습니다. 고개는 약 13도로 원래(17도)보다 조금 덜 기울었습니다. A는 요청문에 구도를 적지 않아 온몸이 나왔습니다. 구도 줄을 넣어 다시 만들고 있습니다.'),
  'beam': ('B', '감은 눈이 위로 볼록한 선을 지켰습니다. 휜 정도는 너비의 약 0.23배로 원래 값(0.29배)보다 조금 완만합니다. 볼의 빗금도 세 줄씩 나왔습니다. A는 요청문에 구도를 적지 않아 온몸이 나왔습니다. 구도 줄을 넣어 다시 만들고 있습니다.'),
}
for _i in ITEMS: _i["res"] = RES.get(_i["id"])
for _i in ITEMS:
    if _i["id"] in ['sleepy', 'beam']: _i["frb"] = False
FIT = {"sleepy":(102,403,290,68,553,312),"beam":(81,382,298,13,625,315)}
OLD = {"shy":("st06_shy_try1","시아에게 없던 안경이 생겼습니다. 구조도를 설명하는 문장에 ‘초록은 안경’이라고 적어 두었는데, 구조도에 안경이 없어도 AI가 그 낱말을 따라 그린 것입니다. 이 문장을 빼고 다시 만들고 있습니다."),"panic":("st06_panic_try1","박사의 안경 선을 구조도에 그대로 두었더니 모아가 초록 안경을 썼습니다. 다른 인물에게 옮길 때는 그 인물에게 없는 것을 구조도에서 지워야 합니다. 작은 눈동자와 치솟은 눈썹은 잘 옮겨졌습니다.")}
for _i in ITEMS: _i["fit"] = FIT.get(_i["id"]); _i["old"] = OLD.get(_i["id"])
META["found"] = ["지금까지 배운 것","구조도를 설명하는 낱말도 그림이 됩니다. ‘초록은 안경’이라고 적었더니 안경이 없는 인물에게도 안경이 생겼습니다. 설명에는 그 구조도에 실제로 그린 것만 적습니다.","다른 인물에게 옮길 때는 원래 인물의 소품을 구조도에서 지웁니다. 표정은 눈썹, 눈, 입만으로도 충분히 옮겨집니다.","한 문장에 한 번씩만 만들어 본 결과입니다. 다시 만들면 달라질 수 있습니다."]

# 보충 결과까지 넣은 정리
_T=' A는 요청문에 구도를 적지 않아 온몸이 나왔습니다. 구도 줄을 넣어 다시 만들고 있습니다.'
_N={'sleepy': ('=', '구도 줄을 더해 다시 만든 A도 눈꺼풀이 내려오고 고개가 기울어 비슷합니다.'), 'beam': ('=', '구도 줄을 더해 다시 만든 A도 같은 웃는 눈이 나왔습니다.')}
_F={'shy': ('=', '두 그림 모두 눈동자가 화면 오른쪽 끝으로 쏠리고 입이 떨립니다. 이번에는 안경이 생기지 않았습니다. 홍조를 두 볼로 나누라는 문장은 통하지 않아, 둘 다 코까지 붉습니다.'), 'smirk': ('=', '두 그림 모두 내려온 눈썹과 한쪽이 올라간 입으로 얄미운 자신감이 살아났습니다. B의 얼굴은 구조도보다 조금 작게 놓였지만 비율은 맞습니다.'), 'panic': ('B', 'B는 눈동자가 점처럼 작아지고 입의 물결이 더 크게 벌어져 당황한 정도가 셉니다. A도 같은 표정이지만 입이 작습니다. 두 그림 모두 안경 없이 나왔습니다.'), 'think': ('B', 'B는 구조도처럼 화면 왼쪽 위를 보고 손가락이 턱에 닿습니다. A는 반대쪽인 오른쪽 위를 봅니다. B의 눈썹에는 구조도의 빨간색이 조금 남았습니다.')}
for _i in ITEMS:
    if _i["id"] in _N: _i["res"]=(_N[_i["id"]][0], _i["res"][1].replace(_T," "+_N[_i["id"]][1]))
    if _i["id"] in _F: _i["res"]=_F[_i["id"]]
    if _i.get("old"): _i["old"]=(_i["old"][0], _i["old"][1].replace("다시 만들고 있습니다","다시 만든 것이 위의 그림입니다"))
META["found"]=['여섯 장을 견주어 보니', '표정 자체는 문장만으로도 잘 나왔습니다. 구조도는 시선의 방향과 눈동자의 크기를 정확히 맞출 때 도움이 되었습니다.', '구조도를 설명하는 낱말도 그림이 됩니다. ‘초록은 안경’이라고 적었더니 안경이 없는 인물에게도 안경이 생겼습니다. 그 말을 빼고 소품 선을 지우자 네 장 모두 고쳐졌습니다.', '홍조를 나누는 일은 두 방법 모두 실패했습니다. 이미 익숙한 기호의 모양은 한 문장으로 바꾸기 어렵습니다.', '한 문장에 한 번씩만 만들어 본 결과입니다. 다시 만들면 달라질 수 있습니다.']
_v={i["id"]:[float(x) for x in (i.get("vb") or "0 0 600 900").split()] for i in ITEMS}
for _i in ITEMS:
    if _i["id"] in ("shy","smirk"):
        x,y,w,h=_v[_i["id"]]; g1,g2,gx,b1,b2,bx=dict(shy=(252,381,190,216,316,187),smirk=(223,356,191,198,289,166))[_i["id"]]
        _i["fit"]=(y+g1/450*h,y+g2/450*h,x+gx/300*w,b1*2,b2*2,bx*2)  # 얼굴이 구조도보다 작게 나와 눈 높이와 턱을 맞춰 견준다
