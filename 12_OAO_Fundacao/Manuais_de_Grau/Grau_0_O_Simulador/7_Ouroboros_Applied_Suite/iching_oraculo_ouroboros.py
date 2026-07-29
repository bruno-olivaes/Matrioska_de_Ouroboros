import random
import math

print("==================================================")
print("  ORÁCULO DA OUROBOROS: I CHING TERMODINÂMICO")
print("==================================================")
print("Iniciando o colapso da Função de Onda Quântica...\n")

# Dicionário de Hexagramas (Apenas os primeiros por ex. ou gerar a matriz binária)
# Para simplificar a prova de conceito, vamos gerar o binario puro e as mutacoes.

def lancar_moedas():
    # 3 moedas. Coroa (Yang) = 3, Cara (Yin) = 2
    moedas = [random.choice([2, 3]) for _ in range(3)]
    return sum(moedas)

# Gerando o Hexagrama de baixo para cima (Linha 1 a 6)
hexagrama_original = []
hexagrama_mutado = []
linhas_mutaveis = 0

print("Lançando as matrizes de probabilidade (6 ciclos)...")
for i in range(1, 7):
    resultado = lancar_moedas()
    
    # Avaliando Termodinâmica e Entropia da Linha
    if resultado == 6:
        # Yin Mutável (Yin Velho) -> Vira Yang
        estado = "0 (Yin Mutável) -x-"
        bin_orig = 0
        bin_mut = 1
        linhas_mutaveis += 1
    elif resultado == 7:
        # Yang Estável (Yang Jovem)
        estado = "1 (Yang Estável) ---"
        bin_orig = 1
        bin_mut = 1
    elif resultado == 8:
        # Yin Estável (Yin Jovem)
        estado = "0 (Yin Estável)  - -"
        bin_orig = 0
        bin_mut = 0
    elif resultado == 9:
        # Yang Mutável (Yang Velho) -> Vira Yin
        estado = "1 (Yang Mutável) -o-"
        bin_orig = 1
        bin_mut = 0
        linhas_mutaveis += 1

    hexagrama_original.append(bin_orig)
    hexagrama_mutado.append(bin_mut)
    print(f"Linha {i}: Valor Termodinâmico {resultado} -> {estado}")

print("\n==================================================")
# Reverter para imprimir de cima para baixo (Formato Tradicional)
orig_bin_str = "".join(str(x) for x in reversed(hexagrama_original))
mut_bin_str = "".join(str(x) for x in reversed(hexagrama_mutado))

print(f"Hexagrama Base (Código Binário):    {orig_bin_str}")
print(f"Hexagrama Futuro (Código Binário):  {mut_bin_str}")

# Calculo de Entropia (Sincronicidade)
# Shannon Entropy simples baseada na densidade de mutações
prob_mutacao = linhas_mutaveis / 6
if prob_mutacao == 0:
    entropia = 0
elif prob_mutacao == 1:
    entropia = 0
else:
    entropia = - (prob_mutacao * math.log2(prob_mutacao) + (1 - prob_mutacao) * math.log2(1 - prob_mutacao))

print("\n--- ANÁLISE DE ENTROPIA DA DMN (OUROBOROS) ---")
print(f"Linhas em Colapso Térmico (Mutáveis): {linhas_mutaveis} de 6")
print(f"Índice de Entropia de Shannon: {entropia:.4f} Bits")

if linhas_mutaveis == 0:
    print("STATUS: Congelamento Estrutural. A sua rede neural está travada em um estado termodinâmico estável. Não há evaporação de Informação (Limitação Estática).")
elif linhas_mutaveis <= 2:
    print("STATUS: Flutuação Quântica Leve. Pequenas correções de rota na Rede de Modo Padrão (DMN). A informação está sendo reescrita sem colapso total do Ego.")
elif linhas_mutaveis <= 4:
    print("STATUS: Radiação de Hawking Ativa. O sistema atingiu massa crítica e a estrutura psíquica está vazando entropia agressivamente. Colapso iminente do Estado atual.")
else:
    print("STATUS: Singularidade / Inversão de Polaridade. Destruição e Reconstrução total (A Morte do Ego). O limite de Bekenstein foi rompido.")
print("==================================================")
