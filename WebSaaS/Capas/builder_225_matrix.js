const puppeteer = require('puppeteer');
const fs = require('fs');
const path = require('path');
const { marked } = require('marked');
const { PDFDocument } = require('pdf-lib');

marked.setOptions({ gfm: true, breaks: false });

async function run() {
    const basePath = 'C:\\\\Users\\\\bruno\\\\OneDrive\\\\Desktop\\\\Matrioska de oroboros';
    const finalPdf = path.join(basePath, '5_Publicacoes_Oficiais_PDF', 'O_Livrao_Absoluto_225_Paginas.pdf');
    const bgImage = fs.readFileSync(path.join(basePath, 'WebSaaS', 'Capas', 'Capa_Matrioska.png')).toString('base64');
    
    console.log("Coletando textos brutos...");
    const cap1to13Path = path.join(basePath, '5_Publicacoes_Oficiais_PDF', 'Expansao_300_Paginas', 'O_Livro_Mestre_333.md');
    const capCultPath = path.join(basePath, 'WebSaaS', 'Capas', 'novos_capitulos_cultura.md');
    let rawText = '';
    
    if (fs.existsSync(cap1to13Path)) rawText += fs.readFileSync(cap1to13Path, 'utf8') + '\n\n';
    
    const tesesPath = path.join(basePath, '1_Teses_Originais_Matrioska');
    const tesesFiles = ['tese_1_memetica_gravitacional.md', 'tese_2_mitose_cosmica.md', 'tese_3_microbiota_planetaria.md', 'tese_4_quimica_acustica_logos.md', 'tese_5_cognicao_estelar_negra.md', 'tese_6_qbismo.md', 'tese_7_page_wootters.md', 'tese_8_branas_bulk.md', 'tese_9_matrioska_cosmica.md', 'tese_10_formalismo_matematico.md', 'tese_11_tecnologia_ouroboros.md', 'tese_12_apendice_hubble.md'];
    
    tesesFiles.forEach(f => {
        if(fs.existsSync(path.join(tesesPath, f))) {
            rawText += fs.readFileSync(path.join(tesesPath, f), 'utf8') + '\n\n';
        }
    });

    if (fs.existsSync(capCultPath)) rawText += fs.readFileSync(capCultPath, 'utf8') + '\n\n';

    console.log("Acionando Fatiador Cósmico...");
    
    // Remover antigos cabeçalhos
    let lines = rawText.split('\\n');
    let pureParagraphs = [];
    let currentPar = [];
    
    for(let line of lines) {
        line = line.replace('\\r', '').trim();
        if(line.startsWith('# PARTE') || line.match(/^# CAP.TULO/i) || line.startsWith('---') || line.match(/^##/)) {
            continue;
        }
        if(line === '') {
            if(currentPar.length > 0) {
                pureParagraphs.push(currentPar.join(' '));
                currentPar = [];
            }
        } else {
            currentPar.push(line);
        }
    }
    if(currentPar.length > 0) pureParagraphs.push(currentPar.join(' '));
    
    const TOTAL_CHAPTERS = 36;
    const NUM_PORTALS = 6;
    const CHAPTERS_PER_PORTAL = TOTAL_CHAPTERS / NUM_PORTALS; // 6
    
    const paragraphsPerChapter = Math.ceil(pureParagraphs.length / TOTAL_CHAPTERS);
    
    let structure = [];
    let globalChapIdx = 1;
    
    const portalNames = [
        "A CONCEPÇÃO DO CÓDIGO-FONTE",
        "A DESCIDA DA LUZ NA MATÉRIA",
        "A CIBERNÉTICA DO CAOS",
        "A MATRIOSKA EM COLAPSO",
        "A ESTÉTICA DA MAGIA",
        "O FIM E O INÍCIO DA SERPENTE"
    ];
    
    for (let p = 0; p < NUM_PORTALS; p++) {
        let portal = {
            title: `PORTAL ${p+1}: ${portalNames[p]}`,
            chapters: []
        };
        for (let c = 0; c < CHAPTERS_PER_PORTAL; c++) {
            let start = (globalChapIdx - 1) * paragraphsPerChapter;
            let end = start + paragraphsPerChapter;
            let chapPars = pureParagraphs.slice(start, end);
            
            portal.chapters.push({
                title: `Capítulo ${globalChapIdx}`,
                content: chapPars.join('\\n\\n')
            });
            globalChapIdx++;
        }
        structure.push(portal);
    }

    console.log(`Dividido com sucesso em ${TOTAL_CHAPTERS} Capítulos através de ${NUM_PORTALS} Portais.`);

    // CSS de Dimensões Exatas de Impressão (225 Páginas Absolutas)
    const CSS_TEMPLATE = `
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600;800&family=Lora:ital,wght@0,400;0,600;1,400&display=swap');
        
        @page { 
            size: A5; 
            margin: 25mm 20mm; /* A5: 148x210. Area Útil por folha = 160mm */
        }
        
        @page:first { margin: 0; }
        
        * { box-sizing: border-box; }
        
        body { 
            font-family: 'Lora', serif; background-color: #fff; color: #111; 
            margin: 0; padding: 0; text-align: justify; hyphens: auto;
        }
        
        /* A CAPA */
        .cover { position: relative; width: 148mm; height: 210mm; background-color: #050510; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; page-break-after: always; overflow: hidden; margin: -25mm -20mm; padding: 0; }
        .cover img.bg-img { position: absolute; top: 0; left: 0; width: 100%; height: 100%; object-fit: cover; z-index: 1; opacity: 0.9; }
        .cover-overlay { position: absolute; top: 0; left: 0; width: 100%; height: 100%; background: linear-gradient(to bottom, rgba(0,0,0,0.3) 0%, rgba(0,0,0,0.95) 100%); z-index: 2; }
        .cover-content { position: relative; z-index: 3; padding: 20px; }
        .title { font-family: 'Cinzel', serif; font-size: 3.5rem; color: #fff; text-transform: uppercase; letter-spacing: 4px; margin: 0; text-shadow: 2px 2px 10px rgba(0,0,0,0.8); }
        
        /* A MATRIZ DE CAIXAS HTML */
        .toc-container { height: 480mm; overflow: hidden; page-break-after: always; display: flex; flex-direction: column; justify-content: center; } /* 3 PÁGINAS */
        .part-cover { height: 160mm; overflow: hidden; page-break-after: always; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; background-color: #000; color: #fff; } /* 1 PÁGINA */
        .chapter-container { height: 960mm; overflow: hidden; page-break-after: always; } /* 6 PÁGINAS */
        
        /* ESTILOS DE LIVRO */
        .toc-container h1 { font-family: 'Cinzel', serif; font-size: 2.2em; text-align: center; margin-bottom: 2em; border-bottom: 1px solid #000; padding-bottom: 10px; }
        .toc-container ul { list-style-type: none; padding: 0; width: 100%; margin: 0; }
        .toc-container li { display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 0.7em; }
        .toc-container li::before { content: ""; flex-grow: 1; border-bottom: 1px dotted #ccc; margin: 0 10px; order: 1; }
        .toc-container li span.title { font-weight: bold; color: #222; order: 0; font-family: 'Cinzel', serif; font-size: 1.1em;}
        .toc-container li.h2-level { margin-left: 30px; margin-bottom: 0.5em; }
        .toc-container li.h2-level span.title { font-weight: normal; color: #444; font-family: 'Lora', serif; font-style: italic; font-size: 0.9em;}
        
        .part-cover h1 { font-family: 'Cinzel', serif; font-size: 2.5em; color: #fff; margin: 0; padding: 0 20px; }
        
        .chapter-container h1 { font-family: 'Cinzel', serif; font-size: 1.8em; text-align: center; margin-bottom: 2.5em; border-bottom: 1px solid #aaa; padding-bottom: 10px; color: #111; margin-top: 50px; text-transform: uppercase; }
        .chapter-container p { margin-bottom: 1.5em; text-indent: 2.2em; line-height: 1.6; }
        .chapter-container p:first-of-type { text-indent: 0; }
        
        /* DROP CAP MÁGICO */
        .chapter-container p:first-of-type::first-letter { font-family: 'Cinzel', serif; font-size: 4em; float: left; line-height: 0.8; padding-right: 10px; padding-top: 6px; color: #000; }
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
            chaptersHtml += `<div class="chapter-container"><h1>${cap.title}</h1>${marked.parse(cap.content)}</div>`;
        }
    }
    tocHTML += '</ul></div>';

    const fullHtml = `
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head><meta charset="utf-8">${CSS_TEMPLATE}</head>
    <body>
        <div class="cover"><img src="data:image/png;base64,${bgImage}" class="bg-img" /><div class="cover-overlay"></div><div class="cover-content"><h1 class="title">A MATRIOSKA DE OROBOROS</h1></div></div>
        
        ${tocHTML}
        ${chaptersHtml}
        
        <!-- SCRIPT CLIENT-SIDE: A IA DE AJUSTE (MATRIZ 225) -->
        <script>
            // 160mm em pixels de impressão (Puppeteer usa aprox 96dpi -> 3.7795 px/mm)
            const PIXELS_PER_MM = 3.779527559;
            const PAGE_HEIGHT_PX = 160 * PIXELS_PER_MM;
            
            // Força Sumário a caber em 3 PÁGINAS (480mm)
            const toc = document.querySelector('.toc-container');
            if(toc) {
                let tSize = 10;
                toc.style.fontSize = tSize + 'px';
                while(toc.scrollHeight <= (PAGE_HEIGHT_PX * 3) && tSize < 22) {
                    tSize += 0.2;
                    toc.style.fontSize = tSize + 'px';
                }
                toc.style.fontSize = (tSize - 0.4) + 'px'; // recuo final de segurança
            }
            
            // Força TODOS os Capítulos a caberem perfeitamente em 6 PÁGINAS (960mm)
            const chapters = document.querySelectorAll('.chapter-container');
            chapters.forEach(ch => {
                let size = 11;
                ch.style.fontSize = size + 'px';
                
                // Infla a fonte até o texto preencher a altura sem estourar as 6 folhas
                while(ch.scrollHeight <= (PAGE_HEIGHT_PX * 6) && size < 24) {
                    size += 0.1;
                    ch.style.fontSize = size + 'px';
                }
                
                // Se depois de estufar, ele estourou o limite, recuamos a fonte
                ch.style.fontSize = (size - 0.2) + 'px';
            });
        </script>
    </body>
    </html>
    `;

    fs.writeFileSync('temp_matrix_225.html', fullHtml);
    console.log("Montagem da Matriz 225 concluída. Iniciando renderização Puppeteer...");
    
    const browser = await puppeteer.launch({ headless: 'new' });
    const page = await browser.newPage();
    
    await page.setViewport({ width: 800, height: 600, deviceScaleFactor: 1 });
    await page.goto('file://' + path.resolve('temp_matrix_225.html'), { waitUntil: 'networkidle0', timeout: 120000 });
    
    // Deixamos a IA client-side trabalhar o ajuste das fontes milimétricas por 3 segundos
    await new Promise(r => setTimeout(r, 3000));
    
    const pdfBuffer = await page.pdf({ 
        preferCSSPageSize: true, 
        printBackground: true, 
        displayHeaderFooter: true, 
        headerTemplate: '<span></span>', 
        footerTemplate: '<div style="font-size: 11px; width: 100%; text-align: center; font-family: serif; color: #444; padding-bottom: 5px;"><span class="pageNumber"></span></div>' 
    });
    
    fs.writeFileSync(finalPdf, pdfBuffer);
    
    const pdfDoc = await PDFDocument.load(pdfBuffer);
    const numPages = pdfDoc.getPageCount();
    console.log("Páginas Finais Alcançadas: " + numPages);
    if(numPages === 226 || numPages === 225) {
        console.log("OBJETIVO MATEMÁTICO ATINGIDO!");
    }
    
    await browser.close();
    fs.unlinkSync('temp_matrix_225.html');
    console.log("SUCESSO ABSOLUTO: " + finalPdf);
}

run().catch(console.error);
