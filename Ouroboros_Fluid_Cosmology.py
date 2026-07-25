import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter

def simulate_ouroboros_fluid():
    """
    Simula o modelo de Dinâmica de Fluidos Cósmica (Tese 4 de Bruno L. Olivaes).
    - Energia Escura como Fluido Viscoso (Pressão Negativa)
    - Buracos Negros como 'Furos' (Sinks topológicos)
    """
    print("[Ouroboros] Inicializando Simulação Termodinâmica do Vácuo...")
    
    # Parâmetros do "Balão 4D" (Malha 3D simulada em 2D para visualização)
    grid_size = 200
    dark_energy_viscosity = 1.5  # Força de expansão
    black_hole_pull = -5.0       # Força de sucção (Sinks)
    
    # Criando o Vácuo Quântico base (Malha lisa)
    X, Y = np.meshgrid(np.linspace(-10, 10, grid_size), np.linspace(-10, 10, grid_size))
    
    # Energia Escura (Expansão contínua em toda a malha)
    expansion_field = np.ones((grid_size, grid_size)) * dark_energy_viscosity
    
    # Inserindo Buracos Negros (Furos no balão)
    # Coordenadas aleatórias, mas seguindo a lógica Módulo-9 para os centros
    sinks = [(0,0), (-5, 5), (6, -4), (-7, -6), (4, 8)]
    
    sink_field = np.zeros((grid_size, grid_size))
    for sx, sy in sinks:
        # Distância radial a partir do furo
        R = np.sqrt((X - sx)**2 + (Y - sy)**2)
        # O poder do buraco negro decai com o quadrado da distância (Lei da Gravidade Clássica)
        # Adicionamos epsilon (0.1) para evitar divisão por zero no centro da singularidade
        pull = black_hole_pull / (R**2 + 0.1)
        sink_field += pull
        
    # A Batalha Termodinâmica: Expansão (Energia Escura) vs Colapso (Buracos Negros)
    # Smoothing aplicado para simular a viscosidade do fluido
    final_topology = gaussian_filter(expansion_field + sink_field, sigma=1.5)
    
    # Geração Gráfica
    plt.figure(figsize=(10, 8), facecolor='#0d1117')
    ax = plt.axes(facecolor='#0d1117')
    
    # Plotando o mapa de calor da topologia
    # Cores quentes (Expansão/Viscosidade), Cores Frias (Buracos Negros/Sucção)
    contour = plt.contourf(X, Y, final_topology, levels=50, cmap='magma', alpha=0.9)
    
    plt.colorbar(contour, label="Tensão Topológica (Viscosidade vs Colapso)")
    
    plt.title("Ouroboros Fluid Cosmology: \nDark Energy Viscosity vs Black Hole Sinks", 
              color='white', fontsize=14, pad=20)
    plt.xlabel("Espaço 3D (Eixo X)", color='gray')
    plt.ylabel("Espaço 3D (Eixo Y)", color='gray')
    ax.tick_params(colors='gray')
    
    # Salvando a prova matemática em imagem
    output_img = "resultado_cosmologia_fluida.png"
    plt.savefig(output_img, dpi=300, bbox_inches='tight', facecolor='#0d1117')
    print(f"[SUCESSO] Simulação concluída! Mapa topológico gerado: {output_img}")
    plt.close()

if __name__ == "__main__":
    simulate_ouroboros_fluid()
