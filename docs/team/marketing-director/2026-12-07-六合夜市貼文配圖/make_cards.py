# 排版程式：六合夜市貼文配圖草稿（IG 1080x1350、FB 1200x630）
# 只用文章已用過的 4 張照片，不生圖。重跑：python -X utf8 make_cards.py
from PIL import Image, ImageDraw, ImageFont, ImageOps
import os
PH = "C:/myself/ar2two-blog/src/assets/photos/"
OUT = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/") + "/"
BOLD = "C:/Windows/Fonts/msjhbd.ttc"
REG = "C:/Windows/Fonts/msjh.ttc"
BROWN = (38, 22, 12)
AMBER = (246, 199, 122)
WHITE = (255, 250, 242)

def font(p, s): return ImageFont.truetype(p, s)

def shadow_text(d, xy, t, f, fill, sh=3):
    x, y = xy
    d.text((x + sh, y + sh), t, font=f, fill=(0, 0, 0, 170))
    d.text((x, y), t, font=f, fill=fill)

# ---------- IG 1080x1350 ----------
im = Image.open(PH + "民宿大門-夜晚亮燈-阿爾兔兔-1x1.jpg").convert("RGB")
im = im.resize((1350, 1350), Image.LANCZOS)
im = im.crop((270, 0, 1350, 1350))  # 取右側，保留木門與窗
ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
od = ImageDraw.Draw(ov)
for y in range(560, 1350):  # 底部漸層，讓字清楚
    a = int(235 * min(1, (y - 560) / 420))
    od.line([(0, y), (1080, y)], fill=BROWN + (a,))
im = Image.alpha_composite(im.convert("RGBA"), ov)
d = ImageDraw.Draw(im)
M = 80
shadow_text(d, (M, 790), "吃完六合夜市", font(BOLD, 96), WHITE)
shadow_text(d, (M, 905), "走路約 4 分鐘就回到阿爾兔兔", font(BOLD, 56), AMBER)
d.line([(M, 1010), (M + 120, 1010)], fill=AMBER, width=5)
shadow_text(d, (M, 1040), "美麗島站 11 號出口出來，步行約 2 分鐘到夜市", font(REG, 38), WHITE, 2)
shadow_text(d, (M, 1105), "買完宵夜，大廳長桌一起吃", font(REG, 38), WHITE, 2)
shadow_text(d, (M, 1245), "阿爾兔兔民宿", font(BOLD, 40), AMBER, 2)
im.convert("RGB").save(OUT + "IG-1080x1350-六合夜市貼文配圖.png")

# ---------- FB 1200x630 ----------
W, H = 1200, 630
fb = Image.new("RGB", (W, H), BROWN)
lob = Image.open(PH + "高雄包棟民宿10人-阿爾兔兔-大廳外向內.jpg").convert("RGB")
pw = 640
lob = ImageOps.fit(lob, (pw, H), Image.LANCZOS, centering=(0.45, 0.6))
fb.paste(lob, (W - pw, 0))
d = ImageDraw.Draw(fb)
d.rectangle([W - pw - 6, 0, W - pw, H], fill=AMBER)
X = 56
d.text((X, 120), "夜市宵夜買回來", font=font(BOLD, 62), fill=WHITE)
d.text((X, 205), "大廳長桌一起吃", font=font(BOLD, 62), fill=AMBER)
d.line([(X, 305), (X + 100, 305)], fill=AMBER, width=5)
d.text((X, 335), "阿爾兔兔到六合夜市", font=font(REG, 36), fill=WHITE)
d.text((X, 387), "步行約 4 分鐘", font=font(REG, 36), fill=WHITE)
d.text((X, 540), "阿爾兔兔民宿", font=font(BOLD, 34), fill=AMBER)
fb.save(OUT + "FB-1200x630-六合夜市貼文配圖.png")
for n in ("IG-1080x1350-六合夜市貼文配圖.png", "FB-1200x630-六合夜市貼文配圖.png"):
    print(n, Image.open(OUT + n).size)
