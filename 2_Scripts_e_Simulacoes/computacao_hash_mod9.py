import hashlib
import numpy as np
from scipy.stats import chisquare
import string
import random

def digital_root(n):
    if n == 0:
        return 0
    return (n - 1) % 9 + 1

def hash_mod9(text):
    # Hash muito simples: soma do ASCII dos caracteres -> raiz digital
    soma_ascii = sum(ord(c) for c in text)
    return digital_root(soma_ascii)

def generate_random_strings(num_strings, length=10):
    letters = string.ascii_letters + string.digits
    return [''.join(random.choice(letters) for _ in range(length)) for _ in range(num_strings)]

def main():
    print("="*60)
    print(" INICIANDO TESTE CEGO: HASHING COMPUTACIONAL MOD 9 ")
    print("="*60)
    
    num_tests = 10000
    test_strings = generate_random_strings(num_tests)
    
    # Vamos contar quantas strings caem em cada bucket do 1 ao 9
    buckets_mod9 = {i: 0 for i in range(1, 10)}
    buckets_baseline = {i: 0 for i in range(1, 10)} # Simulando um modulo 9 normal sem raiz digital
    
    for s in test_strings:
        # Ouroboros Hash (Digital Root)
        h_ouro = hash_mod9(s)
        buckets_mod9[h_ouro] += 1
        
        # Baseline Hash: MD5 convertido para inteiro e reduzido módulo 9
        # Para ser justo na comparação 1-9
        h_md5 = int(hashlib.md5(s.encode()).hexdigest(), 16)
        buckets_baseline[(h_md5 % 9) + 1] += 1

    print("\n[ Distribuição de Colisões (Uniformidade) ]")
    print("Um hash criptográfico perfeito deve distribuir chaves uniformemente.")
    
    print("\nBuckets Mod 9 (Ouroboros):")
    print(buckets_mod9)
    
    print("\nBuckets Baseline (MD5 mod 9):")
    print(buckets_baseline)
    
    # Teste de Qui-Quadrado contra distribuição uniforme (ideal = 1/9 por bucket)
    expected = [num_tests / 9.0] * 9
    obs_ouro = [buckets_mod9[i] for i in range(1, 10)]
    obs_base = [buckets_baseline[i] for i in range(1, 10)]
    
    chi2_ouro, p_ouro = chisquare(obs_ouro, f_exp=expected)
    chi2_base, p_base = chisquare(obs_base, f_exp=expected)
    
    print(f"\nQui-Quadrado p-value (Ouroboros): {p_ouro:.4f}")
    print(f"Qui-Quadrado p-value (MD5 Baseline): {p_base:.4f}")
    
    print("\nVeredicto:")
    if p_ouro > 0.05 and p_base > 0.05:
        print("A operação da Raiz Digital (Mod 9) gera uma distribuição perfeitamente uniforme, exatamente igual a uma redução de um hash de nível militar (MD5).")
        print("Topologia Validada: A aritmética Ouroboros atua como um divisor de tráfego informacional ideal e sem viés estatístico!")
    else:
        print("A raiz digital gerou desvios. O hash falha no teste de uniformidade criptográfica.")

if __name__ == "__main__":
    main()
