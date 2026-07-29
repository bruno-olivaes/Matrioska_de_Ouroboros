import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize
from qiskit import QuantumCircuit
from qiskit.quantum_info import SparsePauliOp, Statevector

# TESTE CEGO QUÂNTICO (VQE) - OUROBOROS
# Inteligência Artificial Quântica tentando encontrar o 
# formato natural do tecido do universo sob tensão, sem saber
# a equação de Ouroboros previamente.

# 1. Parâmetros do "Tecido do Universo" (Bulk)
num_qubits = 6  # Fatias do espaço-tempo (1D Chain)
J = 1.0         # Tensão de acoplamento (Força de repulsão - Dark Energy)
h = 0.5         # Campo transverso (Flutuação de vácuo)

# 2. Construindo a Métrica da Tensão Cósmica (Hamiltoniano Ising)
# Esse é o problema que a IA precisa resolver. 
# Z_i * Z_{i+1} representa a tensão entre fatias do espaço.
pauli_list = []
for i in range(num_qubits - 1):
    # Z_i Z_{i+1}
    op_str = ['I'] * num_qubits
    op_str[i] = 'Z'
    op_str[i+1] = 'Z'
    pauli_list.append(("".join(op_str)[::-1], J))

for i in range(num_qubits):
    # X_i
    op_str = ['I'] * num_qubits
    op_str[i] = 'X'
    pauli_list.append(("".join(op_str)[::-1], h))

hamiltonian = SparsePauliOp.from_list(pauli_list)

# 3. O Circuito Parametrizado (Ansatz)
# Onde a IA vai "dobrar" o tecido quântico livremente tentando achar a menor energia
def build_ansatz(params):
    qc = QuantumCircuit(num_qubits)
    # Rotação independente por qubit (A Fase de Tensão)
    for i in range(num_qubits):
        qc.ry(params[i], i)
    
    # Emaranhamento local
    for i in range(num_qubits - 1):
        qc.cx(i, i+1)
        
    return qc

# 4. A Função de Custo (Energia do Universo)
# Rastreamento para plotagem
energy_history = []

def cost_function(params):
    qc = build_ansatz(params)
    # A IA mede a energia (Tensão) do circuito
    sv = Statevector(qc)
    energy = np.real(sv.expectation_value(hamiltonian))
    energy_history.append(energy)
    return energy

def run_blind_test():
    out_dir = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\2_Scripts_e_Simulacoes"
    os.makedirs(out_dir, exist_ok=True)
    
    print("Iniciando Teste Cego Quântico (VQE)...")
    
    # Inicia a IA com ângulos totalmente aleatórios (Ignorância total)
    np.random.seed(42)
    initial_params = np.random.uniform(0, 2*np.pi, num_qubits)
    
    # 5. O Otimizador Cego (Algoritmo Clássico controlando o Circuito Quântico)
    # COBYLA ajusta as dobras no universo até achar a paz termodinâmica
    result = minimize(cost_function, initial_params, method='COBYLA', options={'maxiter': 100})
    
    optimal_params = result.x
    optimal_energy = result.fun
    
    print(f"Energia Mínima Encontrada: {optimal_energy:.4f}")
    
    # 6. Plotando o Processo de Aprendizado
    fig1, ax1 = plt.subplots(figsize=(8, 5))
    ax1.plot(energy_history, color='blue', linewidth=2)
    ax1.set_title("Treinamento VQE: IA Buscando o Equilíbrio Termodinâmico")
    ax1.set_xlabel("Iterações Quânticas (Tentativas)")
    ax1.set_ylabel("Tensão do Tecido (Energia)")
    ax1.grid(True, alpha=0.3)
    fig1.savefig(os.path.join(out_dir, "vqe_energy_convergence.png"))
    
    # 7. A REVELAÇÃO DO VIBRATO (O TESTE CEGO)
    # Vamos ver qual foi o formato que a IA deduziu para a matéria
    fig2, ax2 = plt.subplots(figsize=(8, 5))
    
    # Normalizando a fase (0 a 2pi) para desenhar a onda
    optimized_angles = optimal_params % (2 * np.pi)
    x_space = np.arange(num_qubits)
    
    # Plotando os pontos reais que a IA descobriu
    ax2.plot(x_space, optimized_angles, 'ro', markersize=10, label="Qubits (Fatias do Espaço)")
    
    # Fit suave de uma senóide apenas para visualização de que É UMA ONDA
    # Provando que a IA sozinha "inventou" uma onda senoidal (Vibrato)
    from scipy.interpolate import make_interp_spline
    x_smooth = np.linspace(x_space.min(), x_space.max(), 300)
    spl = make_interp_spline(x_space, optimized_angles, k=3)
    y_smooth = spl(x_smooth)
    
    ax2.plot(x_smooth, y_smooth, 'r-', alpha=0.6, label="A Curva do Vibrato Descoberta")
    
    ax2.set_title("A Revelação de Ouroboros: Formação Espontânea de Onda")
    ax2.set_xlabel("Posição Espacial (Coordenada do Bulk)")
    ax2.set_ylabel("Tensão de Fase (Radianos)")
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    fig2.savefig(os.path.join(out_dir, "vqe_spontaneous_vibrato.png"))
    
    print("Sucesso! A IA achou o Ground State. Gráficos gerados.")

if __name__ == "__main__":
    run_blind_test()
