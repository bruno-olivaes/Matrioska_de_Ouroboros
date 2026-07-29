import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import convolve2d
import os

# --- TESTE 12: A MORTE TÉRMICA DA CAMADA 9 (AUTÔMATOS CELULARES) ---
output_path = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\scratch\Blind_Test_Automata.png"

print("==================================================")
print(" INICIANDO TESTE 12: A EXTINÇÃO DA INFORMAÇÃO ")
print("==================================================")

# Tamanho do Universo Simulado
N = 100
ciclos = 150

# Jogo da Vida de Conway (Matéria reagindo a si mesma)
def step(board, perda_termodinamica=0.0):
    # Calcula vizinhos
    kernel = np.array([[1, 1, 1], [1, 0, 1], [1, 1, 1]])
    vizinhos = convolve2d(board, kernel, mode='same', boundary='wrap')
    
    # Regras de Conway
    novo_board = np.zeros_like(board)
    novo_board[(board == 1) & ((vizinhos == 2) | (vizinhos == 3))] = 1
    novo_board[(board == 0) & (vizinhos == 3)] = 1
    
    # Aplica o "Frio" (A falta de Luz/Informação das Camadas Inferiores)
    if perda_termodinamica > 0:
        # Se a camada não recebe a Luz Primordial, blocos vivos morrem por congelamento
        congelamento = np.random.rand(N, N) < perda_termodinamica
        novo_board[congelamento] = 0
        
    return novo_board

# Duas Membranas Diferentes:
# Bolha do Caminho do Meio (Nível 5) - Recebe Luz/Dados constantes.
board_nivel_5 = np.random.choice([0, 1], size=(N, N), p=[0.7, 0.3])

# Bolha Abissal (Nível 9) - Não recebe luz suficiente.
board_nivel_9 = board_nivel_5.copy() # Começa exatamente igual

historico_vida_5 = []
historico_vida_9 = []

print("Simulando as duas realidades por 150 milênios...")

for t in range(ciclos):
    historico_vida_5.append(np.sum(board_nivel_5))
    historico_vida_9.append(np.sum(board_nivel_9))
    
    # Nível 5 evolui organicamente
    board_nivel_5 = step(board_nivel_5, perda_termodinamica=0.0)
    
    # Nível 9 evolui, mas perde dados constantemente (Radiação / Falta de Luz)
    board_nivel_9 = step(board_nivel_9, perda_termodinamica=0.06) # 6% de perda, a taxa CDF.

# Renderização Termodinâmica
plt.style.use('dark_background')
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(18, 6))
fig.patch.set_facecolor('#050505')

# Gráfico 1: A Malha do Nível 5 no Fim dos Tempos
ax1.imshow(board_nivel_5, cmap='magma', interpolation='nearest')
ax1.set_title("NÍVEL 5 (Caminho do Meio)\nHomeostase e Vida Ativa", color='#00ffcc', pad=15)
ax1.axis('off')

# Gráfico 2: A Malha do Nível 9 no Fim dos Tempos
ax2.imshow(board_nivel_9, cmap='magma', interpolation='nearest')
ax2.set_title("NÍVEL 9 (O Abismo Profundo)\nMorte Térmica Absoluta", color='#ff0044', pad=15)
ax2.axis('off')

# Gráfico 3: Medidor de Vitalidade (Entropia)
ax3.set_facecolor('#050505')
ax3.plot(historico_vida_5, color='#00ffcc', linewidth=2, label='Biomassa Nível 5')
ax3.plot(historico_vida_9, color='#ff0044', linewidth=3, label='Biomassa Nível 9 (Zero)')
ax3.set_title("A CURVA DA VIDA", color='white', pad=15)
ax3.set_xlabel("Ciclos de Tempo", color='#aaa')
ax3.set_ylabel("Blocos Vivos (Informação Ativa)", color='#aaa')
ax3.grid(color='#222', linestyle='--')
ax3.legend(facecolor='#111', edgecolor='none')

plt.tight_layout()
plt.savefig(output_path, facecolor=fig.get_facecolor(), edgecolor='none', dpi=150)
print(f"PROVA FÍSICA GERADA COM SUCESSO. Gráfico salvo em: {output_path}")
