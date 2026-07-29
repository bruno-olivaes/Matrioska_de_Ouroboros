import numpy as np
from scipy.stats import chisquare

def digital_root(z):
    if z == 0:
        return 0
    return (z - 1) % 9 + 1

def categorize_mod9(z_list):
    counts = {'147': 0, '258': 0, '369': 0}
    dr_list = []
    for z in z_list:
        dr = digital_root(z)
        dr_list.append(dr)
        if dr in [1, 4, 7]:
            counts['147'] += 1
        elif dr in [2, 5, 8]:
            counts['258'] += 1
        elif dr in [3, 6, 9]:
            counts['369'] += 1
    return counts, dr_list

def main():
    print("="*60)
    print(" INICIANDO TESTE CEGO: TABELA PERIÓDICA MOD 9 ")
    print("="*60)

    # Gases Nobres (Z)
    gases_nobres = [2, 10, 18, 36, 54, 86, 118]
    
    # Elementos Estáveis (Z) - Aproximadamente até 83 (Bismuto), exceto Tc (43) e Pm (61)
    estaveis = [z for z in range(1, 84) if z not in [43, 61, 2, 10, 18, 36, 54]]
    
    # Elementos Instáveis/Radioativos (Z)
    instaveis = [43, 61] + list(range(84, 119))
    instaveis = [z for z in instaveis if z != 86 and z != 118] # Remove gases nobres para análise separada

    # Análise
    gn_counts, gn_dr = categorize_mod9(gases_nobres)
    st_counts, st_dr = categorize_mod9(estaveis)
    un_counts, un_dr = categorize_mod9(instaveis)

    print("\n[ Gases Nobres ]")
    print(f"Z: {gases_nobres}")
    print(f"Raízes Digitais: {gn_dr}")
    print(f"Distribuição: {gn_counts}")

    print("\n[ Elementos Estáveis (Excluindo Gases Nobres) ]")
    print(f"Total: {len(estaveis)}")
    print(f"Distribuição: {st_counts}")
    
    # Teste de Qui-Quadrado para Estáveis (Esperado: distribuição uniforme 1/3 para cada grupo)
    expected_st = [len(estaveis)/3, len(estaveis)/3, len(estaveis)/3]
    observed_st = [st_counts['147'], st_counts['258'], st_counts['369']]
    chi2_st, p_st = chisquare(observed_st, f_exp=expected_st)
    print(f"Qui-Quadrado p-value: {p_st:.4f}")

    print("\n[ Elementos Instáveis/Radioativos (Excluindo Gases Nobres) ]")
    print(f"Total: {len(instaveis)}")
    print(f"Distribuição: {un_counts}")
    
    expected_un = [len(instaveis)/3, len(instaveis)/3, len(instaveis)/3]
    observed_un = [un_counts['147'], un_counts['258'], un_counts['369']]
    chi2_un, p_un = chisquare(observed_un, f_exp=expected_un)
    print(f"Qui-Quadrado p-value: {p_un:.4f}")

    print("\nVeredicto:")
    if p_st < 0.05 or p_un < 0.05:
        print("Existe uma anomalia estatisticamente significativa na distribuição Mod-9!")
    else:
        print("A distribuição dos elementos na topologia Mod-9 é estatisticamente compatível com o acaso (distribuição uniforme).")
        print("Nenhuma força modular óbvia foi detectada governando a estabilidade atômica apenas pelo número Z.")

if __name__ == "__main__":
    main()
