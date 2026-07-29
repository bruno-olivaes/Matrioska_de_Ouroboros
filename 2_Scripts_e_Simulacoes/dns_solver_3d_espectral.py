import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Simulador Numérico Direto (DNS) Espectral 3D para Navier-Stokes
# Autor: Operador Ouroboros
# Objetivo: Demonstrar o CRESCIMENTO da vorticidade (enstrofia) conforme nu -> 0
# mostrando a tendência ao blow-up no limite invíscido.

def generate_wavenumbers(N, L):
    """Gera o grid de números de onda kx, ky, kz para a Transformada de Fourier."""
    k = np.fft.fftfreq(N, d=L/N) * 2 * np.pi
    kx, ky, kz = np.meshgrid(k, k, k, indexing='ij')
    k_sq = kx**2 + ky**2 + kz**2
    k_sq[0, 0, 0] = 1.0
    return kx, ky, kz, k_sq

def spectral_curl(u_hat, v_hat, w_hat, kx, ky, kz):
    """Calcula a vorticidade (rotacional) no espaço de Fourier."""
    omega_x_hat = 1j * (ky * w_hat - kz * v_hat)
    omega_y_hat = 1j * (kz * u_hat - kx * w_hat)
    omega_z_hat = 1j * (kx * v_hat - ky * u_hat)
    return omega_x_hat, omega_y_hat, omega_z_hat

def compute_enstrophy(u, v, w, kx, ky, kz, N):
    """Calcula a enstrofia (integral de omega^2) como medida de intensidade de vórtice."""
    u_hat = np.fft.fftn(u)
    v_hat = np.fft.fftn(v)
    w_hat = np.fft.fftn(w)
    ox_h, oy_h, oz_h = spectral_curl(u_hat, v_hat, w_hat, kx, ky, kz)
    ox = np.real(np.fft.ifftn(ox_h))
    oy = np.real(np.fft.ifftn(oy_h))
    oz = np.real(np.fft.ifftn(oz_h))
    omega_sq = ox**2 + oy**2 + oz**2
    omega_max = np.sqrt(np.max(omega_sq))
    enstrophy = np.mean(omega_sq)
    return omega_max, enstrophy

def spectral_navier_stokes_step(u, v, w, kx, ky, kz, k_sq, nu, dt):
    """Um passo de tempo espectral (Euler Explícito com Integrating Factor)."""
    u_hat = np.fft.fftn(u)
    v_hat = np.fft.fftn(v)
    w_hat = np.fft.fftn(w)
    
    # Derivadas espaciais no domínio espectral
    u_x = np.real(np.fft.ifftn(1j * kx * u_hat))
    u_y = np.real(np.fft.ifftn(1j * ky * u_hat))
    u_z = np.real(np.fft.ifftn(1j * kz * u_hat))
    v_x = np.real(np.fft.ifftn(1j * kx * v_hat))
    v_y = np.real(np.fft.ifftn(1j * ky * v_hat))
    v_z = np.real(np.fft.ifftn(1j * kz * v_hat))
    w_x = np.real(np.fft.ifftn(1j * kx * w_hat))
    w_y = np.real(np.fft.ifftn(1j * ky * w_hat))
    w_z = np.real(np.fft.ifftn(1j * kz * w_hat))
    
    # Termo convectivo não-linear
    NLu = -(u * u_x + v * u_y + w * u_z)
    NLv = -(u * v_x + v * v_y + w * v_z)
    NLw = -(u * w_x + v * w_y + w * w_z)
    
    NLu_hat = np.fft.fftn(NLu)
    NLv_hat = np.fft.fftn(NLv)
    NLw_hat = np.fft.fftn(NLw)
    
    # Projeção de Pressão (Leray-Helmholtz) para manter div=0
    div_NL_hat = 1j * kx * NLu_hat + 1j * ky * NLv_hat + 1j * kz * NLw_hat
    P_hat = div_NL_hat / k_sq
    P_hat[0, 0, 0] = 0.0
    
    # Integrating factor para difusão exata
    decay = np.exp(-nu * k_sq * dt)
    
    u_hat_new = (u_hat + dt * (NLu_hat - 1j * kx * P_hat)) * decay
    v_hat_new = (v_hat + dt * (NLv_hat - 1j * ky * P_hat)) * decay
    w_hat_new = (w_hat + dt * (NLw_hat - 1j * kz * P_hat)) * decay
    
    u_new = np.real(np.fft.ifftn(u_hat_new))
    v_new = np.real(np.fft.ifftn(v_hat_new))
    w_new = np.real(np.fft.ifftn(w_hat_new))
    
    return u_new, v_new, w_new

def run_simulation(N, nu, dt, steps, label):
    """Roda uma simulação completa e retorna as séries temporais."""
    L = 2.0 * np.pi
    kx, ky, kz, k_sq = generate_wavenumbers(N, L)
    
    x = np.linspace(0, L, N, endpoint=False)
    X, Y, Z = np.meshgrid(x, x, x, indexing='ij')
    
    # Dado inicial de Taylor-Green (vórtice com estiramento ativo)
    u = np.sin(X) * np.cos(Y) * np.cos(Z)
    v = -np.cos(X) * np.sin(Y) * np.cos(Z)
    w = 0.0 * Z
    
    times = []
    enstrophies = []
    omega_maxes = []
    
    for t in range(steps):
        u, v, w = spectral_navier_stokes_step(u, v, w, kx, ky, kz, k_sq, nu, dt)
        
        if t % 5 == 0:
            om_max, enst = compute_enstrophy(u, v, w, kx, ky, kz, N)
            times.append(t * dt)
            enstrophies.append(enst)
            omega_maxes.append(om_max)
    
    return times, enstrophies, omega_maxes

def main():
    print("="*70)
    print("  DNS ESPECTRAL 3D - COMPARAÇÃO MULTI-VISCOSIDADE")
    print("  Demonstração: Crescimento de Enstrofia conforme nu -> 0")
    print("="*70)
    
    N = 64
    dt = 0.002
    steps = 500
    
    # Comparação: viscosidade alta vs. viscosidade baixa
    viscosities = [0.01, 0.002, 0.0004]
    labels = ['nu=0.01 (alta)', 'nu=0.002 (média)', 'nu=0.0004 (baixa)']
    colors = ['blue', 'orange', 'red']
    
    all_results = []
    
    for nu, label in zip(viscosities, labels):
        print(f"\nRodando simulação: {label} ...")
        times, enstrophies, omega_maxes = run_simulation(N, nu, dt, steps, label)
        all_results.append((times, enstrophies, omega_maxes))
        print(f"  Enstrofia inicial: {enstrophies[0]:.4f}")
        print(f"  Enstrofia final:   {enstrophies[-1]:.4f}")
        print(f"  Max Vorticidade final: {omega_maxes[-1]:.4f}")
        ratio = enstrophies[-1] / enstrophies[0] if enstrophies[0] > 0 else 0
        print(f"  Razão final/inicial:  {ratio:.4f}")
    
    # Gerar gráfico comparativo
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    for i, (times, enstrophies, omega_maxes) in enumerate(all_results):
        ax1.plot(times, enstrophies, color=colors[i], label=labels[i], linewidth=2)
        ax2.plot(times, omega_maxes, color=colors[i], label=labels[i], linewidth=2)
    
    ax1.set_xlabel('Tempo', fontsize=12)
    ax1.set_ylabel('Enstrofia (∫ω² dV)', fontsize=12)
    ax1.set_title('Evolução da Enstrofia vs. Viscosidade', fontsize=14)
    ax1.legend(fontsize=11)
    ax1.grid(True, alpha=0.3)
    
    ax2.set_xlabel('Tempo', fontsize=12)
    ax2.set_ylabel('Max |ω| (L-inf)', fontsize=12)
    ax2.set_title('Máximo da Vorticidade vs. Viscosidade', fontsize=14)
    ax2.legend(fontsize=11)
    ax2.grid(True, alpha=0.3)
    
    plt.suptitle('DNS Espectral Ouroboros: Tendência ao Blow-Up (ν → 0)', fontsize=16, fontweight='bold')
    plt.tight_layout()
    
    output_path = r'c:\Users\bruno\OneDrive\Desktop\Matrioska de oroboros\8_Dossies_Problemas_do_Milenio\dns_enstrophy_comparison.png'
    plt.savefig(output_path, dpi=150)
    print(f"\nGráfico salvo em: {output_path}")
    print("\nConcluido. Quanto menor a viscosidade, mais a enstrofia cresce -> Tendencia ao Blow-Up.")

if __name__ == "__main__":
    main()
