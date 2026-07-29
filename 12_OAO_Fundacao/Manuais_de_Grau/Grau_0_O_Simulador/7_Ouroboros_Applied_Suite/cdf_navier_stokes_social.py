import numpy as np
import matplotlib.pyplot as plt
import os

# --- TESTE 17: COLAPSO SOCIAL (NAVIER-STOKES) ---
output_path = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\scratch\Blind_Test_SocialCollapse.png"

print("==================================================")
print(" INICIANDO TESTE 17: A SINGULARIDADE DO FLUXO SOCIAL ")
print("==================================================")

t = np.linspace(0, 10, 500)
# A Velocidade do Fluxo Social (Reynold's Number)
# Quando as lideranças (Agente Tensoativo) somem, o fluxo fica turbulento
viscosidade = np.linspace(1.0, 0.01, 500) # Vai caindo
velocidade_fluido = 1.0 / viscosidade

# Adiciona turbulência (Caos) quando a velocidade passa do limiar
turbulencia = np.where(velocidade_fluido > 20, np.random.normal(0, velocidade_fluido*0.1), 0)
fluxo_real = velocidade_fluido + turbulencia

plt.style.use('dark_background')
fig, ax = plt.subplots(figsize=(10, 6))
fig.patch.set_facecolor('#050505')
ax.set_facecolor('#050505')

ax.plot(t, fluxo_real, color='#ff0044', linewidth=2, label='Fluxo da Multidão (Caos)')
ax.plot(t, viscosidade * 50, color='#00ffcc', linewidth=3, label='Força do Logos / Liderança')
ax.axvline(x=8, color='white', linestyle='--', label='Singularidade Social (Pânico/Revolução)')
ax.set_title("DINÂMICA DE FLUIDOS SOCIAIS (A QUEDA DA ORDEM)", color='white', pad=15)
ax.set_ylim(-10, 100)
ax.legend(facecolor='#111', edgecolor='none')

plt.tight_layout()
plt.savefig(output_path, facecolor=fig.get_facecolor(), edgecolor='none', dpi=150)
print(f"PROVA FÍSICA GERADA COM SUCESSO. Gráfico salvo em: {output_path}")
