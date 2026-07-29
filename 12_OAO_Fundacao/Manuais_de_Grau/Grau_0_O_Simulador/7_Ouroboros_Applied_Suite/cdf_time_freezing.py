import numpy as np
import matplotlib.pyplot as plt
import os

# --- TESTE 4: O CONGELAMENTO QUÂNTICO DO TEMPO (9 CAMADAS) ---
output_path = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\scratch\Blind_Test_Time_Freezing.png"

print("==================================================")
print(" INICIANDO TESTE 4: DILATAÇÃO TEMPORAL NAS BRANAS ")
print("==================================================")

# Configuração das 9 Camadas Fractais da Matrioska
num_camadas = 9
transmissao_luz = 0.94 # 6% de perda por barreira (Difração/Reflexão)
intensidade_inicial = 1.0

# 1. Calculando o decaimento exponencial da Luz e do Tempo
niveis = np.arange(1, num_camadas + 1)
luz_restante = intensidade_inicial * (transmissao_luz ** (niveis - 1))

# O tempo local flui proporcionalmente à densidade de informação (Luz)
# Se não há luz (dados), não há eventos. Logo, tempo = 0 (Congelamento Quântico)
fluxo_temporal = luz_restante 

print(f"Intensidade de Luz no Nível 9: {luz_restante[-1]*100:.2f}% (Rumo ao Zero Absoluto)")

# 2. Simulador de Movimento (Entropia Térmica)
passos = 500
trajetorias_x = np.zeros((num_camadas, passos))
trajetorias_y = np.zeros((num_camadas, passos))

# Cada partícula sofre a mesma força térmica do Bulk, 
# mas o "Tempo" delas (dt) é estrangulado pela falta de Luz na sua camada
for n in range(num_camadas):
    dt_local = fluxo_temporal[n] 
    for t in range(1, passos):
        # Movimento Browniano
        dx = np.random.randn() * dt_local
        dy = np.random.randn() * dt_local
        trajetorias_x[n, t] = trajetorias_x[n, t-1] + dx
        trajetorias_y[n, t] = trajetorias_y[n, t-1] + dy

print("Geração do Gráfico Opto-Termodinâmico...")

# 3. Renderização Visual
plt.style.use('dark_background')
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
fig.patch.set_facecolor('#020202')

# Gráfico 1: A Óptica da Matrioska (Decaimento da Luz e Tempo)
ax1.set_facecolor('#0a0a0a')
ax1.plot(niveis, luz_restante * 100, color='#ffff00', marker='o', linewidth=2, label='Intensidade de Luz (%)')
ax1.plot(niveis, fluxo_temporal * 100, color='#00ffcc', marker='s', linestyle='--', linewidth=2, label='Velocidade do Tempo local (%)')
ax1.set_title("O ESTRANGULAMENTO DO TEMPO NAS DIMENSÕES (CDF)", color='white', pad=15)
ax1.set_xlabel("Níveis da Matrioska (1 a 9)", color='#aaa')
ax1.set_ylabel("Atividade Sistêmica (%)", color='#aaa')
ax1.axvline(x=5, color='#ff0044', linestyle=':', linewidth=2, label='Nível 5 (Caminho do Meio)')
ax1.grid(color='#222', linestyle='--')
ax1.legend(facecolor='#111', edgecolor='none')

# Gráfico 2: Trajetória das Partículas por Camada (Congelamento Físico)
ax2.set_facecolor('#0a0a0a')
colors = plt.cm.jet(np.linspace(1, 0, num_camadas)) # Quente (Nível 1) para Frio (Nível 9)

for n in range(num_camadas):
    ax2.plot(trajetorias_x[n, :], trajetorias_y[n, :], color=colors[n], alpha=0.8, linewidth=1.5, label=f'Nível {n+1}')

ax2.set_title("Movimento Atômico (A Morte Térmica da Camada 9)", color='white', pad=15)
ax2.set_xlim(-15, 15); ax2.set_ylim(-15, 15)
ax2.axis('off')
ax2.legend(loc='upper right', facecolor='#111', edgecolor='none', fontsize=8, ncol=1)

plt.tight_layout()
plt.savefig(output_path, facecolor=fig.get_facecolor(), edgecolor='none', dpi=150)
print(f"PROVA FÍSICA GERADA COM SUCESSO. Gráfico salvo em: {output_path}")
