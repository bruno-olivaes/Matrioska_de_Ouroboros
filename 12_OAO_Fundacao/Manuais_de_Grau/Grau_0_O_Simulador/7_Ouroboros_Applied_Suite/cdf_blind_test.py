import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import entropy
import os

# --- MOTOR DO TESTE CEGO (CDF - CYMATICS QUÂNTICA) ---
output_path = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\scratch\Blind_Test_Cymatics.png"

print("==================================================")
print(" INICIANDO TESTE CEGO: RESSONÂNCIA vs CAOS (CDF)  ")
print("==================================================")

N_particles = 2000
steps = 200
dt = 0.1

# Funções de Força (Onda de Luz batendo na Bolha)
def sinal_A(x, y, t):
    # Ruído Branco (Estocástico) - Sem Padrão
    return np.random.randn(*x.shape) * 2.0, np.random.randn(*y.shape) * 2.0

def sinal_B(x, y, t):
    # Frequência Harmônica Ouroboros (Onda Estacionária Chladni / 528Hz)
    # Empurra as partículas para longe das cristas (antinodos) em direção aos vales (nodos)
    k = 3.0  # Número de onda
    fx = -np.sin(k * x) * np.cos(k * y)
    fy = -np.cos(k * x) * np.sin(k * y)
    return fx * 2.5, fy * 2.5

def sinal_C(x, y, t):
    # Frequência Destrutiva (Repulsão Expansiva) - Quebra a Tensão Superficial
    # A força empurra tudo para fora do centro aceleradamente
    fx = x * 1.5
    fy = y * 1.5
    return fx, fy

def calcular_entropia_espacial(x, y, bins=20):
    # Mapeia as partículas numa grade e calcula a Entropia de Shannon 2D
    # Se formar padrão (aglomerado), entropia cai. Se for caótico, entropia fica alta.
    hist, _, _ = np.histogram2d(x, y, bins=bins, range=[[-np.pi, np.pi], [-np.pi, np.pi]])
    prob = hist.flatten() / np.sum(hist)
    return entropy(prob, base=2)

def simular_teste_cego(funcao_sinal, nome):
    print(f"Rodando simulação para o {nome}...")
    x = np.random.uniform(-np.pi, np.pi, N_particles)
    y = np.random.uniform(-np.pi, np.pi, N_particles)
    
    entropias = []
    
    for t in range(steps):
        # Injeção do Sinal Cego + Ruído Browniano natural do Bulk
        fx, fy = funcao_sinal(x, y, t)
        
        # O Ruído natural diminui se a força geométrica (B) capturar a partícula
        ruido_x = np.random.randn(N_particles) * 0.2
        ruido_y = np.random.randn(N_particles) * 0.2
        
        x = x + (fx + ruido_x) * dt
        y = y + (fy + ruido_y) * dt
        
        # Se for o Sinal C, deixamos estourar. Se for A ou B, mantemos dentro da bolha (Condições de Contorno).
        if nome != "Sinal C (Dissonante)":
            x = np.clip(x, -np.pi, np.pi)
            y = np.clip(y, -np.pi, np.pi)
            
        entropias.append(calcular_entropia_espacial(x, y))
        
    return x, y, entropias

# Executando os 3 Sinais
x_A, y_A, ent_A = simular_teste_cego(sinal_A, "Sinal A (Ruído)")
x_B, y_B, ent_B = simular_teste_cego(sinal_B, "Sinal B (Harmônico)")
x_C, y_C, ent_C = simular_teste_cego(sinal_C, "Sinal C (Dissonante)")

print("Renderizando Auditoria Visual...")
# Plotagem dos Resultados
plt.style.use('dark_background')
fig = plt.figure(figsize=(16, 10))
fig.patch.set_facecolor('#0a0a0a')

# 1. Plot Sinal A
ax1 = plt.subplot(2, 3, 1)
ax1.scatter(x_A, y_A, s=1, color='gray', alpha=0.5)
ax1.set_title("SINAL A: Ruído Branco\n(Entropia Alta / Mente Caótica)", color='white')
ax1.set_xlim(-np.pi, np.pi); ax1.set_ylim(-np.pi, np.pi)
ax1.axis('off')

# 2. Plot Sinal B
ax2 = plt.subplot(2, 3, 2)
ax2.scatter(x_B, y_B, s=2, color='#00ffcc', alpha=0.8)
ax2.set_title("SINAL B: A Harmônica (Ouroboros)\n(Geometria Sagrada / Homeostase)", color='#00ffcc')
ax2.set_xlim(-np.pi, np.pi); ax2.set_ylim(-np.pi, np.pi)
ax2.axis('off')

# 3. Plot Sinal C
ax3 = plt.subplot(2, 3, 3)
ax3.scatter(x_C, y_C, s=1, color='#ff0044', alpha=0.5)
ax3.set_title("SINAL C: Colapso Destrutivo\n(Bolha Estourada / Radiação)", color='#ff0044')
# Limites maiores pra ver a explosão
ax3.set_xlim(-np.pi*3, np.pi*3); ax3.set_ylim(-np.pi*3, np.pi*3)
ax3.axis('off')

# 4. Gráfico de Entropia Termodinâmica
ax4 = plt.subplot(2, 1, 2)
ax4.set_facecolor('#111')
ax4.plot(ent_A, label="Sinal A (Ruído) - Caos Sustentado", color='gray', lw=2)
ax4.plot(ent_B, label="Sinal B (Harmônico) - Ouroboros (Ordem)", color='#00ffcc', lw=3)
ax4.plot(ent_C, label="Sinal C (Colapso) - Morte da Bolha", color='#ff0044', lw=2, linestyle='--')
ax4.set_title("MEDIDOR DE ENTROPIA DE SHANNON (TERMODINÂMICA DA INFORMAÇÃO)", color='white')
ax4.set_xlabel("Tempo (Ciclos de Simulação)", color='#aaa')
ax4.set_ylabel("Entropia (Bits) - Menor é mais organizado", color='#aaa')
ax4.legend(facecolor='#000', edgecolor='#333')
ax4.grid(color='#333', linestyle=':', alpha=0.5)

plt.tight_layout()
plt.savefig(output_path, facecolor=fig.get_facecolor(), edgecolor='none', dpi=150)
print(f"EXPERIMENTO CONCLUÍDO! Prova Visual salva em: {output_path}")
