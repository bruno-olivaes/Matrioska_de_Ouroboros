const puppeteer = require('puppeteer');
const path = require('path');

async function generatePDFs() {
    const browser = await puppeteer.launch({ headless: 'new' });
    const page = await browser.newPage();
    
    // Livro Mestre
    const mestrePath = `file://${path.resolve(__dirname, 'Livro_Mestre.html')}`;
    await page.goto(mestrePath, { waitUntil: 'networkidle0' });
    await page.pdf({
        path: 'O_Livro_Mestre.pdf',
        format: 'A4',
        printBackground: true,
        margin: { top: '0', bottom: '0', left: '0', right: '0' }
    });
    console.log("PDF 1 Gerado: O_Livro_Mestre.pdf");

    // Dossiê Arqueológico
    const dossiePath = `file://${path.resolve(__dirname, 'Dossie_Arqueologico.html')}`;
    await page.goto(dossiePath, { waitUntil: 'networkidle0' });
    await page.pdf({
        path: 'O_Dossie_Arqueologico.pdf',
        format: 'A4',
        printBackground: true,
        margin: { top: '0', bottom: '0', left: '0', right: '0' }
    });
    console.log("PDF 2 Gerado: O_Dossie_Arqueologico.pdf");

    await browser.close();
}

generatePDFs().catch(console.error);
