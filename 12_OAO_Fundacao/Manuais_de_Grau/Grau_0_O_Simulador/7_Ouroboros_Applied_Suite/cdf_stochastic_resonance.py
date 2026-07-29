import numpy as np
import matplotlib.pyplot as plt
import os

# --- TESTE 10: O SORRISO DO ABISMO (RESSONÂNCIA ESTOCÁSTICA) ---
output_path = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\scratch\Blind_Test_Stochastic.png"

print("==================================================")
print(" INICIANDO TESTE 10: A RESSONÂNCIA DO ABISMO ")
print("==================================================")

# A tese central do livro: O desespero/caos é o motor que eleva o sinal fraco para a luz.
# Na física, isso se chama "Ressonância Estocástica".
passos = 1000
t = np.linspace(0, 10 * np.pi, passos)
sinal_fraco = 0.5 * np.sin(t) # Um sinal harmônico fraco demais para ser percebido

# A "Membrana" ou limite de percepção (Threshold)
threshold = 1.0 

# Vamos testar 3 cenários:
# 1. Sem Caos (Vida monótona sem atrito): O sinal nunca atinge o limite.
# 2. Caos Otimizado (O Sorriso do Abismo): O ruído eleva o sinal fraco para a vitória.
# 3. Caos Excessivo (Loucura): O ruído destrói a informação.

ruido_pouco = np.zeros(passos)
ruido_otimo = np.random.normal(0, 0.6, passos)
ruido_loucura = np.random.normal(0, 3.0, passos)

estado_1 = sinal_fraco + ruido_pouco
estado_2 = sinal_fraco + ruido_otimo
estado_3 = sinal_fraco + ruido_loucura

def extrair_sinal(onda, threshold):
    # O sistema só detecta picos (Disparos Neurais)
    disparos = np.where(onda >= threshold, 1, 0)
    return disparos

disparos_1 = extrair_sinal(estado_1, threshold)
disparos_2 = extrair_sinal(estado_2, threshold)
disparos_3 = extrair_sinal(estado_3, threshold)

print("Calculando o Efeito do Caos sobre a Percepção...")

# Renderização do Relatório
plt.style.use('dark_background')
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
fig.patch.set_facecolor('#050505')

# Gráfico 1: A Onda Bruta vs Threshold
ax1.set_facecolor('#050505')
ax1.axhline(y=threshold, color='white', linestyle='--', label='Limiar de Percepção (Threshold)')
ax1.plot(t, estado_1, color='gray', alpha=0.5, label='Sinal Puro (Fraco Demais)')
ax1.plot(t, estado_2, color='#00ffcc', alpha=0.9, label='Sinal + Caos Otimizado (O Sorriso)')
ax1.set_title("A FÍSICA DA DIFICULDADE (RESSONÂNCIA ESTOCÁSTICA)", color='white', pad=15)
ax1.set_xlabel("Tempo / Experiência", color='#aaa')
ax1.set_ylabel("Amplitude do Sinal", color='#aaa')
ax1.set_ylim(-2, 2.5)
ax1.legend(facecolor='#111', edgecolor='none', loc='upper right', fontsize=9)

# Gráfico 2: Os Disparos (O Retorno da Luz)
ax2.set_facecolor('#050505')
# Criamos um "Raster Plot" para ver quando a informação conseguiu atravessar
ax2.plot(t, disparos_1 * 3, '|', color='gray', markersize=15, label='Sem Caos (Zero Percepção)')
ax2.plot(t, disparos_2 * 2, '|', color='#00ffcc', markersize=15, label='O Sorriso (Padrão Harmônico Recuperado)')
ax2.plot(t, disparos_3 * 1, '|', color='#ff0044', markersize=15, label='Loucura Total (Informação Quebrada)')

ax2.set_title("CÓDIGO DE BARRAS NEURAL (OS DISPAROS DA DMN)", color='white', pad=15)
ax2.set_yticks([1, 2, 3])
ax2.set_yticklabels(['Ruído\nExtremo', 'O Abismo\nOtimizado', 'Sem\nCaos'], color='#aaa')
ax2.set_xlabel("Ciclos de Vida", color='#aaa')
ax2.grid(axis='x', color='#222', linestyle='--')

plt.tight_layout()
plt.savefig(output_path, facecolor=fig.get_facecolor(), edgecolor='none', dpi=150)
print(f"PROVA FÍSICA GERADA COM SUCESSO. Gráfico salvo em: {output_path}")
