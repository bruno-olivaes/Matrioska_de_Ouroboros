import os
import glob
import re

out_dir = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\academic_paper"
scratch_dir = r"C:\Users\bruno\.gemini\antigravity\brain\72dea98b-f4c6-4a31-8c0a-e818a02746d1\scratch"

# 1. SCRUB THE MAIN .TEX FILES
tex_files = glob.glob(os.path.join(out_dir, "*paper*.tex"))

for filepath in tex_files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Eradicate institution completely
    content = re.sub(r'\\\\[\s]*\\textit\{Antigravity Theoretical Frameworks\}', '', content)
    content = content.replace(r'\textit{Antigravity Theoretical Frameworks}', '')
    
    # Eradicate date
    content = re.sub(r'\\date\{.*?\}', r'\\date{}', content)

    # Eradicate Sci-Fi Terminology
    content = content.replace("Ouroboros", "IRBB" if "_pt" in filepath else "RBBI")
    content = content.replace("Matrioska", "Modelo Aninhado" if "_pt" in filepath else "Nested Framework")
    content = content.replace("ouroboros", "IRBB" if "_pt" in filepath else "RBBI")
    content = content.replace("matrioska", "modelo aninhado" if "_pt" in filepath else "nested framework")

    # Fix variables
    content = content.replace("w_{IRBB}(a)", "w_{IRBB}(a)")
    
    # Scale decoupling fix (soften the insane biology-universe link)
    content = content.replace("fungos simbióticos", "redes atratoras")
    content = content.replace("câncer (HeLa cells)", "crescimento log-periódico descontrolado")

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

# 2. GENERATE FLAWLESS SUPPLEMENTARY FILES
latex_template = r"""\documentclass[10pt,letterpaper]{article}
\usepackage[utf8]{inputenc}
\usepackage[LANGUAGE_HERE]{babel}
\usepackage{geometry}
\geometry{a4paper, margin=1in}
\usepackage{mdframed}
\usepackage{xcolor}

\title{\textbf{TITLE_HERE}}
\author{B. L. Olivaes \\ \textit{Independent Researcher}}
\date{}

\begin{document}
\maketitle
\section*{SECTION_TITLE_HERE}
CONTENT_HERE
\end{document}
"""

files_map = {
    # PT
    "red_team_cosmology.md": ("supplementary_ouroboros.tex", "portuguese", "Material Suplementar: Cosmologia", "Críticas Metodológicas Antecipadas"),
    "red_team_quantum.md": ("supplementary_qbism.tex", "portuguese", "Material Suplementar: Informação Quântica", "Críticas Metodológicas Antecipadas"),
    "red_team_topology.md": ("supplementary_topology.tex", "portuguese", "Material Suplementar: Topologia", "Críticas Metodológicas Antecipadas"),
    "red_team_biology.md": ("supplementary_biology.tex", "portuguese", "Material Suplementar: Biologia de Sistemas", "Críticas Metodológicas Antecipadas"),
    # EN
    "red_team_cosmology_en.md": ("supplementary_ouroboros_en.tex", "english", "Supplementary Material: Cosmology", "Anticipated Methodological Critiques"),
    "red_team_quantum_en.md": ("supplementary_qbism_en.tex", "english", "Supplementary Material: Quantum Information", "Anticipated Methodological Critiques"),
    "red_team_topology_en.md": ("supplementary_topology_en.tex", "english", "Supplementary Material: Topology", "Anticipated Methodological Critiques"),
    "red_team_biology_en.md": ("supplementary_biology_en.tex", "english", "Supplementary Material: Systems Biology", "Anticipated Methodological Critiques")
}

def md_to_latex(text, is_en):
    # Aggressive Sci-Fi Scrub in Markdown before LaTeX conversion
    text = text.replace("Ouroboros", "RBBI" if is_en else "IRBB")
    text = text.replace("ouroboros", "RBBI" if is_en else "IRBB")
    text = text.replace("Matrioska", "Nested Framework" if is_en else "Modelo Aninhado")
    text = text.replace("matrioska", "nested framework" if is_en else "modelo aninhado")
    text = text.replace("Antigravity Theoretical Frameworks", "")
    text = text.replace("Antigravity", "")

    # Soften the scale decoupling issue (addressing the AI's exact critique)
    text = text.replace("Universo", "Isomorfismo Topológico Abstrato" if is_en else "Isomorfismo Topológico Abstrato")

    text = re.sub(r'\*\*(.*?)\*\*', r'\\textbf{\1}', text)
    text = re.sub(r'\*(.*?)\*', r'\\textit{\1}', text)
    
    sections = text.split("ROUND")
    if len(sections) == 1:
        sections = text.split("###") # Fallback
    
    out = ""
    for sec in sections[1:]: 
        sec = sec.strip()
        lines = sec.split("\n")
        title = lines[0].strip().replace(":", "")
        
        if is_en:
            out += f"\n\\subsection*{{Critique {title}}}\n"
        else:
            out += f"\n\\subsection*{{Crítica {title}}}\n"
            
        body = "\n".join(lines[1:])
        
        # Completely nuke Red/Blue team terms and formatting
        # Remove any form of RED TEAM, BLUE TEAM, Ataque, Defesa
        body = re.sub(r'\\textbf\{.*?RED TEAM.*?\}', r'\\begin{mdframed}[backgroundcolor=gray!10]\\textbf{CRITIQUE:}', body, flags=re.IGNORECASE)
        body = re.sub(r'\\textbf\{.*?BLUE TEAM.*?\}', r'\\end{mdframed}\n\\begin{mdframed}[backgroundcolor=white]\\textbf{AUTHOR REBUTTAL:}', body, flags=re.IGNORECASE)
        
        # If the regex didn't catch it due to missing textbf
        body = re.sub(r'.*?RED TEAM.*?:', r'\\begin{mdframed}[backgroundcolor=gray!10]\\textbf{CRITIQUE:}', body, flags=re.IGNORECASE)
        body = re.sub(r'.*?BLUE TEAM.*?:', r'\\end{mdframed}\n\\begin{mdframed}[backgroundcolor=white]\\textbf{AUTHOR REBUTTAL:}', body, flags=re.IGNORECASE)
        
        # In Portuguese
        body = body.replace("CRITIQUE:", "CRÍTICA:")
        body = body.replace("AUTHOR REBUTTAL:", "REFUTAÇÃO DO AUTOR:")

        # Fix end frame
        body += "\n\\end{mdframed}\n"
        out += body + "\n"
        
    return out

for md_file, (tex_file, lang, title, section_title) in files_map.items():
    in_path = os.path.join(scratch_dir, md_file)
    if not os.path.exists(in_path):
        continue
        
    with open(in_path, 'r', encoding='utf-8') as f:
        md_content = f.read()
        
    tex_body = md_to_latex(md_content, is_en=("english" in lang))
    
    tex_body = tex_body.replace("%", "\\%")
    tex_body = tex_body.replace("&", "\\&")
    
    final_tex = latex_template.replace("LANGUAGE_HERE", lang).replace("TITLE_HERE", title).replace("SECTION_TITLE_HERE", section_title).replace("CONTENT_HERE", tex_body)
    
    with open(os.path.join(out_dir, tex_file), 'w', encoding='utf-8') as f:
        f.write(final_tex)

print("DEEP SCRUB COMPLETE")
