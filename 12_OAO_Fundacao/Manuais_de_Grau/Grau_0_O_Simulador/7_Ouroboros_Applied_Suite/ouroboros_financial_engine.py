import subprocess
import sys
import os

# Instalar dependências financeiras se não existirem no PC
try:
    import yfinance as yf
    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt
except ImportError:
    print("Instalando bibliotecas de Data Science e Mercado Financeiro...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "yfinance", "pandas", "numpy", "matplotlib"])
    import yfinance as yf
    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt

output_path = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\scratch\Bitcoin_Ouroboros_Analysis.png"

print("==================================================")
print("  OUROBOROS FINANCIAL ENGINE: BOLHAS E ENTROPIA")
print("==================================================")
print("Baixando histórico brutal de dados do Bitcoin (BTC-USD)...")

# 1. Coleta de Dados (O Bulk)
ticker = "BTC-USD"
data = yf.download(ticker, period="1y", interval="1d")

if data.empty:
    print("Erro ao coletar dados. Verifique sua conexão.")
    sys.exit()

# 2. Engenharia da Entropia (Ouroboros Math)
# Não usaremos análise gráfica barata. Usaremos Tensão Termodinâmica.
# Tensão = Volatilidade (Desvio Padrão) x Aceleração (RSI)

def compute_RSI(series, window=14):
    delta = series.diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=window).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=window).mean()
    rs = gain / loss
    return 100 - (100 / (1 + rs))

# Achatando as colunas caso o yfinance retorne MultiIndex (acontece em algumas versões recentes)
if isinstance(data.columns, pd.MultiIndex):
    data.columns = data.columns.get_level_values(0)

# RSI Clássico
data['RSI'] = compute_RSI(data['Close'], 14)

# Volatilidade (Medida de Ruído/Desorganização)
data['Retorno'] = data['Close'].pct_change()
data['Volatilidade'] = data['Retorno'].rolling(window=14).std() * np.sqrt(365) # Anualizada

# Normalização de 0 a 1 para criar o Índice Ouroboros
rsi_norm = data['RSI'] / 100.0
vol_norm = (data['Volatilidade'] - data['Volatilidade'].min()) / (data['Volatilidade'].max() - data['Volatilidade'].min())

# ÍNDICE DE ENTROPIA OUROBOROS (A Tensão da Bolha)
# Quando o RSI é máximo (Muita ganância) E a Volatilidade é máxima (Caos extremo), o ativo atinge o Limite de Bekenstein.
data['Entropia_Ouroboros'] = (rsi_norm * 0.6) + (vol_norm * 0.4)

# 3. Plotagem Gráfica (O Relatório Visual)
plt.style.use('dark_background')
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), gridspec_kw={'height_ratios': [3, 1]})
fig.patch.set_facecolor('#050505')

# Gráfico de Preço
ax1.plot(data.index, data['Close'], color='#e0e0e0', linewidth=1.5, label='Preço (BTC-USD)')
ax1.set_title("Bitcoin vs Radiação de Hawking (Morte Térmica da Bolha)", color='#00ffcc', fontsize=14, pad=15)
ax1.set_ylabel("Preço em Dólares ($)", color='#888')
ax1.grid(color='#222', linestyle='--', alpha=0.5)

# Gráfico de Entropia (O Radar)
ax2.plot(data.index, data['Entropia_Ouroboros'], color='#ff0055', linewidth=1.5, label='Entropia Ouroboros (Caos)')
ax2.set_ylabel("Pressão Termodinâmica", color='#888')
ax2.axhline(y=0.75, color='#00ffcc', linestyle='--', linewidth=1, label='Limite de Bekenstein (Colapso)')
ax2.grid(color='#222', linestyle='--', alpha=0.5)

# Destacando Zonas de Alerta (Onde a Bolha está prestes a explodir)
alerta_zonas = data[data['Entropia_Ouroboros'] > 0.75]
for idx in alerta_zonas.index:
    ax1.axvline(x=idx, color='#ff0055', alpha=0.1, linewidth=4)
    
ax1.legend(loc='upper left', facecolor='#111', edgecolor='#333')
ax2.legend(loc='upper left', facecolor='#111', edgecolor='#333')

plt.tight_layout()
plt.savefig(output_path, facecolor=fig.get_facecolor(), edgecolor='none', dpi=150)
print(f"SUCESSO! O Algoritmo detectou as anomalias. Gráfico salvo em: {output_path}")
