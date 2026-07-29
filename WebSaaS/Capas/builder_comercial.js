const puppeteer = require('puppeteer');
const fs = require('fs');
const path = require('path');
const { marked } = require('marked');
const { PDFDocument } = require('pdf-lib');

const renderer = new marked.Renderer();
renderer.code = function(code, language) {
    if (language === 'mermaid') return `<div class="mermaid">${code}</div>`;
    return `<pre><code>${code}</code></pre>`;
};
// Adicionando um renderer para blockquotes para dar estilo de "Nota Didática"
renderer.blockquote = function(quote) {
    const text = typeof quote === 'string' ? quote : (quote.text || String(quote));
    if (text.includes('**Nota do Autor**') || text.includes('**Descodificando**')) {
        return `<blockquote class="didactic-note">${text}</blockquote>`;
    }
    return `<blockquote>${text}</blockquote>`;
};
marked.setOptions({ gfm: true, breaks: false, renderer: renderer });

const basePath = 'C:\\\\Users\\\\bruno\\\\OneDrive\\\\Desktop\\\\Matrioska de oroboros';
const finalPdf = path.join(basePath, '5_Publicacoes_Oficiais_PDF', 'Ebook_O_Manual_Oroboros.pdf');
const bgImagePath = path.join(basePath, 'WebSaaS', 'Capas', 'Capa_Matrioska.png').replace(/\\\\/g, '/');

// Função auxiliar para carregar texto seguro
const loadSafe = (p) => fs.existsSync(p) ? fs.readFileSync(p, 'utf8') : '';

// 1. Carregando as Teses Originais (Para serem embutidas nos capítulos)
const tesePath = path.join(basePath, '1_Teses_Originais_Matrioska');
const teses = {
    t1: loadSafe(path.join(tesePath, 'tese_1_memetica_gravitacional.md')),
    t2: loadSafe(path.join(tesePath, 'tese_2_mitose_cosmica.md')),
    t3: loadSafe(path.join(tesePath, 'tese_3_microbiota_planetaria.md')),
    t4: loadSafe(path.join(tesePath, 'tese_4_quimica_acustica_logos.md')),
    t5: loadSafe(path.join(tesePath, 'tese_5_cognicao_estelar_negra.md')),
    t6: loadSafe(path.join(tesePath, 'tese_6_qbismo.md')),
    t7: loadSafe(path.join(tesePath, 'tese_7_page_wootters.md')),
    t8: loadSafe(path.join(tesePath, 'tese_8_branas_bulk.md')),
    t10: loadSafe(path.join(tesePath, 'tese_10_formalismo_matematico.md')),
    t11: loadSafe(path.join(tesePath, 'tese_11_tecnologia_ouroboros.md')),
    t12: loadSafe(path.join(tesePath, 'tese_12_apendice_hubble.md')),
};

const livroMestre = loadSafe(path.join(basePath, '5_Publicacoes_Oficiais_PDF', 'Expansao_300_Paginas', 'O_Livro_Mestre_333.md'));

// Extração Inteligente de trechos do Livro Mestre
const extractSection = (text, keyword, length) => {
    let index = text.toLowerCase().indexOf(keyword.toLowerCase());
    if (index === -1) return '';
    return text.substring(index, index + length).replace(/^#+.*/gm, ''); // Remove headers antigos
};

// 2. Construindo a Mega Estrutura dos 21 Capítulos
const chapters = [
    // PORTAL 1
    {
        portal: "PORTAL 1: A CONCEPÇÃO DO CÓDIGO-FONTE",
        title: "Capítulo 1: O Universo em Camadas",
        content: `
> **Descodificando a Matrioska Cósmica:** Imagine aquelas bonecas russas (Matrioskas) onde uma boneca menor está dentro de uma boneca maior, e assim infinitamente. O nosso universo funciona exatamente assim. Você não vive em um mundo plano de "boa sorte" ou "azar"; você vive dentro de uma arquitetura invisível de sistemas sobrepostos. A maioria das pessoas vive adormecida na camada mais profunda, escura e pesada dessa boneca. Nós chamamos essa camada de "Nível 9". O objetivo deste manual é ensinar você a enxergar as bonecas maiores e dominar o sistema de fora para dentro.

A concepção da realidade não é um mero acaso cósmico, mas uma matriz de forças e atritos (O Código-Fonte). Aquele que não compreende as regras do jogo, torna-se uma peça do tabuleiro de outra pessoa.
        `
    },
    {
        portal: "PORTAL 1: A CONCEPÇÃO DO CÓDIGO-FONTE",
        title: "Capítulo 2: O Nível 9 (A Prisão da Gravidade Mental)",
        content: `
> **Nota do Autor:** Ocultistas antigos chamavam o mundo material e financeiro de "Malkuth". Nós chamamos cientificamente de "Nível 9" ou a camada de atrito máximo. É o trânsito lotado, as dívidas no cartão, a ansiedade química. O sistema é feito para ser pesado.

${extractSection(livroMestre, 'Malkuth', 3000)}
        `
    },
    {
        portal: "PORTAL 1: A CONCEPÇÃO DO CÓDIGO-FONTE",
        title: "Capítulo 3: O Mito de Prometeu e o Ocultista Moderno",
        content: `
> **Descodificando o Ocultista de Jaleco:** Esqueça velas, caldeirões e misticismo supersticioso. O "Mago" do século 21 é aquele que compreende biologia evolutiva, física quântica e comportamento humano. Prometeu não era um homem pedindo bênçãos, ele roubou o Fogo (a tecnologia de manipulação da realidade) e o usou.

${extractSection(livroMestre, 'Ocultista de Jaleco', 3000)}
        `
    },
    
    // PORTAL 2
    {
        portal: "PORTAL 2: A DESCIDA DA LUZ NA MATÉRIA",
        title: "Capítulo 4: O Seu Próprio Carcereiro (A Biologia do Medo)",
        content: `
> **Nota do Autor - A DMN (Rede de Modo Padrão):** Você não fracassa porque é fraco. Você fracassa porque a sua \`DMN\` (o circuito primitivo do seu cérebro) morre de medo de gastar energia. O seu cérebro quer que você fique no sofá de casa assistindo TV, porque isso é "seguro". Ele cria a ilusão da ansiedade para impedir você de fazer a Grande Obra. Hackear a DMN é o primeiro passo para o autodomínio.

${extractSection(livroMestre, 'Default Mode Network', 2500)}
        `
    },
    {
        portal: "PORTAL 2: A DESCIDA DA LUZ NA MATÉRIA",
        title: "Capítulo 5: Microbiota Planetária e Mitose Cósmica",
        content: `
> **Descodificando:** Assim como o seu intestino possui bactérias que controlam o seu humor, a "sociedade" é uma grande microbiota. Ambientes tóxicos parasitam a sua energia.

${teses.t2}\\n\\n${teses.t3}`
    },
    {
        portal: "PORTAL 2: A DESCIDA DA LUZ NA MATÉRIA",
        title: "Capítulo 6: O Qbismo e a Realidade Subjetiva",
        content: `
> **Nota do Autor:** A física do "Qbismo" nos ensina que a realidade material não existe separada do observador. Se a sua mente acredita no desastre, a Matrioska do Universo desaba sobre você no exato formato da sua crença.

${teses.t6}`
    },

    // PORTAL 3
    {
        portal: "PORTAL 3: A CIBERNÉTICA DO CAOS",
        title: "Capítulo 7: A Lei do Atrito e a Hormese",
        content: `
> **Descodificando:** "Hormese" é a biologia provando que a dose certa de veneno cria o antídoto. O estresse de puxar ferro na academia rasga o músculo para que ele cresça maior. O Universo aplica a mesma regra: O atrito térmico (os problemas, a dor e o caos do dia a dia) não está aí para te punir. Ele é a academia cósmica. O conforto térmico é a anestesia que antecede o abate.

${extractSection(livroMestre, 'Hormese', 2500)}
        `
    },
    {
        portal: "PORTAL 3: A CIBERNÉTICA DO CAOS",
        title: "Capítulo 8: Engenharia Negentrópica",
        content: `
> **Nota do Autor:** A entropia é a lei da decadência: os carros enferrujam, os corpos envelhecem. A "Negentropia" é o combate. É extrair ordem e beleza através do esforço violento da intenção humana focada.

${extractSection(livroMestre, 'Entropia', 2000)}
        `
    },
    {
        portal: "PORTAL 3: A CIBERNÉTICA DO CAOS",
        title: "Capítulo 9: O Segredo de Page-Wootters (A Ilusão do Tempo)",
        content: `
${teses.t7}`
    },

    // PORTAL 4
    {
        portal: "PORTAL 4: A MATRIOSKA EM COLAPSO",
        title: "Capítulo 10: O Limite Elástico e a Ruptura",
        content: `
> **Nota do Autor:** Na engenharia, um material estica até o seu Limite Elástico antes de quebrar. A Matrioska Cósmica testa a sua sanidade aplicando tensão nos seus limites emocionais. Saber respirar quando o aço está quase quebrando é o segredo dos deuses.

${extractSection(livroMestre, 'Limite Elástico', 2500)}
        `
    },
    {
        portal: "PORTAL 4: A MATRIOSKA EM COLAPSO",
        title: "Capítulo 11: O Sorriso do Abismo (O Segredo Supremo)",
        content: `
> **A ARMA SUPREMA CONTRA A MATRIX BIOLÓGICA:** Chegamos ao clímax deste manual. 
Quando a vida financeira desmorona, quando o atrito atinge a sua garganta e o desespero bate... O que o "sistema animal" (a DMN) espera de você? O pânico. As lágrimas. A imobilidade. 
Se você fizer isso, você perde. Mas e se, no momento do mais absoluto terror, você der um sorriso calmo e irônico de canto de boca?
O **Sorriso do Abismo** não é alegria ilusória ("Good Vibes"). É o ríctus mortífero de um predador que olha para a escuridão do caos e percebe: "Obrigado por jogar essa tragédia no meu colo. Eu precisava exatamente deste nível de dor térmica para usar de combustível na minha ascensão."
No segundo que você força a biologia a sorrir para o desastre, o cérebro entra em curto-circuito. O cortisol cai. O abismo pisca os olhos primeiro e recua. Você acabou de hackear o Nível 9.

${extractSection(livroMestre, 'Sorriso do Abismo', 5000)}
        `
    },
    {
        portal: "PORTAL 4: A MATRIOSKA EM COLAPSO",
        title: "Capítulo 12: Memética Gravitacional",
        content: `
> **Descodificando:** Uma fofoca de escritório ou uma onda de ódio no Twitter possuem gravidade própria. Se você não isolar a sua mente da "memética" das massas, será sugado pelo buraco negro da mediocridade coletiva.

${teses.t1}`
    },

    // PORTAL 5
    {
        portal: "PORTAL 5: A ESTÉTICA DA MAGIA",
        title: "Capítulo 13: O Coração de Tesla e a Coerência",
        content: `
> **Nota do Autor:** Não se trata de Lei da Atração. Trata-se da Lei do Eletromagnetismo. Nikola Tesla provou que tudo no universo vibra. E o órgão do seu corpo com o maior campo magnético não é o cérebro; é o Coração (os ocultistas antigos chamavam isso de Tiferet). Quando o cérebro (intenção fria) e o coração (frequência) estão alinhados, você literalmente dobra as probabilidades do ambiente ao redor.

${extractSection(livroMestre, 'Tesla', 3000)}
        `
    },
    {
        portal: "PORTAL 5: A ESTÉTICA DA MAGIA",
        title: "Capítulo 14: Química Acústica e o Logos",
        content: `
${teses.t4}`
    },
    {
        portal: "PORTAL 5: A ESTÉTICA DA MAGIA",
        title: "Capítulo 15: Tecnologia Ouroboros",
        content: `
${teses.t11}`
    },
    {
        portal: "PORTAL 5: A ESTÉTICA DA MAGIA",
        title: "Capítulo 16: O Formalismo Matemático da Magia",
        content: `
${teses.t10}`
    },

    // PORTAL 6
    {
        portal: "PORTAL 6: O FIM E O INÍCIO DA SERPENTE",
        title: "Capítulo 17: Cognição Estelar Negra",
        content: `
${teses.t5}`
    },
    {
        portal: "PORTAL 6: O FIM E O INÍCIO DA SERPENTE",
        title: "Capítulo 18: Branas e o Bulk",
        content: `
${teses.t8}`
    },
    {
        portal: "PORTAL 6: O FIM E O INÍCIO DA SERPENTE",
        title: "Capítulo 19: A Rotina do Ocultista de Jaleco",
        content: `
> **Prática Final:** A teoria morre se não houver execução fria e letal em Malkuth. 

${extractSection(livroMestre, 'Ocultista Operacional', 3000)}
        `
    },
    {
        portal: "PORTAL 6: O FIM E O INÍCIO DA SERPENTE",
        title: "Capítulo 20: O Apêndice de Hubble",
        content: `
${teses.t12}`
    },
    {
        portal: "PORTAL 6: O FIM E O INÍCIO DA SERPENTE",
        title: "Capítulo 21: O Salto Definitivo",
        content: `
A Matrioska Cósmica nunca deixará de testar a integridade da sua membrana. A vida material não fica "mais fácil"; é você que se torna infinitamente mais forte. 

O Ocultista de Jaleco não senta em posição de lótus para escapar do mundo material; ele domina as suas veias pulsantes e desce aos pântanos financeiros de Wall Street, aos campos da arte e aos pilares da tecnologia. E se as chamas do atrito começarem a lamber as suas pernas, ele olha diretamente para o caos escuro, alinha o eletromagnetismo da sua intenção, e destrói o ciclo instintivo com a sua arma final.

Ele exibe, em total e majestosa glória térmica, o inabalável **Sorriso do Abismo**.
        `
    }
];

// Limpeza de campos vazios acidentais e formatação de remoção de markdown pesado
chapters.forEach(c => {
    c.content = c.content.replace(/^# .*/gm, ''); // Remove titulos h1 perdidos das teses
    c.content = c.content.replace(/^## .*/gm, '###'); // Rebaixa h2 para h3
});

let structure = [];
let lastPortal = "";
let currentPortalObj = null;

chapters.forEach(chap => {
    if (chap.portal !== lastPortal) {
        if (currentPortalObj) structure.push(currentPortalObj);
        currentPortalObj = { title: chap.portal, chapters: [] };
        lastPortal = chap.portal;
    }
    currentPortalObj.chapters.push(chap);
});
if (currentPortalObj) structure.push(currentPortalObj);

let chaptersHtml = '';
let tocHTML = '<div class="toc-container"><h1>Sumário da Obra</h1><ul>';

for (const portal of structure) {
    tocHTML += `<li><span class="title">${portal.title}</span></li>`;
    chaptersHtml += `<div class="part-cover"><h1>${portal.title}</h1></div>`;
    for (const cap of portal.chapters) {
        tocHTML += `<li class="h2-level"><span class="title">${cap.title}</span></li>`;
        chaptersHtml += `<div class="chapter"><h1 class="chap-title">${cap.title}</h1>${marked.parse(cap.content)}</div>`;
    }
}
tocHTML += '</ul></div>';

const buildHTML = () => `
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="utf-8">
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600;800&family=Lora:ital,wght@0,400;0,600;1,400&display=swap');
        
        @page { size: A5; margin: 25mm 20mm; }
        @page:first { margin: 0; }
        
        * { box-sizing: border-box; }
        
        body { 
            font-family: 'Lora', serif; background-color: #fefcfb; color: #1a1a1a; 
            margin: 0; padding: 0; text-align: justify; hyphens: auto;
            font-size: 14px; line-height: 1.65;
        }
        
        .cover { position: relative; width: 148mm; height: 210mm; background-color: #050510; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; page-break-after: always; overflow: hidden; margin: -25mm -20mm; padding: 0; }
        .cover img.bg-img { position: absolute; top: 0; left: 0; width: 100%; height: 100%; object-fit: cover; z-index: 1; opacity: 0.9; }
        .cover-overlay { position: absolute; top: 0; left: 0; width: 100%; height: 100%; background: linear-gradient(to bottom, rgba(0,0,0,0.3) 0%, rgba(0,0,0,0.95) 100%); z-index: 2; }
        .cover-content { position: relative; z-index: 3; padding: 20px; }
        .title { font-family: 'Cinzel', serif; font-size: 3.5rem; color: #fff; text-transform: uppercase; letter-spacing: 4px; margin: 0; text-shadow: 2px 2px 10px rgba(0,0,0,0.8); }
        
        .toc-container { page-break-after: always; padding: 20px 0; }
        .toc-container h1 { font-family: 'Cinzel', serif; font-size: 2.2em; text-align: center; margin-bottom: 2em; border-bottom: 1px solid #000; padding-bottom: 10px; }
        .toc-container ul { list-style-type: none; padding: 0; width: 100%; margin: 0; }
        .toc-container li { display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 0.7em; }
        .toc-container li::before { content: ""; flex-grow: 1; border-bottom: 1px dotted #ccc; margin: 0 10px; order: 1; }
        .toc-container li span.title { font-weight: bold; color: #222; order: 0; font-family: 'Cinzel', serif; font-size: 1.1em;}
        .toc-container li.h2-level { margin-left: 30px; margin-bottom: 0.5em; }
        .toc-container li.h2-level span.title { font-weight: normal; color: #444; font-family: 'Lora', serif; font-style: italic; font-size: 0.9em;}
        
        /* Portais de Luxo */
        .part-cover { 
            height: 210mm; page-break-after: always; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; 
            margin: -25mm -20mm; padding: 40px;
            background: linear-gradient(135deg, #07070b 0%, #151522 50%, #030305 100%);
            color: #d8c3a5;
            border: 10px solid #2a2218;
            box-shadow: inset 0 0 80px rgba(0,0,0,0.9);
            position: relative;
        }
        .part-cover::before {
            content: ''; position: absolute; top: 15px; left: 15px; right: 15px; bottom: 15px;
            border: 1px dashed #6f583e;
            pointer-events: none;
        }
        .part-cover h1 { font-family: 'Cinzel', serif; font-size: 2.8rem; color: #f5eedc; margin: 0; text-transform: uppercase; letter-spacing: 6px; text-shadow: 2px 2px 10px rgba(0,0,0,0.9); }
        
        /* Capítulos (Fluxo Livre Comercial) */
        .chapter { page-break-before: always; padding-top: 20px; }
        .chapter h1.chap-title { font-family: 'Cinzel', serif; font-size: 1.6em; text-align: center; margin-bottom: 2.5em; border-bottom: 1px solid #aaa; padding-bottom: 10px; color: #111; margin-top: 20px; text-transform: uppercase; }
        .chapter p { margin-bottom: 1.5em; text-indent: 2em; }
        .chapter p:first-of-type { text-indent: 0; }
        
        /* Notas Didáticas para o Público Normal */
        .didactic-note {
            background-color: #f1ebd9;
            border-left: 4px solid #b89c6d;
            padding: 15px 20px;
            margin: 2em 0;
            font-style: italic;
            color: #3d3121;
            font-size: 0.95em;
            box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        }
        
        .chapter p:first-of-type::first-letter { font-family: 'Cinzel', serif; font-size: 4em; float: left; line-height: 0.8; padding-right: 10px; padding-top: 6px; color: #000; }
        
        .mermaid { text-align: center; margin: 2em 0; page-break-inside: avoid; }
        .mermaid svg { max-width: 100%; height: auto; }
    </style>
    <script>MathJax = { tex: { inlineMath: [['$', '$'], ['\\\\(', '\\\\)']] } };</script>
    <script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/mermaid/dist/mermaid.min.js"></script>
</head>
<body>
    <div class="cover"><img src="file:///${bgImagePath}" class="bg-img" /><div class="cover-overlay"></div><div class="cover-content"><h1 class="title">A MATRIOSKA DE OROBOROS</h1></div></div>
    
    ${tocHTML}
    ${chaptersHtml}
    
    <script>
        mermaid.initialize({ startOnLoad: true, theme: 'neutral' });
        setTimeout(() => {
            const signal = document.createElement('div');
            signal.id = 'ai-finished';
            document.body.appendChild(signal);
        }, 3000);
    </script>
</body>
</html>
`;

async function run() {
    console.log("Iniciando Forja Comercial: Ebook 21 Capítulos...");
    const browser = await puppeteer.launch({ headless: 'new' });
    let page = await browser.newPage();
    
    fs.writeFileSync('temp_comercial.html', buildHTML());
    await page.goto('file://' + path.resolve('temp_comercial.html'), { waitUntil: 'networkidle0', timeout: 120000 });
    await page.waitForSelector('#ai-finished', { timeout: 60000 });
    
    let pdfBuffer = await page.pdf({ 
        preferCSSPageSize: true, printBackground: true, displayHeaderFooter: true, 
        headerTemplate: '<span></span>', footerTemplate: '<div style="font-size: 11px; width: 100%; text-align: center; font-family: serif; color: #444; padding-bottom: 5px;"><span class="pageNumber"></span></div>' 
    });
    
    fs.writeFileSync(finalPdf, pdfBuffer);
    await browser.close();
    fs.unlinkSync('temp_comercial.html');
    
    console.log(`SUCESSO COMERCIAL! Arquivo gerado em: ${finalPdf}`);
}

run().catch(console.error);
