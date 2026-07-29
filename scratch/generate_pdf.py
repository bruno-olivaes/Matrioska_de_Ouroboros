import os
import markdown

input_md = r'C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\5_Publicacoes_Oficiais_PDF\Dossie_Arqueologico_Ouroboros_Completo.md'
output_html = r'C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\5_Publicacoes_Oficiais_PDF\Dossie_Arqueologico_Ouroboros_Completo.html'

try:
    with open(input_md, 'r', encoding='utf-8') as f:
        md_text = f.read()

    html_content = markdown.markdown(md_text, extensions=['tables', 'fenced_code'])

    html_template = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>Dossiê Arqueológico Ouroboros</title>
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@700&family=Lora:ital,wght@0,400;0,700;1,400&display=swap');
    
    body {{
        font-family: 'Lora', serif;
        line-height: 1.8;
        color: #1a1a1a;
        background-color: #fdfbf7;
        margin: 0 auto;
        padding: 40px;
        max-width: 800px;
    }}
    h1, h2, h3 {{
        font-family: 'Cinzel', serif;
        color: #0a0a0a;
        text-align: center;
        margin-top: 40px;
        text-transform: uppercase;
        border-bottom: 1px solid #ccc;
        padding-bottom: 10px;
    }}
    h1 {{
        font-size: 2.5em;
        margin-bottom: 50px;
        border-bottom: 3px double #0a0a0a;
    }}
    p {{
        text-align: justify;
        margin-bottom: 20px;
        font-size: 1.15em;
    }}
    blockquote {{
        border-left: 4px solid #b22222;
        padding-left: 20px;
        font-style: italic;
        color: #555;
        background-color: #f4f1ea;
        padding: 15px;
        margin: 20px 0;
    }}
    hr {{
        border: 0;
        border-top: 1px dashed #ccc;
        margin: 40px 0;
    }}
    ul, ol {{
        font-size: 1.15em;
        margin-bottom: 20px;
    }}
    li {{
        margin-bottom: 10px;
        text-align: justify;
    }}
    strong {{
        color: #b22222;
    }}
    
    @media print {{
        body {{
            background-color: #fff;
            padding: 0;
            max-width: 100%;
        }}
        h1 {{ page-break-before: always; }}
        h1:first-of-type {{ page-break-before: avoid; }}
    }}
</style>
</head>
<body>
    {html_content}
</body>
</html>"""

    with open(output_html, 'w', encoding='utf-8') as f:
        f.write(html_template)
    
    print('HTML gerado com sucesso.')

except Exception as e:
    print(f'Erro: {e}')
