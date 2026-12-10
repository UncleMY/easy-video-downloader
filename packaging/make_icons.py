"""產生程式圖示 / Generate the app icons (icon.png, icon.ico, icon.icns)."""
import os
from PIL import Image, ImageDraw
S = 1024
D = os.path.dirname(os.path.abspath(__file__))
im = Image.new('RGBA', (S, S), (0, 0, 0, 0))
# 圓角方形，漸變粉紅色 / rounded square with a pink gradient
grad = Image.new('RGBA', (S, S))
g = ImageDraw.Draw(grad)
for y in range(S):
    t = y / S
    g.line([(0, y), (S, y)], fill=(int(255 - 20 * t), int(70 - 40 * t), int(110 - 40 * t), 255))
mask = Image.new('L', (S, S), 0)
m = 100
ImageDraw.Draw(mask).rounded_rectangle([m, m, S - m, S - m], radius=185, fill=255)
im.paste(grad, (0, 0), mask)
d = ImageDraw.Draw(im)
w = (255, 255, 255, 255)
# 向下箭咀 / down arrow
cx = S // 2
d.rounded_rectangle([cx - 62, 250, cx + 62, 560], radius=30, fill=w)
d.polygon([(cx - 205, 500), (cx + 205, 500), (cx, 715)], fill=w)
# 底線 / tray line
d.rounded_rectangle([cx - 235, 760, cx + 235, 830], radius=35, fill=w)
im.save(os.path.join(D, 'icon.png'))
im.resize((256, 256), Image.LANCZOS).save(os.path.join(D, 'icon-256.png'))
im.save(os.path.join(D, 'icon.ico'), sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
im.save(os.path.join(D, 'icon.icns'))
print('ok')
