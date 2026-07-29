"""
generalized_weyl.py
===================
O FLUIDO DE WEYL GENERALIZADO: A última chance do modelo.

Modelo: H^2 = Om/a^3 + Or/a^4 + OL + Ow * a^(-3(1+wC))

Parâmetros livres: H0, Omega_m, xi (= Ow/OL), w_C
Ajuste: dados BAO do DESI DR1 (2024)
Verificação: BBN, Hubble Tension, S8 Tension
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad, solve_ivp
from scipy.optimize import minimize, differential_evolution

# =============================================
# DADOS DESI DR1 (2024)
# =============================================
desi_data = [
    (0.295, 7.93, 0.15, 'DV_rd'),
    (0.510, 13.62, 0.25, 'DM_rd'),
    (0.510, 20.98, 0.61, 'DH_rd'),
    (0.706, 16.85, 0.32, 'DM_rd'),
    (0.706, 20.08, 0.60, 'DH_rd'),
    (0.930, 21.71, 0.28, 'DM_rd'),
    (0.930, 17.88, 0.35, 'DH_rd'),
    (1.317, 27.79, 0.69, 'DM_rd'),
    (1.317, 13.82, 0.42, 'DH_rd'),
    (1.491, 26.07, 0.67, 'DV_rd'),
    (2.330, 39.71, 0.94, 'DM_rd'),
    (2.330, 8.52, 0.17, 'DH_rd'),
]

c_km_s = 299792.458
r_d_fid = 147.09
Or = 9.15e-5

# =============================================
# MODELO GENERALIZADO
# =============================================
def E2(a, Om, OL, xi, wC):
    """E(a)^2 = H(a)^2/H0^2"""
    Ow = xi * OL  # densidade do fluido de Weyl hoje
    n = 3 * (1 + wC)
    return Om / a**3 + Or / a**4 + OL + Ow * a**(-n)

def E(a, Om, OL, xi, wC):
    val = E2(a, Om, OL, xi, wC)
    if val <= 0:
        return 1e10
    return np.sqrt(val)

def comoving_dist(z, Om, OL, xi, wC):
    def integrand(zp):
        a = 1.0 / (1.0 + zp)
        return 1.0 / E(a, Om, OL, xi, wC)
    result, _ = quad(integrand, 0, z, limit=100)
    return result

def DM_rd(z, H0, Om, xi, wC):
    OL = 1.0 - Om - Or - xi * (1.0 - Om - Or) / (1.0 + xi)
    # Recalcular: OL + Ow = 1 - Om - Or, com Ow = xi*OL
    # OL(1+xi) = 1 - Om - Or => OL = (1 - Om - Or)/(1+xi)
    OL = (1.0 - Om - Or) / (1.0 + xi)
    dc = comoving_dist(z, Om, OL, xi, wC)
    return dc * c_km_s / (H0 * r_d_fid)

def DH_rd(z, H0, Om, xi, wC):
    OL = (1.0 - Om - Or) / (1.0 + xi)
    a = 1.0 / (1.0 + z)
    Hz = H0 * E(a, Om, OL, xi, wC)
    return c_km_s / (Hz * r_d_fid)

def DV_rd(z, H0, Om, xi, wC):
    dm = DM_rd(z, H0, Om, xi, wC) * r_d_fid
    dh = DH_rd(z, H0, Om, xi, wC) * r_d_fid
    dv = (z * dm**2 * dh)**(1.0 / 3.0)
    return dv / r_d_fid

# =============================================
# CHI-SQUARED
# =============================================
def chi2(params):
    H0, Om, xi, wC = params
    if Om < 0.1 or Om > 0.5 or xi < 0 or xi > 2.0:
        return 1e10
    if wC < -1.0 or wC > 0.4:
        return 1e10
    if H0 < 50 or H0 > 90:
        return 1e10

    OL = (1.0 - Om - Or) / (1.0 + xi)
    if OL < 0:
        return 1e10

    # BBN constraint: Delta_Neff < 0.5 (relaxed for generalized model)
    n = 3 * (1 + wC)
    Ow = xi * OL
    Omega_nu_1 = 1.24e-5
    z_BBN = 1e9
    a_BBN = 1 / (1 + z_BBN)
    rho_W_BBN = Ow * a_BBN**(-n)
    rho_r_BBN = Or * a_BBN**(-4)
    if rho_r_BBN > 0:
        ratio = rho_W_BBN / rho_r_BBN
        if ratio > 0.1:  # BBN constraint
            return 1e10

    total = 0.0
    try:
        for (z, val, sig, dtype) in desi_data:
            if dtype == 'DM_rd':
                pred = DM_rd(z, H0, Om, xi, wC)
            elif dtype == 'DH_rd':
                pred = DH_rd(z, H0, Om, xi, wC)
            elif dtype == 'DV_rd':
                pred = DV_rd(z, H0, Om, xi, wC)
            else:
                continue
            total += ((pred - val) / sig) ** 2
    except:
        return 1e10
    return total

# =============================================
# AJUSTE COM EVOLUÇÃO DIFERENCIAL (robusto)
# =============================================
print("=" * 70)
print("  FLUIDO DE WEYL GENERALIZADO: Busca Global")
print("=" * 70)

# Bounds: [H0, Om, xi, wC]
bounds = [(60, 80), (0.2, 0.4), (0.0, 1.5), (-0.9, 0.3)]

print("\nRodando Evolucao Diferencial (busca global)...")
result = differential_evolution(chi2, bounds, seed=42, maxiter=1000,
                                 tol=1e-10, polish=True, workers=1)

H0_fit, Om_fit, xi_fit, wC_fit = result.x
chi2_fit = result.fun
OL_fit = (1.0 - Om_fit - Or) / (1.0 + xi_fit)
Ow_fit = xi_fit * OL_fit

print(f"\n--- MELHOR AJUSTE ---")
print(f"  H0      = {H0_fit:.2f} km/s/Mpc")
print(f"  Omega_m = {Om_fit:.4f}")
print(f"  xi      = {xi_fit:.4f}")
print(f"  w_C     = {wC_fit:.4f}")
print(f"  Omega_L = {OL_fit:.4f}")
print(f"  Omega_W = {Ow_fit:.4f}")
print(f"  chi2    = {chi2_fit:.2f}")

# Comparar com LCDM
res_lcdm = minimize(lambda p: chi2([p[0], p[1], 0.0, 1/3]),
                     x0=[67.4, 0.31], method='Nelder-Mead')
chi2_lcdm = res_lcdm.fun
print(f"\n  chi2(LCDM) = {chi2_lcdm:.2f}")
print(f"  Delta_chi2 = {chi2_fit - chi2_lcdm:.2f}")

# =============================================
# VERIFICAR w0, wa EFETIVOS
# =============================================
n_fit = 3 * (1 + wC_fit)

# w_eff(a) = (-OL + wC * Ow * a^(-n)) / (OL + Ow * a^(-n))
def w_eff(a):
    return (-OL_fit + wC_fit * Ow_fit * a**(-n_fit)) / (OL_fit + Ow_fit * a**(-n_fit))

w0_eff = w_eff(1.0)
# wa via numerical derivative
da = 0.001
wa_eff = -(w_eff(1.0 - da) - w_eff(1.0)) / da

print(f"\n--- EQUACAO DE ESTADO EFETIVA ---")
print(f"  w0_eff = {w0_eff:.4f}")
print(f"  wa_eff = {wa_eff:.4f}")
print(f"  DESI:   w0 = -0.727 +/- 0.067, wa = -1.05 +0.31/-0.27")

# =============================================
# VERIFICAR BBN
# =============================================
z_BBN = 1e9
a_BBN = 1 / (1 + z_BBN)
rho_W_BBN = Ow_fit * a_BBN**(-n_fit)
rho_r_BBN = Or * a_BBN**(-4)
ratio_BBN = rho_W_BBN / rho_r_BBN

Omega_nu_1 = 1.24e-5
Delta_Neff = rho_W_BBN / (Omega_nu_1 * a_BBN**(-4))

print(f"\n--- VINCULO BBN ---")
print(f"  rho_W/rho_r (BBN) = {ratio_BBN:.2e}")
print(f"  Delta_Neff        = {Delta_Neff:.4f}")
print(f"  Limite (Planck):   < 0.30")
print(f"  Status BBN:       {'SOBREVIVE' if Delta_Neff < 0.3 else 'VIOLADO'}")

# =============================================
# VERIFICAR HUBBLE TENSION
# =============================================
print(f"\n--- TENSAO DE HUBBLE ---")
print(f"  Planck (CMB):     H0 = 67.4 km/s/Mpc")
print(f"  SH0ES (Cefeidas): H0 = 73.0 km/s/Mpc")
print(f"  Nosso modelo:     H0 = {H0_fit:.2f} km/s/Mpc")

if H0_fit > 68.5 and H0_fit < 72.0:
    print(f"  >>> O modelo ALIVIA parcialmente a Tensao de Hubble!")
elif H0_fit > 72.0:
    print(f"  >>> O modelo favorece SH0ES!")
else:
    print(f"  >>> O modelo NAO alivia a Tensao de Hubble.")

# =============================================
# CALCULAR FATOR DE CRESCIMENTO -> S8
# =============================================
print(f"\n--- TENSAO S8 (Crescimento de Estruturas) ---")

def growth_ode(a, y, Om, OL, xi, wC):
    """ODE para o fator de crescimento linear D(a)."""
    D, dD = y
    n = 3 * (1 + wC)
    Ow = xi * OL

    E2_val = Om / a**3 + Or / a**4 + OL + Ow * a**(-n)
    if E2_val <= 0:
        return [0, 0]
    E_val = np.sqrt(E2_val)

    # dE2/da
    dE2 = -3 * Om / a**4 - 4 * Or / a**5 - n * Ow * a**(-n - 1)
    dE_over_E = dE2 / (2 * E2_val)

    # D'' + [3/a + E'/E] D' = (3/2) Om / (a^5 E^2) D
    coeff1 = 3.0 / a + dE_over_E
    source = 1.5 * Om / (a**5 * E2_val)

    ddD = source * D - coeff1 * dD
    return [dD, ddD]

# Resolver para o modelo generalizado
a_init = 1e-3
sol = solve_ivp(growth_ode, [a_init, 1.0], [a_init, 1.0],
                args=(Om_fit, OL_fit, xi_fit, wC_fit),
                method='RK45', dense_output=True, rtol=1e-8, atol=1e-10)
D_model = sol.y[0, -1]

# Resolver para LCDM
OL_lcdm = 1.0 - 0.3153 - Or
sol_lcdm = solve_ivp(growth_ode, [a_init, 1.0], [a_init, 1.0],
                      args=(0.3153, OL_lcdm, 0.0, 1/3),
                      method='RK45', dense_output=True, rtol=1e-8, atol=1e-10)
D_lcdm = sol_lcdm.y[0, -1]

# sigma8 escalado
sigma8_planck = 0.8111  # Planck 2018
sigma8_model = sigma8_planck * D_model / D_lcdm

S8_model = sigma8_model * np.sqrt(Om_fit / 0.3)
S8_planck = sigma8_planck * np.sqrt(0.3153 / 0.3)
S8_lensing = 0.776  # KiDS-1000/DES-Y3

print(f"  D(a=1) modelo:    {D_model:.6f}")
print(f"  D(a=1) LCDM:      {D_lcdm:.6f}")
print(f"  Razao D/D_LCDM:   {D_model/D_lcdm:.4f}")
print(f"  sigma8 (modelo):  {sigma8_model:.4f}")
print(f"  S8 (modelo):      {S8_model:.4f}")
print(f"  S8 (Planck):      {S8_planck:.4f}")
print(f"  S8 (Lensing):     {S8_lensing:.4f}")

if abs(S8_model - S8_lensing) < abs(S8_planck - S8_lensing):
    print(f"  >>> O modelo REDUZ a Tensao S8!")
else:
    print(f"  >>> O modelo NAO melhora a Tensao S8.")

# =============================================
# VEREDITO FINAL
# =============================================
print("\n" + "=" * 70)
print("  VEREDITO FINAL: A NATUREZA COOPEROU?")
print("=" * 70)

score = 0
tests = []

# Teste 1: Melhor que LCDM?
if chi2_fit < chi2_lcdm - 2.0:
    tests.append(("DESI BAO", "SIM", f"Delta_chi2 = {chi2_fit - chi2_lcdm:.2f}"))
    score += 1
else:
    tests.append(("DESI BAO", "MARGINAL", f"Delta_chi2 = {chi2_fit - chi2_lcdm:.2f}"))

# Teste 2: BBN OK?
if Delta_Neff < 0.3:
    tests.append(("BBN", "SOBREVIVE", f"Delta_Neff = {Delta_Neff:.4f}"))
    score += 1
else:
    tests.append(("BBN", "MORTO", f"Delta_Neff = {Delta_Neff:.4f}"))

# Teste 3: Hubble Tension?
if H0_fit > 68.5:
    tests.append(("Hubble", "ALIVIA", f"H0 = {H0_fit:.2f}"))
    score += 1
else:
    tests.append(("Hubble", "NAO AJUDA", f"H0 = {H0_fit:.2f}"))

# Teste 4: S8 Tension?
if abs(S8_model - S8_lensing) < abs(S8_planck - S8_lensing) * 0.7:
    tests.append(("S8", "ALIVIA", f"S8 = {S8_model:.4f}"))
    score += 1
else:
    tests.append(("S8", "NAO AJUDA", f"S8 = {S8_model:.4f}"))

print(f"\n{'Teste':<15} {'Resultado':<15} {'Valor':<30}")
print("-" * 60)
for name, status, val in tests:
    emoji = "[OK]" if "SIM" in status or "SOBREVIVE" in status or "ALIVIA" in status else "[X]"
    print(f"  {emoji} {name:<13} {status:<15} {val}")

print(f"\n  PONTUACAO: {score}/4")

if score >= 3:
    print(f"\n  >>> A NATUREZA COOPEROU.")
    print(f"  >>> Este modelo tem potencial para um preprint original.")
elif score >= 2:
    print(f"\n  >>> RESULTADO MISTO.")
    print(f"  >>> O modelo sobrevive mas nao e' revolucionario.")
else:
    print(f"\n  >>> A NATUREZA NOS ESMAGOU.")
    print(f"  >>> O modelo nao resolve os problemas simultaneamente.")

# =============================================
# GRAFICO FINAL: w(a) do modelo generalizado
# =============================================
fig, axes = plt.subplots(1, 2, figsize=(18, 8))
fig.patch.set_facecolor('#0a0a0a')

# Painel 1: w(a)
ax = axes[0]
ax.set_facecolor('#0a0a0a')

a_plot = np.linspace(0.25, 1.0, 500)
w_model = [w_eff(a) for a in a_plot]
w_lcdm = [-1.0] * len(a_plot)
w_desi = [-0.727 + (-1.05) * (1 - a) for a in a_plot]

ax.plot(a_plot, w_lcdm, '--', color='#888888', linewidth=2, label=r'$\Lambda$CDM')
ax.plot(a_plot, w_desi, ':', color='#ffaa00', linewidth=2.5, label='DESI CPL')
ax.plot(a_plot, w_model, '-', color='#00ff88', linewidth=3,
        label=f'Weyl Gen. ($\\xi$={xi_fit:.3f}, $w_C$={wC_fit:.3f})')

w_desi_up = [(-0.727+0.067) + (-1.05+0.31)*(1-a) for a in a_plot]
w_desi_dn = [(-0.727-0.067) + (-1.05-0.27)*(1-a) for a in a_plot]
ax.fill_between(a_plot, w_desi_dn, w_desi_up, alpha=0.15, color='#ffaa00')

ax.set_xlabel('Fator de escala $a$', fontsize=14, color='white')
ax.set_ylabel('$w(a)$', fontsize=14, color='white')
ax.set_title('Equacao de Estado: Weyl Generalizado vs DESI', fontsize=14, color='white', fontweight='bold')
ax.tick_params(colors='white', labelsize=12)
ax.legend(fontsize=12, facecolor='#1a1a1a', edgecolor='#333', labelcolor='white')
ax.grid(True, alpha=0.15, color='white')
ax.set_ylim(-2.5, 0.0)
for spine in ax.spines.values():
    spine.set_color('#333')

# Painel 2: Scorecard
ax2 = axes[1]
ax2.set_facecolor('#0a0a0a')
ax2.set_xlim(0, 10)
ax2.set_ylim(0, 10)
ax2.axis('off')

ax2.text(5, 9.5, 'SCORECARD DO MODELO', fontsize=20, color='white',
         fontweight='bold', ha='center', va='top')

y_pos = 8.0
for name, status, val in tests:
    color = '#00ff88' if 'SIM' in status or 'SOBREVIVE' in status or 'ALIVIA' in status else '#ff4444'
    marker = 'O' if color == '#00ff88' else 'X'
    ax2.text(1, y_pos, f"[{marker}]", fontsize=18, color=color, fontweight='bold', va='center')
    ax2.text(2.5, y_pos, name, fontsize=16, color='white', va='center')
    ax2.text(6, y_pos, status, fontsize=16, color=color, fontweight='bold', va='center')
    ax2.text(8.5, y_pos, val.split('=')[1].strip() if '=' in val else val,
             fontsize=14, color='#aaa', va='center')
    y_pos -= 1.5

ax2.text(5, y_pos - 0.5, f'PONTUACAO: {score}/4', fontsize=24, color='#ffaa00',
         fontweight='bold', ha='center', va='center',
         bbox=dict(boxstyle='round,pad=0.5', facecolor='#1a1a00', edgecolor='#ffaa00'))

plt.tight_layout()
plt.savefig('final_verdict.png', dpi=200, bbox_inches='tight', facecolor='#0a0a0a')
plt.close()
print("\nGrafico salvo: final_verdict.png")
