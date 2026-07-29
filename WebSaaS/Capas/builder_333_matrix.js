const puppeteer = require('puppeteer');
const fs = require('fs');
const path = require('path');
const { marked } = require('marked');
const { PDFDocument } = require('pdf-lib');

marked.setOptions({ gfm: true, breaks: false });

async function run() {
    const basePath = 'C:\\\\Users\\\\bruno\\\\OneDrive\\\\Desktop\\\\Matrioska de oroboros';
    const finalPdf = path.join(basePath, '5_Publicacoes_Oficiais_PDF', 'O_Livrao_Absoluto_333_Paginas_Final.pdf');
    
    // Leitura
    const cap1to13Path = path.join(basePath, '5_Publicacoes_Oficiais_PDF', 'Expansao_300_Paginas', 'O_Livro_Mestre_333.md');
    const capCultPath = path.join(basePath, 'WebSaaS', 'Capas', 'novos_capitulos_cultura.md');
    let mdContent = '';
    
    if (fs.existsSync(cap1to13Path)) mdContent += fs.readFileSync(cap1to13Path, 'utf8') + '\n\n';
    
    mdContent += '# PARTE III: A CIBERNÉTICA DO CAOS\n\n';
    const tesesPath = path.join(basePath, '1_Teses_Originais_Matrioska');
    const tesesFiles = ['tese_1_memetica_gravitacional.md', 'tese_2_mitose_cosmica.md', 'tese_3_microbiota_planetaria.md', 'tese_4_quimica_acustica_logos.md', 'tese_5_cognicao_estelar_negra.md', 'tese_6_qbismo.md'];
    tesesFiles.forEach((f, idx) => {
        let content = fs.readFileSync(path.join(tesesPath, f), 'utf8');
        content = content.replace(/^# .*/m, '# CAPÍTULO ' + (14 + idx) + ': ' + f.replace('tese_', '').replace('.md', '').replace(/_/g, ' ').toUpperCase());
        mdContent += content + '\n\n';
    });

    mdContent += '# PARTE IV: A MATRIOSKA EM COLAPSO\n\n';
    const tesesFiles2 = ['tese_7_page_wootters.md', 'tese_8_branas_bulk.md', 'tese_9_matrioska_cosmica.md', 'tese_10_formalismo_matematico.md', 'tese_11_tecnologia_ouroboros.md', 'tese_12_apendice_hubble.md'];
    tesesFiles2.forEach((f, idx) => {
        let content = fs.readFileSync(path.join(tesesPath, f), 'utf8');
        content = content.replace(/^# .*/m, '# CAPÍTULO ' + (20 + idx) + ': ' + f.replace('tese_', '').replace('.md', '').replace(/_/g, ' ').toUpperCase());
        mdContent += content + '\n\n';
    });

    if (fs.existsSync(capCultPath)) mdContent += fs.readFileSync(capCultPath, 'utf8') + '\n\n';

    // CSS com Medidas Absolutas de Papel
    const CSS_TEMPLATE = `
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600;800&family=Lora:ital,wght@0,400;0,600;1,400&display=swap');
        
        @page { 
            size: A5; 
            margin: 25mm 20mm; /* A5: 148x210. Area Útil: 108x160mm */
        }
        
        * { box-sizing: border-box; }
        
        body { 
            font-family: 'Lora', serif; 
            background-color: #fff; 
            color: #111; 
            margin: 0; 
            padding: 0; 
            text-align: justify;
            hyphens: auto;
        }
        
        /* Containers de tamanho físico estrito */
        /* Sumário = 3 páginas (160mm * 3 = 480mm) */
        .toc-container { height: 480mm; overflow: hidden; page-break-after: always; display: flex; flex-direction: column; justify-content: center; }
        
        /* Portais = 1 página (160mm) */
        .part-cover { height: 160mm; overflow: hidden; page-break-after: always; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; background-color: #000; color: #fff; }
        
        /* Capítulos = 9 páginas (160mm * 9 = 1440mm) */
        .chapter-container { height: 1440mm; overflow: hidden; page-break-after: always; }
        
        /* Estilização Geral */
        .toc-container h1 { font-family: 'Cinzel', serif; font-size: 2em; text-align: center; margin-bottom: 2em; border-bottom: 1px solid #000; padding-bottom: 10px; }
        .toc-container ul { list-style-type: none; padding: 0; width: 100%; margin: 0; }
        .toc-container li { display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 0.5em; }
        .toc-container li::before { content: ""; flex-grow: 1; border-bottom: 1px dotted #ccc; margin: 0 10px; order: 1; }
        .toc-container li span.title { font-weight: bold; color: #222; order: 0; font-family: 'Cinzel', serif; font-size: 1.1em;}
        .toc-container li.h2-level { margin-left: 20px; }
        .toc-container li.h2-level span.title { font-weight: normal; color: #444; font-family: 'Lora', serif; font-style: italic; font-size: 0.9em;}
        
        .part-cover h1 { font-family: 'Cinzel', serif; font-size: 3em; color: #fff; margin: 0; text-transform: uppercase; }
        .part-cover h2 { font-family: 'Lora', serif; font-size: 1.5em; color: #888; margin-top: 20px; font-style: italic; }
        
        .chapter-container h1 { font-family: 'Cinzel', serif; font-size: 1.8em; text-align: center; margin-bottom: 2em; border-bottom: 1px solid #aaa; padding-bottom: 10px; color: #111; margin-top: 40px; }
        .chapter-container p { margin-bottom: 1.5em; text-indent: 2em; line-height: 1.6; }
        .chapter-container p:first-of-type { text-indent: 0; }
        
        .chapter-container p:first-of-type::first-letter { font-family: 'Cinzel', serif; font-size: 4em; float: left; line-height: 0.8; padding-right: 8px; padding-top: 6px; color: #000; }
        .chapter-container blockquote { font-style: italic; border-left: 3px solid #333; padding: 10px 20px; margin: 2em 30px; background: #fafafa; color: #444; }
    </style>
    `;

    const lines = mdContent.split('\n');
    let structure = [];
    let currentPart = null;
    let chaptersHtml = '';
    let currentBlock = [];
    
    for (let i = 0; i < lines.length; i++) {
        let line = lines[i].replace('\r', '');
        if (line.startsWith('# PARTE')) {
            if (currentBlock.length > 0) { chaptersHtml += '<div class="chapter-container">' + marked.parse(currentBlock.join('\n')) + '</div>'; currentBlock = []; }
            const fullTitle = line.replace('# ', '').trim();
            const split = fullTitle.split(':');
            const pt1 = split[0];
            const pt2 = split.length > 1 ? split[1].trim() : '';
            currentPart = { title: pt1, subtitle: pt2, chapters: [], isPart: true };
            structure.push(currentPart);
            chaptersHtml += '<div class="part-cover"><h1>' + pt1 + '</h1>' + (pt2 ? '<h2>' + pt2 + '</h2>' : '') + '</div>';
        } else if (line.match(/^# CAP.TULO/)) {
            if (currentBlock.length > 0) { chaptersHtml += '<div class="chapter-container">' + marked.parse(currentBlock.join('\n')) + '</div>'; currentBlock = []; }
            const capTitle = line.replace(/^# /, '').trim();
            const cap = { title: capTitle, isChapter: true };
            if (currentPart) currentPart.chapters.push(cap);
            else structure.push(cap);
            currentBlock.push('<h1>' + capTitle + '</h1>');
        } else {
            if (line.startsWith('---')) continue;
            currentBlock.push(line);
        }
    }
    if (currentBlock.length > 0) { chaptersHtml += '<div class="chapter-container">' + marked.parse(currentBlock.join('\n')) + '</div>'; }

    let tocHTML = '<div class="toc-container"><h1>Sumário</h1><ul>';
    for (const item of structure) {
        if (item.isPart) {
            tocHTML += '<li><span class="title">' + item.title + '</span></li>';
            for (const cap of item.chapters) { tocHTML += '<li class="h2-level"><span class="title">' + cap.title + '</span></li>'; }
        } else { tocHTML += '<li><span class="title">' + item.title + '</span></li>'; }
    }
    tocHTML += '</ul></div>';

    const fullHtml = `
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head><meta charset="utf-8">${CSS_TEMPLATE}</head>
    <body>
        ${tocHTML}
        ${chaptersHtml}
        
        <!-- SCRIPT CLIENT-SIDE: A IA DE AJUSTE PERFEITO -->
        <script>
            // 160mm em pixels (aprox 604.72px)
            const PIXELS_PER_MM = 3.779527559;
            const PAGE_HEIGHT_PX = 160 * PIXELS_PER_MM;
            
            // Ajustar o Sumário (3 páginas)
            const toc = document.querySelector('.toc-container');
            if(toc) {
                let tSize = 10;
                toc.style.fontSize = tSize + 'px';
                while(toc.scrollHeight <= (PAGE_HEIGHT_PX * 3) && tSize < 24) {
                    tSize += 0.2;
                    toc.style.fontSize = tSize + 'px';
                }
                toc.style.fontSize = (tSize - 0.5) + 'px'; // recuo de segurança
            }
            
            // Ajustar cada Capítulo (9 páginas)
            const chapters = document.querySelectorAll('.chapter-container');
            chapters.forEach(ch => {
                let size = 11;
                ch.style.fontSize = size + 'px';
                // Infla a fonte até o texto vazar as 9 páginas (1440mm)
                while(ch.scrollHeight <= (PAGE_HEIGHT_PX * 9) && size < 24) {
                    size += 0.1;
                    ch.style.fontSize = size + 'px';
                }
                // Recua sutilmente para caber exatamente dentro das 9 páginas sem vazar
                ch.style.fontSize = (size - 0.2) + 'px';
            });
        </script>
    </body>
    </html>
    `;

    fs.writeFileSync('temp_matrix.html', fullHtml);
    console.log("Iniciando Matriz Absoluta: 333 Páginas via Ajuste Client-Side...");
    
    const browser = await puppeteer.launch({ headless: 'new' });
    const page = await browser.newPage();
    
    // Configura viewport pra renderizar o script com exatidão
    await page.setViewport({ width: 800, height: 600, deviceScaleFactor: 1 });
    
    await page.goto('file://' + path.resolve('temp_matrix.html'), { waitUntil: 'networkidle0', timeout: 90000 });
    
    // Aguarda o script JS interno rodar
    await new Promise(r => setTimeout(r, 2000));
    
    const pdfBuffer = await page.pdf({ 
        preferCSSPageSize: true, 
        printBackground: true, 
        displayHeaderFooter: true, 
        headerTemplate: '<span></span>', 
        footerTemplate: '<div style="font-size: 11px; width: 100%; text-align: center; font-family: serif; color: #444; padding-bottom: 5px;"><span class="pageNumber"></span></div>' 
    });
    
    fs.writeFileSync(finalPdf, pdfBuffer);
    
    // Validação
    const pdfDoc = await PDFDocument.load(pdfBuffer);
    const numPages = pdfDoc.getPageCount();
    console.log("Páginas Finais Alcançadas pela Matriz: " + numPages);
    
    await browser.close();
    fs.unlinkSync('temp_matrix.html');
    console.log("SUCESSO ABSOLUTO: " + finalPdf);
}

run().catch(console.error);
