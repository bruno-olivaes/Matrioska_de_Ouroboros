import numpy as np
import matplotlib.pyplot as plt
import os

# Parametros do Teste Cego (ABM)
N_AGENTS = 5000
STEPS = 600

# Todos iniciam fortemente engajados na bolha
beliefs = np.ones(N_AGENTS)
active_population = np.zeros(STEPS)

print("Iniciando Teste Cego Ab Initio (Modelo de Agentes) para Fase 6...")

for t in range(STEPS):
    # Contabiliza quantos ainda estao na bolha (belief > 0)
    active_idx = np.where(beliefs > 0)[0]
    current_pop = len(active_idx)
    active_population[t] = current_pop
    
    if current_pop <= 1:
        continue # Todos sairam
        
    # Sorteamos quem vai conversar hoje. 
    # Em uma rede, quanto menos pessoas, menor a chance de alguem cruzar com outro membro ativo.
    # Simulamos isso pegando pares aleatorios na populacao global.
    talkers = np.random.choice(N_AGENTS, size=current_pop, replace=True)
    
    for agent in active_idx:
        # Atrito constante: a memoria esfria um pouco todo dia se nao for retroalimentada (Isolamento)
        beliefs[agent] -= 0.05
        
        # Interacao: Se o agente conversou com outro ativo hoje, eles reforcam o transe
        # Como talkers simula encontros na rua (onde alguns sao inativos), as chances caem conforme a rede míngua
        if agent in talkers:
            partner = np.random.choice(N_AGENTS)
            if beliefs[partner] > 0:
                beliefs[agent] += 0.08  # Reforco por câmara de eco
        
        # Limita a crenca maxima em 1.0
        if beliefs[agent] > 1.0:
            beliefs[agent] = 1.0

# Gera o Grafico
fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(active_population, color='#ff00ff', linewidth=3, label="Massa da Seita (População)")

ax.set_title("Teste Cego Ab Initio: Decaimento Psicológico", fontsize=16, color='white')
ax.set_xlabel("Ciclos Temporais (Dias)", fontsize=12, color='white')
ax.set_ylabel("Agentes Engajados", fontsize=12, color='white')
ax.set_facecolor('#111111')
fig.patch.set_facecolor('#111111')
ax.tick_params(colors='white')
ax.grid(color='#333333', linestyle='-', linewidth=0.5)
legend = ax.legend(facecolor='#222222', edgecolor='white')
for text in legend.get_texts(): text.set_color("white")

save_path = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\2_Scripts_e_Simulacoes\teste_cego_agentes.png"
os.makedirs(os.path.dirname(save_path), exist_ok=True)
plt.savefig(save_path, facecolor=fig.get_facecolor(), dpi=200, bbox_inches='tight')

print(f"Teste cego concluido. Grafico salvo em {save_path}")
