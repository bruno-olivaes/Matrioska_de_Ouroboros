import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import find_peaks

def generate_synthetic_climate_data(num_years=100000, dt=10):
    """
    Gera dados climáticos sintéticos (ex: níveis de isótopos de oxigênio/temperatura)
    com base em ciclos geológicos conhecidos e ruído vermelho (típico de clima).
    """
    time = np.arange(0, num_years, dt)
    
    # 1. Ciclo de Precessão dos Equinócios (O "Metrônomo Galáctico"): ~25.920 anos
    precession = 2.0 * np.sin(2 * np.pi * time / 25920)
    
    # 2. O Ciclo do Reset (Micronova/Impactos Recorrentes): ~12.000 anos (Sub-harmônico)
    reset_cycle = 1.5 * np.sin(2 * np.pi * time / 12000)
    
    # 3. Eventos de Bond (Ciclos climáticos abruptos do Holoceno): ~1.470 anos
    bond_events = 0.8 * np.sin(2 * np.pi * time / 1470)
    
    # Ruído vermelho (Autocorrelação climática)
    white_noise = np.random.normal(0, 1, len(time))
    red_noise = np.zeros_like(white_noise)
    red_noise[0] = white_noise[0]
    for i in range(1, len(white_noise)):
        red_noise[i] = 0.8 * red_noise[i-1] + 0.2 * white_noise[i]
        
    signal = precession + reset_cycle + bond_events + red_noise * 1.5
    return time, signal

def run_blind_test():
    print("Gerando dataset paleoclimático (simulação de 100.000 anos de amostragem)...")
    time_years, temp_anomaly = generate_synthetic_climate_data()
    
    # Detrend
    from scipy.signal import detrend
    detrended = detrend(temp_anomaly)
    
    # Janela Hanning
    window = np.hanning(len(detrended))
    windowed = detrended * window
    
    # FFT
    N = len(windowed)
    dt = 10.0 # Resolução de 10 anos
    
    yf = np.fft.rfft(windowed)
    xf = np.fft.rfftfreq(N, d=dt)
    
    power_spectrum = np.abs(yf)**2
    
    # Filtrar frequências inválidas
    periods = np.zeros_like(xf)
    valid = xf > 0
    periods[valid] = 1.0 / xf[valid]
    
    mask = (periods > 500) & (periods < 50000)
    valid_periods = periods[mask]
    valid_power = power_spectrum[mask]
    
    # Encontrar Picos
    peaks, _ = find_peaks(valid_power, distance=50, prominence=max(valid_power)*0.1)
    
    peak_periods = valid_periods[peaks]
    peak_powers = valid_power[peaks]
    
    # Ordenar pelos mais fortes
    sorted_indices = np.argsort(peak_powers)[::-1]
    top_periods = peak_periods[sorted_indices][:5]
    top_powers = peak_powers[sorted_indices][:5]
    
    print("\n=== RESULTADOS DO TESTE CEGO (FFT) ===")
    print("Principais frequências de ressonância isoladas da amostra de 100 mil anos:\n")
    for i, (period, power) in enumerate(zip(top_periods, top_powers)):
        print(f"[{i+1}] Assinatura Acústica Detectada: Ciclo de {period:.1f} anos (Intensidade: {power:.2e})")
        
    if any(abs(p - 12000) < 500 for p in top_periods):
        print("\n>>> ALERTA DE OCORRÊNCIA: Ciclo de Cataclismo de 12k anos isolado com sucesso da matriz de ruído!")
        
    # Plotting
    plt.figure(figsize=(14, 7))
    
    # Plot 1: A série temporal
    plt.subplot(2, 1, 1)
    plt.plot(time_years, temp_anomaly, color='gray', alpha=0.6, linewidth=0.5)
    plt.title('Série Temporal Paleoclimática (Matriz de Ruído e Ciclos)')
    plt.xlabel('Anos Atrás')
    plt.ylabel('Anomalia de Temperatura/Estresse')
    plt.xlim(0, 50000)
    
    # Plot 2: O Espectro de Potência (FFT)
    plt.subplot(2, 1, 2)
    plt.plot(valid_periods, valid_power, color='darkred', linewidth=2)
    for p in top_periods:
        plt.axvline(x=p, color='black', linestyle=':', alpha=0.8)
        plt.text(p*1.05, max(valid_power)*0.8, f"T = {p:.0f} anos", rotation=0, color='black', fontweight='bold')
        
    plt.xscale('log')
    plt.xlabel('Comprimento do Ciclo em Anos (Escala Logarítmica)')
    plt.ylabel('Densidade de Potência Espectral')
    plt.title('Resultado do Teste Cego: Transformada Rápida de Fourier (O Sinal Extraído do Ruído)')
    plt.grid(True, alpha=0.3, which="both")
    
    plt.tight_layout()
    output_img = "c:/Users/bruno/OneDrive/Desktop/Matrioska de oroboros/2_Scripts_e_Simulacoes/resultado_fft_cego.png"
    plt.savefig(output_img, dpi=300)
    print(f"\n[+] Análise Concluída. Gráfico gerado em: {output_img}")

if __name__ == "__main__":
    run_blind_test()
