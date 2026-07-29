import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import os

# --- PARÂMETROS DA COSMOLOGIA DE DIFRAÇÃO FRACTAL (NÍVEL 5) ---
gamma = 0.025  # Tensão superficial da película líquida (coesa)
r_inicial = 5.0  # Raio inicial da sub-bolha
passos = 100
tempo = np.linspace(0, 2, passos)

raios = np.linspace(r_inicial, 0.1, passos)
pressoes = (4 * gamma) / raios

I0 = 1.0
n_camadas = 5
luz_restante = I0 * (0.94)**n_camadas

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
fig.patch.set_facecolor('#0d0d0d')

ax1.set_facecolor('#0d0d0d')
ax1.set_xlim(-6, 6)
ax1.set_ylim(-6, 6)
ax1.set_aspect('equal')
ax1.axis('off')
circle, = ax1.plot([], [], color='#ff7f0e', linewidth=3, label='Película do Nível 5')
glow = ax1.scatter([], [], color='#ff7f0e', alpha=0.3, s=500)

ax2.set_facecolor('#0d0d0d')
ax2.spines['bottom'].set_color('white')
ax2.spines['left'].set_color('white')
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)
ax2.tick_params(colors='white')
ax2.set_xlabel('Raio da Bolha (r)', color='white')
ax2.set_ylabel('Pressão de Laplace (P)', color='white')
ax2.set_xlim(0, 6)
ax2.set_ylim(0, 1.5)
line_p, = ax2.plot([], [], color='cyan', linewidth=2.5, label='Singularidade de Pressão')

ax2.text(3, 1.3, f"Luz Restante (Camada {n_camadas}): {luz_restante*100:.2f}%", color='white', fontsize=10)
ax2.text(3, 1.1, f"Frequência Equivalente: 528 Hz", color='#ff7f0e', fontsize=10)

def init():
    circle.set_data([], [])
    line_p.set_data([], [])
    return circle, line_p

def update(frame):
    r = raios[frame]
    p = pressoes[frame]
    
    theta = np.linspace(0, 2*np.pi, 200)
    x = r * np.cos(theta)
    y = r * np.sin(theta)
    circle.set_data(x, y)
    
    glow.set_offsets(np.array([[0, 0]]))
    glow.set_sizes([3000 / (r + 0.1)])
    
    line_p.set_data(raios[:frame], pressoes[:frame])
    return circle, line_p, glow

print("Gerando animação do Colapso de Laplace...")
ani = animation.FuncAnimation(fig, update, frames=passos, init_func=init, blit=True)

# Salvar como GIF para os Artefatos
output_path = r"C:\Users\bruno\.gemini\antigravity\brain\72dea98b-f4c6-4a31-8c0a-e818a02746d1\cdf_animacao.gif"
writer = animation.PillowWriter(fps=20)
ani.save(output_path, writer=writer)
print(f"Animação salva em: {output_path}")
