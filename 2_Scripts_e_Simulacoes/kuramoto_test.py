import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
from scipy.integrate import odeint
import os

# Simulador de Kuramoto: Sincronização Explosiva
# Compara Topologia Ouroboros vs Erdos-Renyi vs Scale-Free

def kuramoto_deriv(theta, t, omega, K, A):
    N = len(theta)
    # Theta is a vector of phases
    # A is the adjacency matrix
    # Sum_j A_ij * sin(theta_j - theta_i)
    theta_j, theta_i = np.meshgrid(theta, theta)
    interaction = A * np.sin(theta_j - theta_i)
    dtheta = omega + (K / N) * np.sum(interaction, axis=1)
    return dtheta

def calculate_order_parameter(theta):
    return np.abs(np.mean(np.exp(1j * theta)))

def generate_ouroboros_network(N, p_intra, p_inter):
    A = np.zeros((N, N))
    groups = {
        '147': [i for i in range(N) if (i % 9 + 1) in [1, 4, 7]],
        '258': [i for i in range(N) if (i % 9 + 1) in [2, 5, 8]],
        '369': [i for i in range(N) if (i % 9 + 1) in [3, 6, 9]]
    }
    
    # Conexões intra-grupo
    for g_name, nodes in groups.items():
        for i in nodes:
            for j in nodes:
                if i < j and np.random.rand() < p_intra:
                    A[i, j] = 1
                    A[j, i] = 1
                    
    # Conexões inter-grupo (369 funciona como ponte/âncora para 147 e 258)
    for i in groups['369']:
        for j in groups['147'] + groups['258']:
            if np.random.rand() < p_inter:
                A[i, j] = 1
                A[j, i] = 1
                
    G = nx.from_numpy_array(A)
    return G, A

def simulate_kuramoto(A, K_values, t, omega):
    N = A.shape[0]
    R_forward = []
    
    # Adiabatically increase K (Forward continuation)
    theta0 = np.random.uniform(0, 2 * np.pi, N)
    
    for K in K_values:
        # Resolve EDO
        theta_t = odeint(kuramoto_deriv, theta0, t, args=(omega, K, A))
        # Usa o estado final como estado inicial para o próximo K
        theta0 = theta_t[-1]
        
        # Calcula R no estado final
        R_steady = calculate_order_parameter(theta_t[-1])
        R_forward.append(R_steady)
        
    return R_forward

def main():
    print("="*60)
    print(" INICIANDO TESTE CEGO: SINCRONIZAÇÃO DE KURAMOTO ")
    print("="*60)
    
    N = 270 # 30 de cada número de 1 a 9
    
    # 1. Gerar Topologia Ouroboros
    # P_intra alto para formar ilhas, P_inter baixo para âncora
    G_ouro, A_ouro = generate_ouroboros_network(N, p_intra=0.8, p_inter=0.05)
    avg_degree = np.mean([d for n, d in G_ouro.degree()])
    print(f"Topologia Ouroboros gerada. Grau médio: {avg_degree:.2f}")
    
    # 2. Gerar Topologia Erdos-Renyi equivalente
    p_er = avg_degree / (N - 1)
    G_er = nx.erdos_renyi_graph(N, p_er)
    A_er = nx.to_numpy_array(G_er)
    print(f"Topologia Erdos-Renyi gerada. Grau médio: {np.mean([d for n, d in G_er.degree()]):.2f}")
    
    # 3. Gerar Topologia Scale-Free (Barabási-Albert) equivalente
    m = int(avg_degree / 2)
    G_sf = nx.barabasi_albert_graph(N, m)
    A_sf = nx.to_numpy_array(G_sf)
    print(f"Topologia Scale-Free gerada. Grau médio: {np.mean([d for n, d in G_sf.degree()]):.2f}")
    
    # Frequências naturais (omega) uniformemente distribuídas entre -1 e 1
    np.random.seed(42)
    omega = np.random.uniform(-1, 1, N)
    
    # Parâmetros de simulação
    t = np.linspace(0, 50, 200) # Tempo por passo de K
    K_values = np.linspace(0, 15, 60) # Valores de acoplamento
    
    print("\nSimulando Ouroboros...")
    R_ouro = simulate_kuramoto(A_ouro, K_values, t, omega)
    
    print("Simulando Erdos-Renyi...")
    R_er = simulate_kuramoto(A_er, K_values, t, omega)
    
    print("Simulando Scale-Free...")
    R_sf = simulate_kuramoto(A_sf, K_values, t, omega)
    
    # Plotting
    plt.figure(figsize=(10, 6))
    plt.plot(K_values, R_ouro, 'r-', linewidth=2, label='Ouroboros (Mod-9)')
    plt.plot(K_values, R_er, 'b--', linewidth=2, label='Erdos-Renyi (Random)')
    plt.plot(K_values, R_sf, 'g:', linewidth=2, label='Barabási-Albert (Scale-Free)')
    
    plt.title('Transição de Sincronização de Kuramoto (Teste Cego)', fontsize=14)
    plt.xlabel('Força de Acoplamento (K)', fontsize=12)
    plt.ylabel('Parâmetro de Ordem (R)', fontsize=12)
    plt.legend(fontsize=12)
    plt.grid(True, alpha=0.3)
    
    output_path = r'c:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\Descobertas\kuramoto_explosivo_comparacao.png'
    plt.savefig(output_path, dpi=150)
    print(f"\nResultados salvos em: {output_path}")
    print("\nTeste concluído. Verifique o gráfico para observar se a topologia Ouroboros exibe transição abrupta (Explosiva) comparada às outras.")

if __name__ == "__main__":
    main()
