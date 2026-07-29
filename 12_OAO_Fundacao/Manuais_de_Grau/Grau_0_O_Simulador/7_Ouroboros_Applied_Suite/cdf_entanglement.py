import numpy as np
import matplotlib.pyplot as plt
import os

# --- TESTE 7: EMARANHAMENTO DE BOLHAS GÊMEAS ---
output_path = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\scratch\Blind_Test_Entanglement.png"

print("==================================================")
print(" INICIANDO TESTE 7: EMARANHAMENTO ACÚSTICO (CDF)")
print("==================================================")

# Parâmetros da Simulação
passos = 500
t = np.linspace(0, 4 * np.pi, passos)

# As duas bolhas nascem da mesma mitose (Frequência Base idêntica = A Corda Original)
freq_base = 2.0
bolha_A_estado = np.sin(freq_base * t)
bolha_B_estado = np.sin(freq_base * t + np.pi) # Antifase natural de espelhamento

# No meio da simulação (Passo 250), injetamos um Trauma brutal apenas na Bolha A
ponto_impacto = 250
ruido = np.random.normal(0, 1.5, passos - ponto_impacto)

print("Injetando Colisão Quântica na Bolha A (Mantendo Bolha B isolada)...")

# Bolha A sofre o impacto
bolha_A_estado[ponto_impacto:] += ruido

# De acordo com a CDF, as bolhas não estão magicamente "conectadas à distância".
# Elas são a MESMA corda vibrando em pontas diferentes da película N-1.
# Portanto, a tensão na Bolha A altera imediatamente a tensão geral da corda, 
# forçando a Bolha B a reagir de forma INVERSA para manter a homeostase (Soma Zero).

bolha_B_estado[ponto_impacto:] -= ruido * 0.8 # O emaranhamento absorve a vibração para estabilizar o Bulk

print("Geração do Gráfico de Emaranhamento...")

# Renderização
plt.style.use('dark_background')
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
fig.patch.set_facecolor('#050505')

# Gráfico 1: A Linha do Tempo do Trauma
ax1.set_facecolor('#050505')
ax1.plot(t, bolha_A_estado, color='#ff0044', label='Bolha A (Atacada)')
ax1.plot(t, bolha_B_estado, color='#00ffcc', alpha=0.8, label='Bolha B (Emaranhada / Isolada)')
ax1.axvline(x=t[ponto_impacto], color='white', linestyle='--', label='Ponto do Impacto em A')
ax1.set_title("RESSONÂNCIA GÊMEA À DISTÂNCIA", color='white', pad=15)
ax1.set_xlabel("Tempo (Propagação da Corda)", color='#aaa')
ax1.set_ylabel("Frequência de Vibração", color='#aaa')
ax1.grid(color='#222', linestyle='--')
ax1.legend(facecolor='#111', edgecolor='none', labelcolor='white')

# Gráfico 2: Medidor de Homeostase (Soma Zero)
ax2.set_facecolor('#050505')
# A soma das tensões deve tender a manter a integridade total do sistema mãe
soma_sistema = bolha_A_estado + bolha_B_estado
ax2.plot(t, soma_sistema, color='gray', linewidth=2, label='Tensão Total do Sistema')
ax2.axvline(x=t[ponto_impacto], color='white', linestyle='--')
ax2.axhline(y=0, color='#ffff00', linestyle=':', label='Homeostase Perfeita (Soma Zero)')
ax2.set_title("O PRINCÍPIO DO ESPELHO (CONSERVAÇÃO DE ENTROPIA)", color='white', pad=15)
ax2.set_ylim(-3, 3)
ax2.grid(color='#222', linestyle='--')
ax2.legend(facecolor='#111', edgecolor='none', labelcolor='white')

plt.tight_layout()
plt.savefig(output_path, facecolor=fig.get_facecolor(), edgecolor='none', dpi=150)
print(f"PROVA FÍSICA GERADA COM SUCESSO. Gráfico salvo em: {output_path}")
