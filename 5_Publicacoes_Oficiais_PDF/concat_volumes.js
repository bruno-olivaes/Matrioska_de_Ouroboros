const fs = require('fs');
const path = require('path');

const basePath = 'C:\\\\Users\\\\bruno\\\\.gemini\\\\antigravity\\\\brain\\\\72dea98b-f4c6-4a31-8c0a-e818a02746d1';
const outPath = 'C:\\\\Users\\\\bruno\\\\OneDrive\\\\Desktop\\\\Matrioska de oroboros\\\\5_Publicacoes_Oficiais_PDF\\\\O_Livrao_Completo_Oficial.md';

let fullContent = '';

for (let i = 1; i <= 6; i++) {
    const file = path.join(basePath, 'Livrao_Volume_' + i + '.md');
    if (fs.existsSync(file)) {
        const content = fs.readFileSync(file, 'utf8');
        fullContent += content + '\n\n';
    }
}

fs.writeFileSync(outPath, fullContent, 'utf8');
console.log('Concatenated files into', outPath);
