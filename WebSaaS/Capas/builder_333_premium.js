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

    // CSS de Alta Tipografia Editora Premium
    const CSS_TEMPLATE = `
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600;800&family=Lora:ital,wght@0,400;0,600;1,400&display=swap');
        
        :root {
            --base-font-size: 15.5px; /* FONTE PROFISSIONAL FIXA! */
            --layout-multiplier: 1.0; /* A SER AJUSTADO PELA IA (Busca Binária no Espaçamento) */
        }

        @page {
            size: A5;
            margin: 28mm 25mm; /* Margens literárias generosas */
        }
        @page:first {
            margin: 0mm !important; /* Capa Full Bleed */
        }
        
        * { box-sizing: border-box; }
        
        body { 
            font-family: 'Lora', serif; 
            background-color: #fff; 
            color: #1a1a1a; 
            /* A MÁGICA: A busca binária dilata a entrelinha e o espaçamento em vez da fonte! */
            line-height: calc(var(--base-font-size) * 1.5 * var(--layout-multiplier)); 
            letter-spacing: calc(0.15px * var(--layout-multiplier));
            margin: 0; 
            padding: 0; 
            font-size: var(--base-font-size); 
            text-align: justify;
            hyphens: auto; /* Hifenização profissional ativa */
            word-spacing: -0.05em;
        }
        
        /* Capa Exata */
        .cover {
            position: relative; width: 100vw; height: 100vh;
            background-color: #050510; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center;
            page-break-after: always; overflow: hidden;
        }
        .cover img.bg-img { position: absolute; top: 0; left: 0; width: 100%; height: 100%; object-fit: cover; z-index: 1; opacity: 0.9; }
        .cover-overlay { position: absolute; top: 0; left: 0; width: 100%; height: 100%; background: linear-gradient(to bottom, rgba(0,0,0,0.3) 0%, rgba(0,0,0,0.95) 100%); z-index: 2; }
        .cover-content { position: relative; z-index: 3; padding: 20px; }
        .title { font-family: 'Cinzel', serif; font-size: 3rem; color: #fff; text-transform: uppercase; letter-spacing: 4px; margin: 0; text-shadow: 2px 2px 10px rgba(0,0,0,0.8); }
        .subtitle { font-family: 'Cinzel', serif; font-size: 1.3rem; color: #4dc4ff; font-weight: 300; letter-spacing: 2px; margin-top: 15px; }
        .author { font-family: 'Cinzel', serif; font-size: 1rem; color: #a0a0a0; letter-spacing: 3px; margin-top: 60px; }
        
        /* Front Matter (Elementos Pré-Textuais Profissionais) */
        .front-matter { page-break-after: always; display: flex; flex-direction: column; justify-content: center; align-items: center; height: 95vh; text-align: center; }
        .half-title h1 { font-family: 'Cinzel', serif; font-size: 1.8rem; letter-spacing: 4px; text-transform: uppercase; border: none; font-weight: 400; }
        .title-page h1 { font-family: 'Cinzel', serif; font-size: 2.5rem; margin-bottom: 0; }
        .title-page h2 { font-family: 'Cinzel', serif; font-size: 1.2rem; color: #555; margin-top: 10px; font-weight: 400; }
        .title-page h3 { font-family: 'Cinzel', serif; font-size: 1rem; margin-top: 150px; color: #333; }
        
        .copyright { justify-content: flex-end; align-items: flex-start; text-align: left; height: 90vh; font-size: 0.85em; color: #555; padding-bottom: 30px; }
        .epigraph blockquote { font-family: 'Lora', serif; font-style: italic; font-size: 1.1em; border: none; text-align: right; margin-left: 20%; background: none; }
        
        /* Separadores de Partes */
        .part-cover {
            position: relative; width: 100%; height: 95vh;
            display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center;
            background-color: #000; color: #fff;
            page-break-before: always; page-break-after: always;
        }
        .part-cover h1 { font-family: 'Cinzel', serif; border: none; font-size: 2.2rem; color: #fff; margin: 0; }
        .part-cover h2 { font-family: 'Lora', serif; border: none; font-size: 1.2rem; color: #888; margin-top: 20px; font-style: italic; }
        
        /* Sumário Elegante */
        .toc-container { page-break-after: always; padding: 10px 0; font-size: 0.9em; display: block; }
        .toc-container h1 { font-family: 'Cinzel', serif; font-size: 1.8rem; text-align: center; margin-bottom: 35px; border-bottom: 1px solid #000; padding-bottom: 15px; }
        .toc-container ul { list-style-type: none; padding: 0; width: 100%; }
        .toc-container li { margin-bottom: 10px; display: flex; justify-content: space-between; align-items: baseline; }
        .toc-container li::before { content: ""; flex-grow: 1; border-bottom: 1px dotted #ccc; margin: 0 10px; order: 1; }
        .toc-container li span.title { font-weight: bold; color: #222; order: 0; font-family: 'Cinzel', serif; }
        .toc-container li span.page { font-weight: bold; color: #222; order: 2; }
        .toc-container li.h2-level { margin-left: 20px; font-size: 0.9em; margin-bottom: 6px; }
        .toc-container li.h2-level span.title { font-weight: normal; color: #444; font-family: 'Lora', serif; font-style: italic; }
        
        /* Capítulos com Respiro (Sink) e Drop Caps */
        .chapter { page-break-before: always; padding-top: 40px; } /* Sink do capítulo */
        
        /* LETRA CAPITULAR (Drop Cap) - O Segredo dos Livros Clássicos */
        .chapter-content > p:first-of-type::first-letter {
            font-family: 'Cinzel', serif;
            font-size: 3.6em;
            float: left;
            line-height: 0.8;
            padding-right: 8px;
            padding-top: 6px;
            color: #000;
        }
        
        h1.chapter-title { font-family: 'Cinzel', serif; font-size: 1.6rem; text-align: center; margin-bottom: 40px; border-bottom: 1px solid #aaa; padding-bottom: 15px; color: #111; }
        h2 { font-family: 'Cinzel', serif; color: #222; font-size: 1.3rem; margin-top: 2em; }
        h3 { font-family: 'Cinzel', serif; color: #444; font-size: 1.1rem; }
        
        p { margin-bottom: 1.2em; text-indent: 1.8em; }
        .chapter-content > p:first-of-type { text-indent: 0; } /* Sem recuo no parágrafo do Drop Cap */
        
        blockquote { font-style: italic; border-left: 3px solid #333; padding: 10px 20px; margin: 2em 25px; background: #fafafa; font-size: 0.95em; text-indent: 0; color: #444; }
        
        img { max-width: 100%; height: auto; display: block; margin: 30px auto; }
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
                chaptersHtml += '<div class="chapter"><div class="chapter-content">' + marked.parse(currentBlock.join('\n')) + '</div></div>';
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
                chaptersHtml += '<div class="chapter"><div class="chapter-content">' + marked.parse(currentBlock.join('\n')) + '</div></div>';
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
        chaptersHtml += '<div class="chapter"><div class="chapter-content">' + marked.parse(currentBlock.join('\n')) + '</div></div>';
    }

    let tocHTML = '<div class="toc-container"><h1>Sumário</h1><ul>';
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

    // Construção HTML com os Elementos Pré-Textuais Clássicos
    const fullHtml = `
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head><meta charset="utf-8">${CSS_TEMPLATE}</head>
    <body>
        <!-- Capa Sangrando -->
        <div class="cover">
            <img src="data:image/png;base64,${bgImage}" class="bg-img" />
            <div class="cover-overlay"></div>
            <div class="cover-content">
                <h1 class="title">A MATRIOSKA DE OROBOROS</h1>
                <h2 class="subtitle">O Livro Mestre Absoluto</h2>
                <h3 class="author">BRUNO</h3>
            </div>
        </div>
        
        <!-- Front Matter -->
        <div class="front-matter half-title">
            <h1>A Matrioska de Oroboros</h1>
        </div>
        
        <div class="front-matter title-page">
            <h1>A MATRIOSKA DE OROBOROS</h1>
            <h2>O Livro Mestre Absoluto</h2>
            <h3>BRUNO</h3>
        </div>
        
        <div class="front-matter copyright">
            <p>Copyright © 2026 Bruno Luçardo Olivaes.</p>
            <p>Todos os direitos reservados.</p>
            <p>Semente de Silício Editorial.</p>
            <p><br>A reprodução mecânica deste código-fonte biológico é estritamente encorajada.</p>
        </div>
        
        <div class="front-matter epigraph">
            <blockquote>
                "Se quiser entender os segredos do universo,<br>
                pense em termos de energia, frequência e vibração."<br><br>
                — Nikola Tesla
            </blockquote>
        </div>

        <!-- Sumário e Miolo -->
        ${tocHTML}
        ${chaptersHtml}
    </body>
    </html>
    `;

    fs.writeFileSync('temp_premium.html', fullHtml);
    console.log("Iniciando IA de Busca Binária (Modo Entrelinha Premium)...");
    
    const browser = await puppeteer.launch({ headless: 'new' });
    const page = await browser.newPage();
    await page.goto('file://' + path.resolve('temp_premium.html'), { waitUntil: 'networkidle0', timeout: 90000 });
    
    // Busca Binária no MULTIPLICADOR DE LAYOUT (line-height e letter-spacing)
    // Mantendo a fonte fixa em 15.5px (Tamanho de Luxo)!
    let low = 1.0; 
    let high = 2.0; 
    const TARGET = 333;
    let bestFitBuffer = null;
    let bestFitPages = -1;
    let bestMid = 0;

    for (let i = 0; i < 15; i++) {
        let mid = (low + high) / 2;
        console.log(`[Passo ${i+1}/15] Testando Multiplicador de Espaçamento: ${mid.toFixed(3)}`);
        
        await page.evaluate((mult) => {
            document.documentElement.style.setProperty('--layout-multiplier', mult);
        }, mid);
        
        const pdfBuffer = await page.pdf({
            preferCSSPageSize: true, 
            printBackground: true,
            displayHeaderFooter: true,
            headerTemplate: '<span></span>', // Limpo em cima
            footerTemplate: '<div style="font-size: 11px; width: 100%; text-align: center; font-family: serif; color: #444; padding-bottom: 5px;"><span class="pageNumber"></span></div>'
        });
        
        const pdfDoc = await PDFDocument.load(pdfBuffer);
        const numPages = pdfDoc.getPageCount();
        console.log(`   Resultado: ${numPages} páginas.`);
        
        bestFitBuffer = pdfBuffer;
        bestFitPages = numPages;
        bestMid = mid;

        if (numPages === TARGET) {
            console.log("ALVO ATINGIDO! 333 páginas exatas com Tipografia Clássica.");
            break;
        } else if (numPages < TARGET) {
            // Estica o espaçamento para aumentar as páginas
            low = mid;
        } else {
            // Comprime o espaçamento para diminuir as páginas
            high = mid;
        }
    }

    console.log(`Gravando PDF Premium com ${bestFitPages} páginas (Multiplicador: ${bestMid.toFixed(3)})`);
    fs.writeFileSync(finalPdf, bestFitBuffer);
    
    await browser.close();
    fs.unlinkSync('temp_premium.html');
    console.log("SUCESSO ABSOLUTO: " + finalPdf);
}

run().catch(console.error);
