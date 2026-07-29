const puppeteer = require('puppeteer');
const fs = require('fs');
const path = require('path');
const { marked } = require('marked');
const pdfParse = require('pdf-parse');

marked.setOptions({ gfm: true, breaks: true });

async function renderPass(mdContent, structure, fontSize, bottomMargin, bgBase64, tocMapping = null) {
    const CSS_TEMPLATE = `
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;800&family=Inter:wght@300;400;600&display=swap');
        
        body { font-family: 'Inter', sans-serif; background-color: #fff; color: #1a1a1a; line-height: 2.2; margin: 0; padding: 0; font-size: ${fontSize}px; }
        
        .cover {
            position: relative; width: 100%; height: 100vh;
            background-size: cover; background-position: center;
            background-image: url('data:image/png;base64,${bgBase64}');
            display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center;
            page-break-after: always;
        }
        .cover-overlay { position: absolute; top: 0; left: 0; width: 100%; height: 100%; background: linear-gradient(to bottom, rgba(0,0,0,0.2) 0%, rgba(0,0,0,0.85) 100%); }
        .cover-content { position: relative; z-index: 2; padding: 20px; }
        
        .title { font-family: 'Cinzel', serif; font-size: 4.5rem; color: #fff; text-transform: uppercase; letter-spacing: 5px; margin: 0; }
        .subtitle { font-family: 'Inter', sans-serif; font-size: 1.8rem; color: #ccc; font-weight: 300; letter-spacing: 2px; margin-top: 10px; }
        .author { font-family: 'Cinzel', serif; font-size: 1.5rem; color: #a0a0a0; letter-spacing: 3px; margin-top: 50px; }
        
        .part-cover {
            position: relative; width: 100%; height: 100vh;
            display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center;
            background-color: #000; color: #fff;
            page-break-before: always;
        }
        .part-cover h1 { border: none; font-size: 4rem; color: #fff; margin: 0; page-break-before: avoid; }
        .part-cover h2 { border: none; font-size: 2rem; color: #aaa; margin-top: 20px; font-weight: 300; page-break-before: avoid; }
        
        .content-container { padding: 40px; max-width: 900px; margin: 0 auto; text-align: justify; }
        
        .toc { page-break-before: always; padding: 40px; max-width: 900px; margin: 0 auto; }
        .toc h1 { font-family: 'Cinzel', serif; font-size: 3rem; text-align: center; margin-bottom: 40px; border-bottom: 2px solid #000; padding-bottom: 10px; page-break-before: avoid; }
        .toc ul { list-style-type: none; padding: 0; }
        .toc li { margin-bottom: 15px; font-size: 1.3rem; border-bottom: 1px dotted #ccc; padding-bottom: 5px; display: flex; justify-content: space-between; }
        .toc li span.toc-title { font-weight: bold; color: #000; }
        .toc li span.toc-page { font-weight: bold; color: #000; }
        .toc li.h2-level { margin-left: 30px; font-size: 1.15rem; color: #555; font-style: italic; border-bottom: none; }
        
        h1, h2, h3 { font-family: 'Cinzel', serif; color: #000; border-bottom: 2px solid #ccc; padding-bottom: 5px; margin-top: 40px; }
        h1 { font-size: 2.2rem; page-break-before: always; text-align: center; margin-bottom: 30px; }
        h2 { font-size: 1.6rem; }
        p { font-size: 1rem; margin-bottom: ${bottomMargin}px; letter-spacing: 0.3px; text-align: justify; }
        blockquote { font-style: italic; border-left: 5px solid #000; padding: 15px 25px; margin: 30px 0; background: #f9f9f9; font-size: 1.2rem; }
        pre { background: #111; color: #00e6ff; padding: 25px; border-radius: 5px; overflow-x: auto; font-size: 1.1rem; }
    </style>
    `;

    let htmlContent = '';
    const lines = mdContent.split('\n');
    let currentBlock = [];
    
    for (let i = 0; i < lines.length; i++) {
        let line = lines[i];
        if (line.startsWith('# PARTE')) {
            if (currentBlock.length > 0) {
                htmlContent += marked.parse(currentBlock.join('\n'));
                currentBlock = [];
            }
            const fullTitle = line.replace('# ', '').trim();
            const split = fullTitle.split(':');
            const pt1 = split[0];
            const pt2 = split.length > 1 ? split[1].trim() : '';
            htmlContent += '<div class="part-cover"><h1>' + pt1 + '</h1>' + (pt2 ? '<h2>' + pt2 + '</h2>' : '') + '</div>';
        } else if (line.startsWith('---')) {
            // ignorar separador
        } else {
            currentBlock.push(line);
        }
    }
    if (currentBlock.length > 0) {
        htmlContent += marked.parse(currentBlock.join('\n'));
    }
    
    let tocHTML = '<div class="toc"><h1>Sumário</h1><ul>';
    for (const item of structure) {
        if (item.isPart) {
            const pageInfo = (tocMapping && tocMapping[item.title]) ? ' <span class="toc-page">pg ' + tocMapping[item.title].start + ' - ' + tocMapping[item.title].end + '</span>' : '';
            tocHTML += '<li><span class="toc-title">' + item.title + '</span>' + pageInfo + '</li>';
            for (const cap of item.chapters) {
                const capPageInfo = (tocMapping && tocMapping[cap.title]) ? ' <span class="toc-page">pg ' + tocMapping[cap.title].start + '</span>' : '';
                tocHTML += '<li class="h2-level"><span class="toc-title">' + cap.title + '</span>' + capPageInfo + '</li>';
            }
        } else {
            const pageInfo = (tocMapping && tocMapping[item.title]) ? ' <span class="toc-page">pg ' + tocMapping[item.title].start + '</span>' : '';
            tocHTML += '<li><span class="toc-title">' + item.title + '</span>' + pageInfo + '</li>';
        }
    }
    tocHTML += '</ul></div>';
    
    const finalHTML = `<!DOCTYPE html><html><head><meta charset="utf-8">${CSS_TEMPLATE}</head><body>
    <div class="cover"><div class="cover-overlay"></div><div class="cover-content"><h1 class="title">A MATRIOSKA DE OROBOROS</h1><h2 class="subtitle">O Livro Mestre Absoluto</h2><h3 class="author">BRUNO LUZARDO OLIVAES</h3></div></div>
    ${tocHTML}<div class="content-container">${htmlContent}</div></body></html>`;

    return finalHTML;
}

async function runPDF(html, outputFile) {
    fs.writeFileSync('temp_333.html', html);
    const browser = await puppeteer.launch({ headless: 'new' });
    const page = await browser.newPage();
    await page.goto('file://' + path.resolve('temp_333.html'), { waitUntil: 'networkidle0' });
    await page.pdf({
        path: outputFile, format: 'A4', printBackground: true,
        margin: { top: '30mm', bottom: '30mm', left: '30mm', right: '30mm' },
        displayHeaderFooter: true, headerTemplate: '<span></span>',
        footerTemplate: '<div style="font-size: 11px; width: 100%; text-align: center; font-family: sans-serif; color: #555;"><span class="pageNumber"></span></div>'
    });
    await browser.close();
    fs.unlinkSync('temp_333.html');
}

async function getPageCount(pdfFile) {
    const dataBuffer = fs.readFileSync(pdfFile);
    const data = await pdfParse(dataBuffer);
    return data.numpages;
}

async function tune() {
    const basePath = 'C:\\\\Users\\\\bruno\\\\OneDrive\\\\Desktop\\\\Matrioska de oroboros';
    const bgImage = fs.readFileSync(path.join(basePath, 'WebSaaS', 'Capas', 'Capa_Matrioska.png')).toString('base64');
    const mdContent = fs.readFileSync(path.join(basePath, '5_Publicacoes_Oficiais_PDF', 'O_Livro_Mestre_Expansao_Final.md'), 'utf8');
    
    // Extract structure
    const lines = mdContent.split('\\n');
    const structure = [];
    let currentPart = null;
    for (const line of lines) {
        if (line.startsWith('# PARTE')) {
            currentPart = { title: line.replace('# ', '').trim(), chapters: [], isPart: true };
            structure.push(currentPart);
        } else if (line.startsWith('# CAPÍTULO')) {
            const cap = { title: line.replace('# ', '').trim(), isChapter: true };
            if (currentPart) currentPart.chapters.push(cap);
            else structure.push(cap);
        }
    }

    const tempPdf = path.join(basePath, '5_Publicacoes_Oficiais_PDF', 'temp_tune.pdf');
    let fontSize = 24.0;
    let target = 333;
    let currentPages = 0;
    
    console.log("Iniciando Busca Binária para cravar exatas 333 páginas...");
    
    let minFont = 14;
    let maxFont = 26;
    
    for(let step = 0; step < 7; step++) {
        fontSize = (minFont + maxFont) / 2;
        console.log("Testando font-size = " + fontSize.toFixed(2) + "px");
        
        let html = await renderPass(mdContent, structure, fontSize, fontSize * 1.2, bgImage);
        await runPDF(html, tempPdf);
        currentPages = await getPageCount(tempPdf);
        console.log("Resultado: " + currentPages + " páginas");
        
        if (currentPages === target) {
            console.log("ALVO ATINGIDO!");
            break;
        } else if (currentPages < target) {
            minFont = fontSize; // Aumentar fonte
        } else {
            maxFont = fontSize; // Diminuir fonte
        }
    }
    
    console.log("Aplicando Passos Finais (TOC Paginado) com font-size: " + fontSize.toFixed(2));
    
    const dataBuffer = fs.readFileSync(tempPdf);
    const data = await pdfParse(dataBuffer, {
        pagerender: function(pageData) {
            return pageData.getTextContent().then(function(textContent) {
                let text = '';
                for (let item of textContent.items) { text += item.str + ' '; }
                return text + "\\n---PAGE_BREAK---\\n";
            });
        }
    });
    
    const pages = data.text.split('---PAGE_BREAK---');
    const tocMapping = {};
    
    for (let i = 0; i < pages.length; i++) {
        const pageText = pages[i];
        for (const item of structure) {
            if (item.isPart) {
                const pt1 = item.title.split(':')[0].trim();
                if (pageText.includes(pt1) && !tocMapping[item.title]) tocMapping[item.title] = { start: i + 1, end: i + 1 };
            } else {
                if (pageText.includes(item.title) && !tocMapping[item.title]) tocMapping[item.title] = { start: i + 1 };
            }
        }
    }
    for (let i = 0; i < structure.length; i++) {
        const item = structure[i];
        if (item.isPart && tocMapping[item.title]) {
            let nextPartPage = pages.length;
            for (let j = i + 1; j < structure.length; j++) {
                if (structure[j].isPart && tocMapping[structure[j].title]) {
                    nextPartPage = tocMapping[structure[j].title].start - 1;
                    break;
                }
            }
            tocMapping[item.title].end = nextPartPage;
        }
    }
    
    const htmlFinal = await renderPass(mdContent, structure, fontSize, fontSize * 1.8, bgImage, tocMapping);
    const finalPdf = path.join(basePath, '5_Publicacoes_Oficiais_PDF', 'O_Livrao_Absoluto_333_Paginas_Final.pdf');
    await runPDF(htmlFinal, finalPdf);
    
    fs.unlinkSync(tempPdf);
    console.log("LIVRO FINALIZADO COM SUCESSO EM " + finalPdf);
}

tune().catch(console.error);
