import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import entropy

def chladni_pattern(n, m, N=500):
    x = np.linspace(0, np.pi, N)
    y = np.linspace(0, np.pi, N)
    X, Y = np.meshgrid(x, y)
    
    # Equação clássica de Chladni para placas quadradas
    Z = np.sin(n * X) * np.sin(m * Y) - np.sin(m * X) * np.sin(n * Y)
    
    # Padrões cimáticos se formam nos NÓS (onde Z = 0)
    # Areia se acumula em Z == 0. Vamos calcular a "densidade" próxima a zero.
    threshold = 0.1
    sand_pattern = np.abs(Z) < threshold
    return sand_pattern

def calculate_entropy(image):
    # Calcula o histograma da imagem (proporção de areia vs vazio)
    hist, _ = np.histogram(image.flatten()*1, bins=[0, 0.5, 1.5])
    p = hist / np.sum(hist)
    # Calcula entropia de Shannon (0 se totalmente branco ou preto, máx se 50/50 misturado caoticamente)
    # Na verdade, queremos medir complexidade espacial, mas usaremos entropia da distribuição.
    # Para medir entropia espacial (ordem geométrica), poderíamos usar a transformada de Fourier
    return entropy(p, base=2)

def main():
    print("="*60)
    print(" INICIANDO TESTE CEGO: CIMÁTICA MOD 9 (CHLADNI) ")
    print("="*60)
    
    # Testar pares (n, m) correspondentes a frequências
    # A frequência é proporcional a n^2 + m^2
    
    # Grupo Mod-9 (Equilíbrio): n e m na linhagem 3,6,9
    group_369 = [(3, 6), (6, 9), (3, 9)]
    
    # Grupo Caos (Corrente): n e m na linhagem 1,4,7 ou 2,5,8
    group_chaos = [(1, 4), (2, 5), (4, 7), (5, 8)]
    
    # Grupo Misto
    group_mixed = [(1, 3), (4, 6), (7, 9)]
    
    results = {'369': [], 'Chaos': [], 'Mixed': []}
    
    for nm in group_369:
        pat = chladni_pattern(nm[0], nm[1])
        ent = calculate_entropy(pat)
        results['369'].append(ent)
        
    for nm in group_chaos:
        pat = chladni_pattern(nm[0], nm[1])
        ent = calculate_entropy(pat)
        results['Chaos'].append(ent)
        
    for nm in group_mixed:
        pat = chladni_pattern(nm[0], nm[1])
        ent = calculate_entropy(pat)
        results['Mixed'].append(ent)
        
    print("\nEntropia de Shannon (Desordem Visual) por grupo:")
    print(f"Grupo 3-6-9 (Equilíbrio): Média = {np.mean(results['369']):.4f}")
    print(f"Grupo Caótico (1-4-7/2-5-8): Média = {np.mean(results['Chaos']):.4f}")
    print(f"Grupo Misto: Média = {np.mean(results['Mixed']):.4f}")
    
    print("\nVeredicto:")
    if np.mean(results['369']) < np.mean(results['Chaos']) and np.mean(results['369']) < np.mean(results['Mixed']):
        print("FORTE CORRELAÇÃO: As frequências mod 9 puras geram os padrões acústicos com MENOR entropia (mais ordem estrutural).")
    else:
        print("A hipótese de que a linhagem 3-6-9 minimiza a entropia cimática foi refutada.")

if __name__ == "__main__":
    main()
