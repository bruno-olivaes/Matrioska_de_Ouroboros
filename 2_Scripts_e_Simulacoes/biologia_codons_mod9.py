import numpy as np
from collections import defaultdict
from scipy.stats import chisquare

def digital_root(n):
    if n == 0:
        return 0
    return (n - 1) % 9 + 1

# Massas molares aproximadas das nucleobases (inteiros)
# Uracila = 112, Citosina = 111, Adenina = 135, Guanina = 151
base_masses = {'U': 112, 'C': 111, 'A': 135, 'G': 151}
base_dr = {k: digital_root(v) for k, v in base_masses.items()}
print(f"Raízes digitais das bases (via massa molar): {base_dr}")

# O Código Genético Padrão
genetic_code = {
    'UUU': 'Phe', 'UUC': 'Phe', 'UUA': 'Leu', 'UUG': 'Leu',
    'UCU': 'Ser', 'UCC': 'Ser', 'UCA': 'Ser', 'UCG': 'Ser',
    'UAU': 'Tyr', 'UAC': 'Tyr', 'UAA': 'STOP', 'UAG': 'STOP',
    'UGU': 'Cys', 'UGC': 'Cys', 'UGA': 'STOP', 'UGG': 'Trp',
    'CUU': 'Leu', 'CUC': 'Leu', 'CUA': 'Leu', 'CUG': 'Leu',
    'CCU': 'Pro', 'CCC': 'Pro', 'CCA': 'Pro', 'CCG': 'Pro',
    'CAU': 'His', 'CAC': 'His', 'CAA': 'Gln', 'CAG': 'Gln',
    'CGU': 'Arg', 'CGC': 'Arg', 'CGA': 'Arg', 'CGG': 'Arg',
    'AUU': 'Ile', 'AUC': 'Ile', 'AUA': 'Ile', 'AUG': 'Met/START',
    'ACU': 'Thr', 'ACC': 'Thr', 'ACA': 'Thr', 'ACG': 'Thr',
    'AAU': 'Asn', 'AAC': 'Asn', 'AAA': 'Lys', 'AAG': 'Lys',
    'AGU': 'Ser', 'AGC': 'Ser', 'AGA': 'Arg', 'AGG': 'Arg',
    'GUU': 'Val', 'GUC': 'Val', 'GUA': 'Val', 'GUG': 'Val',
    'GCU': 'Ala', 'GCC': 'Ala', 'GCA': 'Ala', 'GCG': 'Ala',
    'GAU': 'Asp', 'GAC': 'Asp', 'GAA': 'Glu', 'GAG': 'Glu',
    'GGU': 'Gly', 'GGC': 'Gly', 'GGA': 'Gly', 'GGG': 'Gly'
}

def analyze_codons():
    counts = {'147': 0, '258': 0, '369': 0}
    stop_drs = []
    start_dr = 0
    
    for codon, aa in genetic_code.items():
        mass_sum = sum(base_dr[b] for b in codon)
        dr = digital_root(mass_sum)
        
        if dr in [1, 4, 7]:
            counts['147'] += 1
        elif dr in [2, 5, 8]:
            counts['258'] += 1
        elif dr in [3, 6, 9]:
            counts['369'] += 1
            
        if aa == 'STOP':
            stop_drs.append((codon, dr))
        elif aa == 'Met/START':
            start_dr = (codon, dr)
            
    print("\n[ Códons Mod 9 ]")
    print(f"Distribuição total dos 64 códons: {counts}")
    
    expected = [64/3, 64/3, 64/3]
    observed = [counts['147'], counts['258'], counts['369']]
    chi2, p = chisquare(observed, f_exp=expected)
    print(f"Qui-Quadrado p-value global: {p:.4f}")
    
    print("\n[ Funções de Controle (Start/Stop) ]")
    print(f"Start codon (AUG): Mod 9 = {start_dr[1]}")
    for codon, dr in stop_drs:
        print(f"Stop codon ({codon}): Mod 9 = {dr}")
        
    print("\nVeredicto:")
    if start_dr[1] in [3,6,9] and all(dr in [3,6,9] for _, dr in stop_drs):
        print("FORTE CORRELAÇÃO: Os códons de controle de início/parada da vida caem estritamente na âncora 3-6-9 do equilíbrio!")
    elif p < 0.05:
        print("Existe uma anomalia estatisticamente significativa na distribuição global dos códons.")
    else:
        print("A distribuição não mostra uma preferência estatística clara pela geometria Mod-9.")
        print("Os códons de controle não estão isolados na linhagem do equilíbrio 3-6-9.")

if __name__ == "__main__":
    analyze_codons()
