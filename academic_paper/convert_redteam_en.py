import os
import re

scratch_dir = r"C:\Users\bruno\.gemini\antigravity\brain\72dea98b-f4c6-4a31-8c0a-e818a02746d1\scratch"
out_dir = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\academic_paper"

files_map = {
    "red_team_cosmology_en.md": ("supplementary_ouroboros_en.tex", "Supplementary Material: Red Team Defense Matrix (Astrophysics)"),
    "red_team_quantum_en.md": ("supplementary_qbism_en.tex", "Supplementary Material: Red Team Defense Matrix (Quantum Information)"),
    "red_team_topology_en.md": ("supplementary_topology_en.tex", "Supplementary Material: Red Team Defense Matrix (Topology)"),
    "red_team_biology_en.md": ("supplementary_biology_en.tex", "Supplementary Material: Red Team Defense Matrix (Systems Biology)")
}

latex_template = r"""\documentclass[10pt,letterpaper]{article}
\usepackage[utf8]{inputenc}
\usepackage[english]{babel}
\usepackage{geometry}
\geometry{a4paper, margin=1in}
\usepackage{mdframed}
\usepackage{xcolor}

\title{\textbf{TITLE_HERE}}
\author{B. L. Olivaes \\ Antigravity Theoretical Frameworks}
\date{}

\begin{document}
\maketitle
\section*{Anticipated Methodological Critiques and Rebuttals}
CONTENT_HERE
\end{document}
"""

def md_to_latex(text):
    text = re.sub(r'\*\*(.*?)\*\*', r'\\textbf{\1}', text)
    text = re.sub(r'\*(.*?)\*', r'\\textit{\1}', text)
    
    sections = text.split("### ROUND")
    out = ""
    for sec in sections[1:]: 
        sec = sec.strip()
        lines = sec.split("\n")
        title = lines[0].strip()
        out += f"\n\\subsection*{{ROUND {title}}}\n"
        
        body = "\n".join(lines[1:])
        
        if "🔴 RED TEAM" in body:
            body = body.replace("\\textbf{🔴 RED TEAM (Attack):}", "\\begin{mdframed}[backgroundcolor=red!10]\\textbf{CRITIQUE (Red Team):}")
            body = body.replace("🔴 RED TEAM (Attack):", "\\begin{mdframed}[backgroundcolor=red!10]\\textbf{CRITIQUE (Red Team):}")
            # Also catch if they translated differently
            body = body.replace("\\textbf{🔴 RED TEAM", "\\begin{mdframed}[backgroundcolor=red!10]\\textbf{CRITIQUE (Red Team):}\n\\textbf{")
            body = body.replace("🔴 RED TEAM", "\\begin{mdframed}[backgroundcolor=red!10]\\textbf{CRITIQUE (Red Team):}")
            
        if "🔵 BLUE TEAM" in body:
            body = body.replace("\\textbf{🔵 BLUE TEAM (Defense):}", "\\end{mdframed}\n\\begin{mdframed}[backgroundcolor=blue!10]\\textbf{DEFENSE (Blue Team):}")
            body = body.replace("🔵 BLUE TEAM (Defense):", "\\end{mdframed}\n\\begin{mdframed}[backgroundcolor=blue!10]\\textbf{DEFENSE (Blue Team):}")
            body = body.replace("\\textbf{🔵 BLUE TEAM", "\\end{mdframed}\n\\begin{mdframed}[backgroundcolor=blue!10]\\textbf{DEFENSE (Blue Team):}\n\\textbf{")
            body = body.replace("🔵 BLUE TEAM", "\\end{mdframed}\n\\begin{mdframed}[backgroundcolor=blue!10]\\textbf{DEFENSE (Blue Team):}")
            
            body += "\n\\end{mdframed}\n"
            
        out += body + "\n"
        
    return out

for md_file, (tex_file, title) in files_map.items():
    in_path = os.path.join(scratch_dir, md_file)
    if not os.path.exists(in_path):
        print(f"Missing {md_file}")
        continue
        
    with open(in_path, 'r', encoding='utf-8') as f:
        md_content = f.read()
        
    tex_body = md_to_latex(md_content)
    
    tex_body = tex_body.replace("%", "\\%")
    tex_body = tex_body.replace("&", "\\&")
    
    final_tex = latex_template.replace("TITLE_HERE", title).replace("CONTENT_HERE", tex_body)
    
    with open(os.path.join(out_dir, tex_file), 'w', encoding='utf-8') as f:
        f.write(final_tex)

print("English Conversion complete!")
