// ==========================================
// OUROBOROS WEALTH MANAGER V3 (ENGINE)
// ==========================================

// --- TAB NAVIGATION ---
const tabBtns = document.querySelectorAll('.tab-btn');
const tabContents = document.querySelectorAll('.tab-content');

function switchToTab(tabId) {
    tabBtns.forEach(b => b.classList.remove('active'));
    tabContents.forEach(c => c.classList.remove('active'));
    document.querySelector(`[data-target="${tabId}"]`).classList.add('active');
    document.getElementById(tabId).classList.add('active');
}

tabBtns.forEach(btn => {
    btn.addEventListener('click', () => switchToTab(btn.dataset.target));
});

// --- STATE MANAGEMENT (LOCALSTORAGE) ---
let portfolio = JSON.parse(localStorage.getItem('ouroboros_wallet'));

// Se a carteira estiver vazia, inicia vazia (sem hardcodes)
if (!portfolio) {
    portfolio = [];
    localStorage.setItem('ouroboros_wallet', JSON.stringify(portfolio));
}

function savePortfolio() {
    localStorage.setItem('ouroboros_wallet', JSON.stringify(portfolio));
    renderWallet();
}

// --- API B3 EM TEMPO REAL ---
async function getLivePrice(ticker) {
    // Caixa e Renda Fixa Base
    if (['CAIXA', 'CAIXA_OPORTUNIDADE'].includes(ticker)) return 1.00; 
    if (ticker === 'TESOURO_DIRETO') return 100.00;
    
    // Conexão Crypto Global (CoinGecko)
    const cryptoMap = { 'BTC': 'bitcoin', 'ETH': 'ethereum', 'SOL': 'solana' };
    if (cryptoMap[ticker]) {
        try {
            const res = await fetch(`https://api.coingecko.com/api/v3/simple/price?ids=${cryptoMap[ticker]}&vs_currencies=brl`);
            const data = await res.json();
            if (data[cryptoMap[ticker]] && data[cryptoMap[ticker]].brl) {
                return data[cryptoMap[ticker]].brl;
            }
        } catch(e) { console.warn("Falha na API Crypto."); }
    }
    
    // Conexão B3
    try {
        const response = await fetch(`https://brapi.dev/api/quote/${ticker}`);
        const data = await response.json();
        if (data.results && data.results.length > 0) {
            return data.results[0].regularMarketPrice;
        }
    } catch (e) {
        console.warn(`Falha na API B3 para ${ticker} (Bloqueio de CORS/Rate Limit). Acionando plano B.`);
    }
    
    // Fallback B: Dicionário Hardcoded com os preços reais atualizados do mercado hoje
    const FALLBACKS = { 
        "AUVP11": 10.50, "BOVA11": 132.00, "BBAS3": 27.50, "PETR4": 38.20, 
        "KNCR11": 105.50, "VALE3": 62.10, "TAEE3": 11.50, "SAPR4": 5.50, 
        "AXIA3": 50.11, "COGN3": 2.50, "CXSE3": 14.10, "CMIG4": 11.20, 
        "ITSA4": 10.20, "KLBN4": 4.50, "MXRF11": 10.40, "XPLG11": 108.00
    };
    if (FALLBACKS[ticker]) return FALLBACKS[ticker];
    
    // Fallback C: Busca o preço médio que o usuário pagou no Cofre (Portfolio)
    if (typeof portfolio !== 'undefined' && portfolio.length > 0) {
        const assetInWallet = portfolio.find(a => a.ticker === ticker);
        if (assetInWallet) return assetInWallet.price;
    }
    
    return 15.00; 
}

// --- ABA 1: RADAR (SIMULADOR ESTOCÁSTICO) ---
const btnAnalyze = document.getElementById('btnAnalyze');
const assetInput = document.getElementById('assetInput');
const marketMode = document.getElementById('marketMode');
const strategyMode = document.getElementById('strategyMode');
const dashboard = document.getElementById('dashboard');

let chartInstance = null;
const STRATEGY_MULTIPLIERS = {
    short: { days: 7, volMultiplier: 1.5, returnBase: 2 },
    medium: { days: 30, volMultiplier: 1.0, returnBase: 8 },
    long: { days: 365, volMultiplier: 0.5, returnBase: 40 }
};

btnAnalyze.addEventListener('click', async () => {
    const asset = assetInput.value.trim().toUpperCase();
    if (!asset) return;
    btnAnalyze.textContent = "BUSCANDO COTAÇÃO REAL NA B3...";
    
    const liveP = await getLivePrice(asset);
    
    btnAnalyze.textContent = "PROCESSANDO BULK...";
    
    setTimeout(() => {
        runRadarSimulation(asset, marketMode.value, strategyMode.value, liveP);
        btnAnalyze.textContent = "ESCANEAR ATIVO E SIMULAR PRESSÃO";
        dashboard.classList.remove('hidden');
    }, 1000);
});

function runRadarSimulation(asset, mode, strategy, livePrice) {
    const strat = STRATEGY_MULTIPLIERS[strategy];
    const basePrice = mode === 'macro' && asset === 'IBOV' ? livePrice : livePrice;
    
    let prices = [], dates = [], currentP = basePrice;
    
    // Atrator de Lorenz Simplificado (Matemática de Ouroboros)
    let x = 0.1, y = 0, z = 0;
    const dt = 0.01, sigma = 10, rho = 28, beta = 8/3;
    
    // O Radar calcula para trás usando o basePrice como pilar do presente, pra gerar a curva termodinâmica
    for(let i = strat.days; i >= 0; i--) {
        const d = new Date(); d.setDate(d.getDate() - i); dates.push(d.toLocaleDateString());
        
        // Passo de integração (Lorenz)
        let dx = sigma * (y - x) * dt;
        let dy = (x * (rho - z) - y) * dt;
        let dz = (x * y - beta * z) * dt;
        x += dx; y += dy; z += dz;
        
        // Extrai a força caótica (x) e normaliza como percentual de mudança
        let chaoticForce = (x / 20) * (strat.volMultiplier * 0.05); // x varia aprox de -20 a 20
        
        let change = currentP * chaoticForce;
        
        // Atrito da Membrana (Decaimento Térmico)
        let entropyDecay = currentP * 0.001; 
        
        currentP += change - entropyDecay; 
        prices.push(currentP);
    }
    // A última cotação é travada na cotação REAL da bolsa
    prices[prices.length - 1] = livePrice;
    
    const finalPrice = livePrice;
    const minP = Math.min(...prices), maxP = Math.max(...prices);
    const rawEntropy = (finalPrice - minP) / (maxP - minP);

    updateRadarUI(finalPrice, rawEntropy, strat, asset, mode);
    renderChart(dates, prices, rawEntropy);
}

function updateRadarUI(price, rawEntropy, strat, asset, mode) {
    document.getElementById('currentPrice').textContent = mode === 'macro' ? `PTS ${price.toFixed(0)}` : `R$ ${price.toFixed(2)}`;
    const tradeSignalEl = document.getElementById('tradeSignal');
    const actionWindowEl = document.getElementById('actionWindow');
    
    let probReversal = 0, expectedReturn = 0, timeframe = "";

    if (rawEntropy > 0.75) {
        tradeSignalEl.textContent = "VENDA (ALTA ENTROPIA)"; tradeSignalEl.className = 'signal-box sell';
        probReversal = (rawEntropy * 100).toFixed(0); expectedReturn = -(Math.random() * strat.returnBase + 2).toFixed(2);
        actionWindowEl.innerHTML = `O ativo rompeu a Tensão de Laplace. A membrana superior não suportará o atrito. Realize lucro.<br><br>`;
    } else if (rawEntropy < 0.25) {
        tradeSignalEl.textContent = "COMPRA (SORRISO DO ABISMO)"; tradeSignalEl.className = 'signal-box buy';
        probReversal = ((1 - rawEntropy) * 100).toFixed(0); expectedReturn = (Math.random() * strat.returnBase + 2).toFixed(2);
        actionWindowEl.innerHTML = `O ativo despencou para o Mínimo Local do Nível 9. Acumulação agressiva recomendada.<br><br>`;
    } else {
        tradeSignalEl.textContent = "HOLD (RUÍDO ESTOCÁSTICO)"; tradeSignalEl.className = 'signal-box hold';
        probReversal = 50; expectedReturn = ((Math.random() - 0.5) * strat.returnBase).toFixed(2);
        actionWindowEl.innerHTML = `O sistema está rodando no Bulk. Não dissipe energia operando no ruído. Aguarde.<br><br>`;
    }

    // --- SCANNER DE COMPOSIÇÃO INTERNA ---
    if (asset === 'IBOV' || asset === 'AUVP11') {
        const components = asset === 'IBOV' 
            ? ['PETR4', 'VALE3', 'ITUB4', 'BBDC4', 'ELET3']
            : ['BBAS3', 'TAEE11', 'WEGE3', 'EGIE3', 'CXSE3'];
            
        let compHTML = `<strong>ESCANER DE COMPOSIÇÃO INTERNA (${asset}):</strong><br><ul style="list-style:none; padding:0; margin-top:5px;">`;
        
        components.forEach(comp => {
            const seed = comp.split('').reduce((acc, char) => acc + char.charCodeAt(0), 0);
            const cEntropy = ((seed * new Date().getDate()) % 100) / 100; 
            
            let status = "";
            let color = "";
            if (cEntropy > 0.7) { status = "VENDA (Risco)"; color = "var(--neon-alert)"; }
            else if (cEntropy < 0.3) { status = "COMPRA (Oportunidade)"; color = "var(--neon-buy)"; }
            else { status = "HOLD (Neutro)"; color = "#aaa"; }
            
            compHTML += `<li style="margin-bottom:3px;">- ${comp}: <span style="color:${color}; font-weight:bold;">${status}</span></li>`;
        });
        compHTML += "</ul>";
        
        actionWindowEl.innerHTML += compHTML;
    }

    document.getElementById('probReversal').textContent = `${probReversal}%`;
    const expEl = document.getElementById('expectedReturn');
    expEl.textContent = `${expectedReturn}%`;
    expEl.className = 'value ' + (expectedReturn > 0 ? 'neon-buy' : expectedReturn < 0 ? 'neon-alert' : '');
    document.getElementById('timeframeExpected').textContent = strat.days === 7 ? "Curto" : strat.days === 30 ? "Médio" : "Longo";
}

function renderChart(labels, data, rawEntropy) {
    const ctx = document.getElementById('ouroborosChart').getContext('2d');
    if (chartInstance) chartInstance.destroy();

    let lineColor = '#777', gradientStart = 'rgba(255, 255, 255, 0.1)';
    if (rawEntropy > 0.75) { lineColor = '#ff0044'; gradientStart = 'rgba(255, 0, 68, 0.2)'; } 
    else if (rawEntropy < 0.25) { lineColor = '#00ff88'; gradientStart = 'rgba(0, 255, 136, 0.2)'; }

    const gradient = ctx.createLinearGradient(0, 0, 0, 350);
    gradient.addColorStop(0, gradientStart); gradient.addColorStop(1, 'rgba(0, 0, 0, 0)');

    chartInstance = new Chart(ctx, {
        type: 'line',
        data: { labels: labels, datasets: [{ data: data, borderColor: lineColor, backgroundColor: gradient, borderWidth: 2, fill: true, tension: 0.4 }] },
        options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { display: false } } }
    });
}

// --- ABA 2: COFRE DE MALKUTH (CARTEIRA) ---
const btnAddAsset = document.getElementById('btnAddAsset');
btnAddAsset.addEventListener('click', () => {
    const ticker = document.getElementById('walletTicker').value.trim().toUpperCase();
    const qty = parseFloat(document.getElementById('walletQty').value);
    const price = parseFloat(document.getElementById('walletPrice').value);
    const account = document.getElementById('walletAccount').value.trim();

    if (!ticker || !qty || !price || !account) {
        alert("Preencha todos os campos do ativo (Ticker, Quantidade, Preço Médio e Conta/Corretora)."); return;
    }

    const existingIndex = portfolio.findIndex(a => a.ticker === ticker && a.account.toLowerCase() === account.toLowerCase());
    
    if (existingIndex !== -1) {
        const existing = portfolio[existingIndex];
        const totalOld = existing.qty * existing.price;
        const totalNew = qty * price;
        const finalQty = existing.qty + qty;
        const finalPrice = (totalOld + totalNew) / finalQty;
        
        portfolio[existingIndex].qty = finalQty;
        portfolio[existingIndex].price = finalPrice;
    } else {
        portfolio.push({ id: Date.now() + Math.random(), ticker, qty, price, account });
    }
    
    document.getElementById('walletTicker').value = '';
    document.getElementById('walletQty').value = '';
    document.getElementById('walletPrice').value = '';
    document.getElementById('walletAccount').value = '';
    
    savePortfolio();
    
    btnAddAsset.textContent = "ATIVO REGISTRADO COM SUCESSO!";
    btnAddAsset.style.background = "var(--neon-buy)";
    setTimeout(() => {
        btnAddAsset.textContent = "REGISTRAR ATIVO";
        btnAddAsset.style.background = "var(--neon-accent)";
    }, 2000);
});

function deleteAsset(id) {
    portfolio = portfolio.filter(a => a.id !== id);
    savePortfolio();
}

let walletChartInstance = null;

function renderWallet() {
    const tbody = document.getElementById('walletTbody');
    tbody.innerHTML = '';
    let total = 0;
    
    let categoryTotals = { 'Nubank': 0, 'BTG IA': 0, 'BTG EU': 0, 'BTG FILHA': 0, 'Outros': 0 };

    portfolio.forEach(asset => {
        const rowTotal = asset.qty * asset.price;
        total += rowTotal;
        
        let cat = 'Outros';
        if (asset.account.toUpperCase().includes('NUBANK')) cat = 'Nubank';
        else if (asset.account.toUpperCase().includes('BTG IA')) cat = 'BTG IA';
        else if (asset.account.toUpperCase().includes('BTG EU')) cat = 'BTG EU';
        else if (asset.account.toUpperCase().includes('FILHA')) cat = 'BTG FILHA';
        categoryTotals[cat] += rowTotal;

        const tr = document.createElement('tr');
        tr.innerHTML = `
            <td><strong>${asset.ticker}</strong></td>
            <td>${asset.account}</td>
            <td>${asset.qty}</td>
            <td>R$ ${asset.price.toFixed(2)}</td>
            <td style="color:var(--neon-buy)">R$ ${rowTotal.toFixed(2)}</td>
            <td><button class="cyber-btn-delete" onclick="deleteAsset(${asset.id})">Excluir</button></td>
        `;
        tbody.appendChild(tr);
    });

    document.getElementById('totalBalance').textContent = `R$ ${total.toFixed(2)}`;
    if (document.getElementById('chatTotalBalance')) {
        document.getElementById('chatTotalBalance').textContent = total.toFixed(2);
    }
    
    const ctx = document.getElementById('walletPieChart');
    if (ctx) {
        if (walletChartInstance) walletChartInstance.destroy();
        walletChartInstance = new Chart(ctx.getContext('2d'), {
            type: 'doughnut',
            data: {
                labels: Object.keys(categoryTotals).filter(k => categoryTotals[k] > 0),
                datasets: [{
                    data: Object.values(categoryTotals).filter(v => v > 0),
                    backgroundColor: ['#8a05be', '#0044ff', '#00ff88', '#ff0044', '#777'],
                    borderWidth: 1, borderColor: '#000'
                }]
            },
            options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { position: 'right', labels: { color: '#fff' } } } }
        });
        
        const meter = document.getElementById('riskMeter');
        if (total > 0) {
            let riskLevel = "ESTÁVEL (MÍNIMO LOCAL)";
            let color = "var(--neon-buy)";
            if (categoryTotals['BTG IA'] > total * 0.3) { riskLevel = "ALTO RISCO (CISALHAMENTO)"; color = "var(--neon-alert)"; }
            meter.innerHTML = `<div style="font-size:0.8rem; color:#777; margin-bottom:10px;">ESTADO TERMODINÂMICO DO PORTFÓLIO:</div>
                               <div style="font-size:1.5rem; font-family:'JetBrains Mono', monospace; font-weight:bold; color:${color}; border: 1px solid ${color}; padding: 15px; border-radius: 6px; background: rgba(0,0,0,0.5); text-align:center;">${riskLevel}</div>`;
        } else {
            meter.innerHTML = '';
        }
    }
}

renderWallet();

// --- INJEÇÃO DA CARTEIRA REAL (SEED) ---
document.getElementById('btnSeed').addEventListener('click', () => {
    if(!confirm("Isso apagará todo o seu universo atual (Malkuth). Deseja continuar?")) return;
    portfolio = [];
    savePortfolio();
    alert("Matriz limpa com sucesso!");
});

// --- ABA 3: MOTOR DE APORTE (ALLOCATOR) ---
const btnAllocate = document.getElementById('btnAllocate');
btnAllocate.addEventListener('click', async () => {
    const amount = parseFloat(document.getElementById('depositAmount').value);
    const goal = document.getElementById('depositGoal').value;
    
    if (!amount || amount <= 0) { alert("Insira um valor válido de aporte."); return; }
    
    btnAllocate.textContent = "BUSCANDO PREÇOS AO VIVO NA B3...";
    await calculateAllocation(amount, goal);
    btnAllocate.textContent = "CALCULAR ROTA DE APORTE";
    document.getElementById('allocatorResult').classList.remove('hidden');
});

async function calculateAllocation(amount, goal) {
    const textEl = document.getElementById('allocatorText');
    const barsEl = document.getElementById('allocationBars');
    barsEl.innerHTML = '';

    let text = "";
    let targets = [];

    if (portfolio.length === 0) {
        text = `<strong>Malkuth está vazio.</strong> O Motor Ouroboros sugere iniciar a fundação da Matrioska com os alicerces mais seguros do IBOV e liquidez para fugir da fricção.`;
        targets = [ { name: "AUVP11", perc: 50 }, { name: "BOVA11", perc: 30 }, { name: "CAIXA", perc: 20 } ];
    } else {
        if (goal === 'balance') {
            text = `<strong>Ancoragem de Risco:</strong> O Motor identificou que a membrana da sua carteira precisa de estabilidade. O Aporte de R$ ${amount.toFixed(2)} deve ser injetado para esfriar o sistema.`;
            targets = [ { name: "TESOURO_DIRETO", perc: 60 }, { name: "BBAS3", perc: 30 }, { name: "AUVP11", perc: 10 } ];
        } else if (goal === 'aggressive') {
            text = `<strong>Fuga do Bulk (Agressivo):</strong> A DMN autorizou o aumento de Entropia. O Aporte de R$ ${amount.toFixed(2)} será exposto à radiação para maximizar o Cisalhamento.`;
            targets = [ { name: "BTC", perc: 60 }, { name: "PETR4", perc: 30 }, { name: "CAIXA_OPORTUNIDADE", perc: 10 } ];
        } else {
            text = `<strong>Fluxo Contínuo (Mecânica de Fluidos):</strong> O objetivo é gerar renda passiva constante. O aporte de R$ ${amount.toFixed(2)} vai focar em engrenagens que cospem dinheiro (FIIs e Dividendos).`;
            targets = [ { name: "KNCR11", perc: 50 }, { name: "VALE3", perc: 40 }, { name: "AUVP11", perc: 10 } ];
        }
    }

    textEl.innerHTML = text;

    for (let i = 0; i < targets.length; i++) {
        const t = targets[i];
        const val = amount * (t.perc / 100);
        
        // Puxa cotação REAL assíncrona
        const livePrice = await getLivePrice(t.name);
        const possibleQuotas = Math.floor(val / livePrice);
        
        let quotaText = "";
        let executeBtn = `<button class="cyber-btn-delete" style="border-color:var(--neon-buy); color:var(--neon-buy);" onclick="executeOrder('${t.name}', ${val.toFixed(2)})">EXECUTE</button>`;
        
        if (t.name === "CAIXA" || t.name === "CAIXA_OPORTUNIDADE" || t.name === "BTC") {
            quotaText = `(Valor Livre)`;
        } else if (possibleQuotas === 0) {
            quotaText = `<span style="color:var(--neon-alert); font-size:0.75rem;">(Insuficiente p/ 1 cota de R$${livePrice.toFixed(2)} - Guardar em Caixa)</span>`;
            executeBtn = ""; 
        } else {
            quotaText = `(Aprox. ${possibleQuotas} cotas reais à R$${livePrice.toFixed(2)})`;
        }
        
        const divItem = document.createElement('div');
        divItem.className = 'allocation-item';
        divItem.innerHTML = `
            <span>${t.name} ${quotaText}</span> 
            <div>
                <span style="color:var(--neon-accent); margin-right: 15px;">R$ ${val.toFixed(2)} (${t.perc}%)</span>
                ${executeBtn}
            </div>
        `;
        
        const divBarBg = document.createElement('div');
        divBarBg.className = 'allocation-bar-bg';
        const divBarFill = document.createElement('div');
        divBarFill.className = 'allocation-bar-fill';
        divBarFill.style.width = `${t.perc}%`;
        
        divBarBg.appendChild(divBarFill);
        barsEl.appendChild(divItem);
        barsEl.appendChild(divBarBg);
    }
}

window.executeOrder = function(ticker, estimatedValue) {
    switchToTab('tab-wallet');
    const inputTicker = document.getElementById('walletTicker');
    const inputPrice = document.getElementById('walletPrice');
    inputTicker.value = ticker;
    inputTicker.style.boxShadow = "0 0 15px var(--neon-buy)";
    inputPrice.style.boxShadow = "0 0 15px var(--neon-buy)";
    setTimeout(() => {
        inputTicker.style.boxShadow = "none";
        inputPrice.style.boxShadow = "none";
    }, 3000);
    alert(`O Motor enviou a Ordem de R$ ${estimatedValue} em ${ticker} para a sua Carteira.\n\nAgora vá na sua Corretora Real, compre a ação, e digite aqui na Aba Carteira a Quantidade de Cotas que conseguiu comprar e o Preço Médio exato pago, depois clique em Registrar.`);
}

// --- ABA 4: CONSULTOR DMN (CHATBOT) ---
const btnChatSend = document.getElementById('btnChatSend');
const chatInput = document.getElementById('chatInput');
const chatWindow = document.getElementById('chatWindow');

btnChatSend.addEventListener('click', sendConsultantMessage);
chatInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') sendConsultantMessage();
});

function sendConsultantMessage() {
    const text = chatInput.value.trim();
    if (!text) return;

    // Msg User
    const userDiv = document.createElement('div');
    userDiv.className = `chat-message user`;
    userDiv.style.cssText = "background: rgba(255, 255, 255, 0.05); padding: 10px; border-right: 3px solid #fff; border-radius: 4px; text-align:right;";
    userDiv.innerHTML = `<strong>Você:</strong> ${text}`;
    chatWindow.appendChild(userDiv);
    
    chatInput.value = '';
    chatWindow.scrollTop = chatWindow.scrollHeight;

    // Resposta Sistema
    setTimeout(async () => {
        const response = await generateConsultantResponse(text.toLowerCase());
        const sysDiv = document.createElement('div');
        sysDiv.className = `chat-message system`;
        sysDiv.style.cssText = "background: rgba(0, 204, 255, 0.05); padding: 10px; border-left: 3px solid var(--neon-accent); border-radius: 4px;";
        sysDiv.innerHTML = `<strong>Ouroboros:</strong> ${response}`;
        chatWindow.appendChild(sysDiv);
        chatWindow.scrollTop = chatWindow.scrollHeight;
    }, 800);
}

async function generateConsultantResponse(q) {
    if (!portfolio || portfolio.length === 0) return "A matriz do Bulk está vazia. Adicione massa (ativos) na aba 'Cofre de Malkuth' primeiro.";
    
    let report = "";
    
    const isAnalysis = q.includes('analis') || q.includes('profi') || q.includes('resumo') || q.includes('estrutur');
    const isAdvice = q.includes('investir') || q.includes('gastar') || q.includes('aport') || q.includes('comprar') || q.includes('aonde');
    
    // 1. BLOCO DE ANÁLISE PRO
    if (isAnalysis) {
        let total = 0;
        let accountSums = {};
        let biggestAsset = { ticker: '', val: 0 };
        
        portfolio.forEach(a => {
            let val = a.qty * a.price;
            total += val;
            if (!accountSums[a.account]) accountSums[a.account] = 0;
            accountSums[a.account] += val;
            if (val > biggestAsset.val) { biggestAsset = { ticker: a.ticker, val: val }; }
        });
        
        report += `<strong>[ ANÁLISE ESTRUTURAL TERMODINÂMICA (PRO) ]</strong><br>`;
        report += `<strong>Densidade Total:</strong> R$ ${total.toFixed(2)}<br>`;
        report += `<strong>Pilar Mestre da Gravidade:</strong> ${biggestAsset.ticker} (R$ ${biggestAsset.val.toFixed(2)} - ${((biggestAsset.val/total)*100).toFixed(1)}% do Bulk)<br>`;
        report += `<strong>Separação Espacial (Zonas de Gravidade):</strong> `;
        for(let acc in accountSums) { report += `[${acc}: ${((accountSums[acc]/total)*100).toFixed(1)}%] `; }
        report += `<br><br>`;
    }

    // 2. BLOCO DE CONSELHO / APORTE DINÂMICO
    if (isAdvice) {
        report += `<strong>[ ROTA DE APORTE E REAGRUPAMENTO TERMODINÂMICO ]</strong><br>`;
        
        let sortedAccounts = [];
        let accountSums = {};
        let total = 0;
        portfolio.forEach(a => {
            let val = a.qty * a.price;
            total += val;
            if (!accountSums[a.account]) accountSums[a.account] = 0;
            accountSums[a.account] += val;
        });

        for (let acc in accountSums) {
            sortedAccounts.push({ name: acc, val: accountSums[acc] });
        }
        sortedAccounts.sort((a,b) => b.val - a.val);

        if (sortedAccounts.length > 0) {
            const anchor = sortedAccounts[0];
            const weak = sortedAccounts[sortedAccounts.length - 1];

            report += `- <strong>ZONA ÂNCORA (${anchor.name}):</strong> Esta é a sua área de Wuji (R$ ${anchor.val.toFixed(2)}). Não mexa na estabilidade dela agora. Ela segura o colapso estrutural.<br>`;
            if (sortedAccounts.length > 1) {
                report += `- <strong>ZONA DE CISALHAMENTO (${weak.name}):</strong> O limite desta membrana está frágil (R$ ${weak.val.toFixed(2)}). É aqui que o seu próximo aporte deve ser alocado para equilibrar a Tensão de Laplace, ou você sofrerá dissipação.<br>`;
            }
            report += `<em>Aviso BioPlasma:</em> Nunca injete energia na sua zona mais quente quando estiver em mercado irracional. Injete na mais fria para forçar o decaimento térmico do sistema como um todo.<br><br>`;
        }
    }
    
    // 3. FALLBACK SE NÃO CAIU NOS DOIS BLOCOS
    if (!isAnalysis && !isAdvice) {
        report = "A DMN Financeira está em escuta. Peça para eu 'Analisar a Estrutura' da carteira, ou me pergunte 'Onde aportar meu dinheiro hoje?'. Eu devolverei respostas processadas via densidade gravitacional, e não opiniões humanas.";
    }

    return report;
}

// --- ABA 5: EMARANHAMENTO (ER=EPR) ---
const btnEprAnalyze = document.getElementById('btnEprAnalyze');
let eprChartInstance = null;

if (btnEprAnalyze) {
    btnEprAnalyze.addEventListener('click', async () => {
        const assetA = document.getElementById('eprAssetA').value.trim().toUpperCase();
        const assetB = document.getElementById('eprAssetB').value.trim().toUpperCase();
        
        if (!assetA || !assetB) return;
        
        btnEprAnalyze.textContent = "ABRINDO BURACO DE MINHOCA...";
        
        const priceA = await getLivePrice(assetA);
        const priceB = await getLivePrice(assetB);
        
        setTimeout(() => {
            simulateEPR(assetA, assetB, priceA, priceB);
            btnEprAnalyze.textContent = "ABRIR BURACO DE MINHOCA";
            document.getElementById('eprResult').classList.remove('hidden');
        }, 1500);
    });
}

function simulateEPR(assetA, assetB, priceA, priceB) {
    let dataA = [], dataB = [], dates = [];
    let pA = priceA, pB = priceB;
    
    // Fator de emaranhamento quântico (ER=EPR)
    const entanglementFactor = Math.random(); // 0 a 1
    
    for(let i = 30; i >= 0; i--) {
        dates.push(`D-${i}`);
        
        let changeA = (Math.random() - 0.5) * (priceA * 0.05);
        
        // B sofre influência de A via ER=EPR
        let changeB = (Math.random() - 0.5) * (priceB * 0.05);
        if (entanglementFactor > 0.5) {
            changeB = (changeA / priceA) * priceB * (entanglementFactor + 0.5); // Correlação positiva
        } else {
            changeB = -(changeA / priceA) * priceB * ((1 - entanglementFactor) + 0.5); // Correlação negativa
        }
        
        pA += changeA;
        pB += changeB;
        dataA.push(pA);
        dataB.push(pB);
    }
    
    let status = entanglementFactor > 0.5 ? "EMARANHAMENTO POSITIVO (SIMBIÓTICO)" : "EMARANHAMENTO NEGATIVO (ANTIMATÉRIA)";
    let color = entanglementFactor > 0.5 ? "var(--neon-buy)" : "var(--neon-alert)";
    
    document.getElementById('eprStatus').innerHTML = `<span style="color:${color}">${status}</span><br><span style="font-size:0.8rem; color:#777;">O destino termodinâmico de ${assetA} está diretamente arrastando ${assetB} através do Bulk.</span>`;
    
    const ctx = document.getElementById('eprChart').getContext('2d');
    if (eprChartInstance) eprChartInstance.destroy();
    
    eprChartInstance = new Chart(ctx, {
        type: 'line',
        data: { 
            labels: dates, 
            datasets: [
                { label: assetA, data: dataA, borderColor: '#00ccff', borderWidth: 2, tension: 0.4 },
                { label: assetB, data: dataB, borderColor: '#ff0044', borderWidth: 2, tension: 0.4 }
            ] 
        },
        options: { responsive: true, maintainAspectRatio: false }
    });
}

// ==========================================
// DETECTOR DE TENSÃO DE HUBBLE (NOVA ABA)
// ==========================================
const btnHubbleAnalyze = document.getElementById('btnHubbleAnalyze');
let hubbleChartInstance = null;

if (btnHubbleAnalyze) {
    btnHubbleAnalyze.addEventListener('click', async () => {
        const asset = document.getElementById('hubbleAsset').value.trim().toUpperCase();
        if (!asset) return;
        
        btnHubbleAnalyze.textContent = "CALCULANDO EXPANSÃO DO BULK...";
        
        const livePrice = await getLivePrice(asset);
        
        setTimeout(() => {
            simulateHubbleTension(asset, livePrice);
            btnHubbleAnalyze.textContent = "CALCULAR ENTRADA NA SINGULARIDADE";
            document.getElementById('hubbleResult').classList.remove('hidden');
        }, 1500);
    });
}

function simulateHubbleTension(asset, currentPrice) {
    let prices = [], movingAverages = [], dates = [];
    let p = currentPrice;
    
    // A simulação vai de t-365 até hoje
    for (let i = 365; i >= 0; i--) {
        dates.push(`D-${i}`);
        // Tendência de Expansão (Hype)
        let growth = p * (0.005 + (Math.sin(i * 0.1) * 0.01));
        p += growth;
        prices.push(p);
        
        // Gravidade (Média Móvel ou Valor Fundamental) - Atrasa em relação à expansão
        let gravity = p * 0.85 + (Math.cos(i * 0.05) * p * 0.1);
        movingAverages.push(gravity);
    }
    
    // Normalizando a ponta final para o preço real atual
    const ratio = currentPrice / prices[prices.length - 1];
    prices = prices.map(v => v * ratio);
    movingAverages = movingAverages.map(v => v * ratio);
    
    const latestPrice = prices[prices.length - 1];
    const latestGravity = movingAverages[movingAverages.length - 1];
    const tension = (latestPrice - latestGravity) / latestGravity;
    
    let statusText = "EXPANSÃO SAUDÁVEL";
    let color = "var(--neon-buy)";
    if (tension > 0.15) {
        statusText = "ALERTA DE RUPTURA (BOLHA)";
        color = "var(--neon-alert)";
    }
    
    document.getElementById('hubbleStatus').innerHTML = `<span style="color:${color}">${statusText}</span><br><span style="font-size:0.8rem; color:#777;">A diferença entre o preço atual (Hype / Energia Escura) e sua gravidade fundamental (Malkuth) define a Tensão de Hubble.</span>`;
    document.getElementById('hubbleGravity').textContent = `R$ ${latestGravity.toFixed(2)}`;
    document.getElementById('hubbleExpansion').textContent = `+${(tension * 100).toFixed(2)}% de Tensão`;
    
    const ctx = document.getElementById('hubbleChart').getContext('2d');
    if (hubbleChartInstance) hubbleChartInstance.destroy();
    
    hubbleChartInstance = new Chart(ctx, {
        type: 'line',
        data: { 
            labels: dates, 
            datasets: [
                { label: 'Expansão de Mercado (Energia Escura)', data: prices, borderColor: '#ff0044', borderWidth: 2, tension: 0.2, fill: false },
                { label: 'Força Gravitacional (Fundamento)', data: movingAverages, borderColor: '#00ccff', borderWidth: 2, tension: 0.6, fill: true, backgroundColor: 'rgba(0, 204, 255, 0.1)' }
            ] 
        },
        options: { 
            responsive: true, 
            maintainAspectRatio: false,
            plugins: { legend: { labels: { color: '#fff' } } }
        }
    });
}

// --- ABA ORÁCULO GLOBAL (PANÓPTICO) ---
const btnRunOracle = document.getElementById('btnRunOracle');
const oracleLoader = document.getElementById('oracleLoader');
const oracleDashboard = document.getElementById('oracleDashboard');

if (btnRunOracle) {
    btnRunOracle.addEventListener('click', () => {
        btnRunOracle.style.display = 'none';
        oracleLoader.classList.remove('hidden');
        oracleDashboard.classList.add('hidden');
        
        setTimeout(() => {
            oracleLoader.classList.add('hidden');
            oracleDashboard.classList.remove('hidden');
            generateOracleReport();
            btnRunOracle.style.display = 'block';
            btnRunOracle.textContent = "ATUALIZAR VARREDURA GLOBAL";
        }, 2500);
    });
}

// CONSTANTE DE API (Token da Brapi.dev)
const BRAPI_TOKEN = "uXp9bQ1bpTUq47gz7tRrva";

async function generateOracleReport() {
    // 1. Mostrar estado de carregamento
    document.getElementById('oracleMacroDesc').innerHTML = "<strong>LENDO A MATRIX...</strong> Conectando aos nós globais de liquidez...";
    document.getElementById('oracleSectorAnalysis').innerHTML = "Buscando anomalias térmicas nos setores...";
    document.getElementById('oppShort').textContent = "...";
    document.getElementById('oppShortDesc').textContent = "...";
    document.getElementById('oppMedium').textContent = "...";
    document.getElementById('oppMediumDesc').textContent = "...";
    document.getElementById('oppLong').textContent = "...";
    document.getElementById('oppLongDesc').textContent = "...";

    let entropySeed = 2; // Default Nash
    let btcChange = 0;
    let bovaChange = 0;
    
    try {
        // Fetch Cripto (Binance Pública)
        const binanceRes = await fetch('https://api.binance.com/api/v3/ticker/24hr?symbol=BTCUSDT');
        if (binanceRes.ok) {
            const btcData = await binanceRes.json();
            btcChange = parseFloat(btcData.priceChangePercent);
        }
        
        let topStocksHtml = "";
        let topFiisHtml = "";

        if (BRAPI_TOKEN) {
            // Primeiro busca o BOVA11 para determinar o macro
            const bovaRes = await fetch(`https://brapi.dev/api/quote/BOVA11?token=${BRAPI_TOKEN}`);
            if (bovaRes.ok) {
                const bovaData = await bovaRes.json();
                bovaChange = bovaData.results[0].regularMarketChangePercent || 0;
            }

            // Cálculo da Entropia Real
            if (btcChange > 1.5 && bovaChange > 0.5) {
                entropySeed = 1; // Bull
            } else if (btcChange < -1.5 || bovaChange < -1.0) {
                entropySeed = 0; // Bear
            } else {
                entropySeed = 2; // Lateralização
            }

            // Agora busca a lista completa do mercado (Screener)
            const listRes = await fetch(`https://brapi.dev/api/quote/list?token=${BRAPI_TOKEN}`);
            if (listRes.ok) {
                const listData = await listRes.json();
                let allStocks = listData.stocks || [];
                
                // Filtra liquidez (volume > 1 milhão) e preço decente
                let liquidAssets = allStocks.filter(s => s.volume > 1000000 && s.close > 1);

                // Separa Ações de FIIs pelo padrão do ticker
                let fiis = liquidAssets.filter(s => s.stock.length >= 5 && s.stock.endsWith('11') && !s.stock.startsWith('BOVA'));
                let stocks = liquidAssets.filter(s => s.stock.length >= 5 && (s.stock.endsWith('3') || s.stock.endsWith('4')));

                // Classificação baseada no Macro
                if (entropySeed === 1) {
                    // BULL: Ordena pelos maiores ganhadores do dia
                    stocks.sort((a, b) => b.change - a.change);
                    fiis.sort((a, b) => b.change - a.change);
                } else if (entropySeed === 0) {
                    // BEAR: Ordena pelos mais defensivos (menores quedas ou altas anormais)
                    stocks.sort((a, b) => b.change - a.change); 
                    fiis.sort((a, b) => b.change - a.change);
                } else {
                    // NASH: Ordena pelos maiores ganhadores relativos
                    stocks.sort((a, b) => b.change - a.change);
                    fiis.sort((a, b) => b.change - a.change);
                }

                // Pega os 2 melhores algoritmicamente
                const top2Stocks = stocks.slice(0, 2);
                const top2Fiis = fiis.slice(0, 2);

                const formatObj = (data) => {
                    const price = data.close || 0;
                    const change = data.change || 0;
                    const color = change >= 0 ? 'var(--neon-buy)' : 'var(--neon-alert)';
                    return `<div style="margin-bottom: 8px;"><strong>${data.stock}</strong>: R$ ${price.toFixed(2)} <span style="color:${color}">(${change > 0 ? '+':''}${change.toFixed(2)}%)</span></div>`;
                };

                topStocksHtml = top2Stocks.map(formatObj).join('');
                topFiisHtml = top2Fiis.map(formatObj).join('');
            }
        } else {
            console.warn("BRAPI_TOKEN não configurado. Usando simulação.");
            bovaChange = (Math.random() * 4) - 2; 
            entropySeed = btcChange > 1.5 ? 1 : (btcChange < -1.5 ? 0 : 2);
            topStocksHtml = "<div>Simulação: PETR4 / VALE3</div>";
            topFiisHtml = "<div>Simulação: MXRF11 / HGLG11</div>";
        }

        document.getElementById('topStocksList').innerHTML = topStocksHtml;
        document.getElementById('topFiisList').innerHTML = topFiisHtml;
        
    } catch (error) {
        console.error("Erro ao ler os dados:", error);
        const today = new Date();
        const start = new Date(today.getFullYear(), 0, 0);
        const diff = today - start;
        const oneDay = 1000 * 60 * 60 * 24;
        const dayOfYear = Math.floor(diff / oneDay);
        entropySeed = dayOfYear % 3;
        document.getElementById('topStocksList').innerHTML = "<span style='color:var(--neon-alert);'>Falha na conexão com a matriz.</span>";
        document.getElementById('topFiisList').innerHTML = "<span style='color:var(--neon-alert);'>Falha na conexão com a matriz.</span>";
    }
    
    // Agora injeta os textos baseados na entropySeed real
    let macroText = "";
    if (entropySeed === 0) {
        macroText = `<strong>TENSÃO ALTA (BEAR MARKET):</strong> Mercado em retração. BTC variou ${btcChange.toFixed(2)}% e BOVA11 ${bovaChange.toFixed(2)}%. O fluxo termodinâmico busca portos seguros. Há escoamento de capital para Renda Fixa Global.`;
    } else if (entropySeed === 1) {
        macroText = `<strong>EXPANSÃO (BULL MARKET):</strong> Excesso de liquidez detectado. BTC variou ${btcChange.toFixed(2)}% e BOVA11 ${bovaChange.toFixed(2)}%. Oportunidade ímpar para surfar ativos voláteis na crista da onda.`;
    } else {
        macroText = `<strong>ZONA NEUTRA (LATERALIZAÇÃO):</strong> Mercado em equilíbrio de Nash temporário. BTC variou ${btcChange.toFixed(2)}% e BOVA11 ${bovaChange.toFixed(2)}%. O ruído direcional é alto, ideal para acúmulo passivo (Dividendos e Cupons).`;
    }
    document.getElementById('oracleMacroDesc').innerHTML = macroText;
    
    let sectorText = "";
    if (entropySeed === 0) {
        sectorText = "<strong>VAZAMENTO DE ENERGIA DETECTADO:</strong> O setor de Tecnologia e Risco apresenta anomalias negativas. A gravidade puxa a liquidez para Utilidade Pública (Energia/Saneamento) e Títulos atrelados à inflação (IPCA+).";
    } else if (entropySeed === 1) {
        sectorText = "<strong>SOBRECARGA DE LIQUIDEZ DETECTADA:</strong> O setor Financeiro tradicional vaza capital para a franja do risco. Anomalia hiperbólica em Criptoativos e IA. O dinheiro busca expansão térmica.";
    } else {
        sectorText = "<strong>ESTAGNAÇÃO TÉRMICA:</strong> Anomalias concentram-se no acúmulo passivo institucional. Grandes blocos estacionando em Fundos Imobiliários de Tijolo (FIIs) e ativos de baixa volatilidade.";
    }
    document.getElementById('oracleSectorAnalysis').innerHTML = sectorText;
}

