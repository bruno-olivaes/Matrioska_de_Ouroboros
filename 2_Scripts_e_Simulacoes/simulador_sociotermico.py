import numpy as np
import matplotlib.pyplot as plt
import os

# Parametros da Simulacao
STEPS = 500
MASS_INITIAL_A = 10000.0  # Rede Aberta (Sociedade Geral)
MASS_INITIAL_B = 10000.0  # Bolha Fechada (Seita Isolada)
ALPHA = 0.5               # Constante de Acoplamento de Informacao

mass_a = np.zeros(STEPS)
mass_b = np.zeros(STEPS)
mass_a[0] = MASS_INITIAL_A
mass_b[0] = MASS_INITIAL_B

print("Iniciando Simulação Sociotérmica (Decaimento de Hawking Memético)...")

# Motor Principal (Tese 1)
for t in range(1, STEPS):
    # REDE ABERTA (Troca de massa de dados constantamente com o mundo exterior)
    # Entra informacao (membros/tráfego) = sai informacao
    mass_a[t] = mass_a[t-1] + np.random.normal(0, 10) # Estabilidade estocastica
    
    # REDE FECHADA (Buraco Negro Memético - Seita Isolada)
    # Radiação de Hawking T_h proporcional a 1/M. 
    # A taxa de perda de massa (dm/dt) é proporcional a -T_h^4 (pela lei de Stefan-Boltzmann) -> decaimento nao-linear.
    # Evaporacao: dm/dt = - C / M^2
    if mass_b[t-1] > 50: # Evita divisao por zero e simula morte do grupo
        loss_rate = 5000000.0 / (mass_b[t-1] ** 2) # Decaimento Ouroboros (Bekenstein-Hawking termico)
        mass_b[t] = mass_b[t-1] - loss_rate
    else:
        mass_b[t] = 0 # O Buraco Negro Social evaporou completamente

# Geracao dos Resultados Gráficos
fig, ax = plt.subplots(figsize=(10, 6))

ax.plot(mass_a, label="Rede Aberta (Tráfego Externo Constante)", color='#00ffcc', linewidth=2.5, alpha=0.9)
ax.plot(mass_b, label="Bolha Isolada (Evaporação de Hawking)", color='#ff3366', linewidth=2.5, linestyle='--')

ax.set_title("Termodinâmica de Redes (Sociofísica da Matéria Escura Memética)", fontsize=16, color='white', pad=20)
ax.set_xlabel("Ciclos de Tempo (Iterações Sociais)", fontsize=12, color='white')
ax.set_ylabel("Massa do Grafo (População da Câmara de Eco)", fontsize=12, color='white')
ax.set_facecolor('#111111')
fig.patch.set_facecolor('#111111')
ax.tick_params(colors='white')
ax.grid(color='#333333', linestyle='-', linewidth=0.5)

legend = ax.legend(facecolor='#222222', edgecolor='white')
for text in legend.get_texts():
    text.set_color("white")

# Salvar e concluir
save_path = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\2_Scripts_e_Simulacoes\simulacao_sociotermica_hawking.png"
os.makedirs(os.path.dirname(save_path), exist_ok=True)
plt.savefig(save_path, facecolor=fig.get_facecolor(), dpi=200, bbox_inches='tight')

print(f"Simulação concluída. Gráfico de decaimento salvo em: {save_path}")
