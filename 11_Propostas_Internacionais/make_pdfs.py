from fpdf import FPDF
import glob
import os

class PDF(FPDF):
    def header(self):
        self.set_font('helvetica', 'B', 15)
        self.set_text_color(26, 54, 93) # Dark blue
        self.cell(0, 10, 'OUROBOROS TOPOLOGICAL FRAMEWORK', border=False, ln=True, align='C')
        self.set_font('helvetica', 'I', 10)
        self.set_text_color(100, 100, 100)
        self.cell(0, 10, 'Formal Deep Tech Research Proposal', border=False, ln=True, align='C')
        self.line(10, 30, 200, 30)
        self.ln(15)

    def footer(self):
        self.set_y(-15)
        self.set_font('helvetica', 'I', 8)
        self.set_text_color(128)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def create_pdf_from_md(md_file):
    pdf = PDF()
    pdf.add_page()
    
    with open(md_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    for line in lines:
        line = line.strip()
        if not line:
            pdf.ln(5)
            continue
            
        line = line.replace('**', '').replace('$', '').replace('`', '')
        
        if line.startswith('# '):
            pdf.set_font('helvetica', 'B', 16)
            pdf.set_text_color(45, 55, 72)
            pdf.multi_cell(0, 10, line[2:])
            pdf.ln(5)
        elif line.startswith('## '):
            pdf.set_font('helvetica', 'B', 14)
            pdf.set_text_color(45, 55, 72)
            pdf.multi_cell(0, 10, line[3:])
            pdf.ln(3)
        elif line.startswith('- '):
            pdf.set_font('helvetica', '', 11)
            pdf.set_text_color(20, 20, 20)
            # handle special characters for fpdf standard fonts
            line = line.encode('latin-1', 'replace').decode('latin-1')
            pdf.multi_cell(0, 7, "- " + line[2:])
        else:
            pdf.set_font('helvetica', '', 11)
            pdf.set_text_color(20, 20, 20)
            line = line.encode('latin-1', 'replace').decode('latin-1')
            pdf.multi_cell(0, 7, line)
            
    out_name = md_file.replace('.md', '.pdf')
    pdf.output(out_name)
    print(f"Generated {out_name}")

for file in glob.glob("*.md"):
    if "Gabarito" not in file:
        create_pdf_from_md(file)
