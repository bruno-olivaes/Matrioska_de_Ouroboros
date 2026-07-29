const puppeteer = require('puppeteer');
const fs = require('fs');
const path = require('path');
const { marked } = require('marked');

marked.setOptions({ gfm: true, breaks: false });

async function run() {
    const basePath = 'C:\\\\Users\\\\bruno\\\\OneDrive\\\\Desktop\\\\Matrioska de oroboros';
    const cap1to13Path = path.join(basePath, '5_Publicacoes_Oficiais_PDF', 'Expansao_300_Paginas', 'O_Livro_Mestre_333.md');
    const capCultPath = path.join(basePath, 'WebSaaS', 'Capas', 'novos_capitulos_cultura.md');
    
    const finalPdf = path.join(basePath, '5_Publicacoes_Oficiais_PDF', 'O_Livrao_Absoluto_333_Paginas_Corrigido.pdf');
    const bgImage = fs.readFileSync(path.join(basePath, 'WebSaaS', 'Capas', 'Capa_Matrioska.png')).toString('base64');
    
    // Leitura e fusão de conteúdo
    let mdContent = '';
    if (fs.existsSync(cap1to13Path)) mdContent += fs.readFileSync(cap1to13Path, 'utf8') + '\n\n';
    
    // Injetar Teses Antigas como Capítulos Intermediários (14 a 24)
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

    const CSS_TEMPLATE = `
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;800&family=Lora:ital,wght@0,400;0,600;1,400&display=swap');
        
        :root {
            --chap-pages: 9;
        }

        body { 
            font-family: 'Lora', serif; 
            background-color: #fff; 
            color: #1a1a1a; 
            line-height: 1.8; 
            margin: 0; 
            padding: 0; 
            font-size: 20px; 
            text-align: justify;
        }
        
        .cover {
            position: relative; width: 100%; height: 100vh;
            background-color: #050510;
            display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center;
            page-break-after: always;
        }
        
        /* Render high-res image directly instead of background-cover to avoid blur */
        .cover img.bg-img {
            position: absolute; top: 0; left: 0; width: 100%; height: 100%; object-fit: cover; z-index: 1; opacity: 0.8;
        }
        
        .cover-overlay { position: absolute; top: 0; left: 0; width: 100%; height: 100%; background: linear-gradient(to bottom, rgba(0,0,0,0.4) 0%, rgba(0,0,0,0.95) 100%); z-index: 2; }
        .cover-content { position: relative; z-index: 3; padding: 20px; }
        
        .title { font-family: 'Cinzel', serif; font-size: 4rem; color: #fff; text-transform: uppercase; letter-spacing: 4px; margin: 0; text-shadow: 2px 2px 10px rgba(0,0,0,0.8); }
        .subtitle { font-family: 'Cinzel', serif; font-size: 1.8rem; color: #4dc4ff; font-weight: 300; letter-spacing: 2px; margin-top: 15px; }
        .author { font-family: 'Cinzel', serif; font-size: 1.4rem; color: #a0a0a0; letter-spacing: 3px; margin-top: 60px; }
        
        .part-cover {
            position: relative; width: 100%; height: 100vh;
            display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center;
            background-color: #0a0a0a; color: #fff;
            page-break-before: always;
            page-break-after: always;
        }
        .part-cover h1 { font-family: 'Cinzel', serif; border: none; font-size: 3.5rem; color: #fff; margin: 0; page-break-before: avoid; }
        .part-cover h2 { font-family: 'Lora', serif; border: none; font-size: 1.8rem; color: #aaa; margin-top: 20px; font-style: italic; page-break-before: avoid; }
        
        /* Sumário Elegante */
        .toc-container { page-break-after: always; min-height: 295vh; padding: 40px; max-width: 800px; margin: 0 auto; font-size: 16px; }
        .toc-container h1 { font-family: 'Cinzel', serif; font-size: 2.8rem; text-align: center; margin-bottom: 50px; border-bottom: 1px solid #000; padding-bottom: 10px; }
        .toc-container ul { list-style-type: none; padding: 0; }
        .toc-container li { margin-bottom: 15px; display: flex; justify-content: space-between; align-items: baseline; }
        .toc-container li::before { content: ""; flex-grow: 1; border-bottom: 1px dotted #999; margin: 0 15px; order: 1; }
        .toc-container li span.title { font-weight: bold; color: #000; order: 0; font-family: 'Cinzel', serif; }
        .toc-container li span.page { font-weight: bold; color: #000; order: 2; }
        .toc-container li.h2-level { margin-left: 30px; font-size: 15px; }
        .toc-container li.h2-level span.title { font-weight: normal; color: #444; font-family: 'Lora', serif; font-style: italic; }
        
        .content-container { padding: 40px; max-width: 850px; margin: 0 auto; }
        
        .chapter { page-break-before: always; min-height: 890vh; /* Força aproximadamente 9 páginas por capítulo */ }
        
        h1, h2, h3 { font-family: 'Cinzel', serif; color: #111; }
        h1.chapter-title { font-size: 2.5rem; text-align: center; margin-bottom: 50px; border-bottom: 2px solid #ccc; padding-bottom: 15px; margin-top: 30px; }
        
        p { font-size: 1.15rem; margin-bottom: 30px; letter-spacing: 0.3px; text-indent: 40px; }
        blockquote { font-style: italic; border-left: 4px solid #000; padding: 10px 20px; margin: 30px 40px; background: #f4f4f4; font-size: 1.1rem; text-indent: 0; }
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
                chaptersHtml += '<div class="chapter">' + marked.parse(currentBlock.join('\n')) + '</div>';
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
                chaptersHtml += '<div class="chapter">' + marked.parse(currentBlock.join('\n')) + '</div>';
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
        chaptersHtml += '<div class="chapter">' + marked.parse(currentBlock.join('\n')) + '</div>';
    }

    // Gerar TOC Placeholder (as páginas reais precisam do passe duplo, mas aqui usaremos CSS min-height para garantir as páginas)
    let tocHTML = '<div class="toc-container"><h1>Sumário Mestre</h1><ul>';
    let fakePage = 10;
    for (const item of structure) {
        if (item.isPart) {
            tocHTML += '<li><span class="title">' + item.title + '</span><span class="page">...</span></li>';
            for (const cap of item.chapters) {
                tocHTML += '<li class="h2-level"><span class="title">' + cap.title + '</span><span class="page">pg ' + fakePage + '</span></li>';
                fakePage += 9; // Adiciona as 9 páginas simuladas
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

    fs.writeFileSync('temp_fixed.html', fullHtml);
    console.log("Iniciando Puppeteer...");
    
    const browser = await puppeteer.launch({ headless: 'new' });
    const page = await browser.newPage();
    await page.goto('file://' + path.resolve('temp_fixed.html'), { waitUntil: 'networkidle0', timeout: 60000 });
    
    await page.pdf({
        path: finalPdf,
        format: 'A4',
        printBackground: true,
        margin: { top: '30mm', bottom: '30mm', left: '35mm', right: '35mm' },
        displayHeaderFooter: true,
        headerTemplate: '<span></span>',
        footerTemplate: '<div style="font-size: 12px; width: 100%; text-align: center; font-family: serif; color: #555;"><span class="pageNumber"></span></div>'
    });

    await browser.close();
    fs.unlinkSync('temp_fixed.html');
    console.log("LIVRO FINALIZADO: " + finalPdf);
}

run().catch(console.error);
