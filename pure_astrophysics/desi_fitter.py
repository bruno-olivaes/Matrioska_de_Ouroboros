"""
desi_fitter.py
==============
Ajuste do modelo de Cosmologia de Branas (Radiação Escura de Weyl)
aos dados públicos do DESI DR1 BAO (2024).

Gera gráficos de qualidade publicação comparando o modelo de brana
com o Lambda-CDM padrão.
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad
from scipy.optimize import minimize

# =============================================
# DADOS OBSERVACIONAIS DO DESI DR1 (2024)
# Tabela 1 de arXiv:2404.03002
# =============================================
# Formato: (z_eff, observable, value, sigma, type)
# type: 'DM_rd' = D_M/r_d, 'DH_rd' = D_H/r_d, 'DV_rd' = D_V/r_d
desi_data = [
    # BGS
    (0.295, 7.93, 0.15, 'DV_rd'),
    # LRG1
    (0.510, 13.62, 0.25, 'DM_rd'),
    (0.510, 20.98, 0.61, 'DH_rd'),
    # LRG2
    (0.706, 16.85, 0.32, 'DM_rd'),
    (0.706, 20.08, 0.60, 'DH_rd'),
    # LRG3 + ELG1
    (0.930, 21.71, 0.28, 'DM_rd'),
    (0.930, 17.88, 0.35, 'DH_rd'),
    # ELG2
    (1.317, 27.79, 0.69, 'DM_rd'),
    (1.317, 13.82, 0.42, 'DH_rd'),
    # QSO
    (1.491, 26.07, 0.67, 'DV_rd'),
    # Lya
    (2.330, 39.71, 0.94, 'DM_rd'),
    (2.330, 8.52, 0.17, 'DH_rd'),
]

# Constantes
c_km_s = 299792.458  # km/s
r_d_fid = 147.09     # Mpc (Planck 2018 fiducial)

# =============================================
# MODELO COSMOLÓGICO: FRIEDMANN MODIFICADO (BRANA)
# =============================================
def E_squared_brane(a, Om, OL, xi):
    """
    E(a)^2 = H(a)^2 / H0^2 para o modelo de brana.
    
    E^2 = Omega_m / a^3 + Omega_r / a^4 + Omega_Lambda + xi * Omega_Lambda / a^4
    
    Onde xi = rho_C / rho_Lambda é o parâmetro de radiação escura.
    """
    Or = 9.15e-5  # Omega_r (radiação + neutrinos, Planck 2018)
    return Om / a**3 + Or / a**4 + OL * (1.0 + xi / a**4)

def E_brane(a, Om, OL, xi):
    return np.sqrt(E_squared_brane(a, Om, OL, xi))

def comoving_distance(z, Om, OL, xi):
    """D_C(z) = integral de 0 a z de c / H(z') dz', em unidades de c/H0."""
    def integrand(zp):
        a = 1.0 / (1.0 + zp)
        return 1.0 / E_brane(a, Om, OL, xi)
    result, _ = quad(integrand, 0, z)
    return result

def DM_over_rd(z, H0, Om, xi):
    """D_M(z) / r_d"""
    OL = 1.0 - Om - 9.15e-5  # Flat universe
    dc = comoving_distance(z, Om, OL, xi)
    DM = dc * c_km_s / H0  # em Mpc
    return DM / r_d_fid

def DH_over_rd(z, H0, Om, xi):
    """D_H(z) / r_d = c / (H(z) * r_d)"""
    OL = 1.0 - Om - 9.15e-5
    a = 1.0 / (1.0 + z)
    Hz = H0 * E_brane(a, Om, OL, xi)
    return c_km_s / (Hz * r_d_fid)

def DV_over_rd(z, H0, Om, xi):
    """D_V(z) / r_d = [z * D_M^2 * D_H]^{1/3} / r_d"""
    dm = DM_over_rd(z, H0, Om, xi) * r_d_fid
    dh = DH_over_rd(z, H0, Om, xi) * r_d_fid
    dv = (z * dm**2 * dh)**(1.0/3.0)
    return dv / r_d_fid

# =============================================
# CHI-SQUARED
# =============================================
def chi2(params, data, model='brane'):
    H0, Om = params[0], params[1]
    xi = params[2] if model == 'brane' else 0.0
    
    chi2_val = 0.0
    for (z, val, sig, dtype) in data:
        if dtype == 'DM_rd':
            pred = DM_over_rd(z, H0, Om, xi)
        elif dtype == 'DH_rd':
            pred = DH_over_rd(z, H0, Om, xi)
        elif dtype == 'DV_rd':
            pred = DV_over_rd(z, H0, Om, xi)
        else:
            continue
        chi2_val += ((pred - val) / sig)**2
    return chi2_val

# =============================================
# AJUSTE: LAMBDA-CDM
# =============================================
print("=" * 60)
print("AJUSTE AOS DADOS DO DESI DR1 (2024)")
print("=" * 60)

# Lambda-CDM
res_lcdm = minimize(chi2, x0=[67.4, 0.315, 0.0], args=(desi_data, 'lcdm'),
                     method='Nelder-Mead', 
                     options={'xatol': 1e-6, 'fatol': 1e-8})
H0_lcdm, Om_lcdm = res_lcdm.x[0], res_lcdm.x[1]
chi2_lcdm = res_lcdm.fun

print(f"\n--- Lambda-CDM ---")
print(f"H0 = {H0_lcdm:.2f} km/s/Mpc")
print(f"Omega_m = {Om_lcdm:.4f}")
print(f"chi2_min = {chi2_lcdm:.2f}")

# Brana (Weyl)
res_brane = minimize(chi2, x0=[69.0, 0.300, 0.07], args=(desi_data, 'brane'),
                      method='Nelder-Mead',
                      options={'xatol': 1e-6, 'fatol': 1e-8})
H0_brane, Om_brane, xi_brane = res_brane.x
chi2_brane = res_brane.fun

# Calcular w0 e wa efetivos
w0_eff = (-1.0 + xi_brane / 3.0) / (1.0 + xi_brane)
wa_eff = (-16.0 * xi_brane / 3.0) / (1.0 + xi_brane)**2

print(f"\n--- Modelo de Brana (Radiação Escura de Weyl) ---")
print(f"H0 = {H0_brane:.2f} km/s/Mpc")
print(f"Omega_m = {Om_brane:.4f}")
print(f"xi = {xi_brane:.4f}")
print(f"w0_eff = {w0_eff:.3f}")
print(f"wa_eff = {wa_eff:.3f}")
print(f"chi2_min = {chi2_brane:.2f}")
print(f"Delta_chi2 = {chi2_brane - chi2_lcdm:.2f}")

# =============================================
# GRÁFICO 1: AJUSTE BAO
# =============================================
fig, axes = plt.subplots(1, 3, figsize=(18, 6))
fig.patch.set_facecolor('#0a0a0a')

z_plot = np.linspace(0.1, 2.5, 300)

titles = [r'$D_M / r_d$', r'$D_H / r_d$', r'$D_V / r_d$']
funcs = [DM_over_rd, DH_over_rd, DV_over_rd]
dtypes = ['DM_rd', 'DH_rd', 'DV_rd']

for ax, title, func, dtype in zip(axes, titles, funcs, dtypes):
    ax.set_facecolor('#0a0a0a')
    
    # Modelo Lambda-CDM
    y_lcdm = [func(z, H0_lcdm, Om_lcdm, 0.0) for z in z_plot]
    ax.plot(z_plot, y_lcdm, '--', color='#888888', linewidth=2, label=r'$\Lambda$CDM')
    
    # Modelo Brana
    y_brane = [func(z, H0_brane, Om_brane, xi_brane) for z in z_plot]
    ax.plot(z_plot, y_brane, '-', color='#ff4444', linewidth=2.5, label=f'Brana ($\\xi={xi_brane:.3f}$)')
    
    # Dados DESI
    for (z, val, sig, dt) in desi_data:
        if dt == dtype:
            ax.errorbar(z, val, yerr=sig, fmt='o', color='#00ccff', markersize=8,
                       capsize=4, capthick=1.5, elinewidth=1.5, zorder=5)
    
    ax.set_xlabel('Redshift $z$', fontsize=13, color='white')
    ax.set_ylabel(title, fontsize=13, color='white')
    ax.tick_params(colors='white', labelsize=11)
    ax.legend(fontsize=11, facecolor='#1a1a1a', edgecolor='#333', labelcolor='white')
    ax.grid(True, alpha=0.15, color='white')
    for spine in ax.spines.values():
        spine.set_color('#333')

plt.suptitle('Ajuste aos Dados BAO do DESI DR1 (2024)\nModelo de Brana (Radiação Escura de Weyl) vs $\\Lambda$CDM',
             fontsize=15, color='white', fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('desi_brane_fit.png', dpi=200, bbox_inches='tight', facecolor='#0a0a0a')
plt.close()
print("\nGráfico 1 salvo: desi_brane_fit.png")

# =============================================
# GRÁFICO 2: EQUAÇÃO DE ESTADO w(a)
# =============================================
fig, ax = plt.subplots(figsize=(10, 7))
fig.patch.set_facecolor('#0a0a0a')
ax.set_facecolor('#0a0a0a')

a_plot = np.linspace(0.3, 1.0, 500)

# w_eff do modelo de Brana
w_brane = [(-1.0 + xi_brane / (3.0 * a**4)) / (1.0 + xi_brane / a**4) for a in a_plot]

# w do Lambda-CDM
w_lcdm = [-1.0] * len(a_plot)

# w CPL do DESI (w0=-0.727, wa=-1.05)
w_desi = [-0.727 + (-1.05) * (1 - a) for a in a_plot]

ax.plot(a_plot, w_lcdm, '--', color='#888888', linewidth=2, label=r'$\Lambda$CDM ($w = -1$)')
ax.plot(a_plot, w_desi, ':', color='#ffaa00', linewidth=2.5, label=r'DESI CPL ($w_0=-0.73, w_a=-1.05$)')
ax.plot(a_plot, w_brane, '-', color='#ff4444', linewidth=3, label=f'Brana Weyl ($\\xi={xi_brane:.3f}$)')

# Região de incerteza DESI (1-sigma)
w_desi_up = [(-0.727 + 0.067) + (-1.05 + 0.31) * (1 - a) for a in a_plot]
w_desi_dn = [(-0.727 - 0.067) + (-1.05 - 0.27) * (1 - a) for a in a_plot]
ax.fill_between(a_plot, w_desi_dn, w_desi_up, alpha=0.15, color='#ffaa00', label='DESI $1\\sigma$')

ax.axhline(y=-1, color='#444', linestyle='-', linewidth=0.8)
ax.set_xlabel('Fator de escala $a$', fontsize=14, color='white')
ax.set_ylabel('Equação de estado $w(a)$', fontsize=14, color='white')
ax.set_title('Equação de Estado da Energia Escura\nModelo de Brana vs DESI DR1 (2024)',
             fontsize=15, color='white', fontweight='bold')
ax.tick_params(colors='white', labelsize=12)
ax.legend(fontsize=12, facecolor='#1a1a1a', edgecolor='#333', labelcolor='white', loc='lower left')
ax.grid(True, alpha=0.15, color='white')
ax.set_ylim(-2.5, 0.0)
for spine in ax.spines.values():
    spine.set_color('#333')

plt.tight_layout()
plt.savefig('w_equation_of_state.png', dpi=200, bbox_inches='tight', facecolor='#0a0a0a')
plt.close()
print("Gráfico 2 salvo: w_equation_of_state.png")

# =============================================
# GRÁFICO 3: PLANO (w0, wa) COM CURVA DE CONSISTÊNCIA
# =============================================
fig, ax = plt.subplots(figsize=(10, 8))
fig.patch.set_facecolor('#0a0a0a')
ax.set_facecolor('#0a0a0a')

# Grade de xi
xi_range = np.linspace(0.001, 0.25, 500)
w0_curve = [(-1 + x/3) / (1 + x) for x in xi_range]
wa_curve = [(-16*x/3) / (1 + x)**2 for x in xi_range]

ax.plot(w0_curve, wa_curve, '-', color='#ff4444', linewidth=3, label='Curva de Consistência (Brana)', zorder=4)

# Ponto do melhor ajuste
ax.plot(w0_eff, wa_eff, 'o', color='#ff4444', markersize=14, zorder=5, markeredgecolor='white', markeredgewidth=2)
ax.annotate(f'Melhor ajuste\n$\\xi={xi_brane:.3f}$', xy=(w0_eff, wa_eff), xytext=(w0_eff+0.06, wa_eff+0.3),
            fontsize=12, color='white', arrowprops=dict(arrowstyle='->', color='white', lw=1.5))

# Contornos DESI (elipses aproximadas)
from matplotlib.patches import Ellipse
# 1-sigma
ell1 = Ellipse(xy=(-0.727, -1.05), width=2*0.067, height=2*0.29,
               angle=-30, fill=True, facecolor='#ffaa00', alpha=0.3, edgecolor='#ffaa00', linewidth=2, label='DESI $1\\sigma$')
ell2 = Ellipse(xy=(-0.727, -1.05), width=2*2*0.067, height=2*2*0.29,
               angle=-30, fill=True, facecolor='#ffaa00', alpha=0.1, edgecolor='#ffaa00', linewidth=1.5, linestyle='--', label='DESI $2\\sigma$')
ax.add_patch(ell2)
ax.add_patch(ell1)

# Lambda-CDM point
ax.plot(-1, 0, 's', color='#888888', markersize=14, zorder=5, markeredgecolor='white', markeredgewidth=2, label=r'$\Lambda$CDM')

ax.set_xlabel(r'$w_0$', fontsize=16, color='white')
ax.set_ylabel(r'$w_a$', fontsize=16, color='white')
ax.set_title(r'Plano $(w_0, w_a)$: Curva de Consistência do Modelo de Brana',
             fontsize=14, color='white', fontweight='bold')
ax.set_xlim(-1.15, -0.55)
ax.set_ylim(-2.5, 0.5)
ax.tick_params(colors='white', labelsize=12)
ax.legend(fontsize=12, facecolor='#1a1a1a', edgecolor='#333', labelcolor='white', loc='upper right')
ax.grid(True, alpha=0.15, color='white')
for spine in ax.spines.values():
    spine.set_color('#333')

plt.tight_layout()
plt.savefig('w0_wa_plane.png', dpi=200, bbox_inches='tight', facecolor='#0a0a0a')
plt.close()
print("Gráfico 3 salvo: w0_wa_plane.png")

print("\n" + "=" * 60)
print("TODOS OS GRÁFICOS GERADOS COM SUCESSO")
print("=" * 60)
