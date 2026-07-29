import markdown
import glob

for file in glob.glob("*.md"):
    if "Gabarito" in file:
        continue
    
    with open(file, 'r', encoding='utf-8') as f:
        text = f.read()
        
    html = markdown.markdown(text)
    
    styled_html = f"""
    <html><head><meta charset="utf-8">
    <style>
        body {{ font-family: 'Segoe UI', Arial, sans-serif; line-height: 1.6; margin: 50px auto; max-width: 850px; color: #222; }}
        h1 {{ color: #1a365d; border-bottom: 2px solid #e2e8f0; padding-bottom: 10px; font-size: 24px; }}
        h2 {{ color: #2d3748; margin-top: 30px; font-size: 20px; }}
        p {{ text-align: justify; font-size: 15px; }}
        strong {{ color: #000; }}
        ul {{ margin-bottom: 20px; font-size: 15px; }}
        li {{ margin-bottom: 10px; }}
    </style>
    </head><body>
    {html}
    </body></html>
    """
    
    out_name = file.replace('.md', '.html')
    with open(out_name, 'w', encoding='utf-8') as f:
        f.write(styled_html)
        
print("Convertido para HTML!")
