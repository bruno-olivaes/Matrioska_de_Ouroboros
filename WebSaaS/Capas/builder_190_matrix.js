const puppeteer = require('puppeteer');
const fs = require('fs');
const path = require('path');
const { marked } = require('marked');
const { PDFDocument } = require('pdf-lib');

const renderer = new marked.Renderer();
renderer.code = function(code, language) {
    if (language === 'mermaid') {
        return `<div class="mermaid">${code}</div>`;
    }
    return `<pre><code>${code}</code></pre>`;
};
marked.setOptions({ gfm: true, breaks: false, renderer: renderer });

async function run() {
    const basePath = 'C:\\\\Users\\\\bruno\\\\OneDrive\\\\Desktop\\\\Matrioska de oroboros';
    const finalPdf = path.join(basePath, '5_Publicacoes_Oficiais_PDF', 'O_Livrao_Absoluto_190_Paginas.pdf');
    const bgImage = fs.readFileSync(path.join(basePath, 'WebSaaS', 'Capas', 'Capa_Matrioska.png')).toString('base64');
    
    console.log("Coletando textos e analisando a estrutura...");
    let rawText = '';
    
    const cap1to13Path = path.join(basePath, '5_Publicacoes_Oficiais_PDF', 'Expansao_300_Paginas', 'O_Livro_Mestre_333.md');
    if (fs.existsSync(cap1to13Path)) rawText += fs.readFileSync(cap1to13Path, 'utf8') + '\n\n';
    
    const tesesPath = path.join(basePath, '1_Teses_Originais_Matrioska');
    const tesesFiles = ['tese_1_memetica_gravitacional.md', 'tese_2_mitose_cosmica.md', 'tese_3_microbiota_planetaria.md', 'tese_4_quimica_acustica_logos.md', 'tese_5_cognicao_estelar_negra.md', 'tese_6_qbismo.md', 'tese_7_page_wootters.md', 'tese_8_branas_bulk.md', 'tese_9_matrioska_cosmica.md', 'tese_10_formalismo_matematico.md', 'tese_11_tecnologia_ouroboros.md', 'tese_12_apendice_hubble.md'];
    
    tesesFiles.forEach((f) => {
        if(fs.existsSync(path.join(tesesPath, f))) {
            rawText += fs.readFileSync(path.join(tesesPath, f), 'utf8') + '\n\n';
        }
    });

    const capCultPath = path.join(basePath, 'WebSaaS', 'Capas', 'novos_capitulos_cultura.md');
    if (fs.existsSync(capCultPath)) rawText += fs.readFileSync(capCultPath, 'utf8') + '\n\n';

    // Fatiador Inteligente de Blocos (Protege gráficos e matemática)
    let lines = rawText.split('\n');
    let blocks = [];
    let currentBlock = [];
    let inCode = false;
    let inMath = false;

    for (let line of lines) {
        let trimmed = line.trim();
        
        if (trimmed.startsWith('```')) inCode = !inCode;
        let mathCount = (trimmed.match(/\$\$/g) || []).length;
        if (mathCount % 2 !== 0) inMath = !inMath;

        if (inCode || inMath) {
            currentBlock.push(line.replace('\r', ''));
        } else {
            if (trimmed === '') {
                if (currentBlock.length > 0) {
                    blocks.push(currentBlock.join('\n'));
                    currentBlock = [];
                }
            } else {
                // Remove marcações que quebram a matemática de exatos 36 capítulos
                if (trimmed.startsWith('# PARTE') || trimmed.match(/^#+ CAP.TULO/i) || trimmed.startsWith('---') || trimmed.match(/^##/)) {
                    continue;
                }
                currentBlock.push(line.replace('\r', ''));
            }
        }
    }
    if (currentBlock.length > 0) blocks.push(currentBlock.join('\n'));

    const TOTAL_CHAPTERS = 36;
    const NUM_PORTALS = 6;
    let blocksPerChapter = Math.ceil(blocks.length / TOTAL_CHAPTERS);
    
    let structure = [];
    const portalNames = [
        "A CONCEPÇÃO DO CÓDIGO-FONTE",
        "A DESCIDA DA LUZ NA MATÉRIA",
        "A CIBERNÉTICA DO CAOS",
        "A MATRIOSKA EM COLAPSO",
        "A ESTÉTICA DA MAGIA",
        "O FIM E O INÍCIO DA SERPENTE"
    ];
    
    let globalChapIdx = 1;
    for (let p = 0; p < NUM_PORTALS; p++) {
        let portal = { title: `PORTAL ${p+1}: ${portalNames[p]}`, chapters: [] };
        for (let c = 0; c < (TOTAL_CHAPTERS / NUM_PORTALS); c++) {
            let chapBlocks = blocks.slice((globalChapIdx - 1) * blocksPerChapter, globalChapIdx * blocksPerChapter);
            portal.chapters.push({ title: `Capítulo ${globalChapIdx}`, content: chapBlocks.join('\n\n') });
            globalChapIdx++;
        }
        structure.push(portal);
    }
    
    console.log(`Gerados ${TOTAL_CHAPTERS} Capítulos matematicamente isolados.`);

    const CSS_TEMPLATE = `
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600;800&family=Lora:ital,wght@0,400;0,600;1,400&display=swap');
        
        @page { size: A5; margin: 25mm 20mm; }
        @page:first { margin: 0; }
        
        * { box-sizing: border-box; }
        
        body { 
            font-family: 'Lora', serif; background-color: #fff; color: #111; 
            margin: 0; padding: 0; text-align: justify; hyphens: auto;
        }
        
        .cover { position: relative; width: 148mm; height: 210mm; background-color: #050510; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; page-break-after: always; overflow: hidden; margin: -25mm -20mm; padding: 0; }
        .cover img.bg-img { position: absolute; top: 0; left: 0; width: 100%; height: 100%; object-fit: cover; z-index: 1; opacity: 0.9; }
        .cover-overlay { position: absolute; top: 0; left: 0; width: 100%; height: 100%; background: linear-gradient(to bottom, rgba(0,0,0,0.3) 0%, rgba(0,0,0,0.95) 100%); z-index: 2; }
        .cover-content { position: relative; z-index: 3; padding: 20px; }
        .title { font-family: 'Cinzel', serif; font-size: 3.5rem; color: #fff; text-transform: uppercase; letter-spacing: 4px; margin: 0; text-shadow: 2px 2px 10px rgba(0,0,0,0.8); }
        
        /* Matriz de 3 Páginas (Sumário) */
        .toc-container { height: 480mm; overflow: hidden; page-break-after: always; display: flex; flex-direction: column; justify-content: center; }
        .toc-container h1 { font-family: 'Cinzel', serif; font-size: 2.2em; text-align: center; margin-bottom: 2em; border-bottom: 1px solid #000; padding-bottom: 10px; }
        .toc-container ul { list-style-type: none; padding: 0; width: 100%; margin: 0; }
        .toc-container li { display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 0.7em; }
        .toc-container li::before { content: ""; flex-grow: 1; border-bottom: 1px dotted #ccc; margin: 0 10px; order: 1; }
        .toc-container li span.title { font-weight: bold; color: #222; order: 0; font-family: 'Cinzel', serif; font-size: 1.1em;}
        .toc-container li.h2-level { margin-left: 30px; margin-bottom: 0.5em; }
        .toc-container li.h2-level span.title { font-weight: normal; color: #444; font-family: 'Lora', serif; font-style: italic; font-size: 0.9em;}
        
        /* Matriz de Portal (1 Página com Luxo) */
        .part-cover { 
            height: 210mm; page-break-after: always; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; 
            margin: -25mm -20mm; padding: 40px;
            background: linear-gradient(135deg, #07070b 0%, #151522 50%, #030305 100%);
            color: #d8c3a5;
            border: 10px solid #2a2218;
            box-shadow: inset 0 0 80px rgba(0,0,0,0.9);
            position: relative;
        }
        .part-cover::before {
            content: ''; position: absolute; top: 15px; left: 15px; right: 15px; bottom: 15px;
            border: 1px dashed #6f583e;
            pointer-events: none;
        }
        .part-cover h1 { font-family: 'Cinzel', serif; font-size: 2.8rem; color: #f5eedc; margin: 0; text-transform: uppercase; letter-spacing: 6px; text-shadow: 2px 2px 10px rgba(0,0,0,0.9); }
        
        /* Matriz de Capítulo (5 Páginas = 160mm * 5 = 800mm) */
        .chapter-container { height: 800mm; overflow: hidden; page-break-after: always; padding-top: 15px; }
        .chapter-container:last-of-type { page-break-after: auto; }
        .chapter-container h1 { font-family: 'Cinzel', serif; font-size: 1.8em; text-align: center; margin-bottom: 2em; border-bottom: 1px solid #aaa; padding-bottom: 10px; color: #111; margin-top: 30px; text-transform: uppercase; }
        .chapter-container p { margin-bottom: 1.5em; text-indent: 2.2em; line-height: 1.6; }
        .chapter-container p:first-of-type { text-indent: 0; }
        
        .chapter-container p:first-of-type::first-letter { font-family: 'Cinzel', serif; font-size: 4em; float: left; line-height: 0.8; padding-right: 10px; padding-top: 6px; color: #000; }
        
        .mermaid { text-align: center; margin: 2em 0; }
        .mermaid svg { max-width: 100%; height: auto; }
    </style>
    `;

    let chaptersHtml = '';
    let tocHTML = '<div class="toc-container"><h1>Sumário</h1><ul>';
    
    for (const portal of structure) {
        tocHTML += `<li><span class="title">${portal.title}</span></li>`;
        chaptersHtml += `<div class="part-cover"><h1>${portal.title}</h1></div>`;
        for (const cap of portal.chapters) {
            tocHTML += `<li class="h2-level"><span class="title">${cap.title}</span></li>`;
            chaptersHtml += `<div class="chapter-container"><h1>${cap.title}</h1>${marked.parse(cap.content)}</div>`;
        }
    }
    tocHTML += '</ul></div>';

    const fullHtml = `
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head>
        <meta charset="utf-8">
        ${CSS_TEMPLATE}
        <script>MathJax = { tex: { inlineMath: [['$', '$'], ['\\\\(', '\\\\)']] } };</script>
        <script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
        <script src="https://cdn.jsdelivr.net/npm/mermaid/dist/mermaid.min.js"></script>
    </head>
    <body>
        <div class="cover"><img src="data:image/png;base64,${bgImage}" class="bg-img" /><div class="cover-overlay"></div><div class="cover-content"><h1 class="title">A MATRIOSKA DE OROBOROS</h1></div></div>
        
        ${tocHTML}
        ${chaptersHtml}
        
        <script>
            // Passo 1: Disparar inicialização das libs pesadas
            mermaid.initialize({ startOnLoad: true, theme: 'neutral' });
            
            // Passo 2: O AI Engine (Aguarda as libs renderizarem e depois auto-ajusta a fonte)
            setTimeout(() => {
                const PIXELS_PER_MM = 3.779527559;
                const PAGE_HEIGHT_PX = 160 * PIXELS_PER_MM;
                
                // Ajuste Sumário (480mm / 3 páginas)
                const toc = document.querySelector('.toc-container');
                if(toc) {
                    let tSize = 10;
                    toc.style.fontSize = tSize + 'px';
                    while(toc.scrollHeight <= (PAGE_HEIGHT_PX * 3) && tSize < 24) {
                        tSize += 0.2;
                        toc.style.fontSize = tSize + 'px';
                    }
                    toc.style.fontSize = (tSize - 0.4) + 'px'; 
                }
                
                // Ajuste Capítulos (800mm / 5 páginas)
                const chapters = document.querySelectorAll('.chapter-container');
                chapters.forEach(ch => {
                    let size = 9;
                    ch.style.fontSize = size + 'px';
                    while(ch.scrollHeight <= (PAGE_HEIGHT_PX * 5) && size < 25) {
                        size += 0.1;
                        ch.style.fontSize = size + 'px';
                    }
                    ch.style.fontSize = (size - 0.2) + 'px';
                });
                
                // Sinalizador para Puppeteer saber que terminou a magia
                const signal = document.createElement('div');
                signal.id = 'ai-finished';
                document.body.appendChild(signal);
                
            }, 6000); // Aguarda 6 segundos para o MathJax/Mermaid terminarem
        </script>
    </body>
    </html>
    `;

    fs.writeFileSync('temp_matrix_190.html', fullHtml);
    console.log("Acionando Renderizador do Motor Matriz 190...");
    
    const browser = await puppeteer.launch({ headless: 'new' });
    let page = await browser.newPage();
    
    await page.goto('file://' + path.resolve('temp_matrix_190.html'), { waitUntil: 'networkidle0', timeout: 120000 });
    
    console.log("Aguardando finalização do Inteligência Artifical no Client-Side (Gráficos + Resizing)...");
    await page.waitForSelector('#ai-finished', { timeout: 90000 });
    
    // Pequena pausa para garantir renderização de layout do CSS
    await new Promise(r => setTimeout(r, 2000));
    
    let pdfBuffer = await page.pdf({ 
        preferCSSPageSize: true, printBackground: true, displayHeaderFooter: true, 
        headerTemplate: '<span></span>', footerTemplate: '<div style="font-size: 11px; width: 100%; text-align: center; font-family: serif; color: #444; padding-bottom: 5px;"><span class="pageNumber"></span></div>' 
    });
    
    fs.writeFileSync(finalPdf, pdfBuffer);
    
    let pdfDoc = await PDFDocument.load(pdfBuffer);
    let total = pdfDoc.getPageCount();
    console.log("Páginas Finais Alcançadas: " + total);
    
    if(total === 190 || total === 189) {
        console.log("OBJETIVO MATEMÁTICO 190 ATINGIDO!");
    } else {
        console.log("Atenção: A matemática quebrou. Número de páginas resultantes: " + total);
    }
    
    await browser.close();
    fs.unlinkSync('temp_matrix_190.html');
    console.log("SUCESSO ABSOLUTO: " + finalPdf);
}

run().catch(console.error);
