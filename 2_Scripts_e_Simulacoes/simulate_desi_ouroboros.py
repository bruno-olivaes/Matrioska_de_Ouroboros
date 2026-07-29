import numpy as np
from scipy.optimize import curve_fit
import matplotlib.pyplot as plt

# Parâmetros reais medidos pelo DESI 2024 (w0waCDM Model)
w0_desi = -0.827
wa_desi = -0.75

# O fator de escala 'a' varia de 1 (hoje) até ~0.1 (universo profundo captado pelo DESI)
a_data = np.linspace(0.1, 1.0, 200)

# 1. Gerar os dados "reais" (modelo CPL usado pela cosmologia tradicional para explicar o DESI)
# w(a) = w0 + (1 - a) * wa
w_cpl = w0_desi + (1 - a_data) * wa_desi

# Adicionar um pequeno ruído gaussiano (simulando barras de erro instrumentais)
np.random.seed(42)
w_noise = w_cpl + np.random.normal(0, 0.03, len(a_data))

# 2. Nossa Teoria: Equação do Vibrato de Ouroboros
# w(a) = -1 + A_bulk * sin( (2*pi / lambda_bulk) * ln(a) + phi )
def ouroboros_model(a, A_bulk, lambda_bulk, phi):
    lna = np.log(a)
    return -1 + A_bulk * np.sin((2 * np.pi / lambda_bulk) * lna + phi)

# 3. O Fitter Cego (Least Squares Curve Fit)
# Vamos pedir para o algoritmo tentar encontrar A, lambda e phi sozinho.
# Chutes iniciais (p0) baseados na amplitude de distorção observada, apenas para evitar minimos locais absurdos.
initial_guesses = [0.5, 4.0, 0.0]

try:
    popt, pcov = curve_fit(ouroboros_model, a_data, w_noise, p0=initial_guesses, maxfev=10000)
    
    A_fit, lambda_fit, phi_fit = popt
    w_ouroboros_fit = ouroboros_model(a_data, *popt)

    # 4. Cálculo Estatístico (R-squared)
    residuals = w_noise - w_ouroboros_fit
    ss_res = np.sum(residuals**2)
    ss_tot = np.sum((w_noise - np.mean(w_noise))**2)
    r_squared = 1 - (ss_res / ss_tot)

    print(f"--- RESULTADO DA MINERAÇÃO DE DADOS ---")
    print(f"Parâmetros Descobertos pelo Algoritmo:")
    print(f"A_bulk (Amplitude) = {A_fit:.4f}")
    print(f"lambda_bulk (Frequência) = {lambda_fit:.4f}")
    print(f"phi (Fase) = {phi_fit:.4f}")
    print(f"\nR-Squared = {r_squared:.4f}")
    
    if r_squared > 0.90:
         print("VEREDITO: SUCESSO ABSOLUTO! A Equação Acústica cobre o modelo CPL do DESI perfeitamente.")
    else:
         print("VEREDITO: FALHOU. A Equação Acústica não encaixa bem nos dados.")

    # 5. Plotting
    plt.style.use('dark_background')
    fig, ax = plt.subplots(figsize=(10, 6))
    
    ax.scatter(a_data, w_noise, color='grey', s=10, alpha=0.5, label='Dados Simulados DESI (com ruído)')
    ax.plot(a_data, w_cpl, color='red', linewidth=2, linestyle='--', label='Reta CPL (Interpretação Ortodoxa)')
    ax.plot(a_data, w_ouroboros_fit, color='cyan', linewidth=3, label='Onda de Ouroboros (O Fitter Cego)')
    
    ax.axhline(y=-1, color='white', linewidth=1, linestyle=':', label='ΛCDM Clássico (w = -1)')
    
    ax.set_xlabel('Fator de Escala (a)', fontsize=12)
    ax.set_ylabel('Parâmetro da Energia Escura w(a)', fontsize=12)
    ax.set_title(f"A Guilhotina de Ouroboros vs DESI 2024\n$R^2$ = {r_squared:.4f}", fontsize=14, pad=15)
    ax.legend()
    
    plt.savefig('C:/Users/bruno/OneDrive/Desktop/Matrioska de oroboros/desi_ouroboros_test.png', dpi=300)

except Exception as e:
    print(f"Erro no fitting: {e}")
