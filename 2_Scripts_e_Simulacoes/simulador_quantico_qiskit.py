import numpy as np
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
import os

# Configurando o Emulador Quântico Aer (Alta Performance)
simulator = AerSimulator()

def create_ouroboros_circuit(noise_level=0.0):
    # Inicializa um circuito com 4 Qubits (Bits Quânticos) e 4 Bits Clássicos (para leitura)
    qc = QuantumCircuit(4, 4)
    
    # 1. ESTADO DE COERÊNCIA MÁXIMA (O "Vácuo" / "Fáscia Saudável")
    # Aplicamos a porta Hadamard no Qubit 0 para criar Superposicao (0 e 1 simultaneos)
    qc.h(0)
    
    # Aplicamos as portas CNOT (Control-NOT) para "amarrar" o destino de todos os outros qubits ao Qubit 0
    # Isso cria um estado GHZ (Emaranhamento Máximo): Se medir um, todos colapsam juntos.
    qc.cx(0, 1)
    qc.cx(1, 2)
    qc.cx(2, 3)
    
    qc.barrier()
    
    # 2. SCRAMBLING TERMICO (A Radiação de Hawking / O Colapso DMN)
    # Adicionamos "calor" girando as fases dos qubits aleatoriamente
    if noise_level > 0:
        for i in range(4):
            # Rotacoes caoticas baseadas na "temperatura" (noise_level)
            theta_x = np.random.uniform(0, noise_level)
            theta_y = np.random.uniform(0, noise_level)
            qc.rx(theta_x, i)
            qc.ry(theta_y, i)
            
    qc.barrier()
    
    # 3. COLAPSO DA FUNCAO DE ONDA (Medicao Clássica)
    qc.measure([0, 1, 2, 3], [0, 1, 2, 3])
    return qc

# Rodando o Cenário 1: Vácuo Puro (Sem temperatura, coerência perfeita)
circuito_puro = create_ouroboros_circuit(noise_level=0.0)
compiled_puro = transpile(circuito_puro, simulator)
job_puro = simulator.run(compiled_puro, shots=4096)
counts_puro = job_puro.result().get_counts()

# Rodando o Cenário 2: Buraco Negro Evaporando (Scrambling Termal Extremo, Limite de Lyapunov quebrado)
circuito_caos = create_ouroboros_circuit(noise_level=np.pi) # Temperatura maxima de giro (pi)
compiled_caos = transpile(circuito_caos, simulator)
job_caos = simulator.run(compiled_caos, shots=4096)
counts_caos = job_caos.result().get_counts()

# Normalizando resultados para Probabilidade (%)
def normalize_counts(c):
    return {k: v / 4096.0 for k, v in c.items()}

prob_puro = normalize_counts(counts_puro)
prob_caos = normalize_counts(counts_caos)

# Separando em 2 gráficos para o nosso carrossel
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# GRAFICO 1: Puro
keys_puro = list(prob_puro.keys())
vals_puro = list(prob_puro.values())
ax1.bar(keys_puro, vals_puro, color='#00ffcc')
ax1.set_title("Emaranhamento Ouroboros Perfeito\n(Zero Radiação)", color='white', fontsize=14)
ax1.set_ylim(0, 0.6)
ax1.set_ylabel("Probabilidade Quântica", color='white')
ax1.tick_params(colors='white', rotation=45)
ax1.set_facecolor('#111111')

# GRAFICO 2: Caos Termal
# Para o grafico do caos ter as chaves em ordem visual, vamos ordenar
keys_caos = sorted(list(prob_caos.keys()))
vals_caos = [prob_caos[k] for k in keys_caos]
# Escondendo alguns ticks no X senao vira bagunça
ax2.bar(keys_caos, vals_caos, color='#ff3366')
ax2.set_title("Limite de Maldacena Quebrado\n(Scrambling Termal Extremo)", color='white', fontsize=14)
ax2.set_ylim(0, 0.6)
ax2.tick_params(colors='white', rotation=90)
ax2.set_xticks(keys_caos[::2]) # Mostra metades dos labels pra caber
ax2.set_facecolor('#111111')

fig.patch.set_facecolor('#111111')

# Salvar Imagem
save_path = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\2_Scripts_e_Simulacoes\simulacao_quantica_scrambling.png"
os.makedirs(os.path.dirname(save_path), exist_ok=True)
plt.savefig(save_path, facecolor=fig.get_facecolor(), dpi=200, bbox_inches='tight')

print(f"Simulacao Quântica executada. Gráficos de colapso de onda salvos em: {save_path}")
