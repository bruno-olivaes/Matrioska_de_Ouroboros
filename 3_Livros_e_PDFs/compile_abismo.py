import os
import glob
import re
import subprocess
import fitz  # PyMuPDF

md_file = "abismo_processado.md"
temp_pdf = "abismo_temp.pdf"
final_pdf = "abismo_final.pdf"
numbered_pdf = "abismo_numbered.pdf"
cover_img = "../Sorriso_do_Abismo_LP/cover_placeholder.png"
cover_pdf = "capa_abismo.pdf"
master_pdf = "../ebooks/O Sorriso do Abismo Premium.pdf"

print("0. Gerando Capa A5 Perfeita...")
if os.path.exists(cover_img):
    doc_capa = fitz.open()
    w, h = fitz.paper_size("A5") if hasattr(fitz, "paper_size") else (419.53, 595.28)
    page_capa = doc_capa.new_page(width=w, height=h)
    page_capa.insert_image(page_capa.rect, filename=cover_img)
    doc_capa.save(cover_pdf)
    doc_capa.close()
else:
    print(f"Capa não encontrada em {cover_img}. O livro será gerado sem capa.")

print("1. Processando Marcações de Co-Capas e Capítulos...")
with open("abismo.txt", "r", encoding="utf-8") as f:
    linhas = f.read().split('\n')

titulos = []
novo_md = []
id_counter = 1

for linha in linhas:
    if linha.startswith("# ") and "O SORRISO DO ABISMO" not in linha:
        # Partes (Co-Capas)
        texto_original = linha.replace("# ", "").strip()
        if ":" in texto_original:
            parts = texto_original.split(":", 1)
            parte = parts[0].strip()
            titulo = parts[1].strip()
        else:
            parte = ""
            titulo = texto_original
            
        marker = f"XYZ_TOC_{id_counter}_ZYX"
        titulos.append({"level": 1, "text": texto_original, "page": "00", "marker": marker})
        
        html_block = f"""
<div class="co-capa-container">
    <div style="color:white; font-size:1px;">{marker}</div>
    <div class="co-capa-title">{parte}</div>
    <div class="co-capa-subtitle">{titulo}</div>
</div>
"""
        novo_md.append(html_block)
        id_counter += 1
        
    elif linha.startswith("### "):
        # Capítulos - Forçando quebra de página
        texto_original = linha.replace("### ", "").strip()
        marker = f"XYZ_TOC_{id_counter}_ZYX"
        titulos.append({"level": 2, "text": texto_original, "page": "00", "marker": marker})
        
        # Insere quebra de página, a tag secreta e depois o h2 (que no CSS fica bonito)
        html_block = f"""
<div style="page-break-before: always;"></div>
<div style="color:white; font-size:1px;">{marker}</div>
<h2>{texto_original}</h2>
"""
        novo_md.append(html_block)
        id_counter += 1
    else:
        novo_md.append(linha)

def build_toc(titulos_list):
    html = "<div style='page-break-before: always; padding-top: 2cm; padding-bottom: 2cm;'>"
    html += "<h1 style='text-align: center; font-size: 32px; border:none; margin-bottom: 40px;'>SUMÁRIO</h1>"
    html += "<table style='width: 100%; font-family: Georgia, serif; font-size: 16px; border-collapse: collapse;'>"
    for t in titulos_list:
        padding = "0" if t["level"] == 1 else "20px"
        bold = "font-weight: bold;" if t["level"] == 1 else ""
        html += f"<tr>\n"
        html += f"<td style='padding-left: {padding}; padding-top: 15px; padding-bottom: 5px; border-bottom: 1px dotted #ccc; {bold}'>{t['text']}</td>\n"
        html += f"<td style='text-align: right; border-bottom: 1px dotted #ccc; vertical-align: bottom;'>{t['page']}</td>\n"
        html += f"</tr>\n"
    html += "</table></div>\n<div style='page-break-after: always;'></div>\n"
    return html

sumario_dummy = build_toc(titulos)

# Montagem Final: Folha de Rosto + Sumario + Miolo
linhas_finais = []
folha_rosto = """
<div style="text-align:center; height: 75vh; display: flex; flex-direction: column; justify-content: center; page-break-after: always;">
    <h1 style="border:none; margin-top:0; font-size: 38px;">O SORRISO DO ABISMO</h1>
    <h2 style="font-size: 22px; color: #555;">O Tratado Ambidestro da Máquina de Realidades</h2>
    <br><br><br><br>
    <p style="font-size: 18px; text-align: center;"><b>Autor:</b> Bruno Luçardo Olivaes</p>
    <p style="font-size: 16px; text-align: center; color: #D4AF37; letter-spacing: 2px;"><i>Ouroboros Deep Tech Research Program</i></p>
</div>
"""
linhas_finais.append(folha_rosto)
linhas_finais.append(sumario_dummy)

# Limpa cabeçalho Markdown que foi transformado em folha de rosto
conteudo_limpo = "\n".join(novo_md)
conteudo_limpo = re.sub(r'# 📖 O SORRISO DO ABISMO.*?\n', '', conteudo_limpo, flags=re.IGNORECASE)

linhas_finais.append(conteudo_limpo)

with open(md_file, "w", encoding="utf-8") as f:
    f.write("\n".join(linhas_finais))

print("2. Gerando PDF temporário via Puppeteer...")
subprocess.run(["node", "render_chrome.js", md_file, temp_pdf], check=True)

print("3. Rastreando páginas do Sumário...")
doc = fitz.open(temp_pdf)
for t in titulos:
    encontrou = False
    for page_num in range(len(doc)):
        text = doc[page_num].get_text()
        if t["marker"] in text:
            t["page"] = str(page_num + 2) # +1 capa, +1 offset
            encontrou = True
            break
    if not encontrou:
        t["page"] = "?"
doc.close()

print("4. Injetando páginas e compilando PDF Final...")
linhas_finais[1] = build_toc(titulos)
with open(md_file, "w", encoding="utf-8") as f:
    f.write("\n".join(linhas_finais))

subprocess.run(["node", "render_chrome.js", md_file, final_pdf], check=True)

print("5. Desenhando numeração das páginas...")
doc_final = fitz.open(final_pdf)
for i in range(len(doc_final)):
    page = doc_final[i]
    text = page.get_text()
    if i > 0 and "XYZ_TOC_" not in text and "SUMÁRIO" not in text and "Tratado Ambidestro" not in text:
        rect = page.rect
        numero_pagina = str(i + 2)
        ponto = fitz.Point(rect.width / 2.0 - 5, rect.height - 30)
        page.insert_text(ponto, numero_pagina, fontsize=11, fontname="times-roman", color=(0.2, 0.2, 0.2))

doc_final.save(numbered_pdf)
doc_final.close()

print("6. Adicionando Capa e Salvando...")
master = fitz.open()
if os.path.exists(cover_pdf):
    master.insert_pdf(fitz.open(cover_pdf))
master.insert_pdf(fitz.open(numbered_pdf))
master.save(master_pdf)
master.close()

print(f"SUCESSO! Livro salvo em {master_pdf}")
