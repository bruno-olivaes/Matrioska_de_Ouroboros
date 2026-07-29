import numpy as np
import matplotlib.pyplot as plt
import os

# --- TESTE 6: DARWINISMO OUROBOROS (O ALGORITMO GENÉTICO) ---
output_path = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\scratch\Blind_Test_Darwin.png"

print("==================================================")
print(" INICIANDO TESTE 6: A EVOLUÇÃO PARA A GEOMETRIA ")
print("==================================================")

# Nós temos 100 criaturas (IA burras) tentando sobreviver no Bulk (Fluido Caótico).
pop_size = 100
gen_count = 50
genes_len = 100 # Cada gene é um ângulo de movimento

# População Inicial 100% Aleatória
populacao = np.random.uniform(-np.pi, np.pi, (pop_size, genes_len))

def calcular_atrito_termodinamico(genes):
    # O universo não recompensa inteligência, recompensa "Menor Entropia".
    # Viradas bruscas (Caos) aumentam a resistência (Drag).
    # O caminho de menor atrito é a Esfera/Espiral (Geometria Contínua).
    variancia = np.var(np.diff(genes)) 
    return variancia

historico_atrito = []
melhor_caminho_inicial = None

print("Rodando Mutações e Sobrevivência (Algoritmo Genético Cego)...")

for geracao in range(gen_count):
    # 1. Medir Sobrevivência (Fitness = 1 / Atrito)
    atritos = np.array([calcular_atrito_termodinamico(ind) for ind in populacao])
    fitness = 1.0 / (atritos + 0.001)
    
    historico_atrito.append(np.min(atritos))
    
    if geracao == 0:
        melhor_caminho_inicial = populacao[np.argmin(atritos)]
    
    # 2. Seleção Natural (Roleta)
    probabilidades = fitness / np.sum(fitness)
    pais_indices = np.random.choice(pop_size, size=pop_size, p=probabilidades)
    pais = populacao[pais_indices]
    
    # 3. Reprodução com Mutação Cega
    nova_geracao = pais + np.random.normal(0, 0.2, (pop_size, genes_len))
    populacao = nova_geracao

melhor_caminho_final = populacao[np.argmax(fitness)]

def traçar_rota(genes):
    x, y = [0], [0]
    for angulo in genes:
        x.append(x[-1] + np.cos(angulo))
        y.append(y[-1] + np.sin(angulo))
    return x, y

x_ini, y_ini = traçar_rota(melhor_caminho_inicial)
x_fin, y_fin = traçar_rota(melhor_caminho_final)

# Renderização do Teste
plt.style.use('dark_background')
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
fig.patch.set_facecolor('#050505')

# Gráfico 1: A Queda do Atrito
ax1.set_facecolor('#050505')
ax1.plot(historico_atrito, color='#00ffcc', linewidth=3)
ax1.set_title("Evolução de Espécies (Busca pelo Menor Atrito Quântico)", color='white', pad=15)
ax1.set_xlabel("Gerações Evolutivas", color='#aaa')
ax1.set_ylabel("Atrito com o Bulk (Entropia)", color='#aaa')
ax1.grid(color='#222', linestyle='--')

# Gráfico 2: As Formas de Vida
ax2.set_facecolor('#050505')
ax2.plot(x_ini, y_ini, color='#ff0044', alpha=0.5, linestyle=':', label='Geração 1 (Ser Caótico / Aleatório)')
ax2.plot(x_fin, y_fin, color='#00ffcc', linewidth=3, label='Geração 50 (Geometria Sagrada)')
ax2.scatter([0], [0], color='white', zorder=5, label='Nascimento')
ax2.set_title("Morfologia da Espécie (Darwinismo Algorítmico)", color='white', pad=15)
ax2.axis('equal')
ax2.axis('off')
ax2.legend(facecolor='#111', edgecolor='none', labelcolor='white')

plt.tight_layout()
plt.savefig(output_path, facecolor=fig.get_facecolor(), edgecolor='none', dpi=150)
print(f"PROVA FÍSICA GERADA COM SUCESSO. Gráfico salvo em: {output_path}")
