import matplotlib.pyplot as plt
import numpy as np

def is_prime(n):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def generate_primes(limit):
    return [p for p in range(2, limit) if is_prime(p)]

def plot_ouroboros_mandala(primes, output_filename):
    print(f"[+] Calculando Topologia para {len(primes)} números primos...")
    
    # Criar a figura com dois subplots polares
    fig, (ax1, ax2) = plt.subplots(1, 2, subplot_kw={'projection': 'polar'}, figsize=(16, 8))
    fig.patch.set_facecolor('black')
    
    # ----------------------------------------------------
    # MÓDULO 9 (VÓRTICE TESLA 3-6-9)
    # ----------------------------------------------------
    # Roda dividida em 9 setores
    theta_mod9 = [2 * np.pi * (p % 9) / 9 for p in primes]
    r_mod9 = primes
    
    ax1.set_facecolor('black')
    ax1.scatter(theta_mod9, r_mod9, s=0.5, c='lime', alpha=0.7)
    
    # Configurar eixos Módulo-9
    ax1.set_xticks(np.linspace(0, 2*np.pi, 9, endpoint=False))
    ax1.set_xticklabels(['9 (Vazio)', '1 (Matéria)', '2 (Matéria)', '3 (Vazio)', 
                         '4 (Matéria)', '5 (Matéria)', '6 (Vazio)', '7 (Matéria)', '8 (Matéria)'], 
                        color='white', fontsize=8)
    ax1.set_yticks([]) # Ocultar anéis radiais
    ax1.set_title("Onda Acústica Módulo-9 (Tesla)", color='white', pad=20, fontsize=14)
    ax1.grid(color='#333333', linestyle='--', linewidth=0.5)
    
    # ----------------------------------------------------
    # MÓDULO 24 (PERÍODO PISANO / RELÓGIO CÓSMICO)
    # ----------------------------------------------------
    # Roda dividida em 24 setores
    theta_mod24 = [2 * np.pi * (p % 24) / 24 for p in primes]
    r_mod24 = primes
    
    ax2.set_facecolor('black')
    ax2.scatter(theta_mod24, r_mod24, s=0.5, c='cyan', alpha=0.7)
    
    # Configurar eixos Módulo-24
    ax2.set_xticks(np.linspace(0, 2*np.pi, 24, endpoint=False))
    ax2.set_xticklabels([str(i) for i in range(24)], color='white', fontsize=7)
    ax2.set_yticks([]) 
    ax2.set_title("Onda Acústica Módulo-24 (Ouroboros)", color='white', pad=20, fontsize=14)
    ax2.grid(color='#333333', linestyle='--', linewidth=0.5)

    # Ajustes finais
    plt.tight_layout()
    plt.savefig(output_filename, facecolor=fig.get_facecolor(), edgecolor='none', dpi=300)
    print(f"[+] Visualização Topológica salva com sucesso em: {output_filename}")
    plt.close()

if __name__ == "__main__":
    print("===================================================")
    print("=== SONIFICAÇÃO E TOPOLOGIA DOS NÚMEROS PRIMOS ===")
    print("===================================================")
    LIMIT = 100000
    print(f"[+] Gerando campo escalar até {LIMIT}...")
    primes = generate_primes(LIMIT)
    plot_ouroboros_mandala(primes, r"C:\Users\bruno\.gemini\antigravity-ide\brain\a562690c-227f-40a5-9299-60e1ede3ce22\prime_mandala.png")
