import os
import glob
import re

out_dir = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\academic_paper"

# 1. Modify the main .tex files
tex_files = glob.glob(os.path.join(out_dir, "*paper*.tex"))

for filepath in tex_files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Remove the fake institution and keep only Independent Researcher
    content = re.sub(r'\\textit\{Antigravity Theoretical Frameworks\}', '', content)
    content = re.sub(r'\\\\[\s]*\n\\date', r'\n\\date', content) # cleanup extra newlines if any
    
    # Remove the date
    content = re.sub(r'\\date\{\\today\}', r'\\date{}', content)

    # Eradicate "Ouroboros"
    if "_pt" in filepath:
        content = content.replace("Ouroboros", "IRBB (Interação Ressonante Bulk-Brana)")
        content = content.replace("w_{Ouroboros}(a)", "w_{IRBB}(a)")
    else:
        content = content.replace("Ouroboros", "RBBI (Resonant Bulk-Brane Interaction)")
        content = content.replace("w_{Ouroboros}(a)", "w_{RBBI}(a)")

    # Save changes
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

# 2. Update the Python converter scripts for the Red/Blue Team to remove gaming terms
def fix_converter(script_path, is_english):
    with open(script_path, 'r', encoding='utf-8') as f:
        script_content = f.read()
    
    # Remove Institution from template
    script_content = script_content.replace(r'\\author{B. L. Olivaes \\ Antigravity Theoretical Frameworks}', r'\\author{B. L. Olivaes \\ Independent Researcher}')
    script_content = script_content.replace(r'\date{\today}', r'\date{}')

    # Change Section Title
    if is_english:
        script_content = script_content.replace(r'\section*{Peer-Review Anticipation and Rebuttals (25 Rounds)}', r'\section*{Anticipated Methodological Critiques and Rebuttals}')
        script_content = script_content.replace(r'\subsection*{ROUND {title}}', r'\subsection*{Critique {title}}')
        
        # Red Team -> Critique
        script_content = re.sub(r'\\begin\{mdframed\}\[backgroundcolor=red!10\]\\textbf\{CRITIQUE \(Red Team\):\}', r'\\begin{mdframed}[backgroundcolor=gray!10]\\textbf{CRITIQUE:}', script_content)
        # Blue Team -> Rebuttal
        script_content = re.sub(r'\\begin\{mdframed\}\[backgroundcolor=blue!10\]\\textbf\{DEFENSE \(Blue Team\):\}', r'\\end{mdframed}\n\\begin{mdframed}[backgroundcolor=white]\\textbf{AUTHOR REBUTTAL:}', script_content)
    else:
        script_content = script_content.replace(r'\section*{Antecipação de Peer-Review e Refutações (25 Rodadas)}', r'\section*{Críticas Metodológicas Antecipadas e Refutações}')
        script_content = script_content.replace(r'\subsection*{ROUND {title}}', r'\subsection*{Crítica {title}}')
        
        # Red Team -> Critique
        script_content = re.sub(r'\\begin\{mdframed\}\[backgroundcolor=red!10\]\\textbf\{CRÍTICA \(Red Team\):\}', r'\\begin{mdframed}[backgroundcolor=gray!10]\\textbf{CRÍTICA:}', script_content)
        # Blue Team -> Rebuttal
        script_content = re.sub(r'\\begin\{mdframed\}\[backgroundcolor=blue!10\]\\textbf\{DEFESA \(Blue Team\):\}', r'\\end{mdframed}\n\\begin{mdframed}[backgroundcolor=white]\\textbf{REFUTAÇÃO DO AUTOR:}', script_content)

    # Save changes
    with open(script_path, 'w', encoding='utf-8') as f:
        f.write(script_content)

fix_converter(os.path.join(out_dir, "convert_redteam.py"), is_english=False)
fix_converter(os.path.join(out_dir, "convert_redteam_en.py"), is_english=True)

print("Camouflage Applied Successfully.")
