const fs = require('fs');
const path = require('path');

const dir = 'C:\\\\Users\\\\bruno\\\\OneDrive\\\\Desktop\\\\Matrioska de oroboros\\\\5_Publicacoes_Oficiais_PDF\\\\Expansao_300_Paginas';
const outputFile = path.join(dir, 'O_Livro_Mestre_333.md');

let finalContent = '';

for (let i = 1; i <= 6; i++) {
    const file = path.join(dir, `Portal_${i}_Expandido.md`);
    if (fs.existsSync(file)) {
        finalContent += fs.readFileSync(file, 'utf8') + '\n\n';
        console.log(`Lido Portal ${i}`);
    } else {
        console.log(`Arquivo não encontrado: ${file}`);
    }
}

fs.writeFileSync(outputFile, finalContent);
console.log('Arquivos concatenados em O_Livro_Mestre_333.md');
console.log('Total de palavras estimado:', finalContent.split(/\\s+/).length);
