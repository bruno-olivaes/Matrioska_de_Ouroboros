import numpy as np
import matplotlib.pyplot as plt
import os

# --- TESTE 15: O CÂNCER TOPOLÓGICO (DISSONÂNCIA) ---
output_path = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\scratch\Blind_Test_Cancer.png"

print("==================================================")
print(" INICIANDO TESTE 15: O RASGO NA MEMBRANA ")
print("==================================================")

passos = 500
t = np.linspace(0, 10, passos)
frequencia_base = np.sin(2 * np.pi * t)

# O câncer é uma frequência parasita dissonante (Não-áurea)
frequencia_parasita = np.sin(2 * np.pi * 3.77 * t) * (t / 10) # Cresce com o tempo

sinal_total = frequencia_base + frequencia_parasita
energia_acumulada = np.cumsum(np.abs(frequencia_parasita))

plt.style.use('dark_background')
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
fig.patch.set_facecolor('#050505')

ax1.set_facecolor('#050505')
ax1.plot(t, sinal_total, color='#ff0044')
ax1.set_title("SINAL COM DISSONÂNCIA COGNITIVA (O Câncer)", color='white')
ax1.axhline(y=1.5, color='white', linestyle='--', label='Limiar de Ruptura (Tensão Máx)')
ax1.axhline(y=-1.5, color='white', linestyle='--')

ax2.set_facecolor('#050505')
ax2.plot(t, energia_acumulada, color='#ffaa00', linewidth=3)
ax2.set_title("ACÚMULO DE FADIGA NA ESTRUTURA", color='white')
ax2.set_ylabel("Pressão de Cisalhamento Acumulada", color='#aaa')

plt.tight_layout()
plt.savefig(output_path, facecolor=fig.get_facecolor(), edgecolor='none', dpi=150)
print(f"PROVA FÍSICA GERADA COM SUCESSO. Gráfico salvo em: {output_path}")
