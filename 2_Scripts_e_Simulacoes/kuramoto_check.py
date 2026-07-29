import numpy as np
import networkx as nx
from scipy.integrate import odeint

def kuramoto_deriv(theta, t, omega, K, A):
    theta_j, theta_i = np.meshgrid(theta, theta)
    interaction = A * np.sin(theta_j - theta_i)
    return omega + (K / len(theta)) * np.sum(interaction, axis=1)

def calculate_order_parameter(theta):
    return np.abs(np.mean(np.exp(1j * theta)))

def generate_ouroboros_network(N, p_intra, p_inter):
    A = np.zeros((N, N))
    groups = {
        '147': [i for i in range(N) if (i % 9 + 1) in [1, 4, 7]],
        '258': [i for i in range(N) if (i % 9 + 1) in [2, 5, 8]],
        '369': [i for i in range(N) if (i % 9 + 1) in [3, 6, 9]]
    }
    for g_name, nodes in groups.items():
        for i in nodes:
            for j in nodes:
                if i < j and np.random.rand() < p_intra:
                    A[i, j] = A[j, i] = 1
    for i in groups['369']:
        for j in groups['147'] + groups['258']:
            if np.random.rand() < p_inter:
                A[i, j] = A[j, i] = 1
    return A

def get_max_slope(A, K_values, t, omega):
    N = A.shape[0]
    theta0 = np.random.uniform(0, 2 * np.pi, N)
    R = []
    for K in K_values:
        theta_t = odeint(kuramoto_deriv, theta0, t, args=(omega, K, A))
        theta0 = theta_t[-1]
        R.append(calculate_order_parameter(theta0))
    dR_dK = np.diff(R) / np.diff(K_values)
    return np.max(dR_dK), R

np.random.seed(42)
N = 100 # Reduced for speed
A_ouro = generate_ouroboros_network(N, p_intra=0.8, p_inter=0.05)
avg_degree = np.mean(np.sum(A_ouro, axis=0))
p_er = avg_degree / (N - 1)
A_er = nx.to_numpy_array(nx.erdos_renyi_graph(N, p_er))
A_sf = nx.to_numpy_array(nx.barabasi_albert_graph(N, int(avg_degree/2)))

omega = np.random.uniform(-1, 1, N)
t = np.linspace(0, 20, 100)
K_values = np.linspace(0, 10, 40)

max_slope_ouro, _ = get_max_slope(A_ouro, K_values, t, omega)
max_slope_er, _ = get_max_slope(A_er, K_values, t, omega)
max_slope_sf, _ = get_max_slope(A_sf, K_values, t, omega)

print(f"Max slope Ouroboros: {max_slope_ouro:.4f}")
print(f"Max slope Erdos-Renyi: {max_slope_er:.4f}")
print(f"Max slope Scale-Free: {max_slope_sf:.4f}")
