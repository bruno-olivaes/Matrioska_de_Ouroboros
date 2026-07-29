import numpy as np
import matplotlib.pyplot as plt
import os

# Configuracoes da Simulacao
N_PARTICLES = 3000
STEPS = 600
DT = 0.05
BOX_SIZE = 10.0
WAVE_NUMBER = 2.0 * np.pi / (BOX_SIZE / 3)  # 3 'celulas' completas de onda no box
DAMPING = 0.08      # Viscosidade do meio (Bulk)
NOISE_LEVEL = 0.02  # Ruido Browniano (temperatura quantica/estocastica)

# Inicializa as particulas de forma uniformemente caotica
positions = np.random.uniform(0, BOX_SIZE, (N_PARTICLES, 2))
velocities = np.zeros((N_PARTICLES, 2))

# Guardando o estado inicial para visualizacao comparativa
initial_positions = positions.copy()

print("Iniciando Simulação N-Body (Cimática Ouroboros)...")

# Loop Temporal
for step in range(STEPS):
    # Calcula as forcas acusticas (onda estacionaria em 2D)
    # A forca empurra em direcao aos nós (seno da posicao)
    force_x = -np.sin(WAVE_NUMBER * positions[:, 0])
    force_y = -np.sin(WAVE_NUMBER * positions[:, 1])
    forces = np.column_stack((force_x, force_y))
    
    # Atualiza as velocidades com damping e ruido termico estocastico
    noise = np.random.randn(N_PARTICLES, 2) * NOISE_LEVEL
    velocities = velocities * (1 - DAMPING) + forces * DT + noise
    
    # Atualiza as posicoes
    positions += velocities * DT
    
    # Bordas periodicas (toroidal space) para que elas nao fujam da tela
    positions = positions % BOX_SIZE
    
    if (step + 1) % 100 == 0:
        print(f"Passo {step + 1}/{STEPS} computado.")

print("Simulação Concluída. Gerando Gráfico...")

# Gerar Visualizacao
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 7))

# Grafico Antes (Caos)
ax1.scatter(initial_positions[:, 0], initial_positions[:, 1], s=1, color='blue', alpha=0.6)
ax1.set_title("Antes: Caos Estocástico Inicial", fontsize=14, color='white')
ax1.set_xlim(0, BOX_SIZE)
ax1.set_ylim(0, BOX_SIZE)
ax1.set_facecolor('black')
ax1.set_xticks([])
ax1.set_yticks([])

# Grafico Depois (Cimática)
ax2.scatter(positions[:, 0], positions[:, 1], s=2, color='cyan', alpha=0.8)
ax2.set_title("Depois: Colapso por Pressão Acústica (Tese 4)", fontsize=14, color='white')
ax2.set_xlim(0, BOX_SIZE)
ax2.set_ylim(0, BOX_SIZE)
ax2.set_facecolor('black')
ax2.set_xticks([])
ax2.set_yticks([])

# Estilizacao
fig.patch.set_facecolor('#1a1a1a')
fig.suptitle("Simulação N-Body de Gravidade Cimática Emergente", fontsize=18, color='cyan', y=0.95)

# Salvar
save_path = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\2_Scripts_e_Simulacoes\simulacao_nbody_cimatica.png"
os.makedirs(os.path.dirname(save_path), exist_ok=True)
plt.savefig(save_path, facecolor=fig.get_facecolor(), dpi=200, bbox_inches='tight')
print(f"Gráfico salvo com sucesso em: {save_path}")

# Para que o terminal saiba que terminamos sem bloquear, nao usamos plt.show()
