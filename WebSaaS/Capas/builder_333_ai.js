const puppeteer = require('puppeteer');
const fs = require('fs');
const path = require('path');
const { marked } = require('marked');
const { PDFDocument } = require('pdf-lib');

marked.setOptions({ gfm: true, breaks: false });

async function run() {
    const basePath = 'C:\\\\Users\\\\bruno\\\\OneDrive\\\\Desktop\\\\Matrioska de oroboros';
    
    const cap1to13Path = path.join(basePath, '5_Publicacoes_Oficiais_PDF', 'Expansao_300_Paginas', 'O_Livro_Mestre_333.md');
    const capCultPath = path.join(basePath, 'WebSaaS', 'Capas', 'novos_capitulos_cultura.md');
    const finalPdf = path.join(basePath, '5_Publicacoes_Oficiais_PDF', 'O_Livrao_Absoluto_333_Paginas_Final.pdf');
    
    const bgImage = fs.readFileSync(path.join(basePath, 'WebSaaS', 'Capas', 'Capa_Matrioska.png')).toString('base64');
    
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

    const CSS_TEMPLATE = `
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;800&family=Lora:ital,wght@0,400;0,600;1,400&display=swap');
        
        :root {
            --base-font-size: 15px; /* A SER AJUSTADO PELA IA (Busca Binária) */
        }

        /* Configuração Nativa do Papel e Margens (Grandes Margens = Mais páginas naturais) */
        @page {
            size: A5;
            margin: 25mm 25mm; 
        }
        @page:first {
            margin: 0mm !important; /* Capa sem bordas brancas */
        }
        
        * { box-sizing: border-box; }
        
        body { 
            font-family: 'Lora', serif; 
            background-color: #fff; 
            color: #1a1a1a; 
            line-height: calc(var(--base-font-size) * 1.85); /* Entrelinha poética e espaçosa */
            margin: 0; 
            padding: 0; 
            font-size: var(--base-font-size); 
            text-align: justify;
        }
        
        /* Capa Exata */
        .cover {
            position: relative; width: 100vw; height: 100vh;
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
        
        .title { font-family: 'Cinzel', serif; font-size: 3rem; color: #fff; text-transform: uppercase; letter-spacing: 4px; margin: 0; text-shadow: 2px 2px 10px rgba(0,0,0,0.8); }
        .subtitle { font-family: 'Cinzel', serif; font-size: 1.3rem; color: #4dc4ff; font-weight: 300; letter-spacing: 2px; margin-top: 15px; }
        .author { font-family: 'Cinzel', serif; font-size: 1rem; color: #a0a0a0; letter-spacing: 3px; margin-top: 60px; }
        
        /* Separadores de Partes (Tivemos que garantir que pule de página sem gerar bug) */
        .part-cover {
            position: relative; width: 100%; height: 95vh;
            display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center;
            background-color: #000; color: #fff;
            page-break-before: always;
            page-break-after: always;
        }
        .part-cover h1 { font-family: 'Cinzel', serif; border: none; font-size: 2.2rem; color: #fff; margin: 0; }
        .part-cover h2 { font-family: 'Lora', serif; border: none; font-size: 1.2rem; color: #888; margin-top: 20px; font-style: italic; }
        
        /* Sumário Elegante (Sem "min-height" gigantesco que estoura páginas) */
        .toc-container { page-break-after: always; padding: 10px 0; font-size: 0.85em; display: block; }
        .toc-container h1 { font-family: 'Cinzel', serif; font-size: 1.8rem; text-align: center; margin-bottom: 25px; border-bottom: 1px solid #000; padding-bottom: 10px; }
        .toc-container ul { list-style-type: none; padding: 0; width: 100%; }
        .toc-container li { margin-bottom: 8px; display: flex; justify-content: space-between; align-items: baseline; }
        .toc-container li::before { content: ""; flex-grow: 1; border-bottom: 1px dotted #aaa; margin: 0 10px; order: 1; }
        .toc-container li span.title { font-weight: bold; color: #111; order: 0; font-family: 'Cinzel', serif; }
        .toc-container li span.page { font-weight: bold; color: #111; order: 2; }
        .toc-container li.h2-level { margin-left: 20px; font-size: 0.9em; }
        .toc-container li.h2-level span.title { font-weight: normal; color: #333; font-family: 'Lora', serif; font-style: italic; }
        
        /* O livro real - Sem forçar tamanhos vazios */
        .chapter { 
            page-break-before: always;
        }
        
        h1.chapter-title { font-family: 'Cinzel', serif; font-size: 1.7rem; text-align: center; margin-bottom: 30px; border-bottom: 2px solid #ccc; padding-bottom: 10px; margin-top: 10px; color: #000; }
        h2 { font-family: 'Cinzel', serif; color: #222; font-size: 1.3rem; margin-top: 20px; }
        h3 { font-family: 'Cinzel', serif; color: #333; font-size: 1.1rem; }
        
        p { margin-bottom: 1em; letter-spacing: 0.2px; text-indent: 1.5em; }
        blockquote { font-style: italic; border-left: 3px solid #000; padding: 10px 20px; margin: 1.5em 20px; background: #f9f9f9; font-size: 0.95em; text-indent: 0; color: #333; }
        
        img { max-width: 100%; height: auto; display: block; margin: 20px auto; }
    </style>
    `;

    const lines = mdContent.split('\n');
    let structure = [];
    let currentPart = null;
    let chaptersHtml = '';
    let currentBlock = [];
    let chapCounter = 1;
    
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
            
            currentBlock.push('<h1 class="chapter-title" id="cap_'+chapCounter+'">' + capTitle + '</h1>');
            chapCounter++;
        } else {
            if (line.startsWith('---')) continue;
            currentBlock.push(line);
        }
    }
    if (currentBlock.length > 0) {
        chaptersHtml += '<div class="chapter">' + marked.parse(currentBlock.join('\n')) + '</div>';
    }

    let tocHTML = '<div class="toc-container"><h1>Sumário Mestre</h1><ul>';
    let fakePage = 10;
    for (const item of structure) {
        if (item.isPart) {
            tocHTML += '<li><span class="title">' + item.title + '</span><span class="page"></span></li>';
            for (const cap of item.chapters) {
                tocHTML += '<li class="h2-level"><span class="title">' + cap.title + '</span><span class="page">Ver Capítulo</span></li>';
            }
        } else {
            tocHTML += '<li><span class="title">' + item.title + '</span><span class="page">Ver Capítulo</span></li>';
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
        ${chaptersHtml}
    </body>
    </html>
    `;

    fs.writeFileSync('temp_ai.html', fullHtml);
    console.log("Iniciando IA de Busca Binária Tipográfica...");
    
    const browser = await puppeteer.launch({ headless: 'new' });
    const page = await browser.newPage();
    await page.goto('file://' + path.resolve('temp_ai.html'), { waitUntil: 'networkidle0', timeout: 90000 });
    
    // Algoritmo de Busca Binária para bater as 333 páginas exatas!
    let low = 13.0; 
    let high = 24.0;
    const TARGET = 333;
    let bestFitBuffer = null;
    let bestFitPages = -1;
    let bestMid = 0;

    for (let i = 0; i < 15; i++) {
        let mid = (low + high) / 2;
        console.log(`[Passo ${i+1}/15] Testando fonte: ${mid.toFixed(2)}px`);
        
        await page.evaluate((fs) => {
            document.documentElement.style.setProperty('--base-font-size', fs + 'px');
        }, mid);
        
        const pdfBuffer = await page.pdf({
            preferCSSPageSize: true, // DEIXA O CSS CONTROLAR O TAMANHO E MARGEM!
            printBackground: true,
            displayHeaderFooter: true,
            headerTemplate: '<span></span>',
            footerTemplate: '<div style="font-size: 10px; width: 100%; text-align: center; font-family: serif; color: #666;"><span class="pageNumber"></span></div>'
        });
        
        const pdfDoc = await PDFDocument.load(pdfBuffer);
        const numPages = pdfDoc.getPageCount();
        console.log(`   Resultado: ${numPages} páginas.`);
        
        bestFitBuffer = pdfBuffer;
        bestFitPages = numPages;
        bestMid = mid;

        if (numPages === TARGET) {
            console.log("ALVO ATINGIDO! 333 páginas exatas.");
            break;
        } else if (numPages < TARGET) {
            // Faltou página. Precisamos engrossar o livro (Aumentar a fonte).
            low = mid;
        } else {
            // Estourou. Precisamos espremer o livro (Diminuir a fonte).
            high = mid;
        }
    }

    console.log(`Gravando PDF Final com ${bestFitPages} páginas (Fonte ideal: ${bestMid.toFixed(2)}px)`);
    fs.writeFileSync(finalPdf, bestFitBuffer);
    
    await browser.close();
    fs.unlinkSync('temp_ai.html');
    console.log("SUCESSO: " + finalPdf);
}

run().catch(console.error);
