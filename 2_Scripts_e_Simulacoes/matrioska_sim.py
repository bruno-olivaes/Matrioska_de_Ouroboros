import numpy as np
import matplotlib.pyplot as plt
import os

def run_matrioska_simulation():
    print("Iniciando Simulação Termo-Acústica da Matrioska de Oroboros...")
    
    # Parâmetros da Simulação
    grid_size = 100
    center = grid_size // 2
    
    # 1. O Vácuo Quântico Inicial (Caos Termodinâmico / Entropia Alta)
    # Matriz de 'temperatura' ou 'caos' aleatório
    np.random.seed(42)
    vacuum_entropy = np.random.uniform(0.8, 1.0, (grid_size, grid_size))
    
    # 2. Injeção de Frequência Acústica (A Vontade / O Som)
    # Criando uma onda acústica estacionária (Harmônicos) a partir do centro
    y, x = np.ogrid[:grid_size, :grid_size]
    distance_from_center = np.sqrt((x - center)**2 + (y - center)**2)
    
    # Frequência da onda (Fônons)
    frequency = 0.5
    acoustic_wave = np.sin(distance_from_center * frequency) * np.exp(-distance_from_center / 20)
    
    # 3. O Princípio de Fricção (Interação Termo-Acústica)
    # Onde a onda tem alta amplitude (nós de ressonância), o atrito reduz a entropia (esfria o vácuo)
    friccion_factor = np.abs(acoustic_wave)
    
    # O vácuo reage: a entropia cai drasticamente onde o som é mais intenso
    cooled_vacuum = vacuum_entropy - (friccion_factor * 1.5)
    
    # 4. A Coagulação (Formação da Matéria)
    # Se a temperatura do vácuo cai abaixo de um limiar crítico, o gel coagula numa partícula (Matéria Sólida)
    critical_threshold = 0.2
    particles = np.where(cooled_vacuum < critical_threshold, 1.0, 0.0)
    
    # 5. A Gravidade Emergente e a Matéria Escura (Tensão do Vácuo)
    # A malha ao redor das partículas fica "esticada" (Poço Gravitacional) e forma um eco acústico
    tension_field = np.zeros_like(cooled_vacuum)
    for i in range(1, grid_size-1):
        for j in range(1, grid_size-1):
            if particles[i, j] == 1.0:
                # O repuxo da malha afeta os vizinhos (Gravidade Emergente)
                tension_field[i-5:i+6, j-5:j+6] += 0.1
                
    # Matéria Escura = O Eco Acústico da rotação/tensão no vácuo
    dark_matter_echo = tension_field + friccion_factor * 0.2

    # --- PLOTAGEM DOS RESULTADOS ---
    fig, axs = plt.subplots(1, 3, figsize=(18, 6))
    fig.suptitle('Simulação Termo-Acústica da Matrioska de Oroboros: Do Caos à Gravidade', fontsize=16)

    # Gráfico 1: O Vácuo Fervente
    im1 = axs[0].imshow(vacuum_entropy, cmap='magma')
    axs[0].set_title('1. Vácuo Quântico Inicial\n(Alta Entropia / Caos Fervente)')
    axs[0].axis('off')

    # Gráfico 2: A Injeção Acústica
    im2 = axs[1].imshow(acoustic_wave, cmap='coolwarm')
    axs[1].set_title('2. A Onda Sonora (Fônons)\n(Geometria da Vontade Injetada)')
    axs[1].axis('off')

    # Gráfico 3: Coagulação e Gravidade
    # Mostrar partículas e a tensão do vácuo (Massa e Matéria Escura)
    im3 = axs[2].imshow(dark_matter_echo, cmap='viridis')
    # Sobrepor as partículas em branco
    axs[2].contour(particles, levels=[0.5], colors='white', linewidths=2)
    axs[2].set_title('3. Matéria e Gravidade Emergente\n(Branco: Quarks Coagulados | Verde/Amarelo: Tensão/Eco)')
    axs[2].axis('off')

    plt.tight_layout()
    output_path = r'c:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\2_Scripts_e_Simulacoes\simulacao_coagulacao.png'
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"Resultado visual salvo em: {output_path}")

if __name__ == '__main__':
    run_matrioska_simulation()
