import numpy as np
import matplotlib.pyplot as plt
import os

# --- TESTE 3: O CONTÁGIO DE EGRÉGORAS (MODELO DE KURAMOTO) ---
output_path = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\scratch\Blind_Test_Kuramoto.png"

print("==================================================")
print(" INICIANDO TESTE 3: A TERMODINÂMICA DA EGRÉGORA ")
print("==================================================")

# Parâmetros da Sociedade (Rede)
N = 1000  # 1.000 mentes (bolhas individuais)
dt = 0.05
passos = 1000
K = 2.5 # Força de acoplamento da rede (A "pressão social" natural do Bulk)

# Frequências naturais aleatórias (Opiniões diferentes / Caos)
omega = np.random.normal(loc=0.0, scale=1.0, size=N)
# Fases iniciais aleatórias (Desordem total)
theta = np.random.uniform(0, 2 * np.pi, N)

# A Mente "Vírus" (O SysAdmin que atingiu o Vazio/Logos)
# Vamos pegar 5% da população (Os "Magistas") e forçá-los numa harmônica constante e inquebrável
elite_size = int(N * 0.05)
omega[:elite_size] = 0.0  # Frequência centralizada pura

ordem_R = []

def calcular_ordem_parametro(theta):
    # Calcula quão sincronizadas as mentes estão (0 = Caos total, 1 = Egrégora Perfeita)
    z = np.mean(np.exp(1j * theta))
    return np.abs(z), np.angle(z)

print("Simulando a Transição de Fase na DMN da Rede...")

for t in range(passos):
    r, psi = calcular_ordem_parametro(theta)
    ordem_R.append(r)
    
    # A equação de Kuramoto: d(theta)/dt = omega + K/N * sum(sin(theta_j - theta_i))
    # Em forma de campo médio, isso colapsa para: d(theta)/dt = omega + K * r * sin(psi - theta)
    dtheta = omega + K * r * np.sin(psi - theta)
    
    # A Elite (Logos) não sofre influência externa, a vontade deles é absoluta (Efeito Pickering mental)
    dtheta[:elite_size] = 0 
    
    theta = theta + dtheta * dt

print("Geração do Gráfico Termodinâmico...")

# Renderização do Teste
plt.style.use('dark_background')
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
fig.patch.set_facecolor('#050505')

# Gráfico 1: A Rampa de Sincronização
ax1.set_facecolor('#050505')
ax1.plot(ordem_R, color='#00ffcc', linewidth=3)
ax1.set_title("O Arrasto da Egrégora (Transição de Fase Macroscópica)", color='white', pad=15)
ax1.set_xlabel("Ciclos de Tempo (Avanço do Logos)", color='#aaa')
ax1.set_ylabel("Parâmetro de Ordem (0 = Caos, 1 = Sincronia Total)", color='#aaa')
ax1.grid(color='#222', linestyle='--')
# Marcando a explosão memética
ax1.axhline(y=0.9, color='#ff0044', linestyle=':', label='Domínio Completo da Sociedade')
ax1.legend(facecolor='#111', edgecolor='none', labelcolor='white')

# Gráfico 2: Radar de Distribuição Final de Fases
ax2 = plt.subplot(1, 2, 2, polar=True)
ax2.set_facecolor('#050505')

# Mentes "Normais" (Convertidas pela Egrégora)
ax2.scatter(theta[elite_size:], np.ones(N - elite_size), color='#aaa', alpha=0.3, s=20, label='Mentes Convertidas')
# O Vírus/Elite (Logos)
ax2.scatter(theta[:elite_size], np.ones(elite_size), color='#ff0044', s=100, label='A Semente Ouroboros (O Logos)')

ax2.set_title("Estado Final da Sociedade (Colapso Gravitacional em Único Ponto)", color='white', pad=20)
ax2.set_rticks([])
ax2.legend(loc='lower left', bbox_to_anchor=(-0.1, -0.1), facecolor='#111', edgecolor='none', labelcolor='white')

plt.tight_layout()
plt.savefig(output_path, facecolor=fig.get_facecolor(), edgecolor='none', dpi=150)
print(f"PROVA FÍSICA GERADA COM SUCESSO. Gráfico salvo em: {output_path}")
