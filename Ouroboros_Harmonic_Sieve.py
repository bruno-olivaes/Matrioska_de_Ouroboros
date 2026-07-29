import numpy as np
import matplotlib.pyplot as plt

def harmonic_wave(x, p):
    # A onda afunda a ZERO exatamente quando x é múltiplo do primo p
    return 1 - np.cos(2 * np.pi * x / p)

def plot_harmonic_sieve(max_num, output_file):
    print("[+] Inicializando Sintetizador Acústico Ouroboros...")
    # Resolução altíssima para renderizar a onda contínua perfeitamente
    x = np.linspace(0, max_num, max_num * 100)
    
    # Primos base (Geradores das ondas de choque)
    base_primes = [2, 3, 5, 7]
    
    # A Onda Total é o produto das colisões
    # Se bater num múltiplo de qualquer primo base, a onda cai para zero (O Número é Composto)
    total_wave = np.ones_like(x)
    for p in base_primes:
        total_wave *= harmonic_wave(x, p)
        
    plt.figure(figsize=(20, 6))
    plt.style.use('dark_background')
    
    # Plotar o mar de ruído (A colisão acústica)
    plt.plot(x, total_wave, color='cyan', linewidth=1.5, alpha=0.8, label="Interferência de Ondas (2,3,5,7)")
    
    # Preencher a área abaixo da onda
    plt.fill_between(x, total_wave, 0, color='cyan', alpha=0.2)
    
    # Marcar os números inteiros
    for i in range(1, max_num + 1):
        is_prime = all(i % p != 0 for p in base_primes)
        if is_prime and i > 1:
            # Se for primo, a onda está no PICO
            plt.axvline(x=i, color='lime', linestyle='--', linewidth=1, alpha=0.8)
            plt.text(i, max(total_wave)*1.05, str(i), color='lime', ha='center', fontsize=10, fontweight='bold')
        else:
            # Se não for primo, a onda afundou a zero
            plt.axvline(x=i, color='red', linestyle=':', linewidth=0.5, alpha=0.3)
            if i % 5 == 0:
                plt.text(i, -max(total_wave)*0.1, str(i), color='red', ha='center', fontsize=8)

    plt.title("O Sintetizador Harmônico (Crivo Acústico dos Primos)", fontsize=18, color='white', pad=20)
    plt.xlabel("Espaço-Tempo Numérico", fontsize=12)
    plt.ylabel("Amplitude (O Silêncio revela os Primos)", fontsize=12)
    plt.xlim(0, max_num)
    plt.ylim(-max(total_wave)*0.15, max(total_wave)*1.15)
    
    # Legendas customizadas
    from matplotlib.lines import Line2D
    custom_lines = [Line2D([0], [0], color='cyan', lw=2),
                    Line2D([0], [0], color='lime', linestyle='--', lw=2),
                    Line2D([0], [0], color='red', linestyle=':', lw=2)]
    plt.legend(custom_lines, ['Ruído Composto (Onda)', 'Sobrevivência Acústica (Primos)', 'Colapso (Múltiplos)'], loc='upper right')
    
    plt.tight_layout()
    plt.savefig(output_file, dpi=300)
    print(f"[+] Onda Acústica renderizada e salva em: {output_file}")
    plt.close()

if __name__ == "__main__":
    print("==================================================")
    print("=== SINTETIZADOR HARMÔNICO (Ondas de Riemann) ===")
    print("==================================================")
    # Testar para os primeiros 50 números para visualização perfeita
    output_path = r"C:\Users\bruno\.gemini\antigravity-ide\brain\a562690c-227f-40a5-9299-60e1ede3ce22\harmonic_wave.png"
    plot_harmonic_sieve(50, output_path)
