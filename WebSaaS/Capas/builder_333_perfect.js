const puppeteer = require('puppeteer');
const fs = require('fs');
const path = require('path');
const { marked } = require('marked');
const { PDFDocument } = require('pdf-lib');

marked.setOptions({ gfm: true, breaks: false });

async function run() {
    const basePath = 'C:\\\\Users\\\\bruno\\\\OneDrive\\\\Desktop\\\\Matrioska de oroboros';
    const finalPdf = path.join(basePath, '5_Publicacoes_Oficiais_PDF', 'O_Livrao_Absoluto_333_Paginas_Final.pdf');
    const bgImage = fs.readFileSync(path.join(basePath, 'WebSaaS', 'Capas', 'Capa_Matrioska.png')).toString('base64');
    
    // Leitura do Conteúdo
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

    // CSS Perfeito de Tipografia Suíça
    const CSS_TEMPLATE = `
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600;800&family=Lora:ital,wght@0,400;0,600;1,400&display=swap');
        
        @page { size: A5; margin: 28mm 25mm; }
        @page:first { margin: 0mm !important; }
        
        * { box-sizing: border-box; }
        
        body { 
            font-family: 'Lora', serif; 
            background-color: #fff; 
            color: #111; 
            line-height: 1.6; 
            margin: 0; 
            padding: 0; 
            font-size: 14.5px; 
            text-align: justify;
            hyphens: auto;
        }
        
        /* Capa Full Bleed */
        .cover { position: relative; width: 100vw; height: 100vh; background-color: #050510; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; page-break-after: always; overflow: hidden; }
        .cover img.bg-img { position: absolute; top: 0; left: 0; width: 100%; height: 100%; object-fit: cover; z-index: 1; opacity: 0.9; }
        .cover-overlay { position: absolute; top: 0; left: 0; width: 100%; height: 100%; background: linear-gradient(to bottom, rgba(0,0,0,0.3) 0%, rgba(0,0,0,0.95) 100%); z-index: 2; }
        .cover-content { position: relative; z-index: 3; padding: 20px; }
        .title { font-family: 'Cinzel', serif; font-size: 3rem; color: #fff; text-transform: uppercase; letter-spacing: 4px; margin: 0; text-shadow: 2px 2px 10px rgba(0,0,0,0.8); }
        .subtitle { font-family: 'Cinzel', serif; font-size: 1.3rem; color: #4dc4ff; font-weight: 300; letter-spacing: 2px; margin-top: 15px; }
        .author { font-family: 'Cinzel', serif; font-size: 1rem; color: #a0a0a0; letter-spacing: 3px; margin-top: 60px; }
        
        /* Front Matter */
        .front-matter { page-break-after: always; display: flex; flex-direction: column; justify-content: center; align-items: center; height: 140mm; text-align: center; }
        .half-title h1 { font-family: 'Cinzel', serif; font-size: 1.8rem; letter-spacing: 4px; text-transform: uppercase; border: none; font-weight: 400; }
        .title-page h1 { font-family: 'Cinzel', serif; font-size: 2.5rem; margin-bottom: 0; }
        .title-page h2 { font-family: 'Cinzel', serif; font-size: 1.2rem; color: #555; margin-top: 10px; font-weight: 400; }
        .title-page h3 { font-family: 'Cinzel', serif; font-size: 1rem; margin-top: 150px; color: #333; }
        
        .copyright { justify-content: flex-end; align-items: flex-start; text-align: left; height: 90vh; font-size: 0.85em; color: #555; padding-bottom: 30px; }
        .epigraph blockquote { font-family: 'Lora', serif; font-style: italic; font-size: 1.1em; border: none; text-align: right; margin-left: 20%; background: none; }
        
        /* Partes */
        .part-cover { position: relative; width: 100%; height: 140mm; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; background-color: #000; color: #fff; page-break-before: always; page-break-after: always; }
        .part-cover h1 { font-family: 'Cinzel', serif; border: none; font-size: 2.2rem; color: #fff; margin: 0; }
        
        /* Sumário */
        .toc-container { page-break-after: always; padding: 10px 0; font-size: 0.9em; display: block; }
        .toc-container h1 { font-family: 'Cinzel', serif; font-size: 1.8rem; text-align: center; margin-bottom: 35px; border-bottom: 1px solid #000; padding-bottom: 15px; }
        .toc-container ul { list-style-type: none; padding: 0; width: 100%; }
        .toc-container li { margin-bottom: 10px; display: flex; justify-content: space-between; align-items: baseline; }
        .toc-container li::before { content: ""; flex-grow: 1; border-bottom: 1px dotted #ccc; margin: 0 10px; order: 1; }
        .toc-container li span.title { font-weight: bold; color: #222; order: 0; font-family: 'Cinzel', serif; }
        .toc-container li.h2-level { margin-left: 20px; font-size: 0.9em; margin-bottom: 6px; }
        .toc-container li.h2-level span.title { font-weight: normal; color: #444; font-family: 'Lora', serif; font-style: italic; }
        
        /* Capítulos e Drop Caps */
        .chapter { page-break-before: always; padding-top: 40px; } 
        .chapter-content > p:first-of-type::first-letter { font-family: 'Cinzel', serif; font-size: 3.6em; float: left; line-height: 0.8; padding-right: 8px; padding-top: 6px; color: #000; }
        h1.chapter-title { font-family: 'Cinzel', serif; font-size: 1.6rem; text-align: center; margin-bottom: 40px; border-bottom: 1px solid #aaa; padding-bottom: 15px; color: #111; }
        h2 { font-family: 'Cinzel', serif; color: #222; font-size: 1.3rem; margin-top: 2em; }
        h3 { font-family: 'Cinzel', serif; color: #444; font-size: 1.1rem; }
        p { margin-bottom: 1.2em; text-indent: 1.8em; }
        .chapter-content > p:first-of-type { text-indent: 0; }
        blockquote { font-style: italic; border-left: 3px solid #333; padding: 10px 20px; margin: 2em 25px; background: #fafafa; font-size: 0.95em; text-indent: 0; color: #444; }
        
        /* Paginas Negras de Preenchimento Final */
        .black-pad-page {
            page-break-before: always;
            width: 100%; height: 140mm;
            background-color: #000;
            color: #444;
            display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center;
        }
        .black-pad-page h2 {
            font-family: 'Cinzel', serif;
            font-size: 1rem;
            letter-spacing: 5px;
            color: #444;
            border-bottom: 1px solid #222;
            padding-bottom: 10px;
        }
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
            if (currentBlock.length > 0) { chaptersHtml += '<div class="chapter"><div class="chapter-content">' + marked.parse(currentBlock.join('\n')) + '</div></div>'; currentBlock = []; }
            const fullTitle = line.replace('# ', '').trim();
            const split = fullTitle.split(':');
            const pt1 = split[0];
            const pt2 = split.length > 1 ? split[1].trim() : '';
            currentPart = { title: pt1, subtitle: pt2, chapters: [], isPart: true };
            structure.push(currentPart);
            chaptersHtml += '<div class="part-cover"><h1>' + pt1 + '</h1>' + (pt2 ? '<h2>' + pt2 + '</h2>' : '') + '</div>';
        } else if (line.match(/^# CAP.TULO/)) {
            if (currentBlock.length > 0) { chaptersHtml += '<div class="chapter"><div class="chapter-content">' + marked.parse(currentBlock.join('\n')) + '</div></div>'; currentBlock = []; }
            const capTitle = line.replace(/^# /, '').trim();
            const cap = { title: capTitle, isChapter: true };
            if (currentPart) currentPart.chapters.push(cap);
            else structure.push(cap);
            currentBlock.push('<h1 class="chapter-title">' + capTitle + '</h1>');
        } else {
            if (line.startsWith('---')) continue;
            currentBlock.push(line);
        }
    }
    if (currentBlock.length > 0) { chaptersHtml += '<div class="chapter"><div class="chapter-content">' + marked.parse(currentBlock.join('\n')) + '</div></div>'; }

    let tocHTML = '<div class="toc-container"><h1>Sumário</h1><ul>';
    for (const item of structure) {
        if (item.isPart) {
            tocHTML += '<li><span class="title">' + item.title + '</span></li>';
            for (const cap of item.chapters) { tocHTML += '<li class="h2-level"><span class="title">' + cap.title + '</span></li>'; }
        } else { tocHTML += '<li><span class="title">' + item.title + '</span></li>'; }
    }
    tocHTML += '</ul></div>';

    const buildHTML = (paddingHtml = '') => `
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head><meta charset="utf-8">${CSS_TEMPLATE}</head>
    <body>
        <div class="cover"><img src="data:image/png;base64,${bgImage}" class="bg-img" /><div class="cover-overlay"></div><div class="cover-content"><h1 class="title">A MATRIOSKA DE OROBOROS</h1><h2 class="subtitle">O Livro Mestre Absoluto</h2><h3 class="author">BRUNO</h3></div></div>
        <div class="front-matter half-title"><h1>A Matrioska de Oroboros</h1></div>
        <div class="front-matter title-page"><h1>A MATRIOSKA DE OROBOROS</h1><h2>O Livro Mestre Absoluto</h2><h3>BRUNO</h3></div>
        <div class="front-matter copyright"><p>Copyright © 2026 Bruno Luçardo Olivaes.</p><p>Todos os direitos reservados.</p><p>Semente de Silício Editorial.</p><p><br>A reprodução mecânica deste código-fonte biológico é estritamente encorajada.</p></div>
        <div class="front-matter epigraph"><blockquote>"Se quiser entender os segredos do universo,<br>pense em termos de energia, frequência e vibração."<br><br>— Nikola Tesla</blockquote></div>
        ${tocHTML}
        ${chaptersHtml}
        ${paddingHtml}
    </body>
    </html>
    `;

    // PASSO 1: Renderizar sem padding para contar as páginas base
    fs.writeFileSync('temp_pass1.html', buildHTML(''));
    console.log("Iniciando Renderização Passo 1 (Alta Tipografia)...");
    
    const browser = await puppeteer.launch({ headless: 'new' });
    let page = await browser.newPage();
    await page.goto('file://' + path.resolve('temp_pass1.html'), { waitUntil: 'networkidle0', timeout: 90000 });
    
    let pdfBuffer = await page.pdf({ preferCSSPageSize: true, printBackground: true, displayHeaderFooter: true, headerTemplate: '<span></span>', footerTemplate: '<div style="font-size: 11px; width: 100%; text-align: center; font-family: serif; color: #444; padding-bottom: 5px;"><span class="pageNumber"></span></div>' });
    let pdfDoc = await PDFDocument.load(pdfBuffer);
    let basePages = pdfDoc.getPageCount();
    console.log("Páginas Base (Fonte 14.5px, Hifenização, Capitulares): " + basePages);
    
    const TARGET = 333;
    
    if (basePages < TARGET) {
        let diff = TARGET - basePages;
        console.log(`Faltam ${diff} páginas para o milagre cabalístico. Injetando Páginas de Registro Hermético no final do livro...`);
        
        let padHtml = '';
        padHtml += '<div class="part-cover"><h1>APÊNDICE</h1><h2>O Registro de Malkuth</h2></div>';
        
        for (let i = 0; i < (diff - 1); i++) {
            padHtml += '<div class="black-pad-page"><h2>ANOTAÇÕES HERMÉTICAS</h2></div>';
        }
        
        // PASSO 2: Renderizar com o padding injetado
        fs.writeFileSync('temp_pass2.html', buildHTML(padHtml));
        await page.goto('file://' + path.resolve('temp_pass2.html'), { waitUntil: 'networkidle0', timeout: 90000 });
        pdfBuffer = await page.pdf({ preferCSSPageSize: true, printBackground: true, displayHeaderFooter: true, headerTemplate: '<span></span>', footerTemplate: '<div style="font-size: 11px; width: 100%; text-align: center; font-family: serif; color: #444; padding-bottom: 5px;"><span class="pageNumber"></span></div>' });
        
        pdfDoc = await PDFDocument.load(pdfBuffer);
        let finalPages = pdfDoc.getPageCount();
        console.log("Páginas Finais Alcançadas: " + finalPages);
    }
    
    fs.writeFileSync(finalPdf, pdfBuffer);
    await browser.close();
    
    if (fs.existsSync('temp_pass1.html')) fs.unlinkSync('temp_pass1.html');
    if (fs.existsSync('temp_pass2.html')) fs.unlinkSync('temp_pass2.html');
    
    console.log("SUCESSO ABSOLUTO: " + finalPdf);
}

run().catch(console.error);
