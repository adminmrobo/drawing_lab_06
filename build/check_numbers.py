# -*- coding: utf-8 -*-
"""본문 '숫자로 한 번 해 보기'·퀴즈 숫자와 평가 점수 검산. python3 build/check_numbers.py"""
import sys, os, re
sys.path.insert(0, os.path.dirname(__file__))
from content_a import P1, P2, P3
from content_b import P4, P5, P6
from content_c import P7, P8
from content_make import MAKE
from content_drill import DRILL
ok = True
def chk(name, got, want, tol=0.01):
    global ok
    good = abs(got - want) <= tol
    ok &= good
    print(("OK " if good else "XX "), name, round(got, 4), "기대", want)
# 1부 — 실험 얼굴의 기본 감정 값(js_face.js EMO6)과 같은 숫자
SURPRISE_BIN, JOY_BIN, JOY_MC, SUR_MC = 0.9, 0.2, 0.9, 0.0
SAD = (0.85, -0.5); ANGER = (-0.9, 0.45); SERIOUS = (-0.45, 0.2)
chk("1-1 27", 3 * 3 * 3, 27); chk("1-1 54", 27 * 2, 54); chk("1-1 36(퀴즈)", 3 * 4 * 3, 36)
chk("1-2 반반 눈썹", 0.5 * SURPRISE_BIN + 0.5 * JOY_BIN, 0.55); chk("1-2 0.8", 0.8 * SURPRISE_BIN + 0.2 * JOY_BIN, 0.76); chk("1-2 입꼬리", 0.5 * SUR_MC + 0.5 * JOY_MC, 0.45); chk("1-2 퀴즈", 0.3 * 1.0 + 0.7 * 0.0, 0.3)
chk("1-3 슬픔", SAD[0] - SAD[1], 1.35); chk("1-3 분노", ANGER[0] - ANGER[1], -1.35); chk("1-3 진지", SERIOUS[0] - SERIOUS[1], -0.65); chk("1-3 퀴즈", 0.6 - (-0.2), 0.8)
# 2부
chk("2-3 빗금 5", 5 * 0.6, 3); chk("2-3 빗금 10", 10 * 0.6, 6); chk("2-3 넓이 4", 0.2 + 0.05 * 4, 0.4); chk("2-3 넓이 10", 0.2 + 0.05 * 10, 0.7); chk("2-3 시선 10", 0.08 * 10, 0.8)
# 3부
chk("3-2 0.3", (10 - 7) / 10, 0.3); chk("3-2 0.5", (10 - 5) / 10, 0.5); chk("3-2 12/8.4", (12 - 8.4) / 12, 0.3); chk("3-2 퀴즈", (12 - 9) / 12, 0.25)
# 4부
chk("4-2 1.5", (1.5 - 1.0) / 1.0, 0.5); chk("4-2 1.3", (1.3 - 1.0) / 1.0, 0.3); chk("4-2 퀴즈", (1.8 - 1.2) / 1.2, 0.5)
# 5부
chk("5-1 0.4", (10 - 6) / 10, 0.4); chk("5-1 0.7", (10 - 3) / 10, 0.7); chk("5-1 0.2", (10 - 8) / 10, 0.2); chk("5-1 퀴즈", (12 - 4) / 12, 0.67, 0.005)
# 6부
chk("6-1 20", 40 * 0.5, 20); chk("6-1 30", 60 * 0.5, 30); chk("6-1 퀴즈", 30 * 0.5, 15)
chk("6-3 0.6", 6 / 10, 0.6); chk("6-3 0.4", 4 / 10, 0.4); chk("6-3 퀴즈", 4 / 10, 0.4)
# 7부
chk("7-2 0.9^12", 0.9 ** 12, 0.28, 0.005); chk("7-2 0.97^12", 0.97 ** 12, 0.69, 0.005); chk("7-2 0.99^12", 0.99 ** 12, 0.89, 0.005); chk("7-2 퀴즈", 0.9 * 0.9, 0.81)
chk("7-4 1.25", 1 / 0.8, 1.25); chk("7-4 15", 12 / 0.8, 15); chk("7-4 0.8^12", 0.8 ** 12, 0.069, 0.0005); chk("7-4 14.5", 1 / 0.8 ** 12, 14.5, 0.06); chk("7-4 174장", 12 / 0.8 ** 12, 174, 1); chk("7-4 퀴즈", 1 / 0.5, 2)
# 평가 점수 합계가 박사의 말과 같은가
for P in (P1, P2, P3, P4, P5, P6, P7, P8):
    J = P["judge"]; sa, sb = sum(J["a"][1]), sum(J["b"][1]); txt = J["result"][0][2]
    good = f"초파리 {sb} : 주판봇 {sa}" in txt; ok &= good
    print(("OK " if good else "XX "), P["no"], "부 평가", sb, ":", sa, txt[:24])
# 부마다 직접 만들기 3개, 연습 과제 3개(1~7부)
for no in range(1, 8):
    good = len(MAKE[no]) == 3 and len(DRILL[no]) == 3; ok &= good
    print(("OK " if good else "XX "), no, "부 직접 만들기", len(MAKE[no]), "· 연습 과제", len(DRILL[no]))
# 퀴즈 정답 번호가 보기 안에 있는가
for P in (P1, P2, P3, P4, P5, P6, P7, P8):
    for s in P["steps"]:
        q = s["quiz"]; good = 0 <= q[2] < len(q[1]); ok &= good
        if not good: print("XX 퀴즈 정답 번호", P["no"], s["id"])
print("전체 통과" if ok else "검산 실패"); sys.exit(0 if ok else 1)
