import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import img2pdf

# Caminho da imagem original sem texto
image_path = r"C:\Users\bruno\.gemini\antigravity-ide\brain\a562690c-227f-40a5-9299-60e1ede3ce22\capa_matrioska_ouroboros_1784850940290.png"
output_pdf = "capa_a5.pdf"
output_png = "capa_a5_preview.png"

# Tamanho A5 em pixels a 300 DPI (aproximadamente)
# 1748 x 2480 (proporção 1:1.414)
TARGET_W = 1748
TARGET_H = 2480

try:
    img = Image.open(image_path).convert("RGBA")
except Exception as e:
    print("Erro ao carregar a imagem original:", e)
    exit(1)

# Cortar/Redimensionar a imagem para caber no A5 (Crop to fill)
img_ratio = img.width / img.height
target_ratio = TARGET_W / TARGET_H

if img_ratio > target_ratio:
    # Imagem é mais larga que o A5, cortar os lados
    new_w = int(target_ratio * img.height)
    offset = (img.width - new_w) // 2
    img = img.crop((offset, 0, offset + new_w, img.height))
else:
    # Imagem é mais alta que o A5, cortar cima/baixo
    new_h = int(img.width / target_ratio)
    offset = (img.height - new_h) // 2
    img = img.crop((0, offset, img.width, offset + new_h))

# Redimensionar para o tamanho exato do A5
img = img.resize((TARGET_W, TARGET_H), Image.LANCZOS)

# Criar a camada de sombra (Gradiente) para destacar o texto
shadow = Image.new('RGBA', (TARGET_W, TARGET_H), (0,0,0,0))
draw = ImageDraw.Draw(shadow)

# Gradiente escuro no topo e na base
for y in range(TARGET_H):
    alpha_top = max(0, int(220 - (y / (TARGET_H * 0.3)) * 220))
    alpha_bottom = max(0, int(((y - TARGET_H * 0.7) / (TARGET_H * 0.3)) * 255))
    alpha = max(alpha_top, alpha_bottom)
    draw.line([(0, y), (TARGET_W, y)], fill=(0, 0, 0, alpha))

img = Image.alpha_composite(img, shadow)

# Tipografia
draw = ImageDraw.Draw(img)

# Tentar carregar fontes elegantes
try:
    font_title = ImageFont.truetype("georgiab.ttf", 140)
    font_sub = ImageFont.truetype("georgiab.ttf", 55)
    font_author = ImageFont.truetype("georgia.ttf", 50)
except:
    font_title = ImageFont.load_default()
    font_sub = ImageFont.load_default()
    font_author = ImageFont.load_default()

title = "A MATRIOSKA\nDE OUROBOROS"
subtitle = "O CÓDIGO OCULTO DA REALIDADE"
author = "BRUNO L. OLIVAES"

# Cor do texto: Dourado elegante (inspirado no Sorriso do Abismo)
color_gold = (212, 175, 55, 255)
color_white = (240, 240, 240, 255)

# Funções auxiliares para centralizar texto
def draw_text_centered(draw, text, font, y_pos, color, shadow_offset=4):
    # Calcular largura e altura do texto usando o método recomendado nas versões novas do Pillow
    bbox = draw.multiline_textbbox((0, 0), text, font=font, align="center")
    w = bbox[2] - bbox[0]
    x = (TARGET_W - w) // 2
    
    # Sombra
    draw.multiline_text((x+shadow_offset, y_pos+shadow_offset), text, font=font, fill=(0,0,0,200), align="center")
    # Texto
    draw.multiline_text((x, y_pos), text, font=font, fill=color, align="center")

# Título bem no meio (dentro do vazio cósmico)
draw_text_centered(draw, title, font_title, TARGET_H * 0.42, color_gold)

# Subtítulo logo abaixo do título
draw_text_centered(draw, subtitle, font_sub, TARGET_H * 0.57, color_white, shadow_offset=2)

# Autor bem discreto na parte inferior, como pedido
draw_text_centered(draw, author, font_author, TARGET_H * 0.92, color_gold, shadow_offset=2)

# Salvar PNG
final_img = img.convert("RGB")
final_img.save(output_png, quality=95)

# Converter PNG para PDF full-bleed com tamanho exato A5 em pontos (pt)
# 148mm x 210mm = 419.53pt x 595.28pt
a5_layout = img2pdf.get_layout_fun((img2pdf.mm_to_pt(148), img2pdf.mm_to_pt(210)))
with open(output_pdf, "wb") as f:
    f.write(img2pdf.convert(output_png, layout_fun=a5_layout))

print("Capa A5 Full-Bleed gerada com sucesso em", output_pdf)
