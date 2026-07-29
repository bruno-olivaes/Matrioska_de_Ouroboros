import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
import re

output_path = r"C:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\scratch\ouroboros_chaos_engine.gif"

print("==========================================================")
print(" OUROBOROS CHAOS ENGINE: O COMPUTADOR HUMANO DE 3 CORPOS ")
print("==========================================================")

# 1. ENGENHARIA DA PALAVRA (MAGIA DO CAOS E SIGILOS)
palavra_input = "OUROBOROS"
print(f"[*] Input Recebido: {palavra_input}")

def gerar_sigilo_binario(texto):
    # Técnica de Austin Osman Spare: Remover vogais e letras repetidas
    texto = texto.upper()
    consoantes = re.sub(r'[AEIOU]', '', texto)
    sigilo_chars = []
    for char in consoantes:
        if char not in sigilo_chars:
            sigilo_chars.append(char)
            
    print(f"[*] Sigilo Reduzido (Consoantes Únicas): {''.join(sigilo_chars)}")
    
    # Converter para Binário (I Ching: Yin 0, Yang 1)
    bin_str = "".join([format(ord(c), '08b') for c in sigilo_chars])
    
    # Transformar a string binária em uma matriz geométrica 2D (Semente do Vórtice)
    tamanho = int(np.ceil(np.sqrt(len(bin_str))))
    matriz_sigilo = np.zeros((tamanho, tamanho), dtype=int)
    idx = 0
    for i in range(tamanho):
        for j in range(tamanho):
            if idx < len(bin_str):
                matriz_sigilo[i, j] = int(bin_str[idx])
                idx += 1
                
    print("[*] Matriz de Adjacência do Sigilo (Yin/Yang) Forjada.")
    return matriz_sigilo

semente_sigilo = gerar_sigilo_binario(palavra_input)

# 2. O ESPAÇO DE FASE E O COMPUTADOR HUMANO (I CHING)
N = 128 # 128x128 soldados levantando placas (Preto=0, Branco=1)
grid = np.random.choice([0, 1], size=(N, N)) # Caos Primordial (Wuji)

fig, ax = plt.subplots(figsize=(6, 6), dpi=100)
ax.axis('off')
img = ax.imshow(grid, cmap='gray', interpolation='nearest')

frames_caos = 30
frames_colapso = 120
total_frames = frames_caos + frames_colapso

def update(frame):
    global grid
    
    # FASE 1: O ABISMO (CAOS E RUÍDO DA DMN)
    if frame < frames_caos:
        # A DMN está desregulada, o I Ching roda em entropia máxima (Linhas 6 e 9 mutando loucamente)
        grid = np.random.choice([0, 1], size=(N, N))
        img.set_data(grid)
        return [img]
        
    # O PONTO DE INFLEXÃO: A INJEÇÃO DA PALAVRA
    if frame == frames_caos:
        print("[!] ENGRENAGEM DA PALAVRA INJETADA: Colapso da Função de Onda Iniciado!")
        grid = np.zeros((N, N), dtype=int) # Silêncio absoluto (O Sorriso do Abismo)
        
        # Injeta o Sigilo Binário no centro da grade
        s_N = semente_sigilo.shape[0]
        centro = N // 2
        offset = s_N // 2
        grid[centro - offset : centro - offset + s_N, centro - offset : centro - offset + s_N] = semente_sigilo
        img.set_data(grid)
        return [img]
        
    # FASE 2: O CÓDIGO DA OUROBOROS (Transição Fractal / 3 Body Problem)
    # Autômato Celular: A regra do "Replicator" (Regra 1357/1357). 
    # Essa regra prova a invariância de escala: um pequeno input binário 
    # cresce forçando a matriz a se tornar um fractal perfeito de Sierpinski.
    
    # Contar vizinhos de cada placa (usando deslocamento matricial para otimização)
    vizinhos = (
        np.roll(grid, 1, axis=0) + np.roll(grid, -1, axis=0) +
        np.roll(grid, 1, axis=1) + np.roll(grid, -1, axis=1) +
        np.roll(np.roll(grid, 1, axis=0), 1, axis=1) +
        np.roll(np.roll(grid, 1, axis=0), -1, axis=1) +
        np.roll(np.roll(grid, -1, axis=0), 1, axis=1) +
        np.roll(np.roll(grid, -1, axis=0), -1, axis=1)
    )
    
    # Aplica a Porta Lógica do I Ching Fractal (Condição XOR de vizinhos ímpares)
    # Se os soldados vizinhos que levantam placa branca (Yang) somam 1, 3, 5 ou 7, 
    # o soldado central também levanta a placa branca (Onda de Entrainment).
    novo_grid = np.zeros((N, N), dtype=int)
    novo_grid[(vizinhos == 1) | (vizinhos == 3) | (vizinhos == 5) | (vizinhos == 7)] = 1
    
    grid = novo_grid
    img.set_data(grid)
    
    if frame % 20 == 0:
        print(f"Processando frame {frame}/{total_frames}...")
        
    return [img]

print("Renderizando a Simulação (Computador de Soldados). Aguarde...")
ani = FuncAnimation(fig, update, frames=total_frames, blit=True)
writer = PillowWriter(fps=15)
ani.save(output_path, writer=writer)

print(f"SIMULAÇÃO CONCLUÍDA! Matriz de colapso salva em: {output_path}")
