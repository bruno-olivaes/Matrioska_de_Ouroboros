import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Simulação da Herança Topológica do Spin Primordial (Matrizes SU(2))
# Se a Bolha-Mãe rotaciona, a conservação do momento angular transfere a topologia
# para o Buraco Negro (Bolha-Filha) através da Fibrilação de Hopf.

def hopf_fibration(alpha, beta, phase):
    # Mapeamento do SU(2) (esfera S3) para o espaço 3D real (esfera S2) usando Quaternions/Hopf
    x = np.sin(beta) * np.cos(alpha + phase)
    y = np.sin(beta) * np.sin(alpha + phase)
    z = np.cos(beta)
    return x, y, z

plt.style.use('dark_background')
fig = plt.figure(figsize=(12, 6))

# Subplot 1: A Bolha-Mãe (O Universo Macro)
ax1 = fig.add_subplot(121, projection='3d')
alpha = np.linspace(0, 2 * np.pi, 50)
beta = np.linspace(0, np.pi, 50)
A, B = np.meshgrid(alpha, beta)

X, Y, Z = hopf_fibration(A, B, 0)
ax1.plot_surface(X, Y, Z, color='blue', alpha=0.3, edgecolor='cyan', linewidth=0.1)

# Vetor de Spin Primordial da Mãe
ax1.quiver(0, 0, -1.5, 0, 0, 3.0, color='red', linewidth=3, arrow_length_ratio=0.1, label='Spin da Bolha-Mãe')
ax1.set_title("O Universo Matriz (O *Bulk*)", fontsize=12)
ax1.axis('off')
ax1.legend()

# Subplot 2: A Fissão (Bolha-Filha / Próton / Buraco Negro)
ax2 = fig.add_subplot(122, projection='3d')
# Fator Ômega reduz a escala topologicamente, mas o grupo SU(2) exige que o Spin seja preservado.
X_child, Y_child, Z_child = hopf_fibration(A, B, np.pi/4) # Fase deslocada
ax2.plot_surface(X_child*0.5, Y_child*0.5, Z_child*0.5, color='purple', alpha=0.5, edgecolor='magenta', linewidth=0.2)

# Vetor de Spin Herdado da Filha
ax2.quiver(0, 0, -0.75, 0, 0, 1.5, color='yellow', linewidth=3, arrow_length_ratio=0.1, label='Spin do Próton/Galáxia (Herdado)')
ax2.set_title("O Macro-Próton (Filha Mitótica)", fontsize=12)
ax2.axis('off')
ax2.legend()

plt.suptitle("A Fibrilação de Hopf e a Herança do Spin Primordial", fontsize=16, y=0.95)
fig.tight_layout()

plt.savefig('primordial_spin.png', dpi=300, transparent=True)
print("Primordial Spin simulation completed.")
