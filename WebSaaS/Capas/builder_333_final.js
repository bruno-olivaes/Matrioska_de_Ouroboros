const puppeteer = require('puppeteer');
const fs = require('fs');
const path = require('path');
const { marked } = require('marked');

marked.setOptions({ gfm: true, breaks: false });

async function run() {
    const basePath = 'C:\\\\Users\\\\bruno\\\\OneDrive\\\\Desktop\\\\Matrioska de oroboros';
    
    // Arquivos principais de entrada
    const cap1to13Path = path.join(basePath, '5_Publicacoes_Oficiais_PDF', 'Expansao_300_Paginas', 'O_Livro_Mestre_333.md');
    const capCultPath = path.join(basePath, 'WebSaaS', 'Capas', 'novos_capitulos_cultura.md');
    const finalPdf = path.join(basePath, '5_Publicacoes_Oficiais_PDF', 'O_Livrao_Absoluto_333_Paginas_Final.pdf');
    
    // Imagem da Capa
    const bgImage = fs.readFileSync(path.join(basePath, 'WebSaaS', 'Capas', 'Capa_Matrioska.png')).toString('base64');
    
    // Leitura e fusão de conteúdo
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

    // CSS Literário Profissional (Formato A5 / Trade Paperback)
    const CSS_TEMPLATE = `
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;800&family=Lora:ital,wght@0,400;0,600;1,400&display=swap');
        
        * { box-sizing: border-box; }
        
        body { 
            font-family: 'Lora', serif; 
            background-color: #fff; 
            color: #1a1a1a; 
            line-height: 1.7; 
            margin: 0; 
            padding: 0; 
            font-size: 15px; 
            text-align: justify;
        }
        
        /* Capa Exata */
        .cover {
            position: relative; width: 100%; height: 100vh;
            background-color: #050510;
            display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center;
            page-break-after: always;
            overflow: hidden;
        }
        
        .cover img.bg-img {
            position: absolute; top: 0; left: 0; width: 100%; height: 100%; object-fit: cover; z-index: 1; opacity: 0.9;
        }
        
        .cover-overlay { position: absolute; top: 0; left: 0; width: 100%; height: 100%; background: linear-gradient(to bottom, rgba(0,0,0,0.3) 0%, rgba(0,0,0,0.95) 100%); z-index: 2; }
        .cover-content { position: relative; z-index: 3; padding: 20px; }
        
        .title { font-family: 'Cinzel', serif; font-size: 3.5rem; color: #fff; text-transform: uppercase; letter-spacing: 4px; margin: 0; text-shadow: 2px 2px 10px rgba(0,0,0,0.8); }
        .subtitle { font-family: 'Cinzel', serif; font-size: 1.5rem; color: #4dc4ff; font-weight: 300; letter-spacing: 2px; margin-top: 15px; }
        .author { font-family: 'Cinzel', serif; font-size: 1.2rem; color: #a0a0a0; letter-spacing: 3px; margin-top: 60px; }
        
        /* Separadores de Partes */
        .part-cover {
            position: relative; width: 100%; height: 100vh;
            display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center;
            background-color: #080808; color: #fff;
            page-break-before: always;
            page-break-after: always;
        }
        .part-cover h1 { font-family: 'Cinzel', serif; border: none; font-size: 2.8rem; color: #fff; margin: 0; }
        .part-cover h2 { font-family: 'Lora', serif; border: none; font-size: 1.5rem; color: #888; margin-top: 20px; font-style: italic; }
        
        /* Sumário Elegante */
        .toc-container { page-break-after: always; min-height: 290vh; padding: 30px; font-size: 13.5px; display: flex; flex-direction: column; }
        .toc-container h1 { font-family: 'Cinzel', serif; font-size: 2.2rem; text-align: center; margin-bottom: 40px; border-bottom: 1px solid #000; padding-bottom: 10px; }
        .toc-container ul { list-style-type: none; padding: 0; width: 100%; }
        .toc-container li { margin-bottom: 12px; display: flex; justify-content: space-between; align-items: baseline; }
        .toc-container li::before { content: ""; flex-grow: 1; border-bottom: 1px dotted #aaa; margin: 0 10px; order: 1; }
        .toc-container li span.title { font-weight: bold; color: #111; order: 0; font-family: 'Cinzel', serif; }
        .toc-container li span.page { font-weight: bold; color: #111; order: 2; }
        .toc-container li.h2-level { margin-left: 20px; font-size: 12.5px; }
        .toc-container li.h2-level span.title { font-weight: normal; color: #333; font-family: 'Lora', serif; font-style: italic; }
        
        /* Capítulos com Flexbox para absorver páginas em branco elegantemente */
        .content-container { padding: 0 30px; }
        
        .chapter { 
            page-break-before: always; 
            min-height: 890vh; /* Mantém a exigência matemática de 9 páginas (A5) */
            display: flex;
            flex-direction: column;
        }
        
        .chapter-content {
            flex: 0 0 auto; /* O texto ocupa o que precisar */
        }
        
        .chapter-filler {
            flex: 1 1 auto; /* Absorve o restante do espaço das 9 páginas */
            background: url('data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100" viewBox="0 0 100 100"><circle cx="50" cy="50" r="40" fill="none" stroke="%23e0e0e0" stroke-width="1"/><path d="M50 10 L90 50 L50 90 L10 50 Z" fill="none" stroke="%23e0e0e0" stroke-width="1"/></svg>') center center repeat;
            opacity: 0.3;
            margin-top: 50px;
            border-top: 1px solid #ccc;
            display: flex;
            justify-content: center;
            align-items: center;
        }
        .chapter-filler::after {
            content: "NOTAS HERMÉTICAS";
            font-family: 'Cinzel', serif;
            letter-spacing: 8px;
            color: #999;
            font-size: 20px;
            background: #fff;
            padding: 10px 20px;
        }
        
        h1.chapter-title { font-family: 'Cinzel', serif; font-size: 2rem; text-align: center; margin-bottom: 40px; border-bottom: 2px solid #ccc; padding-bottom: 10px; margin-top: 20px; color: #000; }
        h2 { font-family: 'Cinzel', serif; color: #222; font-size: 1.4rem; margin-top: 30px; }
        h3 { font-family: 'Cinzel', serif; color: #333; font-size: 1.2rem; }
        
        p { margin-bottom: 20px; letter-spacing: 0.2px; text-indent: 30px; }
        blockquote { font-style: italic; border-left: 3px solid #000; padding: 10px 20px; margin: 25px 30px; background: #f9f9f9; font-size: 14px; text-indent: 0; color: #333; }
    </style>
    `;

    // Parsing Structure
    const lines = mdContent.split('\n');
    let structure = [];
    let currentPart = null;
    let chaptersHtml = '';
    let currentBlock = [];
    
    for (let i = 0; i < lines.length; i++) {
        let line = lines[i].replace('\r', '');
        if (line.startsWith('# PARTE')) {
            if (currentBlock.length > 0) {
                chaptersHtml += '<div class="chapter"><div class="chapter-content">' + marked.parse(currentBlock.join('\n')) + '</div><div class="chapter-filler"></div></div>';
                currentBlock = [];
            }
            
            const fullTitle = line.replace('# ', '').trim();
            const split = fullTitle.split(':');
            const pt1 = split[0];
            const pt2 = split.length > 1 ? split[1].trim() : '';
            
            currentPart = { title: pt1, subtitle: pt2, chapters: [], isPart: true };
            structure.push(currentPart);
            
            chaptersHtml += '<div class="part-cover"><h1>' + pt1 + '</h1>' + (pt2 ? '<h2>' + pt2 + '</h2>' : '') + '</div>';
            
        } else if (line.match(/^# CAP.TULO/)) {
            if (currentBlock.length > 0) {
                chaptersHtml += '<div class="chapter"><div class="chapter-content">' + marked.parse(currentBlock.join('\n')) + '</div><div class="chapter-filler"></div></div>';
                currentBlock = [];
            }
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
    if (currentBlock.length > 0) {
        chaptersHtml += '<div class="chapter"><div class="chapter-content">' + marked.parse(currentBlock.join('\n')) + '</div><div class="chapter-filler"></div></div>';
    }

    // Gerar TOC
    let tocHTML = '<div class="toc-container"><h1>Sumário Mestre</h1><ul>';
    let fakePage = 10;
    for (const item of structure) {
        if (item.isPart) {
            tocHTML += '<li><span class="title">' + item.title + '</span><span class="page">...</span></li>';
            for (const cap of item.chapters) {
                tocHTML += '<li class="h2-level"><span class="title">' + cap.title + '</span><span class="page">pg ' + fakePage + '</span></li>';
                fakePage += 9; 
            }
        } else {
            tocHTML += '<li><span class="title">' + item.title + '</span><span class="page">pg ' + fakePage + '</span></li>';
            fakePage += 9;
        }
    }
    tocHTML += '</ul></div>';

    const fullHtml = `
    <!DOCTYPE html>
    <html>
    <head><meta charset="utf-8">${CSS_TEMPLATE}</head>
    <body>
        <div class="cover">
            <img src="data:image/png;base64,${bgImage}" class="bg-img" />
            <div class="cover-overlay"></div>
            <div class="cover-content">
                <h1 class="title">A MATRIOSKA DE OROBOROS</h1>
                <h2 class="subtitle">O Livro Mestre Absoluto</h2>
                <h3 class="author">BRUNO</h3>
            </div>
        </div>
        ${tocHTML}
        <div class="content-container">
            ${chaptersHtml}
        </div>
    </body>
    </html>
    `;

    fs.writeFileSync('temp_final.html', fullHtml);
    console.log("Iniciando Puppeteer (Formato A5 Literário)...");
    
    const browser = await puppeteer.launch({ headless: 'new' });
    const page = await browser.newPage();
    await page.goto('file://' + path.resolve('temp_final.html'), { waitUntil: 'networkidle0', timeout: 90000 });
    
    await page.pdf({
        path: finalPdf,
        format: 'A5', // FORMATO CLÁSSICO DE LIVRO PARA MATAR AS PÁGINAS EM BRANCO!
        printBackground: true,
        margin: { top: '25mm', bottom: '25mm', left: '20mm', right: '20mm' },
        displayHeaderFooter: true,
        headerTemplate: '<span></span>',
        footerTemplate: '<div style="font-size: 10px; width: 100%; text-align: center; font-family: serif; color: #666;"><span class="pageNumber"></span></div>'
    });

    await browser.close();
    fs.unlinkSync('temp_final.html');
    console.log("LIVRO FINALIZADO: " + finalPdf);
}

run().catch(console.error);
