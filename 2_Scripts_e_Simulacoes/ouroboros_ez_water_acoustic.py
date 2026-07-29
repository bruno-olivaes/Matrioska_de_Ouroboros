import os
import numpy as np
import matplotlib.pyplot as plt

# SIMULADOR DA FÁSCIA E DO SAN JIAO (TESE 13)
# Prova a diferença termodinâmica na transmissão de Fônons 
# (ondas acústicas) entre a Água Comum (Sangue/Linfático) 
# e a Água Estruturada H3O2 (Interstício/Meridianos).

def simulate_wave_propagation(density, viscosity, length=100, time_steps=200):
    """
    Simula uma onda sonora unidimensional atenuada (Equação de Onda com Damping).
    """
    dx = 0.5
    dt = 0.05
    c = np.sqrt(density) * 1.5 # Velocidade do som depende da estruturação
    
    # CFL Condição de Estabilidade
    alpha = (c * dt / dx)**2
    beta = viscosity * dt / (dx**2)
    
    u = np.zeros(length)
    u_prev = np.zeros(length)
    u_next = np.zeros(length)
    
    # Injetando um Pulso Sônico Inicial (O Toque da Acupuntura)
    u[10:15] = np.sin(np.linspace(0, np.pi, 5))
    u_prev[:] = u[:]
    
    signal_strength = []
    
    for t in range(time_steps):
        for i in range(1, length - 1):
            # Equação da Onda com Amortecimento Viscoso
            u_next[i] = (2 * u[i] - u_prev[i] 
                         + alpha * (u[i+1] - 2*u[i] + u[i-1]) 
                         + beta * (u[i+1] - 2*u[i] + u[i-1] - (u_prev[i+1] - 2*u_prev[i] + u_prev[i-1])))
            
            # Decaimento termodinâmico natural da água
            u_next[i] *= (1.0 - viscosity * 0.01)
            
        u_prev[:] = u[:]
        u[:] = u_next[:]
        
        # Medimos a Força do Sinal (Amplitude Máxima) que restou no tubo
        signal_strength.append(np.max(np.abs(u)))
        
    return signal_strength

def run_ez_water_test():
    out_dir = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\2_Scripts_e_Simulacoes"
    os.makedirs(out_dir, exist_ok=True)
    
    print("Iniciando Teste Hidrodinâmico do San Jiao...")
    
    # 1. Água Comum (H2O) - Alto Caos Térmico, Baixa Estrutura
    h2o_density = 1.0
    h2o_viscosity = 0.8 # Alto atrito pro som
    
    # 2. Água de Zona de Exclusão (H3O2) - Plasma Frio, Cristal Líquido
    ez_density = 1.2
    ez_viscosity = 0.05 # Supercondutividade Acústica
    
    print("Disparando pulso fonônico nos canais...")
    signal_h2o = simulate_wave_propagation(h2o_density, h2o_viscosity)
    signal_ez = simulate_wave_propagation(ez_density, ez_viscosity)
    
    # Plotagem
    fig, ax = plt.subplots(figsize=(10, 6))
    time_axis = np.arange(len(signal_h2o))
    
    ax.plot(time_axis, signal_h2o, 'r-', linewidth=2, label="Água Comum (H2O) - Sangue")
    ax.plot(time_axis, signal_ez, 'c-', linewidth=3, label="Água Estruturada (H3O2) - Fáscia/Meridianos")
    
    ax.set_title("O Cabo de Fibra Óptica Biológico (Tese 13: San Jiao)", fontsize=14)
    ax.set_xlabel("Tempo (Propagação do Fônon)")
    ax.set_ylabel("Amplitude Sobrevivente do Sinal (Força da Memória)")
    
    ax.fill_between(time_axis, signal_h2o, color='red', alpha=0.1)
    ax.fill_between(time_axis, signal_ez, color='cyan', alpha=0.1)
    
    ax.legend(fontsize=12)
    ax.grid(True, linestyle='--', alpha=0.5)
    
    # Adicionando uma marca de "Limiar de Perda de Informação"
    ax.axhline(0.1, color='gray', linestyle=':', label='Limiar de Ruído (Informação Perdida)')
    
    fig.savefig(os.path.join(out_dir, "ez_water_acoustic_decay.png"))
    print("Sucesso! O gráfico do San Jiao foi gerado.")

if __name__ == "__main__":
    run_ez_water_test()
