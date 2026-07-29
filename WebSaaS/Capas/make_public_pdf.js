const puppeteer = require('puppeteer');
const fs = require('fs');
const path = require('path');
const { marked } = require('marked');

marked.setOptions({ gfm: true, breaks: true });

const CSS_TEMPLATE = `
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;800&family=Inter:wght@300;400;600&display=swap');
    
    body { font-family: 'Inter', sans-serif; background-color: #fff; color: #1a1a1a; line-height: 1.6; margin: 0; padding: 0; }
    
    .cover {
        position: relative; width: 100%; height: 100vh;
        background-size: cover; background-position: center;
        display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center;
        page-break-after: always;
    }
    .cover-overlay { position: absolute; top: 0; left: 0; width: 100%; height: 100%; background: linear-gradient(to bottom, rgba(0,0,0,0.4) 0%, rgba(0,0,0,0.85) 100%); }
    .cover-content { position: relative; z-index: 2; padding: 20px; }
    
    .title { font-family: 'Cinzel', serif; font-size: 4rem; color: #fff; text-transform: uppercase; letter-spacing: 5px; margin: 0; }
    .subtitle { font-family: 'Inter', sans-serif; font-size: 1.5rem; color: #ccc; font-weight: 300; letter-spacing: 2px; margin-top: 10px; }
    .author { font-family: 'Cinzel', serif; font-size: 1.2rem; color: #a0a0a0; letter-spacing: 3px; margin-top: 50px; }
    
    .content-container { padding: 40px; max-width: 900px; margin: 0 auto; text-align: justify; }
    
    .toc { page-break-after: always; padding: 40px; max-width: 900px; margin: 0 auto; }
    .toc h1 { font-family: 'Cinzel', serif; font-size: 2.5rem; text-align: center; margin-bottom: 40px; border-bottom: 2px solid #000; padding-bottom: 10px; }
    .toc ul { list-style-type: none; padding: 0; }
    .toc li { margin-bottom: 15px; font-size: 1.2rem; border-bottom: 1px dotted #ccc; padding-bottom: 5px; display: flex; justify-content: space-between; }
    .toc li.h2-level { margin-left: 30px; font-size: 1.05rem; color: #555; font-style: italic; border-bottom: none; }
    
    h1, h2, h3 { font-family: 'Cinzel', serif; color: #000; border-bottom: 2px solid #ccc; padding-bottom: 5px; margin-top: 40px; }
    h1 { font-size: 2.2rem; page-break-before: always; text-align: center; margin-bottom: 30px; }
    h2 { font-size: 1.6rem; }
    p { font-size: 1.1rem; margin-bottom: 20px; }
    blockquote { font-style: italic; border-left: 4px solid #000; padding: 15px 20px; margin: 30px 0; background: #f9f9f9; }
    pre { background: #111; color: #00e6ff; padding: 20px; border-radius: 5px; overflow-x: auto; }
    code { font-family: monospace; }
</style>
`;

function generateTOC(markdown) {
    const lines = markdown.split('\n');
    let tocHtml = '<div class="toc"><h1>Sumário</h1><ul>';
    for (const line of lines) {
        if (line.startsWith('# ') && !line.includes('Sumário') && !line.includes('LIVRO:')) {
            const text = line.replace('# ', '').trim();
            tocHtml += `<li><span>${text}</span></li>`;
        } else if (line.startsWith('## ')) {
            const text = line.replace('## ', '').trim();
            tocHtml += `<li class="h2-level"><span>${text}</span></li>`;
        }
    }
    tocHtml += '</ul></div>';
    return tocHtml;
}

async function compileBook(mdFilePath, coverImageName, pdfOutputName, title, subtitle, includeTOC = false) {
    console.log(`Lendo ${mdFilePath}...`);
    const mdContent = fs.readFileSync(mdFilePath, 'utf-8');
    const htmlContent = marked.parse(mdContent);
    const tocContent = includeTOC ? generateTOC(mdContent) : '';

    const coverPath = path.resolve(__dirname, coverImageName).replace(/\\/g, '/');
    const finalHtml = `
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        ${CSS_TEMPLATE}
    </head>
    <body>
        <div class="cover" style="background-image: url('file:///${coverPath}');">
            <div class="cover-overlay"></div>
            <div class="cover-content">
                <div class="title">${title}</div>
                <div class="subtitle">${subtitle}</div>
                <div class="author">POR BRUNO</div>
            </div>
        </div>
        ${tocContent}
        <div class="content-container">
            ${htmlContent}
        </div>
    </body>
    </html>
    `;

    const htmlTempPath = path.resolve(__dirname, 'temp_final.html');
    fs.writeFileSync(htmlTempPath, finalHtml, 'utf-8');

    console.log(`Gerando PDF: ${pdfOutputName}`);
    const browser = await puppeteer.launch({ headless: 'new' });
    const page = await browser.newPage();
    await page.goto(`file://${htmlTempPath}`, { waitUntil: 'networkidle0' });
    
    await page.pdf({
        path: pdfOutputName,
        format: 'A4',
        printBackground: true,
        margin: { top: '0', bottom: '0', left: '0', right: '0' }
    });

    await browser.close();
    fs.unlinkSync(htmlTempPath);
    console.log(`Sucesso: ${pdfOutputName} concluído!`);
}

async function run() {
    try {
        const basePath = 'C:\\Users\\bruno\\OneDrive\\Desktop\\Matrioska de oroboros\\5_Publicacoes_Oficiais_PDF';
        
        // Agora usando o arquivo REAL do livro com as 36 capítulos
        await compileBook(
            path.join(basePath, 'LIVRAO_COMPLETO_Matrioska_Oroboros.md'),
            'Capa_Matrioska.png',
            path.join(basePath, 'O_Livro_Mestre_Publico.pdf'),
            'A Matrioska de Ouroboros',
            'O Livro Mestre',
            true // generate TOC
        );
    } catch (e) {
        console.error(e);
    }
}
run();
