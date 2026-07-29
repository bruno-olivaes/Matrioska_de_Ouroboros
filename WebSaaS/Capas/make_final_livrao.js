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
</style>
`;

function generateTOC(mdContent) {
    const lines = mdContent.split('\n');
    let tocHTML = '<div class="toc"><h1>Sumário</h1><ul>';
    for (const line of lines) {
        if (line.startsWith('# ')) {
            const title = line.replace('# ', '').trim();
            tocHTML += '<li><span>' + title + '</span></li>';
        } else if (line.startsWith('## ')) {
            const title = line.replace('## ', '').trim();
            tocHTML += '<li class="h2-level"><span>' + title + '</span></li>';
        }
    }
    tocHTML += '</ul></div>';
    return tocHTML;
}

async function createBook(markdownFile, outputFile, bgImage, title, subtitle) {
    const mdContent = fs.readFileSync(markdownFile, 'utf8');
    const htmlContent = marked.parse(mdContent);
    const tocHTML = generateTOC(mdContent);
    const bgUrl = bgImage.replace(/\\/g, '/');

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
                <h3 class="author">BRUNO LUÇARDO OLIVAES</h3>
            </div>
        </div>
        ${tocHTML}
        <div class="content-container">
            ${htmlContent}
        </div>
    </body>
    </html>
    `;

    fs.writeFileSync('temp_final.html', fullHTML);

    const browser = await puppeteer.launch({ headless: 'new' });
    const page = await browser.newPage();
    await page.goto('file://' + path.resolve('temp_final.html'), { waitUntil: 'networkidle0' });
    
    await page.pdf({
        path: outputFile,
        format: 'A4',
        printBackground: true,
        margin: { top: '20mm', bottom: '20mm', left: '20mm', right: '20mm' },
        displayHeaderFooter: true,
        headerTemplate: '<span></span>',
        footerTemplate: '<div style="font-size: 10px; width: 100%; text-align: center; font-family: sans-serif;"><span class="pageNumber"></span></div>'
    });

    await browser.close();
    fs.unlinkSync('temp_final.html');
    console.log('Book created:', outputFile);
}

const basePath = 'C:\\\\Users\\\\bruno\\\\OneDrive\\\\Desktop\\\\Matrioska de oroboros';
const coverDir = path.join(basePath, 'WebSaaS', 'Capas');

async function run() {
    await createBook(
        path.join(basePath, '5_Publicacoes_Oficiais_PDF', 'O_Livro_Mestre_Expansao_Final.md'),
        path.join(basePath, '5_Publicacoes_Oficiais_PDF', 'O_Livrao_Absoluto_300_Paginas.pdf'),
        path.join(coverDir, 'cover_dark_matrioska.png'),
        'A MATRIOSKA DE OROBOROS',
        'O Livro Mestre Absoluto (Ocultismo Operacional)'
    );
}

run();
