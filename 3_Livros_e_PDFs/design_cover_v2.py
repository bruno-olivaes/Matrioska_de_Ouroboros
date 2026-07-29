import os
from PIL import Image, ImageDraw, ImageFont

image_path = r"C:\Users\bruno\.gemini\antigravity-ide\brain\a562690c-227f-40a5-9299-60e1ede3ce22\capa_matrioska_ouroboros_1784850940290.png"
output_path = "capa_editorial.png"

img = Image.open(image_path).convert("RGBA")
width, height = img.size

# Dark gradient for readability
overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
draw_over = ImageDraw.Draw(overlay)
for y in range(int(height * 0.45)):
    alpha = int(240 * (1 - (y / (height * 0.45))))
    draw_over.rectangle([0, y, width, y+1], fill=(5, 5, 10, alpha))

for y in range(int(height * 0.65), height):
    alpha = int(255 * ((y - height * 0.65) / (height * 0.35)))
    draw_over.rectangle([0, y, width, y+1], fill=(5, 5, 10, alpha))

img = Image.alpha_composite(img, overlay)
draw = ImageDraw.Draw(img)

# Fallback to guaranteed elegant Windows fonts
try:
    font_title = ImageFont.truetype("C:/Windows/Fonts/georgiab.ttf", int(height * 0.10))
    font_subtitle = ImageFont.truetype("C:/Windows/Fonts/georgia.ttf", int(height * 0.035))
    font_author = ImageFont.truetype("C:/Windows/Fonts/trebuc.ttf", int(height * 0.05))
except:
    try:
        font_title = ImageFont.truetype("timesbd.ttf", int(height * 0.10))
        font_subtitle = ImageFont.truetype("times.ttf", int(height * 0.035))
        font_author = ImageFont.truetype("arial.ttf", int(height * 0.05))
    except:
        font_title = ImageFont.load_default()
        font_subtitle = ImageFont.load_default()
        font_author = ImageFont.load_default()

title1 = "A MATRIOSKA"
title2 = "DE OUROBOROS"
subtitle = "O CÓDIGO OCULTO DA REALIDADE"
author = "BRUNO LUÇARDO OLIVAES"

def draw_centered_text(text, font, y_pos, color="white", shadow=True):
    bbox = draw.textbbox((0, 0), text, font=font)
    w = bbox[2] - bbox[0]
    x = (width - w) / 2
    if shadow:
        draw.text((x + 4, y_pos + 4), text, font=font, fill="black")
    draw.text((x, y_pos), text, font=font, fill=color)
    return bbox[3] - bbox[1]

# Title
y_cursor = height * 0.08
h1 = draw_centered_text(title1, font_title, y_cursor)
y_cursor += h1 + (height * 0.01)
h2 = draw_centered_text(title2, font_title, y_cursor)
y_cursor += h2 + (height * 0.03)

# Subtitle
draw_centered_text(subtitle, font_subtitle, y_cursor, color="#d4af37", shadow=True)

# Author
draw_centered_text(author, font_author, height * 0.88, color="#e0e0e0", shadow=True)

img.convert("RGB").save(output_path)
print("Capa Editorial salva com fontes locais!")
