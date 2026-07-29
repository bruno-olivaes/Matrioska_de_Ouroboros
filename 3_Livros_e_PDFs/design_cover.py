import urllib.request
import os
from PIL import Image, ImageDraw, ImageFont

# Baixar fonte Cinzel do Google Fonts (Elegante, Serifada, estilo Livro)
font_url = "https://github.com/google/fonts/raw/main/ofl/cinzel/Cinzel-Bold.ttf"
font_path = "Cinzel-Bold.ttf"
if not os.path.exists(font_path):
    urllib.request.urlretrieve(font_url, font_path)

author_font_url = "https://github.com/google/fonts/raw/main/ofl/montserrat/Montserrat-Light.ttf"
author_font_path = "Montserrat-Light.ttf"
if not os.path.exists(author_font_path):
    urllib.request.urlretrieve(author_font_url, author_font_path)

image_path = r"C:\Users\bruno\.gemini\antigravity-ide\brain\a562690c-227f-40a5-9299-60e1ede3ce22\capa_matrioska_ouroboros_1784850940290.png"
output_path = "capa_editorial.png"

img = Image.open(image_path).convert("RGBA")
width, height = img.size

# Gradiente Suave para Leitura (Mais escuro nas bordas, limpo no centro)
overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
draw_over = ImageDraw.Draw(overlay)
for y in range(int(height * 0.4)):
    alpha = int(230 * (1 - (y / (height * 0.4))))
    draw_over.rectangle([0, y, width, y+1], fill=(5, 5, 10, alpha))

for y in range(int(height * 0.7), height):
    alpha = int(255 * ((y - height * 0.7) / (height * 0.3)))
    draw_over.rectangle([0, y, width, y+1], fill=(5, 5, 10, alpha))

img = Image.alpha_composite(img, overlay)
draw = ImageDraw.Draw(img)

# Fontes Gigantescas e Editoriais
font_title = ImageFont.truetype(font_path, int(height * 0.10))
font_subtitle = ImageFont.truetype(author_font_path, int(height * 0.035))
font_author = ImageFont.truetype(author_font_path, int(height * 0.05))

title1 = "A MATRIOSKA"
title2 = "DE OUROBOROS"
subtitle = "O CÓDIGO OCULTO DA REALIDADE"
author = "BRUNO LUÇARDO OLIVAES"

def draw_centered_text(text, font, y_pos, color="white"):
    bbox = draw.textbbox((0, 0), text, font=font)
    w = bbox[2] - bbox[0]
    x = (width - w) / 2
    # Shadow
    draw.text((x + 4, y_pos + 4), text, font=font, fill="black")
    # Text
    draw.text((x, y_pos), text, font=font, fill=color)
    return bbox[3] - bbox[1]

# Layout Editorial
y_cursor = height * 0.08
h1 = draw_centered_text(title1, font_title, y_cursor)
y_cursor += h1 + (height * 0.01)
h2 = draw_centered_text(title2, font_title, y_cursor)
y_cursor += h2 + (height * 0.02)
draw_centered_text(subtitle, font_subtitle, y_cursor, color="#d4af37") # Gold color

# Author at bottom
h_auth = draw.textbbox((0, 0), author, font=font_author)
h_a = h_auth[3] - h_auth[1]
draw_centered_text(author, font_author, height * 0.85, color="#e0e0e0")

img.convert("RGB").save(output_path)
print("Capa Editorial gerada com Cinzel e Montserrat!")
