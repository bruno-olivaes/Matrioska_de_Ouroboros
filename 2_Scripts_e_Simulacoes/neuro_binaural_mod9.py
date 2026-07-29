import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

# Modelo Neural de FitzHugh-Nagumo Forçado por Batimento Binaural
# v' = v - v^3/3 - w + I_ext
# w' = a * (v + b - c * w)
# I_ext = A * (sin(2*pi*f1*t) + sin(2*pi*f2*t))

def fitzhugh_nagumo(state, t, a, b, c, A, f1, f2):
    v, w = state
    # O sinal binaural como a soma de duas frequências
    I_ext = A * (np.sin(2 * np.pi * f1 * t) + np.sin(2 * np.pi * f2 * t))
    
    dvdt = v - (v**3)/3 - w + I_ext
    dwdt = a * (v + b - c * w)
    return [dvdt, dwdt]

def calculate_entrainment(v, dt):
    # Encontra os picos do potencial de ação (spikes)
    spikes = []
    for i in range(1, len(v)-1):
        if v[i-1] < v[i] and v[i] > v[i+1] and v[i] > 1.0:
            spikes.append(i * dt)
            
    if len(spikes) < 2:
        return 0.0 # Sem disparos suficientes
        
    # Calcula a variância dos intervalos inter-spikes (ISI)
    # Menor variância = Melhor Entrainment (Sincronização mais perfeita)
    isi = np.diff(spikes)
    return np.var(isi)

def main():
    print("="*60)
    print(" INICIANDO TESTE CEGO: ENTRAINMENT NEURAL BINAURAL ")
    print("="*60)
    
    # Parâmetros padrão do FHN
    a = 0.08
    b = 0.7
    c = 0.8
    A = 0.5 # Amplitude do estímulo
    
    # Frequência base (Ouvido Esquerdo)
    f_base = 40.0 # 40 Hz (Gama)
    
    # Frequências diferença a testar (Ouvido Direito = f_base + diff)
    differences = {
        '147 (Corrente A)': [1.0, 4.0, 7.0],
        '258 (Corrente B)': [2.0, 5.0, 8.0],
        '369 (Equilíbrio)': [3.0, 6.0, 9.0]
    }
    
    t_max = 50.0
    dt = 0.01
    t = np.arange(0, t_max, dt)
    state0 = [-1.0, 1.0] # Condição inicial de repouso
    
    results = {}
    
    for group, diffs in differences.items():
        print(f"\nTestando Grupo: {group}")
        vars_isi = []
        for d in diffs:
            f2 = f_base + d
            state = odeint(fitzhugh_nagumo, state0, t, args=(a, b, c, A, f_base, f2))
            v = state[:, 0]
            var_isi = calculate_entrainment(v, dt)
            vars_isi.append(var_isi)
            print(f"  Diferença {d} Hz: Variância do ISI = {var_isi:.6f}")
        results[group] = np.mean(vars_isi)
        print(f"  -> Média do Grupo {group}: {results[group]:.6f}")
        
    print("\nVeredicto:")
    best_group = min(results, key=results.get)
    print(f"O grupo com MELHOR sincronização neural (menor variância) foi: {best_group}")
    
    if '369' in best_group:
        print("FORTE CORRELAÇÃO: A linhagem do equilíbrio (3, 6, 9 Hz) induziu um entrainment neural mais perfeito do que as correntes caóticas!")
    else:
        print("A hipótese de que o 3-6-9 estabiliza melhor a rede neural FHN foi refutada neste modelo.")

if __name__ == "__main__":
    main()
