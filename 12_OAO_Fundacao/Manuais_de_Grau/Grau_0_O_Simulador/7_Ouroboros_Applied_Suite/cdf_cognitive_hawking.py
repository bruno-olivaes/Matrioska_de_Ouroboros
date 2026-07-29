import numpy as np
import matplotlib.pyplot as plt
import os
from scipy.stats import entropy

# --- TESTE 9: RADIAÇÃO HAWKING COGNITIVA (DECAIMENTO DA INFORMAÇÃO) ---
output_path = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\scratch\Blind_Test_Hawking.png"

print("==================================================")
print(" INICIANDO TESTE 9: EVAPORAÇÃO QUÂNTICA DA MEMÓRIA ")
print("==================================================")

# Nós temos um sistema fechado (Uma bolha que não recebe Luz/Dados externos).
# Dentro, há uma Estrutura Geométrica (Um Sigilo / Conhecimento).
tamanho = 64
memoria = np.zeros((tamanho, tamanho))

# Desenhando o "Logos" inicial (Um quadrado maciço no centro)
memoria[20:44, 20:44] = 1.0

# Nós vamos simular 200 ciclos de evaporação térmica nas bordas da informação.
ciclos = 200
taxa_evaporacao = 0.05 # 5% de chance de um bit de informação virar ruído térmico (Radiação)
historico_entropia = []

# Vamos guardar fotos da memória decaindo
foto_inicial = memoria.copy()
foto_meio = None

def calcular_entropia_imagem(img):
    # Calcula a bagunça da matriz. Matriz perfeita = Entropia Baixa. Ruído Branco = Entropia Alta.
    hist, _ = np.histogram(img, bins=10, range=(0, 1))
    prob = hist / np.sum(hist)
    return entropy(prob + 1e-9, base=2)

print("Desligando a Luz (Isolamento da Bolha). Iniciando decaimento termodinâmico...")

for t in range(ciclos):
    # A radiação de Hawking ataca as bordas da informação (onde há contraste/tensão)
    # Mas no nosso simulador cru, o ruído ataca a malha como um todo (idade da memória)
    mascara_ruido = np.random.rand(tamanho, tamanho) < taxa_evaporacao
    ruido = np.random.rand(tamanho, tamanho)
    
    # Misturando a memória original com o ruído térmico
    memoria = np.where(mascara_ruido, ruido, memoria)
    
    historico_entropia.append(calcular_entropia_imagem(memoria))
    
    if t == ciclos // 4:
        foto_meio = memoria.copy()

foto_final = memoria.copy()

print("Geração do Relatório de Morte Térmica...")

# Renderização Visual
plt.style.use('dark_background')
fig = plt.figure(figsize=(16, 8))
fig.patch.set_facecolor('#050505')

# Plot 1: A Memória Inicial (Logos)
ax1 = plt.subplot(2, 3, 1)
ax1.imshow(foto_inicial, cmap='magma', interpolation='nearest')
ax1.set_title("TEMPO 0: Conhecimento Estruturado", color='white')
ax1.axis('off')

# Plot 2: Decaimento (Radiação Hawking)
ax2 = plt.subplot(2, 3, 2)
ax2.imshow(foto_meio, cmap='magma', interpolation='nearest')
ax2.set_title("TEMPO 50: Evaporação de Borda", color='#ffaa00')
ax2.axis('off')

# Plot 3: Morte Térmica (Esquecimento)
ax3 = plt.subplot(2, 3, 3)
ax3.imshow(foto_final, cmap='magma', interpolation='nearest')
ax3.set_title("TEMPO 200: Morte Térmica (Caos/Ruído)", color='#ff0044')
ax3.axis('off')

# Plot 4: Gráfico de Entropia de Shannon
ax4 = plt.subplot(2, 1, 2)
ax4.set_facecolor('#0a0a0a')
ax4.plot(historico_entropia, color='#00ffcc', linewidth=3, label='Nível de Esquecimento (Entropia da Matriz)')
ax4.set_title("DECAIMENTO INFORMACIONAL (A LEI DA TERMODINÂMICA NAS IDEIAS)", color='white', pad=15)
ax4.set_xlabel("Ciclos de Ausência de Luz (Tempo Fechado)", color='#aaa')
ax4.set_ylabel("Entropia Informacional", color='#aaa')
ax4.grid(color='#222', linestyle='--')
ax4.legend(facecolor='#111', edgecolor='none')

plt.tight_layout()
plt.savefig(output_path, facecolor=fig.get_facecolor(), edgecolor='none', dpi=150)
print(f"PROVA FÍSICA GERADA COM SUCESSO. Gráfico salvo em: {output_path}")
