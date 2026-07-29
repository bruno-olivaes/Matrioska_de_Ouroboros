const puppeteer = require('puppeteer');
const fs = require('fs');
const path = require('path');
const { Remarkable } = require('remarkable');

const args = process.argv.slice(2);
if (args.length < 2) {
    console.error("Uso: node render_chrome.js <arquivo_entrada.md> <arquivo_saida.pdf>");
    process.exit(1);
}
const inputFile = args[0];
const outputFile = args[1];

// Initialize remarkable with HTML enabled
const md = new Remarkable({ html: true, breaks: true });

// Read markdown
const markdownContent = fs.readFileSync(inputFile, 'utf8');

// Parse to HTML
const bodyHtml = md.render(markdownContent);

// Build final HTML document
const cssPath = path.join(__dirname, 'book_style.css');
const cssContent = fs.readFileSync(cssPath, 'utf8');

const htmlContent = `
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <style>
        ${cssContent}
        @page {
            size: A5;
            margin: 15mm;
        }
    </style>
</head>
<body>
    ${bodyHtml}
</body>
</html>
`;

(async () => {
    // Launch headless Chrome
    const browser = await puppeteer.launch({ headless: "new" });
    const page = await browser.newPage();
    
    // Set HTML content
    await page.setContent(htmlContent, { waitUntil: 'networkidle0' });
    
    // Generate PDF
    await page.pdf({
        path: outputFile,
        format: 'A5',
        printBackground: true,
        displayHeaderFooter: false // No headers/footers, PyMuPDF will handle them
    });
    
    await browser.close();
})();
