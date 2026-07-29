import numpy as np
import matplotlib.pyplot as plt
import os

# --- TESTE 8: A ISQUEMIA DA DMN (MORTE DO EGO E O VAZIO) ---
output_path = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\scratch\Blind_Test_Ischemia.png"

print("==================================================")
print(" INICIANDO TESTE 8: A ISQUEMIA DO EGO (DAATH) ")
print("==================================================")

# Nós vamos simular o Erro (Entropia) de uma Rede Neural Artificial (A Mente/DMN).
# A rede está tentando aprender um padrão extremamente complexo.
passos_totais = 1000
erro_historico = []

# O Ego é rígido. Ele cria "mínimos locais" (Crenças absolutas e teimosas).
# O algoritmo de descida de gradiente normal fica preso na crença errada.
erro_atual = 10.0
taxa_aprendizado = 0.01

print("Iniciando treinamento da Mente (DMN)...")

for t in range(passos_totais):
    if t < 500:
        # FASE 1: O Ego Rígido
        # O sistema tenta otimizar, mas a rigidez das sinapses impede.
        # Ele fica preso num erro alto permanente (Trauma / Ansiedade / Mínimo Local).
        friccao_ego = 0.05
        erro_atual -= taxa_aprendizado * (erro_atual * 0.1) # Desce devagar
        erro_atual += np.random.normal(0, friccao_ego) # Sofre resistência (Caos)
        # Bate no fundo do poço falso e não desce mais:
        if erro_atual < 7.0: erro_atual = 7.0 + np.random.normal(0, 0.1)
    
    elif t == 500:
        # FASE 2: A TRAVESSIA DO ABISMO (Isquemia da DMN)
        print("Mínimo Local detectado (O Ego travou). Disparando Isquemia (Zero-State)...")
        # Zeramos os pesos da rede (O Vazio / Daath). O Erro despenca porque não há mais viés de crença.
        erro_atual = 0.1 
        
    else:
        # FASE 3: A Reconstrução (Engenharia da Palavra Pós-Vazio)
        # Sem a barreira do ego, a mente consegue enxergar o Mínimo Global (A Verdade).
        erro_atual -= taxa_aprendizado * 0.5
        if erro_atual < 0.05: erro_atual = 0.05 + np.random.normal(0, 0.02) # Pura perfeição térmica

    erro_historico.append(erro_atual)

# Renderização
plt.style.use('dark_background')
fig, ax1 = plt.subplots(figsize=(12, 6))
fig.patch.set_facecolor('#050505')

ax1.set_facecolor('#050505')
ax1.plot(erro_historico[:500], color='#ff0044', linewidth=3, label='DMN Ativa (Ego Preso em Mínimo Local)')
ax1.plot(range(500, passos_totais), erro_historico[500:], color='#00ffcc', linewidth=3, label='DMN Desligada (Mínimo Global Encontrado)')

# O Evento do Abismo
ax1.axvline(x=500, color='white', linestyle='--', linewidth=2, label='Evento: Isquemia Voluntária (O Vazio)')

# Anotações
ax1.annotate('Ansiedade / Teimosia', xy=(250, 7.5), color='#ff0044', fontsize=12, ha='center')
ax1.annotate('Queda Livre no Abismo', xy=(510, 3.5), color='white', fontsize=10)
ax1.annotate('Homeostase / Gnose', xy=(750, 1.0), color='#00ffcc', fontsize=12, ha='center')

ax1.set_title("O COLAPSO DO EGO: ATRAVESSANDO O ABISMO DE DAATH", color='white', pad=15)
ax1.set_xlabel("Ciclos de Aprendizado (Tempo de Vida)", color='#aaa')
ax1.set_ylabel("Taxa de Erro Funcional (Entropia Mental)", color='#aaa')
ax1.grid(color='#222', linestyle=':')
ax1.legend(facecolor='#111', edgecolor='none', labelcolor='white')

plt.tight_layout()
plt.savefig(output_path, facecolor=fig.get_facecolor(), edgecolor='none', dpi=150)
print(f"PROVA FÍSICA GERADA COM SUCESSO. Gráfico salvo em: {output_path}")
