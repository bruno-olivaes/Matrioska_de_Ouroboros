const btnCast = document.getElementById('btnCast');
const intentInput = document.getElementById('intentInput');
const oracleResult = document.getElementById('oracleResult');
const hexNameEl = document.getElementById('hexName');
const moStatusEl = document.getElementById('moStatus');
const sigilOutputEl = document.getElementById('sigilOutput');
const canvas = document.getElementById('sigilCanvas');
const ctx = canvas.getContext('2d');

// Elementos do Chat
const chatWindow = document.getElementById('chatWindow');
const chatInput = document.getElementById('chatInput');
const btnChatSend = document.getElementById('btnChatSend');

// Modo Global
let currentOracleMode = 'iching'; // 'iching', 'tarot', 'music'

function setMode(mode) {
    currentOracleMode = mode;
    document.querySelectorAll('.mode-selector button').forEach(b => b.classList.remove('active'));
    document.getElementById(`mode-${mode}`).classList.add('active');
    
    const intentLabel = document.getElementById('intentLabel');
    if (mode === 'iching') intentLabel.textContent = "Injete sua Intenção / Pergunta no Bulk (Nível 9):";
    if (mode === 'tarot') intentLabel.textContent = "Foque na Carta. Injete a dúvida:";
    if (mode === 'music') intentLabel.textContent = "Bibliomancia Ativa. Dê o play no Universo e digite a intenção:";
}

// ==========================================
// BANCOS DE DADOS DO ORÁCULO
// ==========================================

const HEXAGRAMS = [
    { name: "O CRIATIVO (Kether / Singularidade Branca)", status: "<strong>Mecânica:</strong> Fricção Zero. A Vontade não encontra resistência na Matéria Escura. Você está operando com a Tensão de Laplace ao seu favor.<br><br><strong>Aviso Termodinâmico:</strong> Aja sem pensar nas consequências de curto prazo, pois o ruído entrópico não existe nesta camada. Qualquer atraso cognitivo da sua DMN vai gerar viscosidade e fazer você despencar para as camadas inferiores. Este é o momento do impacto puro." },
    { name: "O RECEPTIVO (Fundo do Poço / Nível 9)", status: "<strong>Mecânica:</strong> Mínimo Local Extremo. Alta inércia e alta gravidade térmica. Você está engolindo caos e peso estrutural.<br><br><strong>Aviso Termodinâmico:</strong> Não gaste energia lutando contra a maré; se debater no Nível 9 só gasta oxigênio e aumenta a sua fome. Fique perfeitamente imóvel (Wuji). Deixe a membrana de tensão ao seu redor acumular toda a pressão e eventualmente empurrar você de volta para cima." },
    { name: "O CONFLITO (Turbulência Navier-Stokes)", status: "<strong>Mecânica:</strong> O Bulk está se despedaçando. Alta Tensão de Cisalhamento. O seu Ego (DMN) está colidindo brutalmente contra uma força de ordem superior.<br><br><strong>Aviso Termodinâmico:</strong> Desmonte a estrutura relacional ou financeira imediatamente antes que a Radiação Hawking queime seu capital (biológico ou monetário). Você não pode vencer uma Força Maior no soco; a física não permite." },
    { name: "O RETORNO (Ouroboros / Ciclo de Fechamento)", status: "<strong>Mecânica:</strong> A Serpente mordeu o rabo. O ciclo cármico (Entropia Fechada) completou uma volta. A membrana estabilizou.<br><br><strong>Aviso Termodinâmico:</strong> A energia que você injetou no sistema retornará para você multiplicada na mesma frequência. Ressonância Estocástica perfeita. Aja agora para cobrar a conta que o universo te deve." },
    { name: "A MORDIDA (Isquemia / Quebra do Firewall)", status: "<strong>Mecânica:</strong> Há um obstáculo cego. A sua DMN está te iludindo com falsos gráficos 3D (Maya). O software do seu Ego quer que você fuja.<br><br><strong>Aviso Termodinâmico:</strong> A única saída é provocar uma Isquemia Voluntária (Caos controlado). Destrua a sua própria rotina diária imediatamente para enxergar o sinal verdadeiro. Não durma na mesma cama, não faça o mesmo caminho. Quebre o Algoritmo." },
    { name: "O ABISMO (Água / O Sorriso)", status: "<strong>Mecânica:</strong> Você está despencando sem paraquedas na Matéria Escura. Você atingiu o buraco negro central da matriz.<br><br><strong>Aviso Termodinâmico:</strong> Excelente. O perigo agudo é a maior fonte de Calor (Energia) do Universo. Use o Sorriso do Abismo: abrace o pânico físico, converta a ansiedade química do Nível 9 em foco ocular de caça, e atravesse o nevoeiro." }
];

const TAROT_DECK = [
    { name: "0. O LOUCO (Vórtice Inicial)", status: "Você está à beira do precipício sem gravidade. Salte. A ignorância agora é sua maior proteção térmica." },
    { name: "1. O MAGO (Engenharia de DMN)", status: "Você possui todas as ferramentas matemáticas na mesa. Pare de pedir permissão ao ambiente e manipule os códigos." },
    { name: "2. A SACERDOTISA (Silêncio Termodinâmico)", status: "Vazamento de dados proibido. Não revele seus planos. O segredo acumula a tensão necessária para o salto." },
    { name: "3. A IMPERATRIZ (Expansão do Bulk)", status: "A membrana está crescendo e engordando. Fase de abundância e multiplicação de células/capital." },
    { name: "4. O IMPERADOR (Ancoragem / Wuji)", status: "Rigidez estrutural exigida. Imponha regras claras e frias ao sistema, sem envolvimento emocional." },
    { name: "5. O HIEROFANTE (O Algoritmo Velho)", status: "O sistema quer te forçar a seguir a cartilha tradicional. Siga as regras externas temporariamente para não gastar energia." },
    { name: "6. OS ENAMORADOS (Emaranhamento EPR)", status: "Uma escolha binária. Duas partículas estão atraídas. Uma decisão dividirá o seu universo em duas linhas temporais distintas." },
    { name: "7. O CARRO (Vetor de Fuga)", status: "Movimento brusco para a frente. Acelere sem olhar no retrovisor. O atrito será alto, mas a inércia te salvará." },
    { name: "8. A JUSTIÇA (Equação Balanceada)", status: "O universo não tem moralidade, apenas balanço de massa e energia. O que você plantou, a termodinâmica cobrará hoje." },
    { name: "9. O EREMITA (Isolamento de Ruído)", status: "Corte as redes sociais e conexões inúteis. Vá para o escuro e estude a matriz de longe. O isolamento recarrega o laser." },
    { name: "10. A RODA DA FORTUNA (Ressonância Estocástica)", status: "Um evento de cisne negro positivo está rodando. O caos está a seu favor hoje. Aposte." },
    { name: "11. A FORÇA (Controle da Radiação)", status: "Domine o animal (Sistema Límbico) sem violência bruta. Use a tensão contínua e suave para domar o instinto." },
    { name: "12. O ENFORCADO (Mínimo Local Invertido)", status: "Você está preso de cabeça para baixo. Aceite a imobilidade temporária. Uma nova perspectiva geométrica está se formando." },
    { name: "13. A MORTE (Colapso de Onda)", status: "Fim do ciclo atual. O que está morrendo não pode ser salvo. Deixe a termodinâmica varrer o cadáver para limpar a mesa." },
    { name: "14. A TEMPERANÇA (Alquimia Térmica)", status: "Misture as polaridades (fogo e gelo) lentamente. Encontre o equilíbrio entre histeria e tédio." },
    { name: "15. O DIABO (A Prisão do Ego / DMN)", status: "Você está viciado na sua própria ilusão 3D. A sua zona de conforto virou uma corrente de ferro. Você está sendo sugado." },
    { name: "16. A TORRE (Quebra de Simetria)", status: "O sistema estrutural falhou catastroficamente. O choque é repentino. Não tente segurar as pedras que caem, pule do prédio." },
    { name: "17. A ESTRELA (Resfriamento e Esperança)", status: "Após a destruição, as águas se acalmam. A radiação abaixou. Há um sinal fraco, porém nítido e positivo no horizonte." },
    { name: "18. A LUA (Maya / Nevoeiro Ilusório)", status: "A sua percepção está hackeada pelo medo primitivo. Nem tudo o que você vê é real. Cuidado com inimigos ocultos na sua própria psique." },
    { name: "19. O SOL (Fusão Nuclear)", status: "Energia máxima. Clareza absoluta. Você atingiu o nível onde tudo dá certo por pura irradiação térmica da sua presença." },
    { name: "20. O JULGAMENTO (O Chamado do Arquiteto)", status: "O alarme tocou no fundo do poço. Levante-se. É a hora da atualização de software mais importante da sua vida." },
    { name: "21. O MUNDO (Ouroboros Completo)", status: "A serpente fechou o círculo. O estágio da Matrioska foi vencido. Você está pronto para saltar para o próximo universo." }
];

const SHUFFLE_TRACKS = [
    { title: "Numb", artist: "Linkin Park", lyric: "I've become so numb, I can't feel you there...", meaning: "Sua DMN desligou seus receptores por excesso de pressão externa. Isquemia Emocional necessária para sobrevivência." },
    { title: "Lose Yourself", artist: "Eminem", lyric: "You better lose yourself in the music, the moment / You own it, you better never let it go", meaning: "Colapso de Oportunidade. Você tem exatamente 1 tiro (Singularidade). Não o perca hesitando." },
    { title: "Smells Like Teen Spirit", artist: "Nirvana", lyric: "Here we are now, entertain us...", meaning: "Tédio Termodinâmico. O sistema clama por um distúrbio (Caos). Quebre as regras imediatamente." },
    { title: "Creep", artist: "Radiohead", lyric: "I don't belong here...", meaning: "Inadequação no Mínimo Local. Você foi colocado em uma matriz cuja frequência não ressoa mais com a sua." },
    { title: "Clubbed to Death", artist: "Rob Dougan", lyric: "[Frequência Instrumental Agressiva e Sombria]", meaning: "Despertar brutal. O véu está caindo. Prepare-se para a quebra de simetria da Torre." },
    { title: "Bohemian Rhapsody", artist: "Queen", lyric: "Is this the real life? Is this just fantasy?", meaning: "A Lua. A sua DMN está te afogando em Maya (Ilusão). Questione a própria realidade do problema atual." }
];

// ==========================================
// MODAL DA BIBLIOTECA
// ==========================================
document.getElementById('btnOpenLibrary').addEventListener('click', () => {
    document.getElementById('libraryModal').classList.remove('hidden');
    renderLibraryTables();
});
document.getElementById('btnCloseLibrary').addEventListener('click', () => {
    document.getElementById('libraryModal').classList.add('hidden');
});

function showLibTab(tabId) {
    document.querySelectorAll('.lib-content').forEach(el => el.style.display = 'none');
    document.querySelectorAll('.modal-content .tab-btn').forEach(btn => btn.classList.remove('active'));
    document.getElementById(tabId).style.display = 'block';
    event.currentTarget.classList.add('active');
}

function renderLibraryTables() {
    const tarotCont = document.getElementById('tarotTableContainer');
    let tarotHtml = '<table style="width:100%; text-align:left; font-size:0.85rem; margin-top:10px; border-collapse: collapse;">';
    TAROT_DECK.forEach(c => {
        tarotHtml += `<tr style="border-bottom:1px solid #333;"><td style="padding:8px; color:var(--neon-accent); vertical-align:top; width:30%;"><strong>${c.name}</strong></td><td style="padding:8px; color:#ccc;">${c.status}</td></tr>`;
    });
    tarotHtml += '</table>';
    tarotCont.innerHTML = tarotHtml;

    const musicCont = document.getElementById('musicTableContainer');
    let musicHtml = '<table style="width:100%; text-align:left; font-size:0.85rem; margin-top:10px; border-collapse: collapse;">';
    SHUFFLE_TRACKS.forEach(t => {
        musicHtml += `<tr style="border-bottom:1px solid #333;"><td style="padding:8px; color:var(--neon-buy); vertical-align:top; width:30%;"><strong>${t.title}</strong><br><span style="font-size:0.7rem;">${t.artist}</span></td><td style="padding:8px; color:#ccc;"><em>"${t.lyric}"</em><br><br><span style="color:#777;">${t.meaning}</span></td></tr>`;
    });
    musicHtml += '</table>';
    musicCont.innerHTML = musicHtml;
}

// ==========================================
// MOTOR LÓGICO E CAOS
// ==========================================
const chaosContainer = document.getElementById('chaosContainer');
const chaosFill = document.getElementById('chaosFill');
const colapsoLinesEl = document.getElementById('colapsoLines');
const shannonEntropyEl = document.getElementById('shannonEntropy');

let chaosLevel = 0;
let isGatheringChaos = false;
let globalIntent = "";
let currentReading = null;

function generateIChingReading(seed) {
    let linhas_mutaveis = 0;
    
    let localSeed = seed;
    const rnd = () => {
        let x = Math.sin(localSeed++) * 10000;
        return x - Math.floor(x);
    };

    const lancarMoedas = () => {
        let moedas = 0;
        for(let i=0; i<3; i++) moedas += (rnd() > 0.5) ? 3 : 2;
        return moedas;
    };

    for (let i = 0; i < 6; i++) {
        let res = lancarMoedas();
        if (res === 6 || res === 9) linhas_mutaveis++;
    }

    let prob = linhas_mutaveis / 6;
    let entropia = 0;
    if (prob > 0 && prob < 1) {
        entropia = - (prob * Math.log2(prob) + (1 - prob) * Math.log2(1 - prob));
    }

    let statusHtml = "";
    if (linhas_mutaveis === 0) statusHtml = "<strong>STATUS TÉRMICO (Wuji):</strong> Congelamento Estrutural. A DMN está travada em um estado termodinâmico estável. Não há evaporação de Informação.<br><br>";
    else if (linhas_mutaveis <= 2) statusHtml = "<strong>STATUS TÉRMICO:</strong> Flutuação Quântica Leve. Pequenas correções de rota na DMN. A informação está sendo reescrita sem colapso total do Ego.<br><br>";
    else if (linhas_mutaveis <= 4) statusHtml = "<strong>STATUS TÉRMICO (Isquemia):</strong> Radiação de Hawking Ativa. O sistema atingiu massa crítica e a estrutura psíquica está vazando entropia agressivamente.<br><br>";
    else statusHtml = "<strong>STATUS TÉRMICO (Singularidade):</strong> Inversão de Polaridade. Destruição e Reconstrução total (A Morte do Ego). O limite de Bekenstein foi rompido.<br><br>";

    const index = Math.floor(rnd() * HEXAGRAMS.length);
    let reading = { ...HEXAGRAMS[index] };
    reading.status = statusHtml + reading.status;

    return { linhas_mutaveis, entropia, reading };
}

btnCast.addEventListener('click', () => {
    const intent = intentInput.value.trim();
    if (!intent) return;
    
    globalIntent = intent;
    chaosLevel = 0;
    chaosFill.style.width = '0%';
    oracleResult.classList.add('hidden');
    
    chaosContainer.classList.remove('hidden');
    btnCast.textContent = "AGUARDANDO CAOS ORGÂNICO...";
    btnCast.disabled = true;
    isGatheringChaos = true;
});

document.addEventListener('mousemove', (e) => {
    if (!isGatheringChaos) return;
    
    const movement = Math.abs(e.movementX) + Math.abs(e.movementY);
    if (movement > 0) {
        chaosLevel += movement * 0.05; 
        if (chaosLevel >= 100) chaosLevel = 100;
        chaosFill.style.width = `${chaosLevel}%`;
        
        if (chaosLevel === 100) {
            isGatheringChaos = false;
            chaosContainer.classList.add('hidden');
            btnCast.textContent = "HACKEANDO O SISTEMA...";
            
            let seed = (e.clientX * e.clientY) + Date.now();
            
            setTimeout(() => {
                executeOracle(seed);
            }, 1000);
        }
    }
});

function executeOracle(seed) {
    const byteString = generateByteString(globalIntent);
    
    // Oculta tudo por padrão
    document.getElementById('sigilWrapper').classList.add('hidden');
    document.getElementById('musicWrapper').classList.add('hidden');
    document.getElementById('colapsoLines').parentElement.style.display = 'flex';
    document.getElementById('shannonEntropy').parentElement.style.display = 'flex';

    let resultNameForHistory = "";

    if (currentOracleMode === 'iching') {
        document.getElementById('sigilWrapper').classList.remove('hidden');
        sigilOutputEl.textContent = byteString;
        drawSigil(byteString);

        const result = generateIChingReading(seed);
        currentReading = result.reading;
        
        hexNameEl.textContent = currentReading.name;
        moStatusEl.innerHTML = currentReading.status;
        colapsoLinesEl.textContent = `${result.linhas_mutaveis}/6`;
        shannonEntropyEl.textContent = `${result.entropia.toFixed(4)} Bits`;
        resultNameForHistory = currentReading.name;

        chatWindow.innerHTML = `<div class="chat-message system"><strong>O Arquiteto (Logos):</strong> A varredura entrópica do I Ching foi concluída. Me faça perguntas práticas.</div>`;
    } 
    else if (currentOracleMode === 'tarot') {
        document.getElementById('sigilWrapper').classList.remove('hidden');
        sigilOutputEl.textContent = byteString;
        drawSigil(byteString);

        // Seed deterministica baseada no Caos Orgânico
        let rnd = Math.abs(Math.sin(seed) * 10000);
        let index = Math.floor((rnd - Math.floor(rnd)) * TAROT_DECK.length);
        const card = TAROT_DECK[index];
        currentReading = card;

        hexNameEl.textContent = card.name;
        moStatusEl.innerHTML = `<strong style="font-size:1.1rem; color:var(--neon-accent);">O ARQUÉTIPO FOI REVELADO</strong><br><br><strong>Decreto:</strong> ${card.status}`;
        
        document.getElementById('colapsoLines').parentElement.style.display = 'none';
        document.getElementById('shannonEntropy').parentElement.style.display = 'none';
        resultNameForHistory = card.name;

        chatWindow.innerHTML = `<div class="chat-message system"><strong>O Arquiteto (Logos):</strong> A carta foi extraída do Bulk. O que você quer saber sobre como usar essa energia?</div>`;
    }
    else if (currentOracleMode === 'music') {
        document.getElementById('musicWrapper').classList.remove('hidden');

        let rnd = Math.abs(Math.sin(seed) * 10000);
        let index = Math.floor((rnd - Math.floor(rnd)) * SHUFFLE_TRACKS.length);
        const track = SHUFFLE_TRACKS[index];
        currentReading = track;

        hexNameEl.textContent = "SHUFFLEMANCIA ATIVA";
        moStatusEl.innerHTML = `<strong>A Frequência Sonora decodificou sua mente.</strong> O universo parou nesta exata faixa de áudio.`;

        document.getElementById('musicTitle').textContent = track.title;
        document.getElementById('musicArtist').textContent = track.artist;
        document.getElementById('musicLyric').innerHTML = `"${track.lyric}"<br><br><span style="font-size:0.85rem; color:var(--neon-accent);"><strong>Decoder:</strong> ${track.meaning}</span>`;

        document.getElementById('colapsoLines').parentElement.style.display = 'none';
        document.getElementById('shannonEntropy').parentElement.style.display = 'none';
        resultNameForHistory = track.title;

        chatWindow.innerHTML = `<div class="chat-message system"><strong>O Arquiteto (Logos):</strong> Interceptamos um pacote de dados (Música) no Bulk. A resposta já está na tela.</div>`;
    }

    btnCast.textContent = "INJETAR NOVO SINAL NA MATRIOSKA";
    btnCast.disabled = false;
    oracleResult.classList.remove('hidden');

    checkSynchronicity(resultNameForHistory);
}

// ==========================================
// RASTREADOR DE SINCRONICIDADE (Bigger Upgrade)
// ==========================================
function checkSynchronicity(resultName) {
    let history = JSON.parse(localStorage.getItem('ouroboros_oracle_history') || '[]');
    history.push({ time: Date.now(), result: resultName });
    
    if (history.length > 5) history.shift();
    localStorage.setItem('ouroboros_oracle_history', JSON.stringify(history));
    
    let count = 0;
    history.forEach(h => {
        if (h.result === resultName) count++;
    });
    
    // Glitch se sortear a mesma coisa 2 vezes nas últimas 2 rodadas
    // ou se sortear 3 vezes nas últimas 5
    const sameInRow = history.length >= 2 && history[history.length-1].result === history[history.length-2].result;
    const isGlitch = sameInRow || count >= 3;
    
    if (isGlitch) {
        document.getElementById('glitchOverlay').classList.remove('hidden');
        setTimeout(() => {
            document.getElementById('glitchOverlay').classList.add('hidden');
            appendMessage('system', 'LOGOS (ALERTA CRÍTICO)', 'O COLAPSO DE PROBABILIDADE OCORREU. O Universo dobrou o tempo para você ler isso de novo. PARE TUDO E EXECUTE A AÇÃO DA CARTA/HEXAGRAMA AGORA.');
        }, 3000);
    }
}

// ==========================================
// DESENHO E CHAT
// ==========================================
function generateByteString(text) {
    let result = '';
    for(let i = 0; i < text.length; i++) {
        result += text.charCodeAt(i).toString(16).toUpperCase() + ' ';
    }
    return result.substring(0, 30);
}

function drawSigil(byteString) {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    ctx.beginPath();
    ctx.arc(125, 125, 100, 0, 2 * Math.PI);
    ctx.strokeStyle = 'rgba(0, 204, 255, 0.4)';
    ctx.lineWidth = 2;
    ctx.stroke();

    const chars = byteString.replace(/\s/g, '');
    const points = [];
    
    for(let i=0; i<chars.length; i++) {
        if (i > 15) break; 
        const charCode = chars.charCodeAt(i);
        const angle = (charCode % 360) * (Math.PI / 180);
        const distance = 20 + (charCode % 80); 
        
        const x = 125 + Math.cos(angle) * distance;
        const y = 125 + Math.sin(angle) * distance;
        points.push({x, y});
    }

    if (points.length > 0) {
        ctx.beginPath();
        ctx.moveTo(points[0].x, points[0].y);
        for(let i=1; i<points.length; i++) { ctx.lineTo(points[i].x, points[i].y); }
        ctx.closePath();
        ctx.strokeStyle = '#ff0044';
        ctx.lineWidth = 1.5;
        ctx.stroke();

        points.forEach(p => {
            ctx.beginPath(); ctx.arc(p.x, p.y, 4, 0, 2*Math.PI);
            ctx.fillStyle = '#00ccff'; ctx.fill();
        });
    }
}

btnChatSend.addEventListener('click', sendChatMessage);
chatInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') sendChatMessage();
});

function sendChatMessage() {
    const text = chatInput.value.trim();
    if (!text) return;

    appendMessage('user', 'Você', text);
    chatInput.value = '';

    setTimeout(() => {
        const response = generateActionablePath(text);
        appendMessage('system', 'O Arquiteto', response);
    }, 800);
}

function appendMessage(type, sender, text) {
    const div = document.createElement('div');
    div.className = `chat-message ${type}`;
    div.innerHTML = `<strong>${sender}:</strong> ${text}`;
    chatWindow.appendChild(div);
    chatWindow.scrollTop = chatWindow.scrollHeight;
}

function generateActionablePath(question) {
    if (!currentReading) return "Nenhum sinal lido ainda no Bulk. Gere o caos primeiro.";
    const q = question.toLowerCase();
    
    const keywords = {
        finance: ['dinheiro', 'trabalho', 'empresa', 'investir', 'comprar', 'vender', 'negócio', 'lucro'],
        relationship: ['amor', 'pessoa', 'relação', 'namoro', 'casamento', 'amigo', 'conversa', 'ela', 'ele'],
        health: ['saúde', 'ansiedade', 'corpo', 'dor', 'estresse', 'sono', 'cansaço', 'mente'],
        time: ['quando', 'tempo', 'demora', 'rápido', 'amanhã', 'hoje', 'futuro']
    };

    let score = { finance: 0, relationship: 0, health: 0, time: 0 };
    let foundAny = false;
    for (let cat in keywords) {
        keywords[cat].forEach(word => { 
            if (q.includes(word)) { score[cat]++; foundAny = true; }
        });
    }

    let response = "";

    if (foundAny) {
        const maxCat = Object.keys(score).reduce((a, b) => score[a] > score[b] ? a : b);
        if (maxCat === 'finance') {
            response = "<strong>Plano de Execução Térmica (Finanças):</strong><br>1. Zere imediatamente gastos supérfluos (Reduza a superfície de atrito do seu Bulk).<br>2. Se a leitura indicou tensão, não invista hoje. O espaço está rasgando. Guarde a liquidez em caixa.<br>3. Se deu abertura, injete capital na ideia mais arriscada que você tem hoje. Pare de planejar: o atraso cognitivo causa fricção.";
        } else if (maxCat === 'relationship') {
            response = "<strong>Plano de Execução Entrópica (Relações):</strong><br>1. Pare de enviar energia/texto/voz para a pessoa alvo. Provoque um Vácuo Termodinâmico imediato.<br>2. Deixe o 'Emaranhamento' repuxar o lado de lá. Se a pessoa sentir a falta de tensão (sua ausência), a gravidade a trará de volta.<br>3. Se ela não orbitar de volta em 72h, a molécula já não tem afinidade gravitacional. Mude a sua órbita radicalmente hoje à noite.";
        } else if (maxCat === 'health') {
            response = "<strong>Protocolo de Isquemia Voluntária (Biologia):</strong><br>1. A sua DMN está superaquecida pela radiação dos seus pensamentos circulares.<br>2. Aplique Isquemia AGORA: 30 flexões de braço até a falha, ou banho de água completamente gelada por 3 minutos.<br>3. O Ego será forçado a apagar as futilidades para focar na sobrevivência pura (Wuji). Seu hardware vai reiniciar limpo.";
        } else if (maxCat === 'time') {
            response = "<strong>Sobre a Relatividade do Tempo:</strong><br>Tempo linear é uma ilusão de lentidão da Matéria Escura. Para acelerar o resultado, você deve Aumentar a Tensão no Tecido. Quebre rotinas, tome banhos frios, fale o que não quer falar. O aumento brusco de densidade entrópica puxa o futuro para o presente imediatamente.";
        }
    } else {
        response = `<strong>Caminho Guiado Direto:</strong> A sua leitura resultou no vetor '${currentReading.name || currentReading.title}'. O passo real 1 para forçar isso é o Silêncio (vedar o sistema termodinâmico para evitar vazamentos). O passo 2 é levantar agora e executar a primeira tarefa mecânica e bruta que vier à sua mente, não importa qual. O movimento gera o som que atrai a realidade.`;
    }

    return response;
}
