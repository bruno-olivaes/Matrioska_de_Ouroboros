import markdown
from xhtml2pdf import pisa
import sys
import os

sys.stdout.reconfigure(encoding='utf-8')

arquivos_para_processar = [
    ("Zenodo_Paper_Ouroboros.md", "Zenodo_Paper_Ouroboros.pdf"),
    ("Zenodo_Paper_Ouroboros_PTBR.md", "Zenodo_Paper_Ouroboros_PTBR.pdf")
]

for input_md, output_pdf in arquivos_para_processar:
    if not os.path.exists(input_md):
        print(f"[Aviso] Arquivo {input_md} não encontrado. Pulando.")
        continue

    print(f"Lendo o arquivo {input_md}...")
    with open(input_md, "r", encoding="utf-8") as f:
        md_text = f.read()

    # Converter Markdown para HTML
    html_body = markdown.markdown(md_text, extensions=['extra', 'tables'])

    # Adicionar CSS básico para formato acadêmico compatível com xhtml2pdf
    html_completo = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <style>
            @page {{
                size: a4;
                margin: 2cm;
                @frame footer {{
                    -pdf-frame-content: footerContent;
                    bottom: 1cm;
                    margin-left: 2cm;
                    margin-right: 2cm;
                    height: 1cm;
                }}
            }}
            body {{
                font-family: Helvetica, Arial, sans-serif;
                font-size: 12pt;
                line-height: 1.5;
                text-align: justify;
            }}
            h1 {{ text-align: center; font-size: 18pt; margin-bottom: 10px; }}
            h2 {{ border-bottom: 1px solid #ccc; padding-bottom: 5px; margin-top: 20px; font-size: 14pt; }}
            h3 {{ font-size: 12pt; }}
            p {{ margin-bottom: 10px; }}
            hr {{ border: 0; border-bottom: 1px solid #ccc; margin: 15px 0; }}
            table {{ border-collapse: collapse; width: 100%; }}
            th, td {{ border: 1px solid #000; padding: 5px; }}
        </style>
    </head>
    <body>
        {html_body}
        <div id="footerContent" style="text-align: right;">
            <pdf:pagenumber> / <pdf:pagecount>
        </div>
    </body>
    </html>
    """

    print(f"Gerando o PDF acadêmico para {output_pdf} com xhtml2pdf...")
    with open(output_pdf, "wb") as result_file:
        pisa_status = pisa.CreatePDF(html_completo, dest=result_file)
    
    if pisa_status.err:
        print(f"[Erro] Falha ao gerar o PDF {output_pdf}")
    else:
        print(f"Sucesso! O arquivo final está pronto: {output_pdf}\n")
