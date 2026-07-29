import os
import math
import numpy as np
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.quantum_info import entanglement_of_formation, DensityMatrix, partial_trace

# Ouroboros Many-Body Scrambling (Termodinâmica do Bulk)
# Simula como o Interstício (Bulk) embaralha a informação (Scrambling)
# provando o Limite Holográfico de Termalização Rápida.

def generate_scrambling_circuit(num_qubits, depth, vibrato_strength=0.0):
    """
    Cria um circuito de embaralhamento caótico (análogo a um buraco negro SYK).
    Adiciona a tensão acústica (Vibrato) como uma quebra de simetria.
    """
    qc = QuantumCircuit(num_qubits)
    
    # Estado inicial: Injeta a informação em um único qubit (Q0)
    qc.x(0)
    qc.barrier()
    
    for d in range(depth):
        # 1. Rotações aleatórias (ou quase-aleatórias) para simular o caos térmico
        for i in range(num_qubits):
            qc.rx(math.pi/4, i)
            qc.ry(math.pi/3, i)
        
        # 2. Interação de Vizinhos (Ising Model / Fuso Mitótico)
        for i in range(num_qubits - 1):
            qc.cz(i, i+1)
        qc.cz(num_qubits-1, 0) # Topologia de anel fechado (Ouroboros)
        
        # 3. Interferência Fonônica (O Vibrato Cósmico)
        if vibrato_strength > 0:
            for i in range(num_qubits):
                # O vibrato distorce o espaço-tempo em Rz
                qc.rz(vibrato_strength, i)
        
        qc.barrier()
        
    return qc

def simulate_nbody():
    out_dir = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\2_Scripts_e_Simulacoes"
    os.makedirs(out_dir, exist_ok=True)
    
    N = 5 # 5 Qubits de Bulk
    max_depth = 8
    
    simulator = Aer.get_backend('statevector_simulator')
    
    purity_classic = []
    purity_vibrato = []
    
    # O vibrato de Ouroboros (O ruído acústico macroscópico)
    v_strength = math.pi / 5.0 
    
    for d in range(1, max_depth + 1):
        # Clássico
        qc_c = generate_scrambling_circuit(N, d, 0.0)
        # Ouroboros
        qc_v = generate_scrambling_circuit(N, d, v_strength)
        
        # Statevector Simulator executa exatamente a matemática pura
        job_c = simulator.run(transpile(qc_c, simulator))
        sv_c = job_c.result().get_statevector()
        
        job_v = simulator.run(transpile(qc_v, simulator))
        sv_v = job_v.result().get_statevector()
        
        # Calcular a Pureza (Purity = Tr(rho^2)) do Qubit 0 após espalhar pelo Bulk
        # Traçamos (esquecemos) os qubits 1 ao 4, deixando apenas a matriz densidade do Qubit 0
        rho_0_c = partial_trace(sv_c, [1, 2, 3, 4])
        rho_0_v = partial_trace(sv_v, [1, 2, 3, 4])
        
        # Purity cai de 1.0 (Puro) para 0.5 (Totalmente Misturado/Termalizado num buraco negro)
        purity_classic.append(np.real(np.trace(rho_0_c.data @ rho_0_c.data)))
        purity_vibrato.append(np.real(np.trace(rho_0_v.data @ rho_0_v.data)))

    # Plotar Resultados de Termalização
    fig, ax = plt.subplots(figsize=(8, 6))
    depths = range(1, max_depth + 1)
    
    ax.plot(depths, purity_classic, marker='o', label='Bulk Clássico (Buraco Negro Padrão)', color='black')
    ax.plot(depths, purity_vibrato, marker='s', linestyle='--', label='Bulk Fonônico (Vibrato Ouroboros)', color='orange')
    
    ax.axhline(0.5, color='red', linestyle=':', label='Limite de Termalização Máxima (Scrambling)')
    
    ax.set_xlabel('Profundidade do Circuito Quântico (Tempo Holográfico)')
    ax.set_ylabel('Pureza do Qubit 0 ($Tr(\\rho^2)$)')
    ax.set_title('Termodinâmica do Bulk N-Body: Espalhamento da Informação')
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    fig.savefig(os.path.join(out_dir, "nbody_scrambling_results.png"))
    
    # Salvar desenho de um dos circuitos
    qc_v_draw = generate_scrambling_circuit(N, 2, v_strength)
    fig_circ = qc_v_draw.draw(output='mpl', style='clifford')
    fig_circ.savefig(os.path.join(out_dir, "quantum_circuit_nbody.png"))
    
    print("Simulação V2 (Many-Body) finalizada com sucesso!")

if __name__ == "__main__":
    simulate_nbody()
