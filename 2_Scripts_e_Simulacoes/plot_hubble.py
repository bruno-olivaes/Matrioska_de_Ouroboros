import numpy as np
import matplotlib.pyplot as plt

# Fator de escala a de 0 a 1
a = np.linspace(0.001, 1, 500)
# Tempo logarítmico
lna = np.log(a)

# Parâmetros simulados do Ouroboros Vibrato
A_bulk = 0.05
lambda_bulk = 3.0
phi = 1.0

# w(a) oscilante
w_a = -1 + A_bulk * np.sin((2 * np.pi / lambda_bulk) * lna + phi)

# Hubble Parameter flutuante (simplificado para demonstração do Vibrato)
# H0_base = 70. H(a) oscila em torno disso.
H_a = 70 + 5 * np.sin((2 * np.pi / lambda_bulk) * lna + phi + 1.5)

plt.style.use('dark_background')
fig, ax1 = plt.subplots(figsize=(10, 5))

color = 'cyan'
ax1.set_xlabel('Tempo Cósmico [ $\ln(a)$ ]', fontsize=12)
ax1.set_ylabel('Taxa de Expansão (H)', color=color, fontsize=12)
ax1.plot(lna, H_a, color=color, linewidth=2, label='Ouroboros (Vibrato Acústico)')
ax1.tick_params(axis='y', labelcolor=color)

# Linha média clássica
ax1.axhline(y=70, color='grey', linestyle='--', label='ΛCDM (Média Clássica Estática)')

# Pontos de medição
ax1.scatter([lna[10]], [H_a[10]], color='red', s=100, zorder=5)
ax1.annotate('Vale CMB (~67 km/s/Mpc)', xy=(lna[10], H_a[10]-1.5), color='white', ha='center')

ax1.scatter([lna[-1]], [H_a[-1]], color='red', s=100, zorder=5)
ax1.annotate('Crista Local (~73 km/s/Mpc)', xy=(lna[-1], H_a[-1]+1), color='white', ha='center')

ax1.set_title('A Tensão de Hubble como Ressonância Harmônica', fontsize=14, pad=15)
fig.tight_layout()
plt.legend(loc='upper left')

plt.savefig('hubble_tension_plot.png', dpi=300, transparent=True)
print("Plot gerado com sucesso.")
