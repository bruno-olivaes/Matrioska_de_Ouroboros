import urllib.request
import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import interp1d
from scipy.signal import find_peaks, detrend
import ssl

def run_real_vostok_test():
    print("[+] Inicializando Teste Cego em Dados Paleoclimáticos Reais (Vostok, Antártida)")
    
    # Ignorar erro de certificado SSL, as vezes NOAA dá erro nisso
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE

    url = "https://www.ncei.noaa.gov/pub/data/paleo/icecore/antarctica/vostok/deutnat.txt"
    print(f"[+] Baixando dados brutos da NOAA: {url}...")
    
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
        response = urllib.request.urlopen(req, context=ctx)
        lines = response.read().decode('utf-8', errors='ignore').split('\n')
    except Exception as e:
        print(f"[-] Erro crítico ao baixar os dados: {e}")
        return

    ages = []
    temps = []
    
    # O arquivo deutnat.txt tem um cabeçalho. Os dados geralmente começam após "Depth"
    # Colunas: Depth (m) | Age of ice (yr) | Delta D (per mil) | Delta Temperature
    data_started = False
    for line in lines:
        line = line.strip()
        if not line:
            continue
            
        parts = line.split()
        if not data_started:
            if len(parts) >= 4 and parts[0].replace('.', '', 1).isdigit():
                # É provável que seja a primeira linha de dados
                data_started = True
            else:
                continue
                
        if data_started and len(parts) >= 4:
            try:
                # Idade do gelo (Ice Age em anos passados)
                age = float(parts[1])
                # Anomalia de Temperatura
                temp = float(parts[3])
                ages.append(age)
                temps.append(temp)
            except ValueError:
                continue
                
    if not ages:
        print("[-] Falha ao parsear os dados do arquivo da NOAA.")
        return
        
    print(f"[+] Download concluído. {len(ages)} pontos de dados isolados, cobrindo até {max(ages):.0f} anos atrás.")
    
    # Ordenar dados por idade (chronological)
    ages, temps = zip(*sorted(zip(ages, temps)))
    ages = np.array(ages)
    temps = np.array(temps)
    
    # Interpolar para uma grade uniforme para o FFT
    dt = 100.0 # Grade de 100 anos (pois Vostok abrange 420.000 anos, amostragem densa)
    min_age, max_age = np.min(ages), np.max(ages)
    uniform_ages = np.arange(min_age, max_age, dt)
    
    f = interp1d(ages, temps, kind='linear')
    uniform_temps = f(uniform_ages)
    
    # Processamento para FFT
    detrended = detrend(uniform_temps)
    window = np.hanning(len(detrended))
    windowed = detrended * window
    
    N = len(windowed)
    yf = np.fft.rfft(windowed)
    xf = np.fft.rfftfreq(N, d=dt)
    
    power_spectrum = np.abs(yf)**2
    
    # Validar períodos (ignorar ruído absurdo e ciclos da idade da Terra)
    periods = np.zeros_like(xf)
    valid = xf > 0
    periods[valid] = 1.0 / xf[valid]
    
    mask = (periods > 2000) & (periods < 150000)
    valid_periods = periods[mask]
    valid_power = power_spectrum[mask]
    
    peaks, _ = find_peaks(valid_power, distance=10, prominence=max(valid_power)*0.05)
    
    peak_periods = valid_periods[peaks]
    peak_powers = valid_power[peaks]
    
    sorted_indices = np.argsort(peak_powers)[::-1]
    top_periods = peak_periods[sorted_indices][:5]
    top_powers = peak_powers[sorted_indices][:5]
    
    print("\n=== RESULTADOS REAIS (GELO VOSTOK - 420.000 ANOS) ===")
    print("A matemática exposta sem viés humano:\n")
    for i, (period, power) in enumerate(zip(top_periods, top_powers)):
        print(f"[{i+1}] Assinatura Real: Ciclo de {period:.1f} anos (Força: {power:.2e})")
        
    # Plotting
    plt.figure(figsize=(14, 7))
    
    plt.subplot(2, 1, 1)
    plt.plot(ages, temps, color='steelblue', linewidth=0.8)
    plt.title('Dados Reais: Vostok Ice Core (Anomalia de Temperatura dos Últimos 420.000 anos)')
    plt.xlabel('Anos Atrás')
    plt.ylabel('Variação de Temp (ºC)')
    plt.xlim(0, 420000)
    
    plt.subplot(2, 1, 2)
    plt.plot(valid_periods, valid_power, color='darkred', linewidth=2)
    for p in top_periods:
        plt.axvline(x=p, color='black', linestyle=':', alpha=0.8)
        plt.text(p*1.05, max(valid_power)*0.8, f"{p:.0f}y", rotation=0, color='black', fontweight='bold')
        
    plt.xscale('log')
    plt.xlabel('Comprimento do Ciclo em Anos (Escala Logarítmica)')
    plt.ylabel('Densidade de Potência Espectral')
    plt.title('Transformada Rápida de Fourier (FFT) do Gelo Vostok')
    plt.grid(True, alpha=0.3, which="both")
    
    plt.tight_layout()
    output_img = "c:/Users/bruno/OneDrive/Desktop/Matrioska de oroboros/2_Scripts_e_Simulacoes/resultado_fft_vostok.png"
    plt.savefig(output_img, dpi=300)
    print(f"\n[+] Análise Concluída. Gráfico real gerado em: {output_img}")

if __name__ == "__main__":
    run_real_vostok_test()
