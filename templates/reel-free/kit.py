"""reel-free 작업 폴더 준비.

python3 kit.py            → project/ 를 새로 만든다 (글꼴, gsap, hyperframes.json, 슬라임 표정 15장)
python3 kit.py --example  → 위와 같고, example/index.html 을 project/index.html 로 복사해 둔다(구조 참고용)
python3 kit.py --motions  → 위와 같고, motions/demo.html(모션 부품 23개 시연)을 project/index.html 로 복사한다
python3 kit.py --ui-motions → 위와 같고, motions/demo-ui.html(UI 카드 모션 12개 시연, 레퍼런스 6)을 project/index.html 로 복사한다
모션 부품(motions/motions.js, motions.css)은 늘 project/ 에 함께 복사된다.

project/slime/<표정>.png 는 256x224 픽셀 그림이다. 화면에서는 image-rendering:pixelated 로 키워 쓴다.
슬라임 그림 자체는 ../reel/make_reel.py 에서만 가져온다. 다른 곳에서 새로 그리지 않는다.
"""
import os, sys, shutil, json

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "reel"))
import make_reel as M
from PIL import Image

PROJ = os.path.join(HERE, "project")
shutil.rmtree(PROJ, ignore_errors=True)
os.makedirs(os.path.join(PROJ, "fonts"))
os.makedirs(os.path.join(PROJ, "slime"))

for f in os.listdir(os.path.join(HERE, "..", "reel-long", "fonts")):
    shutil.copy(os.path.join(HERE, "..", "reel-long", "fonts", f), os.path.join(PROJ, "fonts", f))
gsap = os.path.join(HERE, "node_modules", "gsap", "dist", "gsap.min.js")
if not os.path.exists(gsap):
    # 2027-01-02: npm 설치가 막힌 곳에서도 쓰게 저장소에 넣어 둔 사본(vendor/gsap.min.js, GSAP 3.13.0, GSAP Standard License)
    gsap = os.path.join(HERE, "vendor", "gsap.min.js")
if not os.path.exists(gsap):
    raise SystemExit("gsap 이 없습니다: npm ci 를 실행하거나 vendor/gsap.min.js 를 확인하세요")
shutil.copy(gsap, PROJ)
shutil.copy(os.path.join(HERE, "..", "reel-hf", "hyperframes.json"), PROJ)

for m in M.MOODS:
    M.slime_sprite(False, m).resize((256, 224), Image.NEAREST).save(os.path.join(PROJ, "slime", m + ".png"))
# 슬라임 소품 10개(2026-12-08): project/props/<소품>.png
os.makedirs(os.path.join(PROJ, "props"), exist_ok=True)
for f in os.listdir(os.path.join(HERE, "..", "props")):
    if f.endswith(".png"):
        shutil.copy(os.path.join(HERE, "..", "props", f), os.path.join(PROJ, "props", f))

for f in ("motions.js", "motions.css"):
    shutil.copy(os.path.join(HERE, "motions", f), os.path.join(PROJ, f))

if "--motions" in sys.argv:
    shutil.copy(os.path.join(HERE, "motions", "demo.html"), os.path.join(PROJ, "index.html"))

if "--ui-motions" in sys.argv:
    shutil.copy(os.path.join(HERE, "motions", "demo-ui.html"), os.path.join(PROJ, "index.html"))

if "--example" in sys.argv:
    shutil.copy(os.path.join(HERE, "example", "index.html"), os.path.join(PROJ, "index.html"))

print("project/ 준비됨. 표정:", ", ".join(M.MOODS))
