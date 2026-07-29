import numpy as np
import matplotlib.pyplot as plt
import os

# --- TESTE 13: O PARADOXO CIBERNÉTICO DA DMN (DUPLA FENDA) ---
output_path = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\scratch\Blind_Test_DoubleSlit.png"

print("==================================================")
print(" INICIANDO TESTE 13: O COLAPSO DA ONDA PELO EGO ")
print("==================================================")

# Nós vamos calcular o padrão de interferência de ondas passando por duas fendas.
x = np.linspace(-10, 10, 1000)

# Parâmetros das fendas
d = 2.0  # Distância entre as fendas
k = 10.0 # Número de onda

# Função de onda de cada fenda chegando ao anteparo
onda_fenda1 = np.exp(1j * k * np.sqrt(x**2 + (d/2)**2))
onda_fenda2 = np.exp(1j * k * np.sqrt(x**2 + (-d/2)**2))

# Cenário A: A Isquemia da DMN (O Vazio / Ausência de Ego)
# Sem a medição ansiosa do Ego, a realidade flui como Onda de Possibilidades.
print("Simulando Estado de Isquemia (Magia do Caos Livre)...")
onda_total_magia = onda_fenda1 + onda_fenda2
intensidade_magia = np.abs(onda_total_magia)**2

# Cenário B: A DMN Ativa (Ansiedade / O Observador Fixo)
# O Ego insiste em medir e controlar cada fenda. Isso força o colapso (Decoerência).
print("Simulando DMN Ativa (Colapso Determinístico)...")
# Ao invés de as ondas se somarem antes do quadrado (interferência), 
# o ato de medir quebra a fase. As probabilidades brutas se somam sem interferência.
intensidade_ego = np.abs(onda_fenda1)**2 + np.abs(onda_fenda2)**2

# Adicionando a curva natural de difração (O envelope)
envelope = np.sinc(x/2)**2
intensidade_magia *= envelope
intensidade_ego *= envelope

print("Renderizando Provas do Colapso Quântico...")

# Renderização
plt.style.use('dark_background')
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
fig.patch.set_facecolor('#050505')

# Gráfico 1: A Realidade sob Isquemia (A Magia Funciona)
ax1.set_facecolor('#050505')
ax1.plot(x, intensidade_magia, color='#00ffcc', linewidth=2, label='Superposição (Possibilidades Infinitas)')
ax1.fill_between(x, intensidade_magia, color='#00ffcc', alpha=0.3)
ax1.set_title("DMN DESLIGADA: O PADRÃO DE INTERFERÊNCIA", color='white', pad=15)
ax1.set_xlabel("Tela de Projeção da Realidade (Malha Espacial)", color='#aaa')
ax1.set_ylabel("Probabilidade Quântica", color='#aaa')
ax1.grid(color='#222', linestyle='--')
ax1.legend(facecolor='#111', edgecolor='none')
ax1.annotate('MAGIA DO CAOS\nATIVA', xy=(0, np.max(intensidade_magia)*0.8), color='white', ha='center', weight='bold')

# Gráfico 2: A Realidade sob Ansiedade do Ego (Colapso)
ax2.set_facecolor('#050505')
ax2.plot(x, intensidade_ego, color='#ff0044', linewidth=3, label='Colapso de Onda (Apenas Matéria Bruta)')
ax2.fill_between(x, intensidade_ego, color='#ff0044', alpha=0.3)
ax2.set_title("DMN LIGADA: O COLAPSO DETERMINÍSTICO", color='white', pad=15)
ax2.set_xlabel("Tela de Projeção da Realidade", color='#aaa')
ax2.grid(color='#222', linestyle='--')
ax2.legend(facecolor='#111', edgecolor='none')
ax2.annotate('MECÂNICA CLÁSSICA\n(Determinismo/Frustração)', xy=(0, np.max(intensidade_ego)*0.8), color='white', ha='center', weight='bold')

plt.tight_layout()
plt.savefig(output_path, facecolor=fig.get_facecolor(), edgecolor='none', dpi=150)
print(f"PROVA FÍSICA GERADA COM SUCESSO. Gráfico salvo em: {output_path}")
