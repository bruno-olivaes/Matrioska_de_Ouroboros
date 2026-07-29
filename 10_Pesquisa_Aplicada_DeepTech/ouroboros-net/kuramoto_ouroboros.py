import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
from scipy.integrate import odeint
import warnings
warnings.filterwarnings('ignore')

print("=== INICIANDO ARENA DE SIMULAÇÃO (COLISEU DAS REDES) ===")
print("Injetando caos: 24 osciladores com frequências naturais randômicas...")

# Equação Diferencial do Modelo de Kuramoto
def kuramoto_deriv(theta, t, omega, K, A):
    N = len(theta)
    dtheta = np.zeros(N)
    for i in range(N):
        coupling = 0
        for j in range(N):
            if A[i, j] > 0:
                coupling += A[i, j] * np.sin(theta[j] - theta[i])
        dtheta[i] = omega[i] + (K / N) * coupling
    return dtheta

# Medidor de Ordem (0 = Caos total, 1 = Sincronização Perfeita)
def order_parameter(theta):
    return np.abs(np.mean(np.exp(1j * theta)))

N = 24 # 24 nós para bater com o Período de Pisano

# 1. CRIANDO A REDE ALEATÓRIA (Padrão da Indústria)
print("Construindo Rede Aleatória (Erdos-Renyi)...")
G_random = nx.erdos_renyi_graph(N, 0.4)
A_random = nx.to_numpy_array(G_random)

# 2. CRIANDO A REDE OUROBOROS (Topologia Restrita Módulo-9)
print("Construindo Rede Ouroboros (Triádica Módulo-9)...")
G_ouro = nx.Graph()
G_ouro.add_nodes_from(range(N))
# Base ring (para não quebrar a rede)
for i in range(N):
    G_ouro.add_edge(i, (i+1)%N)
# Conexões Módulo-9 restritas (O "Fechamento Triádico")
for i in range(N):
    for j in range(i+1, N):
        if abs(i - j) % 9 in [3, 6, 0]:
            G_ouro.add_edge(i, j)
            
A_ouro = nx.to_numpy_array(G_ouro)

# Parâmetros Universais Cegos
t = np.linspace(0, 40, 1000)
omega = np.random.normal(0, 1.5, N) # Frequências aleatórias sujas (Caos)
theta0 = np.random.uniform(0, 2*np.pi, N) # Fases iniciais aleatórias
K = 3.5 # Força de acoplamento da rede

print("\nSimulando a Física da Rede Aleatória...")
theta_random = odeint(kuramoto_deriv, theta0, t, args=(omega, K, A_random))
r_random = [order_parameter(th) for th in theta_random]

print("Simulando a Física da Rede Ouroboros...")
theta_ouro = odeint(kuramoto_deriv, theta0, t, args=(omega, K, A_ouro))
r_ouro = [order_parameter(th) for th in theta_ouro]

print("\nGerando gráficos de resultados...")
plt.figure(figsize=(12, 7))
plt.plot(t, r_random, label="Rede Aleatória (Caos Controlado)", color='red', alpha=0.7, linewidth=2)
plt.plot(t, r_ouro, label="Topologia Ouroboros (Resiliência Módulo-9)", color='blue', linewidth=3)
plt.axhline(y=0.9, color='green', linestyle='--', label='Limiar de Sincronização Explosiva')

plt.title("Teste Cego de Sincronização: Aleatório vs Ouroboros\n(Mesmas Condições Iniciais de Caos)", fontsize=14, pad=20)
plt.xlabel("Tempo (Evolução do Sistema)", fontsize=12)
plt.ylabel("Ordem de Sincronização (0 = Caos, 1 = Uníssono)", fontsize=12)
plt.legend(loc='lower right', fontsize=11)
plt.grid(True, linestyle='--', alpha=0.6)
plt.style.use('dark_background')

plt.tight_layout()
plt.savefig("resultado_kuramoto_ouroboros.png", dpi=300)
print("=== SUCESSO! Gráfico salvo em 'resultado_kuramoto_ouroboros.png' ===")
