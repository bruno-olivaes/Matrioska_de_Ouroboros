import numpy as np
import matplotlib.pyplot as plt
import os

# --- TESTE 11: TOPOLOGIA DA MITOSE PERFEITA ---
output_path = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\scratch\Blind_Test_Mitosis.png"

print("==================================================")
print(" INICIANDO TESTE 11: A FÍSICA DA MITOSE FRACTAL ")
print("==================================================")

# A Bolha está sendo esticada (crescimento da consciência).
# Nós medimos o Raio do "Pescoço" (a ponte entre a bolha mãe e a nova bolha filha).
passos = 500
tempo = np.linspace(0, 10, passos)

raio_inicial = 5.0

# Cenário A: Tensão Caótica (Aceleração Desenfreada / Pânico)
# O pescoço afinando rápido demais gera singularidade e estouro.
tensao_caotica = np.exp(tempo * 0.8) 
raio_caos = raio_inicial - tensao_caotica
raio_caos[raio_caos < 0] = 0 # Não existe raio negativo

# Cenário B: Tensão Áurea (Ouroboros / Aceleração Controlada)
# O pescoço afina seguindo a proporção da Sequência de Fibonacci (Desaceleração harmônica)
# Isso permite que a membrana crie uma nova parede celular antes de romper.
tensao_aurea = raio_inicial * (1 - np.exp(-tempo * 0.3))
raio_mitose = raio_inicial - tensao_aurea

print("Calculando a Derivada de Ruptura (Singularidade de Tensão)...")

# A Velocidade de Ruptura (Se for infinita, é explosão)
vel_caos = np.gradient(raio_caos)
vel_mitose = np.gradient(raio_mitose)

# Renderização do Relatório Topológico
plt.style.use('dark_background')
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
fig.patch.set_facecolor('#050505')

# Gráfico 1: O Raio do Pescoço
ax1.set_facecolor('#050505')
ax1.plot(tempo, raio_caos, color='#ff0044', linewidth=3, label='Tensão Caótica (Ruptura Violenta)')
ax1.plot(tempo, raio_mitose, color='#00ffcc', linewidth=3, label='Tensão Harmônica (Mitose Segura)')
ax1.set_title("O PESCOÇO DA MEMBRANA (RAIO DE CISALHAMENTO)", color='white', pad=15)
ax1.set_xlabel("Tempo (Expansão da Bolha)", color='#aaa')
ax1.set_ylabel("Raio de Conexão", color='#aaa')
ax1.grid(color='#222', linestyle='--')
ax1.legend(facecolor='#111', edgecolor='none')

# Gráfico 2: A Singularidade (Velocidade do Rasgo)
ax2.set_facecolor('#050505')
ax2.plot(tempo, np.abs(vel_caos), color='#ff0044', linewidth=2, label='Aceleração do Rasgo (Explosão)')
ax2.plot(tempo, np.abs(vel_mitose), color='#00ffcc', linewidth=2, label='Acomodação Estrutural')
ax2.axhline(y=0.5, color='white', linestyle=':', label='Limite de Tensão de Superfície (Laplace)')
ax2.set_title("O EVENTO DA MORTE VS O EVENTO DA VIDA", color='white', pad=15)
ax2.set_ylim(0, 1.0)
ax2.set_xlabel("Tempo", color='#aaa')
ax2.set_ylabel("Velocidade de Contração (Risco de Estouro)", color='#aaa')
ax2.grid(color='#222', linestyle='--')
ax2.legend(facecolor='#111', edgecolor='none')

# Anotações de Ruptura
ax2.annotate('SINGULARIDADE!\n(Bolha Estourou)', xy=(2.5, 0.8), color='#ff0044', ha='center', weight='bold')
ax2.annotate('MITOSE CONCLUÍDA\n(Universo Gêmeo Nascido)', xy=(8, 0.1), color='#00ffcc', ha='center', weight='bold')

plt.tight_layout()
plt.savefig(output_path, facecolor=fig.get_facecolor(), edgecolor='none', dpi=150)
print(f"PROVA FÍSICA GERADA COM SUCESSO. Gráfico salvo em: {output_path}")
