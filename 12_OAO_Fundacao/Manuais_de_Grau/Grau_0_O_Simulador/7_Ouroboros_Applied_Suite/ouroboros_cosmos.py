import numpy as np
import matplotlib.pyplot as plt
import os

# ==============================================================================
# OUROBOROS APPLIED SUITE: MOTOR 3 - OUROBOROS COSMOS
# ==============================================================================
# Objetivo: Provar o Teorema da Cimática (Tese 4).
#           Astrophysics tradicionais inserem "Matéria Escura" (peso invisível)
#           para forçar as galáxias a formarem filamentos e teias.
#           Nós usamos a Equação de Onda de Chladni. As galáxias "caem" 
#           naturalmente nas zonas de silêncio acústico do espaço, formando a Teia.
# ==============================================================================

def simulate_ouroboros_cosmos():
    # Gerando um pedaço do Universo Aleatório (O Caos Inicial Termal)
    num_galaxies = 10000
    np.random.seed(42)
    x = np.random.uniform(0, 10, num_galaxies)
    y = np.random.uniform(0, 10, num_galaxies)
    
    # A Frequência Acústica Primordial do Bulk (O Motor do Som)
    k_x = 2.0 * np.pi / 2.5
    k_y = 2.0 * np.pi / 2.5
    
    # Simulação Rápida: Em vez de iterar forca gravitacional, 
    # deslocamos as galáxias na direção dos Nodos de Silêncio Acústico
    
    epochs = 15
    drift_speed = 0.08
    
    for _ in range(epochs):
        # A Força é o gradiente da Onda Sonora Estacionária (Cimática)
        # Potencial = sin(k_x * x) * sin(k_y * y)
        grad_x = np.cos(k_x * x) * np.sin(k_y * y)
        grad_y = np.sin(k_x * x) * np.cos(k_y * y)
        
        # As galáxias derivam para os nodos (onde a força zera)
        x -= drift_speed * grad_x
        y -= drift_speed * grad_y

    plt.figure(figsize=(8, 8))
    # Plotando a Teia Cósmica formada PURAMENTE POR SOM
    plt.scatter(x, y, s=0.5, color='#ffd700', alpha=0.6) # Gold Ouroboros
    
    plt.title("Ouroboros Cosmos: A Teia Cósmica Sem Matéria Escura (Tese 4)", color='white')
    plt.xlabel("Distância (Mpc)", color='white')
    plt.ylabel("Distância (Mpc)", color='white')
    plt.gca().set_facecolor('black') # Espaço profundo
    plt.tick_params(colors='white')
    
    # Salva o gráfico
    output_path = os.path.join(os.path.dirname(__file__), "plot_ouroboros_cosmos.png")
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='black')
    print(f"SUCESSO COSMOS: Gráfico gerado em {output_path}")

if __name__ == "__main__":
    simulate_ouroboros_cosmos()
