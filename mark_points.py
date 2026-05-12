from PIL import Image, ImageDraw, ImageFont

src = r'c:\Users\Hanyu_Liao\projects\眼睛保養\682661.jpg'
dst = r'c:\Users\Hanyu_Liao\projects\眼睛保養\682665.jpg'

im = Image.open(src).convert('RGB')
W, H = im.size

# Color categories by effect
RED    = (220, 30, 30)     # 改善血液循環 / 眼壓
BLUE   = (30, 90, 220)     # 舒緩疲勞 / 釋放壓力
GREEN  = (20, 150, 60)     # 放鬆眉骨肌肉
PURPLE = (155, 50, 180)    # 眼袋 / 黑眼圈
ORANGE = (240, 130, 20)    # 全身氣血 (合谷在手部，不在臉部圖中)

# Bounding boxes for each acupoint label on the original diagram
# (x1, y1, x2, y2, color)
labels = [
    (217, 164, 253, 184, BLUE),    # 攢竹 (horizontal, 2 chars)
    (255, 164, 291, 184, GREEN),   # 魚腰 / 鱼腰 (horizontal)
    (310, 154, 326, 198, BLUE),    # 絲竹空 / 丝竹空 (vertical: 丝/竹/空)
    (331, 198, 366, 214, BLUE),    # 太陽 / 太阳 (horizontal)
    (203, 225, 246, 245, RED),     # 睛明 (horizontal)
    (307, 235, 355, 254, RED),     # 瞳子髎 (horizontal, 3 chars)
    (266, 265, 297, 283, PURPLE),  # 四白 (horizontal)
]

px = im.load()
for x1, y1, x2, y2, color in labels:
    for y in range(y1, y2):
        for x in range(x1, x2):
            r, g, b = px[x, y]
            # Treat dark pixels (text) as targets to recolor
            if r + g + b < 240:
                # preserve relative darkness so anti-aliased edges stay smooth
                k = (r + g + b) / 765.0  # 0 = black, 1 = white
                nr = int(color[0] + (255 - color[0]) * k)
                ng = int(color[1] + (255 - color[1]) * k)
                nb = int(color[2] + (255 - color[2]) * k)
                px[x, y] = (nr, ng, nb)

# Legend on the right
LEG_W = 280
canvas = Image.new('RGB', (W + LEG_W, H), 'white')
canvas.paste(im, (0, 0))
draw = ImageDraw.Draw(canvas)

try:
    font_big = ImageFont.truetype('C:/Windows/Fonts/msyh.ttc', 18)
    font_md  = ImageFont.truetype('C:/Windows/Fonts/msyh.ttc', 14)
    font_sm  = ImageFont.truetype('C:/Windows/Fonts/msyh.ttc', 12)
except Exception:
    font_big = ImageFont.truetype('C:/Windows/Fonts/simsun.ttc', 18)
    font_md  = ImageFont.truetype('C:/Windows/Fonts/simsun.ttc', 14)
    font_sm  = ImageFont.truetype('C:/Windows/Fonts/simsun.ttc', 12)

lx0 = W + 12
ly = 18
draw.text((lx0, ly), '眼睛保養穴位（依功效配色）', fill='black', font=font_big)
ly += 34

legend = [
    (RED,    '紅色 ─ 改善血液循環 / 眼壓',  ['睛明：預防青光眼、改善眼壓', '瞳子髎：改善眼周血液循環']),
    (BLUE,   '藍色 ─ 舒緩疲勞 / 釋放壓力',  ['攢竹：頭痛、眼睛脹痛、代謝廢物', '絲竹空：眼尾痠痛、太陽穴壓力', '太陽：頭部與眼部壓力']),
    (GREEN,  '綠色 ─ 放鬆眉骨肌肉',         ['魚腰：用眼過度、皺眉緊繃']),
    (PURPLE, '紫色 ─ 美容 / 眼下循環',      ['四白：消除眼袋、黑眼圈']),
    (ORANGE, '橘色 ─ 全身氣血（手部穴）',   ['合谷：虎口處，疏通全身氣血（非臉部）']),
]

for color, title, items in legend:
    draw.ellipse((lx0, ly+3, lx0+14, ly+17), fill=color, outline=color)
    draw.text((lx0 + 22, ly), title, fill=color, font=font_md)
    ly += 22
    for it in items:
        draw.text((lx0 + 24, ly), '• ' + it, fill='black', font=font_sm)
        ly += 18
    ly += 6

canvas.save(dst, 'JPEG', quality=92)
print('Saved:', dst, canvas.size)
