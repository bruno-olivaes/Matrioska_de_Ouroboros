import numpy as np
import matplotlib.pyplot as plt
import re
import os

output_path = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\scratch\Blind_Test_Sigil.png"

print("==================================================")
print(" INICIANDO SÉRIE 2: ENGENHARIA DA PALAVRA (SIGILOS)")
print("==================================================")

def comprimir_sigilo(frase):
    # Regra de Austin Osman Spare: Remover vogais, espaços e pontuações
    frase = frase.upper()
    apenas_consoantes = re.sub(r'[AEIOU\s\W]', '', frase)
    
    # Remover letras repetidas (Mantendo a ordem original)
    sigilo_final = ""
    for char in apenas_consoantes:
        if char not in sigilo_final:
            sigilo_final += char
            
    return sigilo_final

def calcular_arrasto_termodinamico(tamanho, complexidade):
    # Na CDF, o atrito informacional é proporcional ao tamanho e desordem.
    # Membrana DMN (Rede de Modo Padrão) oferece resistência natural.
    resistencia_membrana = 1.0 # Constante da barreira do ego
    drag = (tamanho * 0.5) + (complexidade * 1.5) * resistencia_membrana
    return drag

def calcular_penetracao(drag, forca_atrator=10):
    # Quanto menor o drag (atrito), maior a taxa de penetração / tunelamento quântico.
    if drag == 0: return 100
    penetracao = (forca_atrator / drag) * 100
    return min(penetracao, 100) # Máximo 100%

# 1. Preparando o Intento Bruto (O Logos Linear)
intento_bruto = "EU DESEJO A ABSOLUTA ORDEM FINANCEIRA E MENTAL"
tamanho_bruto = len(intento_bruto)
complexidade_bruta = len(set(intento_bruto)) # Variabilidade de caracteres

# 2. Aplicando a Magia do Caos (A Engenharia da Palavra Ouroboros)
intento_sigilo = comprimir_sigilo(intento_bruto)
tamanho_sigilo = len(intento_sigilo)
complexidade_sigilo = len(set(intento_sigilo))

# 3. Simulando Físicamente contra a Película
drag_bruto = calcular_arrasto_termodinamico(tamanho_bruto, complexidade_bruta)
drag_sigilo = calcular_arrasto_termodinamico(tamanho_sigilo, complexidade_sigilo)

penetracao_bruta = calcular_penetracao(drag_bruto)
penetracao_sigilo = calcular_penetracao(drag_sigilo)

print(f"FRASE ORIGINAL: '{intento_bruto}'")
print(f"Tamanho em Bytes Mágicos: {tamanho_bruto}")
print(f"Coeficiente de Atrito (Ego): {drag_bruto:.2f}")

print(f"\nCOMPRESSÃO FRACTAL APLICADA (SIGILO): '{intento_sigilo}'")
print(f"Tamanho Compactado: {tamanho_sigilo}")
print(f"Novo Coeficiente de Atrito: {drag_sigilo:.2f}")

# 4. Renderização do Teste Físico
plt.style.use('dark_background')
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
fig.patch.set_facecolor('#050505')

# Gráfico 1: Tamanho de Dados e Atrito (Fricção)
categorias = ['Frase Padrão', 'Sigilo (Ouroboros)']
arrastos = [drag_bruto, drag_sigilo]

barras1 = ax1.bar(categorias, arrastos, color=['gray', '#00ffcc'], width=0.5, edgecolor='white', linewidth=1)
ax1.set_title("Atrito contra a Membrana Mental (Resistência da DMN)", color='white', pad=15)
ax1.set_ylabel("Força de Arrasto (Drag)", color='#aaa')
ax1.grid(axis='y', color='#222', linestyle='--')

# Anotações nas barras
for bar in barras1:
    yval = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2, yval + 1, f'{yval:.1f} drag', ha='center', va='bottom', color='white')

# Gráfico 2: Sucesso no Tunelamento Quântico
taxas = [penetracao_bruta, penetracao_sigilo]
barras2 = ax2.bar(categorias, taxas, color=['#ff0044', '#00ff88'], width=0.5, edgecolor='white', linewidth=1)
ax2.set_title("Taxa de Penetração (Tunelamento Quântico Subconsciente)", color='white', pad=15)
ax2.set_ylabel("Sucesso de Penetração (%)", color='#aaa')
ax2.set_ylim(0, 110)
ax2.grid(axis='y', color='#222', linestyle='--')
ax2.axhline(y=100, color='#00ff88', linestyle=':', linewidth=2, alpha=0.5)

for bar in barras2:
    yval = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2, yval + 2, f'{yval:.1f}%', ha='center', va='bottom', color='white', fontweight='bold')

plt.tight_layout()
plt.savefig(output_path, facecolor=fig.get_facecolor(), edgecolor='none', dpi=150)
print(f"\nPROVA GERADA COM SUCESSO. Gráfico salvo em: {output_path}")
