import numpy as np
import matplotlib.pyplot as plt

# Domínio do Espaço (ex: Posição de uma partícula no vácuo)
x = np.linspace(-10, 10, 1000)

# O Prior Inicial: A função de onda de Schrödinger antes da observação (Névoa difusa)
prior = np.exp(-0.5 * (x / 4.0)**2) / (4.0 * np.sqrt(2 * np.pi))

# O Likelihood: O aparelho sensorial do observador focado no centro (0) com uma margem de erro
# O observador biológico processa a informação.
sensory_evidence = np.exp(-0.5 * (x / 1.0)**2) / (1.0 * np.sqrt(2 * np.pi))

# Evolução no tempo (Ciclos de Renderização QBista)
iterations = 4
posteriors = [prior]

for i in range(iterations):
    # Regra de Bayes: Posterior ∝ Likelihood * Prior
    current_prior = posteriors[-1]
    posterior = current_prior * sensory_evidence
    
    # Normalizar para que a área seja 1 (Conservação da Probabilidade)
    posterior /= np.trapezoid(posterior, x)
    posteriors.append(posterior)

plt.style.use('dark_background')
fig, ax = plt.subplots(figsize=(10, 6))

colors = ['grey', 'cyan', 'blue', 'magenta', 'red']
labels = ['Névoa Inicial (Superposição)', 'Iteração 1 (Surpresa)', 'Iteração 2', 'Iteração 3', 'Colapso Final (Matéria Dura)']

for i, p in enumerate(posteriors):
    ax.plot(x, p, color=colors[i], linewidth=2, label=labels[i])
    ax.fill_between(x, p, alpha=0.1, color=colors[i])

ax.set_title('Motor de Renderização Quântica (Atualização Bayesiana)', fontsize=15, pad=15)
ax.set_xlabel('Espaço Físico (Coordenadas)', fontsize=12)
ax.set_ylabel('Probabilidade Subjetiva (Realidade Material)', fontsize=12)

# Adicionar citação poética
ax.text(0.05, 0.95, "O Universo não tem forma real. Nós o renderizamos.", transform=ax.transAxes, fontsize=11, color='yellow', verticalalignment='top')

ax.legend(loc='upper right')
fig.tight_layout()

plt.savefig('qbism_render_engine.png', dpi=300, transparent=True)
print("QBism Render Engine simulation completed.")
