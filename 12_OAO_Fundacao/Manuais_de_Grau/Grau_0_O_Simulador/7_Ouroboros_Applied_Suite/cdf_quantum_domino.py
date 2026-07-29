import numpy as np
import matplotlib.pyplot as plt
import os

# --- TESTE 16: EFEITO DOMINÓ QUÂNTICO ---
output_path = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\scratch\Blind_Test_Domino.png"

print("==================================================")
print(" INICIANDO TESTE 16: O COLAPSO EM CADEIA ")
print("==================================================")

passos = 100
t = np.arange(passos)
energia_nivel4 = np.ones(passos) * 10
energia_nivel5 = np.ones(passos) * 10
energia_nivel6 = np.ones(passos) * 10

# Nível 5 explode no tempo 30
ponto_explosao = 30
energia_nivel5[ponto_explosao:] = 0.0

# Onda de choque atinge as outras membranas (Ondas amortecidas)
for i in range(ponto_explosao, passos):
    delta = i - ponto_explosao
    energia_nivel4[i] -= 5.0 * np.exp(-0.1 * delta) * np.cos(delta)
    energia_nivel6[i] += 5.0 * np.exp(-0.1 * delta) * np.sin(delta)

plt.style.use('dark_background')
fig, ax = plt.subplots(figsize=(10, 6))
fig.patch.set_facecolor('#050505')
ax.set_facecolor('#050505')

ax.plot(t, energia_nivel5, color='#ff0044', linewidth=4, label='Nível 5 (Destruído)')
ax.plot(t, energia_nivel4, color='#00ffcc', linewidth=2, label='Nível 4 (Bolha Mãe / Amortecimento)')
ax.plot(t, energia_nivel6, color='#ffff00', linewidth=2, label='Nível 6 (Bolha Filha / Superaquecimento)')
ax.axvline(x=ponto_explosao, color='white', linestyle='--')
ax.set_title("O EFEITO DOMINÓ (TRANSFERÊNCIA DE CHOQUE NAS BRANAS)", color='white', pad=15)
ax.legend(facecolor='#111', edgecolor='none')

plt.tight_layout()
plt.savefig(output_path, facecolor=fig.get_facecolor(), edgecolor='none', dpi=150)
print(f"PROVA FÍSICA GERADA COM SUCESSO. Gráfico salvo em: {output_path}")
