import os
import glob
import re
import subprocess
import fitz  # PyMuPDF

input_dir = "Manuscrito_Ouroboros"
md_file = "miolo.md"
temp_pdf = "miolo_temp.pdf"
final_pdf = "miolo_final.pdf"
numbered_pdf = "miolo_numbered.pdf"
cover_img = "capa_a5_preview.png"
cover_pdf = "capa_a5.pdf"
master_pdf = "Matrioska_Ouroboros_Edicao_Master.pdf"

print("0. Gerando Capa A5 Perfeita...")
doc_capa = fitz.open()
w, h = fitz.paper_size("A5") if hasattr(fitz, "paper_size") else (419.53, 595.28)
page_capa = doc_capa.new_page(width=w, height=h)
page_capa.insert_image(page_capa.rect, filename=cover_img)
doc_capa.save(cover_pdf)
doc_capa.close()

# --- 2. MONTAR MARKDOWN E CO-CAPAS HTML ---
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
titulos = []
novo_md = []
id_counter = 1

for linha in linhas:
    if linha.startswith("# ") and "Prefácio" not in linha and "Sumário" not in linha and "Matrioska" not in linha:
        texto_original = linha.replace("# ", "").strip()
        
        # Extrair Parte/Capítulo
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
        
    elif linha.startswith("## ") and "Código Oculto" not in linha:
        texto_original = linha.replace("## ", "").strip()
        
        if ":" in texto_original:
            parts = texto_original.split(":", 1)
            parte = parts[0].strip()
            titulo = parts[1].strip()
        else:
            parte = ""
            titulo = texto_original
            
        marker = f"XYZ_TOC_{id_counter}_ZYX"
        titulos.append({"level": 2, "text": texto_original, "page": "00", "marker": marker})
        
        html_block = f"""
<div class="co-capa-container">
    <div style="color:white; font-size:1px;">{marker}</div>
    <div class="co-capa-title">{parte}</div>
    <div class="co-capa-subtitle">{titulo}</div>
</div>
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
linhas_finais = []

folha_rosto = """
<div style="text-align:center; height: 75vh; display: flex; flex-direction: column; justify-content: center; page-break-after: always;">
    <h1 style="border:none; margin-top:0; font-size: 38px;">A MATRIOSKA DE OUROBOROS</h1>
    <h2 style="font-size: 22px; color: #555;">O CÓDIGO OCULTO DA REALIDADE</h2>
    <br><br><br><br>
    <p style="font-size: 18px; text-align: center;"><b>Autor:</b> Bruno Luçardo Olivaes</p>
    <p style="font-size: 16px; text-align: center; color: #D4AF37; letter-spacing: 2px;"><i>Ouroboros Deep Tech Research Program</i></p>
</div>
"""
linhas_finais.append(folha_rosto)
linhas_finais.append(sumario_dummy)

conteudo_limpo = "\n".join(novo_md)
conteudo_limpo = re.sub(r'# A Matrioska de Ouroboros\n## O Código Oculto da Realidade\n\n\*\*Autor:\*\*.*?\n---\n', '', conteudo_limpo, flags=re.DOTALL)
conteudo_limpo = re.sub(r'# A Matrioska de Ouroboros\n## O Código Oculto da Realidade\n\n\*\*Autor:\*\*.*?\n', '', conteudo_limpo, flags=re.DOTALL)

linhas_finais.append(conteudo_limpo)

with open(md_file, "w", encoding="utf-8") as f:
    f.write("\n".join(linhas_finais))

print("1. Gerando PDF temporário...")
subprocess.run(["node", "render_chrome.js", md_file, temp_pdf], check=True)

print("2. Rastreando páginas exatas com chaves XYZ secretas...")
doc = fitz.open(temp_pdf)

for t in titulos:
    encontrou = False
    for page_num in range(len(doc)):
        page = doc[page_num]
        text = page.get_text()
        if t["marker"] in text:
            t["page"] = str(page_num + 2) # +1 da capa, +1 do index 0
            encontrou = True
            break
    if not encontrou:
        t["page"] = "?"

doc.close()

print("3. Injetando páginas reais no Sumário HTML...")
sumario_real = build_toc(titulos)

linhas_finais[1] = sumario_real
with open(md_file, "w", encoding="utf-8") as f:
    f.write("\n".join(linhas_finais))

print("4. Gerando PDF Final do Miolo...")
subprocess.run(["node", "render_chrome.js", md_file, final_pdf], check=True)

print("5. Desenhando paginação via matriz...")
doc_final = fitz.open(final_pdf)

for i in range(len(doc_final)):
    # Evitar colocar numeração nas páginas que são Capas, Sumário ou Co-Capas.
    # O PyMuPDF permite checar se há a palavra mágica XYZ_TOC_ na página!
    page = doc_final[i]
    text = page.get_text()
    if i > 0 and "XYZ_TOC_" not in text and "SUMÁRIO" not in text and "O CÓDIGO OCULTO DA REALIDADE" not in text:
        rect = page.rect
        numero_pagina = str(i + 2)
        ponto = fitz.Point(rect.width / 2.0 - 5, rect.height - 30)
        page.insert_text(ponto, numero_pagina, fontsize=11, fontname="times-roman", color=(0.2, 0.2, 0.2))

doc_final.save(numbered_pdf)
doc_final.close()

print("6. Juntando Capa...")
master = fitz.open()
capa = fitz.open(cover_pdf)
master.insert_pdf(capa)
miolo = fitz.open(numbered_pdf)
master.insert_pdf(miolo)

master.save(master_pdf)
master.close()
capa.close()
miolo.close()

print(f"SUCESSO ABSOLUTO! O livro mestre foi gerado em {master_pdf}")
