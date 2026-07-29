import os
import glob
import re
import markdown
from weasyprint import HTML, CSS

input_dir = "Manuscrito_Ouroboros"
master_pdf = "Matrioska_Ouroboros_WeasyPrint.pdf"
cover_img = "capa_a5_preview.png" # Usar a imagem PNG baseada na arte A5 com texto no centro

print("Iniciando compilação industrial via WeasyPrint...")

arquivos = sorted(glob.glob(os.path.join(input_dir, "*.md")))
conteudo_completo = ""

for arquivo in arquivos:
    with open(arquivo, "r", encoding="utf-8") as infile:
        conteudo_completo += infile.read() + "\n\n"

# Limpeza pesada de html anterior e marcação latex
conteudo_completo = re.sub(r'!\[.*?\]\(.*?\)', '', conteudo_completo)
conteudo_completo = re.sub(r'<img.*?>', '', conteudo_completo)
conteudo_completo = re.sub(r'<div[^>]*>.*?</div>', '', conteudo_completo, flags=re.IGNORECASE | re.DOTALL)
conteudo_completo = re.sub(r'<div[^>]*>', '', conteudo_completo, flags=re.IGNORECASE)
conteudo_completo = re.sub(r'</div>', '', conteudo_completo, flags=re.IGNORECASE)
conteudo_completo = re.sub(r'\$(\d+)%\$', r'\1%', conteudo_completo)
conteudo_completo = re.sub(r'\$(\d+)%\$', r'\1%', conteudo_completo)
conteudo_completo = re.sub(r'# A Matrioska de Ouroboros\n## O Código Oculto da Realidade\n\n\*\*Autor:\*\*.*?\n---\n', '', conteudo_completo, flags=re.DOTALL)
conteudo_completo = re.sub(r'# A Matrioska de Ouroboros\n## O Código Oculto da Realidade\n\n\*\*Autor:\*\*.*?\n', '', conteudo_completo, flags=re.DOTALL)

# Extrair titulos manualmente para gerar a TOC com âncoras exatas
linhas = conteudo_completo.split('\n')
toc_html = "<ul class='toc'>\n"
novo_md = []
id_counter = 1

for linha in linhas:
    if linha.startswith("# ") and "Prefácio" not in linha and "Sumário" not in linha and "Matrioska" not in linha:
        titulo = linha.replace("# ", "").strip()
        cid = f"capitulo-{id_counter}"
        toc_html += f"<li><a href='#{cid}'>{titulo}</a></li>\n"
        novo_md.append(f"<h1 id='{cid}'>{titulo}</h1>")
        id_counter += 1
    elif linha.startswith("## ") and "Código Oculto" not in linha:
        titulo = linha.replace("## ", "").strip()
        cid = f"capitulo-{id_counter}"
        toc_html += f"<li style='margin-left: 20px;'><a href='#{cid}'>{titulo}</a></li>\n"
        novo_md.append(f"<h2 id='{cid}'>{titulo}</h2>")
        id_counter += 1
    elif linha.startswith("# ") or linha.startswith("## "):
        # Títulos indesejados já estão sendo pulados
        pass
    else:
        novo_md.append(linha)

toc_html += "</ul>\n"

# Converte o markdown processado para HTML
html_body = markdown.markdown("\n".join(novo_md))

# Montagem do HTML Mestre
html_completo = f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
</head>
<body>
    <!-- Capa Full Bleed (Sem numeração, esticada na pagina toda) -->
    <div class="cover-page">
        <img src="file:///{os.path.abspath(cover_img).replace(chr(92), '/')}" />
    </div>

    <!-- Folha de Rosto (Sem numeração) -->
    <div class="title-page">
        <h1>A MATRIOSKA DE OUROBOROS</h1>
        <h2>O CÓDIGO OCULTO DA REALIDADE</h2>
        <br><br><br>
        <p style="text-align: center;"><b>Autor:</b> Bruno Luçardo Olivaes</p>
        <p style="text-align: center;"><i>Ouroboros Deep Tech Research Program</i></p>
    </div>

    <!-- Sumário -->
    <div class="toc-page">
        <h1>Sumário</h1>
        {toc_html}
    </div>

    <!-- Conteúdo (A Numeração começa a valer aqui) -->
    <div class="content">
        {html_body}
    </div>
</body>
</html>
"""

print("Injetando HTML no WeasyPrint para gerar as páginas...")
# A biblioteca renderiza a magia toda de numeração via weasyprint_style.css
HTML(string=html_completo).write_pdf(master_pdf, stylesheets=[CSS("weasyprint_style.css")])

print(f"SUCESSO ABSOLUTO! O PDF final e definitivo foi gerado em: {master_pdf}")
