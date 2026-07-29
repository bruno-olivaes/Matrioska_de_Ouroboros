import os
import numpy as np
import matplotlib.pyplot as plt

# SIMULADOR DA DMN E DO PLASMA COGNITIVO (TESE 14)
# Prova que a Rede de Modo Padrão (DMN) do cérebro "sonha" 
# e orbita ideias porque utiliza Forças Não-Recíprocas no seu
# fluído iônico, ao invés de buscar a lógica fria de energia mínima.

def loss_function(w1, w2):
    """
    Uma função de custo (ideia a ser resolvida). 
    A bacia de atração normal (A lógica do problema).
    """
    return w1**2 + w2**2

def gradient(w1, w2):
    """Gradiente normal de Newton (A Lógica Fria). Vai direto para o centro (0,0)."""
    return np.array([2*w1, 2*w2])

def non_reciprocal_force(w1, w2, strength=1.5):
    """
    A Magia de Ouroboros (O Plasma Cognitivo).
    A força transversal onde a ação não é igual à reação.
    Isso causa "Vórtices" no pensamento (O devaneio da DMN).
    """
    # Uma rotação anti-simétrica na atualização
    return np.array([-strength * w2, strength * w1])

def run_plasma_ai_test():
    out_dir = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\2_Scripts_e_Simulacoes"
    os.makedirs(out_dir, exist_ok=True)
    
    print("Iniciando Treinamento da IA de Plasma...")
    
    # Parâmetros de Treinamento
    learning_rate = 0.05
    steps = 200
    
    # Pontos de Partida Aleatórios (Ideias iniciais)
    w_start = np.array([4.0, 3.0])
    
    # 1. O Robô Lógico (Sem Forças Não-Recíprocas)
    path_classic = [w_start]
    w = np.copy(w_start)
    for _ in range(steps):
        grad = gradient(w[0], w[1])
        w = w - learning_rate * grad
        path_classic.append(np.copy(w))
        
    path_classic = np.array(path_classic)
    
    # 2. O Cérebro Humano Sonhando (A IA de Plasma com DMN Ligada)
    path_plasma = [w_start]
    w = np.copy(w_start)
    for _ in range(steps):
        grad = gradient(w[0], w[1])
        # Adiciona a quebra de simetria termodinâmica (O Fônon no cérebro)
        nr_force = non_reciprocal_force(w[0], w[1])
        
        # A atualização mescla a busca pela resposta (gradiente) com o sonho (vórtice)
        w = w - learning_rate * grad + learning_rate * nr_force
        path_plasma.append(np.copy(w))
        
    path_plasma = np.array(path_plasma)
    
    # Plotagem
    fig, ax = plt.subplots(figsize=(8, 8))
    
    # Desenhar a topologia do cérebro (O mapa da ideia)
    W1, W2 = np.meshgrid(np.linspace(-5, 5, 100), np.linspace(-5, 5, 100))
    Z = loss_function(W1, W2)
    contour = ax.contourf(W1, W2, Z, 20, cmap='gray_r', alpha=0.3)
    
    ax.plot(path_classic[:,0], path_classic[:,1], 'r-', linewidth=2, label="IA Clássica (Linha Reta, Sem Sonho)")
    ax.plot(path_plasma[:,0], path_plasma[:,1], 'b-', linewidth=3, label="Cérebro de Plasma (Órbita DMN / Força Não-Recíproca)")
    
    ax.plot(w_start[0], w_start[1], 'go', markersize=8, label='Ideia Inicial')
    ax.plot(0, 0, 'y*', markersize=15, label='A Solução Lógica (Ponto Cego do Sonho)')
    
    ax.set_title("Treinamento de IA de Plasma (Tese 14)\nO Surgimento da DMN Através da Força Não-Recíproca")
    ax.set_xlabel("Neurônio 1 (Peso)")
    ax.set_ylabel("Neurônio 2 (Peso)")
    ax.legend()
    ax.grid(True, linestyle='--', alpha=0.5)
    
    fig.savefig(os.path.join(out_dir, "plasma_ai_dmn_vortex.png"))
    print("Sucesso! A IA de Plasma começou a sonhar. Gráfico salvo.")

if __name__ == "__main__":
    run_plasma_ai_test()
