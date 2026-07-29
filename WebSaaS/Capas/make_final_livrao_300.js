const puppeteer = require('puppeteer');
const fs = require('fs');
const path = require('path');
const { marked } = require('marked');
const pdfParse = require('pdf-parse');

marked.setOptions({ gfm: true, breaks: true });

const CSS_TEMPLATE = `
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;800&family=Inter:wght@300;400;600&display=swap');
    
    body { font-family: 'Inter', sans-serif; background-color: #fff; color: #1a1a1a; line-height: 1.85; margin: 0; padding: 0; font-size: 18px; }
    
    .cover {
        position: relative; width: 100%; height: 100vh;
        background-size: cover; background-position: center;
        display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center;
        page-break-after: always;
    }
    .cover-overlay { position: absolute; top: 0; left: 0; width: 100%; height: 100%; background: linear-gradient(to bottom, rgba(0,0,0,0.4) 0%, rgba(0,0,0,0.85) 100%); }
    .cover-content { position: relative; z-index: 2; padding: 20px; }
    
    .title { font-family: 'Cinzel', serif; font-size: 4.5rem; color: #fff; text-transform: uppercase; letter-spacing: 5px; margin: 0; }
    .subtitle { font-family: 'Inter', sans-serif; font-size: 1.8rem; color: #ccc; font-weight: 300; letter-spacing: 2px; margin-top: 10px; }
    .author { font-family: 'Cinzel', serif; font-size: 1.5rem; color: #a0a0a0; letter-spacing: 3px; margin-top: 50px; }
    
    .part-cover {
        position: relative; width: 100%; height: 100vh;
        display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center;
        background-color: #000; color: #fff;
        page-break-before: always; page-break-after: always;
    }
    .part-cover h1 { border: none; font-size: 4rem; color: #fff; margin: 0; }
    .part-cover h2 { border: none; font-size: 2rem; color: #aaa; margin-top: 20px; font-weight: 300; }
    
    .content-container { padding: 40px; max-width: 900px; margin: 0 auto; text-align: justify; }
    
    .toc { page-break-after: always; padding: 40px; max-width: 900px; margin: 0 auto; }
    .toc h1 { font-family: 'Cinzel', serif; font-size: 3rem; text-align: center; margin-bottom: 40px; border-bottom: 2px solid #000; padding-bottom: 10px; }
    .toc ul { list-style-type: none; padding: 0; }
    .toc li { margin-bottom: 15px; font-size: 1.3rem; border-bottom: 1px dotted #ccc; padding-bottom: 5px; display: flex; justify-content: space-between; }
    .toc li span.title { font-weight: bold; }
    .toc li span.page { font-weight: bold; }
    .toc li.h2-level { margin-left: 30px; font-size: 1.15rem; color: #555; font-style: italic; border-bottom: none; }
    
    h1, h2, h3 { font-family: 'Cinzel', serif; color: #000; border-bottom: 2px solid #ccc; padding-bottom: 5px; margin-top: 50px; }
    h1 { font-size: 2.5rem; page-break-before: always; text-align: center; margin-bottom: 30px; }
    h2 { font-size: 1.8rem; }
    p { font-size: 1.25rem; margin-bottom: 25px; }
    blockquote { font-style: italic; border-left: 5px solid #000; padding: 15px 25px; margin: 30px 0; background: #f9f9f9; font-size: 1.2rem; }
    pre { background: #111; color: #00e6ff; padding: 25px; border-radius: 5px; overflow-x: auto; font-size: 1.1rem; }
</style>
`;

// Extract structure
function extractStructure(mdContent) {
    const lines = mdContent.split('\n');
    const structure = [];
    let currentPart = null;
    
    for (const line of lines) {
        if (line.startsWith('# PARTE')) {
            currentPart = { title: line.replace('# ', '').trim(), chapters: [], isPart: true };
            structure.push(currentPart);
        } else if (line.startsWith('# CAPÍTULO')) {
            const cap = { title: line.replace('# ', '').trim(), isChapter: true };
            if (currentPart) {
                currentPart.chapters.push(cap);
            } else {
                structure.push(cap);
            }
        }
    }
    return structure;
}

function generateHTML(mdContent, structure, tocMapping = {}) {
    let htmlContent = '';
    const lines = mdContent.split('\n');
    
    let inPart = false;
    let partText = '';
    
    for (let i = 0; i < lines.length; i++) {
        let line = lines[i];
        if (line.startsWith('# PARTE')) {
            const fullTitle = line.replace('# ', '').trim();
            const split = fullTitle.split(':');
            const pt1 = split[0];
            const pt2 = split.length > 1 ? split[1].trim() : '';
            
            htmlContent += `<div class="part-cover"><h1>${pt1}</h1>${pt2 ? `<h2>${pt2}</h2>` : ''}</div>`;
            inPart = true;
        } else if (line.startsWith('---') && inPart) {
            inPart = false;
        } else if (line.startsWith('# CAPÍTULO')) {
            inPart = false;
            htmlContent += marked.parse(line + '\\n');
        } else {
            if (!inPart) {
                htmlContent += marked.parse(line + '\\n');
            }
        }
    }
    
    let tocHTML = '<div class="toc"><h1>Sumário</h1><ul>';
    for (const item of structure) {
        if (item.isPart) {
            const pageInfo = tocMapping[item.title] ? ` <span class="page">pg ${tocMapping[item.title].start} - ${tocMapping[item.title].end}</span>` : '';
            tocHTML += `<li><span class="title">${item.title}</span>${pageInfo}</li>`;
            for (const cap of item.chapters) {
                const capPageInfo = tocMapping[cap.title] ? ` <span class="page">pg ${tocMapping[cap.title].start}</span>` : '';
                tocHTML += `<li class="h2-level"><span class="title">${cap.title}</span>${capPageInfo}</li>`;
            }
        } else {
            const pageInfo = tocMapping[item.title] ? ` <span class="page">pg ${tocMapping[item.title].start}</span>` : '';
            tocHTML += `<li><span class="title">${item.title}</span>${pageInfo}</li>`;
        }
    }
    tocHTML += '</ul></div>';
    
    return tocHTML + '<div class="content-container">' + htmlContent + '</div>';
}

async function renderPDF(html, outputFile, bgUrl, title, subtitle) {
    const fullHTML = `
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        ${CSS_TEMPLATE}
    </head>
    <body>
        <div class="cover" style="background-image: url('file:///${bgUrl}');">
            <div class="cover-overlay"></div>
            <div class="cover-content">
                <h1 class="title">${title}</h1>
                <h2 class="subtitle">${subtitle}</h2>
                <h3 class="author">BRUNO LUZARDO OLIVAES</h3>
            </div>
        </div>
        ${html}
    </body>
    </html>
    `;

    fs.writeFileSync('temp_300.html', fullHTML);

    const browser = await puppeteer.launch({ headless: 'new' });
    const page = await browser.newPage();
    await page.goto('file://' + path.resolve('temp_300.html'), { waitUntil: 'networkidle0' });
    
    await page.pdf({
        path: outputFile,
        format: 'A4',
        printBackground: true,
        margin: { top: '20mm', bottom: '20mm', left: '20mm', right: '20mm' },
        displayHeaderFooter: true,
        headerTemplate: '<span></span>',
        footerTemplate: '<div style="font-size: 11px; width: 100%; text-align: center; font-family: sans-serif; color: #555;"><span class="pageNumber"></span></div>'
    });

    await browser.close();
    fs.unlinkSync('temp_300.html');
}

async function run() {
    const basePath = 'C:\\\\Users\\\\bruno\\\\OneDrive\\\\Desktop\\\\Matrioska de oroboros';
    const coverDir = path.join(basePath, 'WebSaaS', 'Capas');
    const mdFile = path.join(basePath, '5_Publicacoes_Oficiais_PDF', 'O_Livro_Mestre_Expansao_Final.md');
    const tempPdf = path.join(basePath, '5_Publicacoes_Oficiais_PDF', 'temp_pass1.pdf');
    const finalPdf = path.join(basePath, '5_Publicacoes_Oficiais_PDF', 'O_Livrao_Absoluto_300_Paginas_Final.pdf');
    const bgImage = path.join(coverDir, 'cover_dark_matrioska.png').replace(/\\\\/g, '/');
    
    const mdContent = fs.readFileSync(mdFile, 'utf8');
    const structure = extractStructure(mdContent);
    
    // Pass 1
    console.log("Executando Passe 1 (Gerando PDF temporário para contar páginas)...");
    const htmlPass1 = generateHTML(mdContent, structure, {});
    await renderPDF(htmlPass1, tempPdf, bgImage, 'A MATRIOSKA DE OROBOROS', 'O Livro Mestre Absoluto (Ocultismo Operacional)');
    
    // Parse PDF
    console.log("Analisando PDF para mapear páginas...");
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
    
    // Find pages for each item
    for (let i = 0; i < pages.length; i++) {
        const pageText = pages[i];
        
        for (const item of structure) {
            if (item.isPart) {
                const pt1 = item.title.split(':')[0].trim();
                if (pageText.includes(pt1) && !tocMapping[item.title]) {
                    tocMapping[item.title] = { start: i + 1, end: i + 1 };
                }
            } else {
                if (pageText.includes(item.title) && !tocMapping[item.title]) {
                    tocMapping[item.title] = { start: i + 1 };
                }
            }
        }
    }
    
    // Calculate ends for parts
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
    
    // Pass 2
    console.log("Executando Passe 2 (Gerando PDF Final com Sumário Paginado)...");
    const htmlPass2 = generateHTML(mdContent, structure, tocMapping);
    await renderPDF(htmlPass2, finalPdf, bgImage, 'A MATRIOSKA DE OROBOROS', 'O Livro Mestre Absoluto (Ocultismo Operacional)');
    
    fs.unlinkSync(tempPdf);
    console.log("LIVRO FINALIZADO COM SUCESSO: " + finalPdf);
}

run().catch(console.error);
