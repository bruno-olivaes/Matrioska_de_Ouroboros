import os
import glob
import re
import base64

input_dir = "Manuscrito_Ouroboros"
output_file = "Matrioska_Ouroboros_Edicao_Final.md"
cover_image = "capa_editorial.png"

with open(cover_image, "rb") as image_file:
    encoded_string = base64.b64encode(image_file.read()).decode("utf-8")

# Usando HTML puro para a imagem, que será lido pelo node.js (html: true)
capa_markdown = f'<img src="data:image/png;base64,{encoded_string}" style="width: 100%; max-height: 25cm; object-fit: contain; page-break-after: always;" />\n\n'

arquivos = sorted(glob.glob(os.path.join(input_dir, "*.md")))
conteudo_completo = ""

for arquivo in arquivos:
    with open(arquivo, "r", encoding="utf-8") as infile:
        texto = infile.read()
        
        texto = re.sub(r'!\[.*?\]\(.*?\)', '', texto)
        texto = re.sub(r'<img.*?>', '', texto)
        
        texto = re.sub(r'<div[^>]*>.*?</div>', '', texto, flags=re.IGNORECASE | re.DOTALL)
        texto = re.sub(r'<div[^>]*>', '', texto, flags=re.IGNORECASE)
        texto = re.sub(r'</div>', '', texto, flags=re.IGNORECASE)
        
        texto = re.sub(r'\$(\d+)%\$', r'\1%', texto)
        texto = re.sub(r'\$(\d+)%\$', r'\1%', texto)
        
        conteudo_completo += texto + "\n\n"

linhas = conteudo_completo.split('\n')
sumario = "# Sumário\n\n"

for linha in linhas:
    if linha.startswith("# ") and "Prefácio" not in linha and "Sumário" not in linha and "Matrioska" not in linha:
        titulo = linha.replace("# ", "").strip()
        sumario += f"- **{titulo}**\n"
    elif linha.startswith("## ") and "Código Oculto" not in linha:
        titulo = linha.replace("## ", "").strip()
        sumario += f"  - {titulo}\n"

sumario += "\n<div style=\"page-break-after: always;\"></div>\n\n"

linhas_finais = []
linhas_finais.append(capa_markdown)
linhas_finais.append("# A Matrioska de Ouroboros\n## O Código Oculto da Realidade\n\n**Autor:** Bruno Luçardo Olivaes\n*Ouroboros Deep Tech Research Program*\n\n<div style=\"page-break-after: always;\"></div>\n")
linhas_finais.append(sumario)

conteudo_limpo = re.sub(r'# A Matrioska de Ouroboros\n## O Código Oculto da Realidade\n\n\*\*Autor:\*\*.*?\n---\n', '', conteudo_completo, flags=re.DOTALL)
conteudo_limpo = re.sub(r'# A Matrioska de Ouroboros\n## O Código Oculto da Realidade\n\n\*\*Autor:\*\*.*?\n', '', conteudo_limpo, flags=re.DOTALL)

linhas_finais.append(conteudo_limpo)

with open(output_file, "w", encoding="utf-8") as outfile:
    outfile.write("\n".join(linhas_finais))

print("Livro mestre montado com Capa HTML Base64 e Sumário!")
