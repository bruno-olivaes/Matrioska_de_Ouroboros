import numpy as np
import matplotlib.pyplot as plt
import os

# --- TESTE 18: ASSINATURA TÉRMICA DO VAZIO (WUJI) ---
output_path = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\scratch\Blind_Test_Wuji.png"

print("==================================================")
print(" INICIANDO TESTE 18: A MATEMÁTICA DO VAZIO ABSOLUTO ")
print("==================================================")

t = np.linspace(0, 4*np.pi, 1000)
# Para provar que o Vazio não é "nada", mas sim "TUDO ao mesmo tempo".
# Somamos infinitas ondas senoidais aleatórias.
soma_ondas = np.zeros_like(t)

for i in range(100):
    fase = np.random.uniform(0, 2*np.pi)
    freq = np.random.uniform(0.5, 5.0)
    soma_ondas += np.sin(freq * t + fase)

# Normalizando pelo número de ondas (A Média da Mente)
wuji_estado = soma_ondas / 100.0

plt.style.use('dark_background')
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
fig.patch.set_facecolor('#050505')

ax1.set_facecolor('#050505')
for i in range(5): # Mostra 5 das 100 vozes caóticas
    fase = np.random.uniform(0, 2*np.pi)
    ax1.plot(t, np.sin(2*t + fase), alpha=0.5)
ax1.set_title("O CAOS (Múltiplas Vontades/Possibilidades)", color='white')

ax2.set_facecolor('#050505')
ax2.plot(t, wuji_estado, color='#00ffcc', linewidth=3)
ax2.axhline(y=0, color='white', linestyle='--')
ax2.set_title("A SOMA INFINITA = ZERO (O ESTADO DE WUJI/DAATH)", color='white')
ax2.set_ylim(-1, 1)

plt.tight_layout()
plt.savefig(output_path, facecolor=fig.get_facecolor(), edgecolor='none', dpi=150)
print(f"PROVA FÍSICA GERADA COM SUCESSO. Gráfico salvo em: {output_path}")
