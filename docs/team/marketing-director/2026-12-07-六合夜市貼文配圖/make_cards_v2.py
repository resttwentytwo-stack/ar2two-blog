# 排版程式 v2：六合夜市貼文配圖（IG 1080x1350 用地圖背景、FB 1200x630 用大廳照）
# 圖上的字全部是文章原話（見成果檔的出處行號）。不生圖、不抓網路圖。
# 地圖座標照 C:/myself/ar2two-blog/scripts/draw_area_map.py 的道路位置，用 Pillow 直接畫，不動原本 area-map.svg。
# 重跑：python -X utf8 make_cards_v2.py
from PIL import Image, ImageDraw, ImageFont, ImageOps
import os

PH = "C:/myself/ar2two-blog/src/assets/photos/"
OUT = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/") + "/"
BOLD = "C:/Windows/Fonts/msjhbd.ttc"
REG = "C:/Windows/Fonts/msjh.ttc"
BROWN = (38, 22, 12)
AMBER = (246, 199, 122)
WHITE = (255, 250, 242)
ACC = (194, 65, 12)       # 地圖路線橘（同 area-map 的 #c2410c）
TXT = (92, 80, 71)


def font(p, s):
    return ImageFont.truetype(p, s)


def shadow_text(d, xy, t, f, fill, sh=3):
    x, y = xy
    d.text((x + sh, y + sh), t, font=f, fill=(0, 0, 0, 170))
    d.text((x, y), t, font=f, fill=fill)


def width(t, f):
    return f.getlength(t)


# ---------- 地圖（座標與 draw_area_map.py 相同，裁切並放大） ----------
S = 1.8
OX, OY = 100, 45          # 裁切左上角（原圖座標）
MW, MH = 1080, 800        # 地圖輸出大小


def P(x, y):
    return ((x - OX) * S, (y - OY) * S)


def draw_map():
    X_ZILI, X_NANTAI, X_ZHONGSHAN = 110, 470, 660
    Y_LIUHE, Y_ZHONGZHENG, Y_43 = 70, 190, 300
    X_1NONG = 320
    im = Image.new("RGB", (MW, MH), (239, 233, 223))
    d = ImageDraw.Draw(im)
    ROAD, EDGE = (255, 255, 255), (217, 207, 194)

    def hroad(y, w, x1=-1000, x2=2000):
        a = P(x1, y - w / 2); b = P(x2, y + w / 2)
        d.rectangle([a, b], fill=ROAD, outline=EDGE, width=2)

    def vroad(x, w, y1=-1000, y2=2000):
        a = P(x - w / 2, y1); b = P(x + w / 2, y2)
        d.rectangle([a, b], fill=ROAD, outline=EDGE, width=2)

    hroad(Y_LIUHE, 30); hroad(Y_ZHONGZHENG, 40)
    vroad(X_ZILI, 34); vroad(X_NANTAI, 28); vroad(X_ZHONGSHAN, 44)
    hroad(Y_43, 22, X_ZILI, X_NANTAI)
    vroad(X_1NONG, 14, Y_43, 700)

    fr = font(BOLD, 28); fb = font(BOLD, 30)

    def ctext(x, y, t, f, fill=TXT):
        px, py = P(x, y)
        d.text((px, py), t, font=f, fill=fill, anchor="mm")

    ctext(250, Y_LIUHE, "六合二路", fr)
    ctext(250, Y_ZHONGZHENG, "中正四路", fb)
    ctext(215, Y_43, "南台路 43 巷", font(BOLD, 28))
    for i, ch in enumerate("南台路"):
        ctext(X_NANTAI, 360 + i * 22, ch, font(BOLD, 28))
    for i, ch in enumerate("中山一路"):
        ctext(X_ZHONGSHAN, 330 + i * 22, ch, font(BOLD, 28))
    for i, ch in enumerate("自立二路"):
        ctext(X_ZILI, 330 + i * 22, ch, font(BOLD, 28))

    # 阿爾兔兔位置（同 draw_area_map.py：ax, ay）
    ax, ay = X_1NONG + 56, Y_43 + 92
    # 2026-12-08 第二次修改：拿掉路線虛線（文章沒寫怎麼走，路線沒有出處），只留兩個點和時間標籤

    # 阿爾兔兔（橘色地標）
    cx, cy = P(ax, ay)
    d.ellipse([cx - 34, cy - 40, cx + 34, cy + 28], fill=ACC, outline=(255, 255, 255), width=5)
    d.polygon([(cx - 22, cy + 14), (cx + 22, cy + 14), (cx, cy + 52)], fill=ACC)
    d.ellipse([cx - 13, cy - 24, cx + 13, cy + 2], fill=(255, 255, 255))
    lf = font(BOLD, 28); lw = width("阿爾兔兔", lf)
    d.rounded_rectangle([cx - lw / 2 - 16, cy + 60, cx + lw / 2 + 16, cy + 104], radius=22,
                        fill=(255, 255, 255), outline=ACC, width=3)
    d.text((cx, cy + 82), "阿爾兔兔", font=lf, fill=ACC, anchor="mm")

    # 六合夜市（六合二路與中山一路口，文章第 16 行）
    sx, sy = P(X_ZHONGSHAN, Y_LIUHE)
    d.ellipse([sx - 30, sy - 30, sx + 30, sy + 30], fill=(154, 52, 18), outline=(255, 255, 255), width=5)
    d.text((sx, sy), "夜", font=font(BOLD, 34), fill=(255, 255, 255), anchor="mm")
    nf = font(BOLD, 30); nw = width("六合夜市", nf)
    d.rounded_rectangle([sx - nw - 30, sy + 40, sx + 10, sy + 88], radius=24,
                        fill=(255, 255, 255), outline=(154, 52, 18), width=3)
    d.text((sx - nw / 2 - 10, sy + 64), "六合夜市", font=nf, fill=(154, 52, 18), anchor="mm")

    # 兩點中間的時間標籤（文章第 84 行）
    mx = (cx + sx) / 2; my = (cy + sy) / 2
    tf = font(BOLD, 34); tt = "步行約 4 分鐘"; tw = width(tt, tf)
    d.rounded_rectangle([mx - tw / 2 - 24, my - 28, mx + tw / 2 + 24, my + 28], radius=28, fill=ACC)
    d.text((mx, my), tt, font=tf, fill=(255, 255, 255), anchor="mm")
    d.text((MW - 24, MH - 78), "示意圖，非實際比例", font=font(REG, 28), fill=(110, 98, 88), anchor="rm")
    return im


# ---------- IG 1080x1350 ----------
ig = Image.new("RGB", (1080, 1350), BROWN)
ig.paste(draw_map(), (0, 0))
ov = Image.new("RGBA", ig.size, (0, 0, 0, 0))
od = ImageDraw.Draw(ov)
for y in range(MH - 60, MH):          # 地圖底邊淡出到深咖啡
    od.line([(0, y), (1080, y)], fill=BROWN + (int(255 * (y - (MH - 60)) / 60),))
ig = Image.alpha_composite(ig.convert("RGBA"), ov)
d = ImageDraw.Draw(ig)
M = 70
f1 = font(BOLD, 58); f2 = font(BOLD, 46); f3 = font(REG, 40)
t1 = "住在阿爾兔兔，吃完宵夜走回來"        # 第 82 行標題
t2 = "阿爾兔兔民宿到六合夜市步行約 4 分鐘"   # 第 84 行
t3 = "從夜市買宵夜回來，可以圍著長桌一起吃"  # 第 90 行
for t, f in ((t1, f1), (t2, f2), (t3, f3)):
    assert width(t, f) <= 1080 - 2 * M, (t, width(t, f))
d.text((M, 830), t1, font=f1, fill=WHITE)
d.text((M, 920), t2, font=f2, fill=AMBER)
d.line([(M, 1000), (M + 120, 1000)], fill=AMBER, width=5)
d.text((M, 1025), t3, font=f3, fill=WHITE)
# 導購：查看空房與訂房資訊 + ar2two.com（網站設定第 55 行）
cf = font(BOLD, 48); cu = font(BOLD, 44)
ct = "查看空房與訂房資訊"
cw = width(ct, cf)
d.rounded_rectangle([M, 1130, M + cw + 80, 1230], radius=50, fill=AMBER)
d.text((M + 40 + cw / 2, 1180), ct, font=cf, fill=BROWN, anchor="mm")
d.text((M, 1275), "ar2two.com", font=cu, fill=WHITE)
ig.convert("RGB").save(OUT + "IG-1080x1350-六合夜市貼文配圖-v2.png")

# ---------- FB 1200x630（維持大廳照） ----------
W, H = 1200, 630
fb = Image.new("RGB", (W, H), BROWN)
lob = Image.open(PH + "高雄包棟民宿10人-阿爾兔兔-大廳外向內.jpg").convert("RGB")
pw = 640
lob = ImageOps.fit(lob, (pw, H), Image.LANCZOS, centering=(0.45, 0.6))
fb.paste(lob, (W - pw, 0))
d = ImageDraw.Draw(fb)
d.rectangle([W - pw - 6, 0, W - pw, H], fill=AMBER)
X = 50
g1 = font(BOLD, 56); g2 = font(REG, 34); g3 = font(BOLD, 36); g4 = font(BOLD, 40)
lines = [("買完宵夜，", g1, WHITE, 50), ("可以在大廳長桌吃", g1, AMBER, 125),      # 第 88 行標題
         ("阿爾兔兔民宿到六合夜市", g2, WHITE, 245), ("步行約 4 分鐘", g2, WHITE, 292)]   # 第 84 行
for t, f, c, y in lines:
    assert width(t, f) <= W - pw - 6 - X - 20, (t, width(t, f))
    d.text((X, y), t, font=f, fill=c)
d.line([(X, 215), (X + 100, 215)], fill=AMBER, width=5)
ct = "查看空房與訂房資訊"; cw = width(ct, g3)
assert cw + 60 <= W - pw - 6 - X - 20
d.rounded_rectangle([X, 400, X + cw + 56, 470], radius=35, fill=AMBER)
d.text((X + 28 + cw / 2, 435), ct, font=g3, fill=BROWN, anchor="mm")
d.text((X, 500), "ar2two.com", font=g4, fill=WHITE)
fb.save(OUT + "FB-1200x630-六合夜市貼文配圖-v2.png")

for n in ("IG-1080x1350-六合夜市貼文配圖-v2.png", "FB-1200x630-六合夜市貼文配圖-v2.png"):
    print(n, Image.open(OUT + n).size)
