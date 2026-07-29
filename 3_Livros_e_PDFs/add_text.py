from PIL import Image, ImageDraw, ImageFont
import os

image_path = r"C:\Users\bruno\.gemini\antigravity-ide\brain\a562690c-227f-40a5-9299-60e1ede3ce22\capa_matrioska_ouroboros_1784850940290.png"
output_path = "capa_livro.png"

img = Image.open(image_path).convert("RGBA")
width, height = img.size

# Add dark gradient overlay for text readability
overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
draw_over = ImageDraw.Draw(overlay)

# Top gradient (larger and darker)
for y in range(int(height * 0.35)):
    alpha = int(240 * (1 - (y / (height * 0.35))))
    draw_over.rectangle([0, y, width, y+1], fill=(0, 0, 0, alpha))

# Bottom gradient
for y in range(int(height * 0.65), height):
    alpha = int(240 * ((y - height * 0.65) / (height * 0.35)))
    draw_over.rectangle([0, y, width, y+1], fill=(0, 0, 0, alpha))

img = Image.alpha_composite(img, overlay)
draw = ImageDraw.Draw(img)

# Use guaranteed Windows fonts with massive sizes
try:
    font_title = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", int(height * 0.12))
    font_author = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", int(height * 0.07))
except:
    font_title = ImageFont.load_default()
    font_author = ImageFont.load_default()

title = "A MATRIOSKA DE\nOUROBOROS"
author = "BRUNO LUÇARDO OLIVAES"

# Calculate text bounds manually to support multiline title
title_bbox = draw.multiline_textbbox((0, 0), title, font=font_title, align="center")
title_w = title_bbox[2] - title_bbox[0]
title_h = title_bbox[3] - title_bbox[1]

author_bbox = draw.textbbox((0, 0), author, font=font_author)
author_w = author_bbox[2] - author_bbox[0]
author_h = author_bbox[3] - author_bbox[1]

# Shadow and text for Title
title_x = (width - title_w) / 2
title_y = height * 0.05
draw.multiline_text((title_x + 6, title_y + 6), title, font=font_title, fill="black", align="center")
draw.multiline_text((title_x, title_y), title, font=font_title, fill="white", align="center")

# Shadow and text for Author
author_x = (width - author_w) / 2
author_y = height * 0.85
draw.text((author_x + 5, author_y + 5), author, font=font_author, fill="black")
draw.text((author_x, author_y), author, font=font_author, fill="#a0d2ff")

img.convert("RGB").save(output_path)
print("Capa gigante gerada com sucesso!")
