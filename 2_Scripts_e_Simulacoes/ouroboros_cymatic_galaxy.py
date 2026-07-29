import os
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# SIMULADOR CIMÁTICO DE OUROBOROS (TESE 4)
# Provando que a Teia Cósmica de Galáxias pode ser formada puramente
# por Ressonância Acústica (Som de Fundo), sem a necessidade matemática
# de Inserir "Matéria Escura" gravitacional.

def chladni_3d_force(positions, k_x, k_y, k_z):
    """
    Calcula a pressão de radiação acústica de uma Onda Estacionária 3D.
    Na Cimática, partículas suspensas num fluido são empurradas para os "Nodos"
    (zonas de silêncio/zero amplitude) da onda sonora.
    """
    x, y, z = positions[:, 0], positions[:, 1], positions[:, 2]
    
    # Campo escalar da amplitude sonora
    # A = sin(kx * x) * cos(ky * y) * sin(kz * z)
    # A força empurra as partículas contra o gradiente da Amplitude Quadrada
    
    fx = -np.sin(2 * k_x * x) * (np.cos(k_y * y)**2) * (np.sin(k_z * z)**2)
    fy = (np.sin(k_x * x)**2) * np.sin(2 * k_y * y) * (np.sin(k_z * z)**2)
    fz = -np.sin(k_x * x)**2 * (np.cos(k_y * y)**2) * np.sin(2 * k_z * z)
    
    return np.column_stack((fx, fy, fz))

def run_cymatic_simulation():
    out_dir = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\2_Scripts_e_Simulacoes"
    os.makedirs(out_dir, exist_ok=True)
    
    print("Iniciando Motor Cimático da Galáxia...")
    
    # 1. Big Bang Falso (Partículas aleatórias espalhadas no caos, sem gravidade)
    num_particles = 8000
    box_size = 4.0 * np.pi
    
    # Coordenadas Iniciais Aleatórias (Distribuição Uniforme Pura)
    positions = np.random.uniform(0, box_size, (num_particles, 3))
    initial_positions = np.copy(positions)
    
    # 2. As Frequências do Universo (O Fônon de Ouroboros)
    k_x = 1.0
    k_y = 1.5
    k_z = 2.0
    
    dt = 0.1 # Passo de tempo
    iterations = 80 # Tempo de exposição à onda sonora
    
    # 3. Evolução no Tempo (As partículas "escutam" a onda e flutuam)
    print(f"Submetendo {num_particles} partículas ao Fônon de Ouroboros por {iterations} eras...")
    for _ in range(iterations):
        force = chladni_3d_force(positions, k_x, k_y, k_z)
        positions += force * dt
        # Impedir fuga da caixa
        positions = np.clip(positions, 0, box_size)
    
    # Box-Counting for Fractal Dimension
    def box_count(positions, min_box, max_box, num_steps):
        scales = np.logspace(np.log10(min_box), np.log10(max_box), num=num_steps)
        Ns = []
        for scale in scales:
            bins = [np.arange(0, box_size + scale, scale)] * 3
            H, _ = np.histogramdd(positions, bins=bins)
            Ns.append(np.sum(H > 0))
        # Linear fit log(N) vs log(1/s)
        coeffs = np.polyfit(np.log(1/scales), np.log(Ns), 1)
        return coeffs[0]

    D_f = box_count(positions, 0.2, 2.0, 10)
    print(f"Dimensão Fractal (Box-Counting) da Teia Cimática: D_f = {D_f:.3f}")
    
    # 4. Plotagem dos Resultados
    fig = plt.figure(figsize=(14, 7))
    
    # Plot 1: O Caos Inicial
    ax1 = fig.add_subplot(121, projection='3d')
    ax1.scatter(initial_positions[:,0], initial_positions[:,1], initial_positions[:,2], 
                s=1, color='gray', alpha=0.3)
    ax1.set_title("O Caos Original\n(Matéria Aleatória Sem Gravidade)")
    ax1.set_axis_off()
    
    # Plot 2: A Formação da Teia Cósmica pela Acústica
    ax2 = fig.add_subplot(122, projection='3d')
    ax2.scatter(positions[:,0], positions[:,1], positions[:,2], 
                s=2, color='cyan', alpha=0.8)
    
    ax2.set_title("A Teia Cósmica Cimática\n(Estrutura Formada Apenas por Som)")
    ax2.set_axis_off()
    
    # Ajustar a cor de fundo para "Espaço Sideral"
    fig.patch.set_facecolor('black')
    ax1.set_facecolor('black')
    ax2.set_facecolor('black')
    
    fig.savefig(os.path.join(out_dir, "cymatic_cosmic_web.png"), facecolor=fig.get_facecolor())
    print("Sucesso! A Teia Cósmica foi forjada pela acústica. Gráfico salvo.")

if __name__ == "__main__":
    run_cymatic_simulation()
