import numpy as np
import matplotlib.pyplot as plt
import os

# --- TESTE 14: ATRATOR GRAVITACIONAL FINANCEIRO ---
output_path = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\scratch\Blind_Test_Finance.png"

print("==================================================")
print(" INICIANDO TESTE 14: O MAGNETISMO DO DINHEIRO ")
print("==================================================")

# 100 agentes econômicos começam com riqueza igual (100 moedas cada).
N_agentes = 100
riqueza = np.ones(N_agentes) * 100.0

# O Agente 0 é o "Logos" (Entropia Baixa, foco absoluto, sem vazamento de energia).
# Os Agentes 1 a 99 são "Massa" (Entropia Alta, gastos emocionais, desordem).
entropia_agentes = np.random.uniform(0.5, 1.0, N_agentes)
entropia_agentes[0] = 0.05 # Quase zero entropia

historico_elite = []
historico_massa = []

for t in range(500): # 500 ciclos de mercado
    historico_elite.append(riqueza[0])
    historico_massa.append(np.mean(riqueza[1:]))
    
    # Transações Aleatórias (O Livre Mercado)
    i, j = np.random.choice(N_agentes, 2, replace=False)
    
    # O dinheiro flui do sistema de ALTA entropia (caos/desejo) para o de BAIXA entropia (ordem/produto)
    # Probabilidade de i pagar j depende da diferença de entropia
    delta_entropia = entropia_agentes[i] - entropia_agentes[j]
    
    # Se i for mais caótico, ele gasta com j
    if delta_entropia > 0 and riqueza[i] > 0:
        transferencia = riqueza[i] * 0.1 # Transfere 10%
        riqueza[i] -= transferencia
        riqueza[j] += transferencia
    elif delta_entropia < 0 and riqueza[j] > 0:
        transferencia = riqueza[j] * 0.1
        riqueza[j] -= transferencia
        riqueza[i] += transferencia

# Renderização
plt.style.use('dark_background')
fig, ax = plt.subplots(figsize=(10, 6))
fig.patch.set_facecolor('#050505')
ax.set_facecolor('#050505')

ax.plot(historico_elite, color='#00ffcc', linewidth=4, label='O Agente Logos (Entropia Zero)')
ax.plot(historico_massa, color='#ff0044', linewidth=2, label='A Massa Média (Entropia Alta)')
ax.set_title("O FLUXO NATURAL DO DINHEIRO (GRAVIDADE TERMODINÂMICA)", color='white', pad=15)
ax.set_xlabel("Ciclos Econômicos", color='#aaa')
ax.set_ylabel("Acúmulo de Energia (Riqueza)", color='#aaa')
ax.grid(color='#222', linestyle='--')
ax.legend(facecolor='#111', edgecolor='none')

plt.tight_layout()
plt.savefig(output_path, facecolor=fig.get_facecolor(), edgecolor='none', dpi=150)
print(f"PROVA FÍSICA GERADA COM SUCESSO. Gráfico salvo em: {output_path}")
