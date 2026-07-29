const puppeteer = require('puppeteer');
const fs = require('fs');
const path = require('path');
const { marked } = require('marked');
const { PDFDocument } = require('pdf-lib');

// Interceptar código Mermaid para renderização Client-Side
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
    const finalPdf = path.join(basePath, '5_Publicacoes_Oficiais_PDF', 'O_Livrao_Absoluto_225_Paginas.pdf');
    const bgImage = fs.readFileSync(path.join(basePath, 'WebSaaS', 'Capas', 'Capa_Matrioska.png')).toString('base64');
    
    console.log("Coletando textos brutos e identificando Capítulos Reais...");
    let rawText = '';
    
    const cap1to13Path = path.join(basePath, '5_Publicacoes_Oficiais_PDF', 'Expansao_300_Paginas', 'O_Livro_Mestre_333.md');
    if (fs.existsSync(cap1to13Path)) rawText += fs.readFileSync(cap1to13Path, 'utf8') + '\n\n';
    
    const tesesPath = path.join(basePath, '1_Teses_Originais_Matrioska');
    const tesesFiles = ['tese_1_memetica_gravitacional.md', 'tese_2_mitose_cosmica.md', 'tese_3_microbiota_planetaria.md', 'tese_4_quimica_acustica_logos.md', 'tese_5_cognicao_estelar_negra.md', 'tese_6_qbismo.md', 'tese_7_page_wootters.md', 'tese_8_branas_bulk.md', 'tese_9_matrioska_cosmica.md', 'tese_10_formalismo_matematico.md', 'tese_11_tecnologia_ouroboros.md', 'tese_12_apendice_hubble.md'];
    
    tesesFiles.forEach((f, idx) => {
        if(fs.existsSync(path.join(tesesPath, f))) {
            let content = fs.readFileSync(path.join(tesesPath, f), 'utf8');
            content = content.replace(/^# .*/m, '# CAPÍTULO ' + (14 + idx) + ': ' + f.replace('tese_', '').replace('.md', '').replace(/_/g, ' ').toUpperCase());
            rawText += content + '\n\n';
        }
    });

    const capCultPath = path.join(basePath, 'WebSaaS', 'Capas', 'novos_capitulos_cultura.md');
    if (fs.existsSync(capCultPath)) rawText += fs.readFileSync(capCultPath, 'utf8') + '\n\n';

    // Extrair Capítulos Inteiros sem Fatiar!
    let lines = rawText.split('\n');
    let realChapters = [];
    let currentChap = [];
    let title = "Introdução";

    for(let line of lines) {
        let cleanLine = line.replace('\\r', '').trim();
        // Ignora marcadores antigos de parte
        if (cleanLine.startsWith('# PARTE')) continue;
        
        // Novo capítulo detectado
        if (cleanLine.match(/^#+ CAP.TULO/i)) {
            if (currentChap.length > 0) {
                realChapters.push({ title: title, content: currentChap.join('\n') });
                currentChap = [];
            }
            title = cleanLine.replace(/^#+ /, '').trim();
        } else {
            currentChap.push(line.replace('\r', ''));
        }
    }
    if (currentChap.length > 0) {
        realChapters.push({ title: title, content: currentChap.join('\n') });
    }

    // Dividir os capítulos reais através de 6 Portais
    const NUM_PORTALS = 6;
    let structure = [];
    const portalNames = [
        "A CONCEPÇÃO DO CÓDIGO-FONTE",
        "A DESCIDA DA LUZ NA MATÉRIA",
        "A CIBERNÉTICA DO CAOS",
        "A MATRIOSKA EM COLAPSO",
        "A ESTÉTICA DA MAGIA",
        "O FIM E O INÍCIO DA SERPENTE"
    ];
    
    let chapsPerPortal = Math.ceil(realChapters.length / NUM_PORTALS);
    for (let p = 0; p < NUM_PORTALS; p++) {
        structure.push({
            title: `PORTAL ${p+1}: ${portalNames[p]}`,
            chapters: realChapters.slice(p * chapsPerPortal, (p + 1) * chapsPerPortal)
        });
    }

    console.log(`Identificados ${realChapters.length} Capítulos Naturais em ${NUM_PORTALS} Portais.`);

    // CSS Literário (O Texto Flui Naturalmente)
    const CSS_TEMPLATE = `
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600;800&family=Lora:ital,wght@0,400;0,600;1,400&display=swap');
        
        @page { size: A5; margin: 25mm 20mm; }
        @page:first { margin: 0; }
        
        * { box-sizing: border-box; }
        
        body { 
            font-family: 'Lora', serif; background-color: #fff; color: #111; 
            margin: 0; padding: 0; text-align: justify; hyphens: auto;
            font-size: 14.5px; line-height: 1.6;
        }
        
        /* A CAPA */
        .cover { position: relative; width: 148mm; height: 210mm; background-color: #050510; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; page-break-after: always; overflow: hidden; margin: -25mm -20mm; padding: 0; }
        .cover img.bg-img { position: absolute; top: 0; left: 0; width: 100%; height: 100%; object-fit: cover; z-index: 1; opacity: 0.9; }
        .cover-overlay { position: absolute; top: 0; left: 0; width: 100%; height: 100%; background: linear-gradient(to bottom, rgba(0,0,0,0.3) 0%, rgba(0,0,0,0.95) 100%); z-index: 2; }
        .cover-content { position: relative; z-index: 3; padding: 20px; }
        .title { font-family: 'Cinzel', serif; font-size: 3.5rem; color: #fff; text-transform: uppercase; letter-spacing: 4px; margin: 0; text-shadow: 2px 2px 10px rgba(0,0,0,0.8); }
        
        .toc-container { page-break-after: always; padding: 20px 0; }
        .toc-container h1 { font-family: 'Cinzel', serif; font-size: 2.2em; text-align: center; margin-bottom: 2em; border-bottom: 1px solid #000; padding-bottom: 10px; }
        .toc-container ul { list-style-type: none; padding: 0; width: 100%; margin: 0; }
        .toc-container li { display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 0.7em; }
        .toc-container li::before { content: ""; flex-grow: 1; border-bottom: 1px dotted #ccc; margin: 0 10px; order: 1; }
        .toc-container li span.title { font-weight: bold; color: #222; order: 0; font-family: 'Cinzel', serif; font-size: 1.1em;}
        .toc-container li.h2-level { margin-left: 30px; margin-bottom: 0.5em; }
        .toc-container li.h2-level span.title { font-weight: normal; color: #444; font-family: 'Lora', serif; font-style: italic; font-size: 0.9em;}
        
        .part-cover { height: 210mm; page-break-before: always; page-break-after: always; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; background-color: #000; color: #fff; margin: -25mm -20mm; padding: 20px;}
        .part-cover h1 { font-family: 'Cinzel', serif; font-size: 2.5em; color: #fff; margin: 0; padding: 0 20px; }
        
        .chapter { page-break-before: always; padding-top: 30px; }
        .chapter h1.chap-title { font-family: 'Cinzel', serif; font-size: 1.8em; text-align: center; margin-bottom: 2.5em; border-bottom: 1px solid #aaa; padding-bottom: 10px; color: #111; margin-top: 50px; text-transform: uppercase; }
        .chapter p { margin-bottom: 1.5em; text-indent: 2.2em; }
        .chapter p:first-of-type { text-indent: 0; }
        
        .chapter p:first-of-type::first-letter { font-family: 'Cinzel', serif; font-size: 4em; float: left; line-height: 0.8; padding-right: 10px; padding-top: 6px; color: #000; }
        
        .mermaid { text-align: center; margin: 2em 0; page-break-inside: avoid; }
        .mermaid svg { max-width: 100%; height: auto; }
        
        /* Apêndice de Preenchimento */
        .black-pad-page {
            page-break-before: always;
            width: 100%; height: 160mm;
            display: flex; flex-direction: column; justify-content: flex-start; align-items: center; padding-top: 20px;
        }
        .black-pad-page h2 { font-family: 'Cinzel', serif; font-size: 1rem; letter-spacing: 5px; color: #666; border-bottom: 1px solid #ccc; padding-bottom: 10px; margin-bottom: 40px; }
        .lines { width: 100%; flex-grow: 1; background-image: repeating-linear-gradient(transparent, transparent 31px, #ddd 31px, #ddd 32px); }
    </style>
    `;

    // MONTAGEM DO HTML
    let chaptersHtml = '';
    let tocHTML = '<div class="toc-container"><h1>Sumário</h1><ul>';
    
    for (const portal of structure) {
        tocHTML += `<li><span class="title">${portal.title}</span></li>`;
        chaptersHtml += `<div class="part-cover"><h1>${portal.title}</h1></div>`;
        
        for (const cap of portal.chapters) {
            tocHTML += `<li class="h2-level"><span class="title">${cap.title}</span></li>`;
            chaptersHtml += `<div class="chapter"><h1 class="chap-title">${cap.title}</h1>${marked.parse(cap.content)}</div>`;
        }
    }
    tocHTML += '</ul></div>';

    const buildHTML = (paddingHtml = '') => `
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head>
        <meta charset="utf-8">
        ${CSS_TEMPLATE}
        <script>
        MathJax = { tex: { inlineMath: [['$', '$'], ['\\\\(', '\\\\)']] } };
        </script>
        <script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
        <script src="https://cdn.jsdelivr.net/npm/mermaid/dist/mermaid.min.js"></script>
    </head>
    <body>
        <div class="cover"><img src="data:image/png;base64,${bgImage}" class="bg-img" /><div class="cover-overlay"></div><div class="cover-content"><h1 class="title">A MATRIOSKA DE OROBOROS</h1></div></div>
        
        ${tocHTML}
        ${chaptersHtml}
        ${paddingHtml}
        
        <script>
            mermaid.initialize({ startOnLoad: true, theme: 'neutral' });
        </script>
    </body>
    </html>
    `;

    fs.writeFileSync('temp_natural.html', buildHTML(''));
    console.log("Iniciando Renderização Puppeteer (Aguardando Mermaid e MathJax)...");
    
    const browser = await puppeteer.launch({ headless: 'new' });
    let page = await browser.newPage();
    
    await page.goto('file://' + path.resolve('temp_natural.html'), { waitUntil: 'networkidle0', timeout: 120000 });
    await new Promise(r => setTimeout(r, 8000)); // Espera 8 segs para garantir q o Mermaid desenhou os SVGs e o MathJax rodou
    
    let pdfBuffer = await page.pdf({ 
        preferCSSPageSize: true, printBackground: true, displayHeaderFooter: true, 
        headerTemplate: '<span></span>', footerTemplate: '<div style="font-size: 11px; width: 100%; text-align: center; font-family: serif; color: #444; padding-bottom: 5px;"><span class="pageNumber"></span></div>' 
    });
    
    let pdfDoc = await PDFDocument.load(pdfBuffer);
    let basePages = pdfDoc.getPageCount();
    console.log("Páginas do Fluxo Natural: " + basePages);
    
    const TARGET = 225;
    if (basePages < TARGET) {
        let diff = TARGET - basePages;
        console.log(`Faltam ${diff} páginas para 225. Injetando Apêndice de Anotações...`);
        
        let padHtml = '<div class="part-cover"><h1>APÊNDICE</h1><h2>O Código-Fonte Pessoal</h2></div>';
        for (let i = 0; i < (diff - 1); i++) {
            padHtml += '<div class="black-pad-page"><h2>ANOTAÇÕES DO LEITOR</h2><div class="lines"></div></div>';
        }
        
        fs.writeFileSync('temp_natural_pad.html', buildHTML(padHtml));
        await page.goto('file://' + path.resolve('temp_natural_pad.html'), { waitUntil: 'networkidle0', timeout: 120000 });
        await new Promise(r => setTimeout(r, 8000));
        
        pdfBuffer = await page.pdf({ preferCSSPageSize: true, printBackground: true, displayHeaderFooter: true, headerTemplate: '<span></span>', footerTemplate: '<div style="font-size: 11px; width: 100%; text-align: center; font-family: serif; color: #444; padding-bottom: 5px;"><span class="pageNumber"></span></div>' });
        pdfDoc = await PDFDocument.load(pdfBuffer);
        console.log("Páginas Finais: " + pdfDoc.getPageCount());
    }
    
    fs.writeFileSync(finalPdf, pdfBuffer);
    await browser.close();
    
    if (fs.existsSync('temp_natural.html')) fs.unlinkSync('temp_natural.html');
    if (fs.existsSync('temp_natural_pad.html')) fs.unlinkSync('temp_natural_pad.html');
    
    console.log("SUCESSO ABSOLUTO: " + finalPdf);
}

run().catch(console.error);
