import os
import glob
import re

input_dir = "Manuscrito_Ouroboros"
output_file = "Matrioska_Ouroboros_Edicao_Final.md"

arquivos = sorted(glob.glob(os.path.join(input_dir, "*.md")))

with open(output_file, "w", encoding="utf-8") as outfile:
    for arquivo in arquivos:
        with open(arquivo, "r", encoding="utf-8") as infile:
            conteudo = infile.read()
            # Remove any raw html div page breaks that might be lingering
            conteudo = re.sub(r'<div[^>]*page-break[^>]*>.*?</div>', '', conteudo, flags=re.IGNORECASE)
            outfile.write(conteudo)
            outfile.write("\n\n")

print(f"Livro compilado com sucesso sem tags HTML cruas!")
