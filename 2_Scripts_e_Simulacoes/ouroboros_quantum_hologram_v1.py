import os
import math
import numpy as np
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram

# Ouroboros Quantum Teleportation (Tese 10 & 12)
# Simula a transferência de informação da borda do holograma para o bulk
# sob interferência fonônica (A Equação do Vibrato).

def build_ouroboros_circuit(vibrato_phase):
    """
    Constrói o circuito de teletransporte.
    q0: Informação na Borda (Brana)
    q1: Boca do Buraco de Minhoca na Borda
    q2: Boca do Buraco de Minhoca no Córtex (Bulk)
    """
    qc = QuantumCircuit(3, 3)
    
    # 1. Preparar a Informação na Borda (q0) num estado superposto específico
    # Ex: Rotação Ry para criar um estado |psi> diferente de |0>
    qc.ry(math.pi/3, 0)
    qc.barrier()
    
    # 2. Criar o Emaranhamento do Bulk (O Fuso Mitótico ER=EPR) entre q1 e q2
    qc.h(1)
    qc.cx(1, 2)
    qc.barrier()
    
    # 3. INTERFERÊNCIA FONÔNICA DE OUROBOROS
    # O Córtex (q2) sofre o ruído acústico do Vibrato (A Tensão de Hubble)
    # Rz introduz a distorção termodinâmica de fase
    qc.rz(vibrato_phase, 2)
    qc.barrier()
    
    # 4. Teletransporte: Medição de Bell na Borda (q0 e q1)
    qc.cx(0, 1)
    qc.h(0)
    qc.barrier()
    
    # 5. Correção (Deferred Measurement Principle)
    # Em vez de correção clássica, usamos a correção quântica equivalente
    qc.cx(1, 2)
    qc.cz(0, 2)
    
    # Medir o resultado final do Córtex e da Borda
    qc.measure([0,1,2], [0,1,2])
    
    return qc

def simulate_hologram():
    out_dir = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\2_Scripts_e_Simulacoes"
    os.makedirs(out_dir, exist_ok=True)
    
    # Simulação 1: Sem ruído fonônico (Físico Clássica/Perfeita)
    qc_perfect = build_ouroboros_circuit(0.0)
    
    # Simulação 2: Pico da Crista do Vibrato (Tensão de Hubble Máxima)
    # A_{bulk} * sin(...) = Fase destrutiva
    qc_vibrato = build_ouroboros_circuit(math.pi / 2.5) 
    
    # Salvar desenho do circuito
    fig_circ = qc_vibrato.draw(output='mpl', style='clifford')
    fig_circ.savefig(os.path.join(out_dir, "quantum_circuit_vibrato.png"))
    
    simulator = Aer.get_backend('qasm_simulator')
    
    # Rodar Perfect
    compiled_perfect = transpile(qc_perfect, simulator)
    job_perfect = simulator.run(compiled_perfect, shots=2000)
    res_perfect = job_perfect.result().get_counts()
    
    # Rodar Vibrato
    compiled_vibrato = transpile(qc_vibrato, simulator)
    job_vibrato = simulator.run(compiled_vibrato, shots=2000)
    res_vibrato = job_vibrato.result().get_counts()
    
    # Filtrar resultados apenas para o q2 (o bit mais significativo no qiskit out)
    def extract_q2(counts):
        q2_counts = {'0': 0, '1': 0}
        for state, count in counts.items():
            # state é 'q2 q1 q0'
            q2_val = state[0] 
            q2_counts[q2_val] += count
        return q2_counts
    
    q2_perf = extract_q2(res_perfect)
    q2_vib = extract_q2(res_vibrato)
    
    # Plotar comparação
    fig, ax = plt.subplots(figsize=(8, 6))
    labels = ['Estado |0>', 'Estado |1>']
    
    perf_vals = [q2_perf['0'], q2_perf['1']]
    vib_vals = [q2_vib['0'], q2_vib['1']]
    
    x = np.arange(len(labels))
    width = 0.35
    
    ax.bar(x - width/2, perf_vals, width, label='Teoria Clássica (Silêncio)', color='navy')
    ax.bar(x + width/2, vib_vals, width, label='Modelo Ouroboros (Vibrato Fonônico)', color='crimson')
    
    ax.set_ylabel('Frequência de Medição (Shots)')
    ax.set_title('Teletransporte Holográfico: Impacto do Fônon Cósmico no Córtex Negro')
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.legend()
    
    fig.savefig(os.path.join(out_dir, "hologram_teleport_results.png"))
    print(f"Arquivos salvos em {out_dir}")
    print("Sucesso!")

if __name__ == "__main__":
    simulate_hologram()
