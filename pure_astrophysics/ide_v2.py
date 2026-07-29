"""
ide_v2.py — ENERGIA ESCURA INTERAGENTE (CORRIGIDO)
===================================================
BUG ANTERIOR: A formula de rho_dm_extra tinha sinal e expoente errados.

MODELO CORRETO:
  rho_de(a) = OL_eff * a^(3*eps)     [energia escura, escala como fluido com w = -1-eps]
  rho_dm(a) = Om_eff / a^3           [materia escura efetiva, reduzida]
  
  Onde:
    OL_eff = OL0 / (eps + 1)
    Om_eff = Om + eps*OL0/(eps+1) = Om - |eps|*OL0/(1-|eps|)   [para eps < 0]
    OL0    = 1 - Om - Or  (flatness)

  eps < 0  =>  w_eff = -1 - eps > -1  =>  DESI-compatible!
  eps < 0  =>  Om_eff < Om  =>  MENOS materia => S8 MENOR!
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad, solve_ivp
from scipy.optimize import minimize, differential_evolution

# =============================================
# DADOS
# =============================================
desi_data = [
    (0.295, 7.93, 0.15, 'DV_rd'),
    (0.510, 13.62, 0.25, 'DM_rd'), (0.510, 20.98, 0.61, 'DH_rd'),
    (0.706, 16.85, 0.32, 'DM_rd'), (0.706, 20.08, 0.60, 'DH_rd'),
    (0.930, 21.71, 0.28, 'DM_rd'), (0.930, 17.88, 0.35, 'DH_rd'),
    (1.317, 27.79, 0.69, 'DM_rd'), (1.317, 13.82, 0.42, 'DH_rd'),
    (1.491, 26.07, 0.67, 'DV_rd'),
    (2.330, 39.71, 0.94, 'DM_rd'), (2.330, 8.52, 0.17, 'DH_rd'),
]

c_km_s = 299792.458
r_d_fid = 147.09
Or = 9.15e-5

# CMB shift parameter (Planck 2018)
R_planck = 1.7502
R_planck_err = 0.0046
z_star = 1089.92

# =============================================
# MODELO IDE CORRIGIDO
# =============================================
def get_params(Om, eps):
    """Calcula parametros derivados do modelo IDE."""
    OL0 = 1.0 - Om - Or
    if abs(eps + 1) < 1e-10:
        return None
    OL_eff = OL0 / (eps + 1)
    Om_eff = Om + eps * OL0 / (eps + 1)
    return OL0, OL_eff, Om_eff

def E2(a, Om_eff, OL_eff, eps):
    """E(a)^2 = H(a)^2 / H0^2"""
    return Om_eff / a**3 + Or / a**4 + OL_eff * a**(3*eps)

def E(a, Om_eff, OL_eff, eps):
    v = E2(a, Om_eff, OL_eff, eps)
    return np.sqrt(max(v, 1e-30))

def comoving_dist(z, Om_eff, OL_eff, eps):
    def integrand(zp):
        a = 1.0 / (1.0 + zp)
        return 1.0 / E(a, Om_eff, OL_eff, eps)
    result, _ = quad(integrand, 0, z, limit=200)
    return result

def DM_rd(z, H0, Om_eff, OL_eff, eps):
    dc = comoving_dist(z, Om_eff, OL_eff, eps)
    return dc * c_km_s / (H0 * r_d_fid)

def DH_rd(z, H0, Om_eff, OL_eff, eps):
    a = 1.0 / (1.0 + z)
    Hz = H0 * E(a, Om_eff, OL_eff, eps)
    return c_km_s / (Hz * r_d_fid)

def DV_rd(z, H0, Om_eff, OL_eff, eps):
    dm = DM_rd(z, H0, Om_eff, OL_eff, eps) * r_d_fid
    dh = DH_rd(z, H0, Om_eff, OL_eff, eps) * r_d_fid
    return (z * dm**2 * dh)**(1.0/3.0) / r_d_fid

def shift_param(H0, Om, Om_eff, OL_eff, eps):
    dc = comoving_dist(z_star, Om_eff, OL_eff, eps)
    DM = dc * c_km_s / H0
    return np.sqrt(Om * H0**2) * DM / c_km_s

# =============================================
# CHI-SQUARED (BAO + CMB prior)
# =============================================
def chi2(params):
    H0, Om, eps = params
    if Om < 0.15 or Om > 0.45 or eps < -0.35 or eps > 0.05:
        return 1e10
    if H0 < 55 or H0 > 85:
        return 1e10
    
    p = get_params(Om, eps)
    if p is None:
        return 1e10
    OL0, OL_eff, Om_eff = p
    
    if OL_eff < 0 or Om_eff < 0:
        return 1e10
    
    # Verificar que E2 > 0 em todo o range
    for a_test in [0.01, 0.1, 0.3, 0.5, 0.7, 1.0]:
        if E2(a_test, Om_eff, OL_eff, eps) <= 0:
            return 1e10
    
    total = 0.0
    try:
        for (z, val, sig, dtype) in desi_data:
            if dtype == 'DM_rd':
                pred = DM_rd(z, H0, Om_eff, OL_eff, eps)
            elif dtype == 'DH_rd':
                pred = DH_rd(z, H0, Om_eff, OL_eff, eps)
            elif dtype == 'DV_rd':
                pred = DV_rd(z, H0, Om_eff, OL_eff, eps)
            else:
                continue
            total += ((pred - val) / sig)**2
        
        # CMB shift parameter
        R = shift_param(H0, Om, Om_eff, OL_eff, eps)
        total += ((R - R_planck) / R_planck_err)**2
        
    except:
        return 1e10
    
    return total

# =============================================
# AJUSTE
# =============================================
print("=" * 70)
print("  ENERGIA ESCURA INTERAGENTE v2 (CORRIGIDO)")
print("  Lambda decai: w_eff = -1 - epsilon")
print("  Um unico parametro: epsilon")
print("=" * 70)

# LCDM
print("\n[1/3] Ajustando LCDM...")
res_lcdm = minimize(lambda p: chi2([p[0], p[1], 0.0]),
                     x0=[67.4, 0.315], method='Nelder-Mead',
                     options={'xatol': 1e-8, 'fatol': 1e-10, 'maxiter': 10000})
H0_L, Om_L = res_lcdm.x
chi2_L = res_lcdm.fun
print(f"  H0={H0_L:.2f}, Om={Om_L:.4f}, chi2={chi2_L:.2f}")

# IDE: busca global
print("\n[2/3] Ajustando IDE (busca global)...")
bounds = [(60, 80), (0.20, 0.40), (-0.30, -0.001)]
result = differential_evolution(chi2, bounds, seed=42, maxiter=3000,
                                 tol=1e-12, polish=True, workers=1,
                                 popsize=30)

H0_I, Om_I, eps_I = result.x
chi2_I = result.fun
p = get_params(Om_I, eps_I)
OL0_I, OL_eff_I, Om_eff_I = p

# Polishing com Nelder-Mead
res_polish = minimize(chi2, [H0_I, Om_I, eps_I], method='Nelder-Mead',
                       options={'xatol': 1e-10, 'fatol': 1e-12, 'maxiter': 20000})
if res_polish.fun < chi2_I:
    H0_I, Om_I, eps_I = res_polish.x
    chi2_I = res_polish.fun
    OL0_I, OL_eff_I, Om_eff_I = get_params(Om_I, eps_I)

delta_chi2 = chi2_I - chi2_L
w_eff = -1 - eps_I

print(f"\n{'='*70}")
print(f"  RESULTADOS")
print(f"{'='*70}")
print(f"\n  LCDM:  H0={H0_L:.2f}, Om={Om_L:.4f}, chi2={chi2_L:.2f}")
print(f"\n  IDE:   H0={H0_I:.2f}, Om={Om_I:.4f}, eps={eps_I:.4f}")
print(f"         OL0={OL0_I:.4f}, OL_eff={OL_eff_I:.4f}, Om_eff={Om_eff_I:.4f}")
print(f"         chi2={chi2_I:.2f}, Delta_chi2={delta_chi2:.2f}")
print(f"         w_eff = {w_eff:.4f}")
print(f"         DESI: w0 = -0.727 +/- 0.067")

# =============================================
# FATOR DE CRESCIMENTO -> S8
# =============================================
print(f"\n[3/3] Calculando fator de crescimento...")

def growth_ode(a, y, Om_grav, Om_eff, OL_eff, eps):
    """
    Equacao de crescimento linear.
    Om_grav = materia gravitacional que forma estruturas (DM original).
    A taxa de expansao E(a) usa Om_eff e OL_eff.
    """
    D, dD = y
    e2 = E2(a, Om_eff, OL_eff, eps)
    if e2 <= 0:
        return [0, 0]
    
    # dE2/da
    da_h = a * 1e-5
    e2p = E2(a + da_h, Om_eff, OL_eff, eps)
    e2m = E2(a - da_h, Om_eff, OL_eff, eps)
    de2 = (e2p - e2m) / (2 * da_h)
    dE_over_E = de2 / (2 * e2)
    
    # Fonte gravitacional: apenas DM original (fria, aglomera)
    source = 1.5 * Om_grav / (a**5 * e2)
    coeff = 3.0 / a + dE_over_E
    
    ddD = source * D - coeff * dD
    return [dD, ddD]

a_init = 1e-3

# IDE
sol_I = solve_ivp(growth_ode, [a_init, 1.0], [a_init, 1.0],
                   args=(Om_I, Om_eff_I, OL_eff_I, eps_I),
                   method='RK45', rtol=1e-8, atol=1e-10,
                   max_step=0.01)
D_I = sol_I.y[0, -1]

# LCDM
OL_L = 1.0 - Om_L - Or
sol_L = solve_ivp(growth_ode, [a_init, 1.0], [a_init, 1.0],
                   args=(Om_L, Om_L, OL_L, 0.0),
                   method='RK45', rtol=1e-8, atol=1e-10,
                   max_step=0.01)
D_L = sol_L.y[0, -1]

sigma8_planck = 0.8111
sigma8_I = sigma8_planck * D_I / D_L
S8_I = sigma8_I * np.sqrt(Om_I / 0.3)
S8_planck = sigma8_planck * np.sqrt(0.3153 / 0.3)
S8_lensing = 0.776

print(f"  D_IDE/D_LCDM = {D_I/D_L:.4f}")
print(f"  sigma8_IDE   = {sigma8_I:.4f}")
print(f"  S8_IDE       = {S8_I:.4f}")
print(f"  S8_Planck    = {S8_planck:.4f}")
print(f"  S8_Lensing   = {S8_lensing:.4f}")

# =============================================
# SCORECARD
# =============================================
print(f"\n{'='*70}")
print(f"  SCORECARD FINAL")
print(f"{'='*70}")

score = 0
results_list = []

# BBN (automaticamente seguro)
results_list.append(("BBN", "SOBREVIVE", "Lambda irrelevante no BBN"))
score += 1

# Hubble
if H0_I > 69.0:
    results_list.append(("Hubble", "ALIVIA", f"H0 = {H0_I:.2f}"))
    score += 1
elif H0_I > 68.0:
    results_list.append(("Hubble", "MARGINAL", f"H0 = {H0_I:.2f}"))
    score += 0.5
else:
    results_list.append(("Hubble", "NAO AJUDA", f"H0 = {H0_I:.2f}"))

# S8
if abs(S8_I - S8_lensing) < abs(S8_planck - S8_lensing) * 0.5:
    results_list.append(("S8", "RESOLVE", f"S8 = {S8_I:.4f}"))
    score += 1
elif abs(S8_I - S8_lensing) < abs(S8_planck - S8_lensing):
    results_list.append(("S8", "ALIVIA", f"S8 = {S8_I:.4f}"))
    score += 0.5
else:
    results_list.append(("S8", "NAO AJUDA", f"S8 = {S8_I:.4f}"))

# DESI
if delta_chi2 < -4.0:
    results_list.append(("DESI", "MUITO MELHOR", f"Dchi2 = {delta_chi2:.2f}"))
    score += 1
elif delta_chi2 < -2.0:
    results_list.append(("DESI", "MELHOR", f"Dchi2 = {delta_chi2:.2f}"))
    score += 0.5
elif delta_chi2 < 0:
    results_list.append(("DESI", "MARGINAL", f"Dchi2 = {delta_chi2:.2f}"))
else:
    results_list.append(("DESI", "PIOR", f"Dchi2 = {delta_chi2:.2f}"))

# w0 compatibility
w_in_1sigma = abs(w_eff - (-0.727)) < 0.067
w_in_2sigma = abs(w_eff - (-0.727)) < 2*0.067

print(f"\n{'Teste':<15} {'Status':<15} {'Detalhe':<35}")
print("-" * 65)
for name, status, detail in results_list:
    mark = "[OK]" if "SOBREVIVE" in status or "RESOLVE" in status or "ALIVIA" in status or "MELHOR" in status or "MUITO" in status else "[X]" if "NAO" in status or "PIOR" in status else "[~]"
    print(f"  {mark} {name:<13} {status:<15} {detail}")

print(f"\n  w_eff = {w_eff:.4f} (DESI: -0.727 +/- 0.067)")
print(f"  Dentro de 1sigma: {'SIM' if w_in_1sigma else 'NAO'}")
print(f"  Dentro de 2sigma: {'SIM' if w_in_2sigma else 'NAO'}")
print(f"\n  PONTUACAO: {score}/4")

if score >= 3:
    print(f"\n  >>> A NATUREZA COOPEROU! Potencial para preprint.")
elif score >= 2:
    print(f"\n  >>> RESULTADO MISTO. Promissor mas incompleto.")
else:
    print(f"\n  >>> A natureza nos esmagou novamente.")

# =============================================
# GRAFICOS
# =============================================
fig, axes = plt.subplots(2, 2, figsize=(16, 14))
fig.patch.set_facecolor('#0a0a0a')
fig.suptitle('Energia Escura Interagente (IDE) vs DESI DR1',
             fontsize=18, color='white', fontweight='bold', y=0.98)

# [0,0] w(a)
ax = axes[0, 0]
ax.set_facecolor('#0a0a0a')
a_plot = np.linspace(0.2, 1.0, 500)
ax.axhline(-1, color='#888', ls='--', lw=2, label=r'$\Lambda$CDM ($w=-1$)')
ax.axhline(w_eff, color='#00ff88', lw=3, label=f'IDE ($w={w_eff:.3f}$)')
w_desi = [-0.727 + (-1.05)*(1-a) for a in a_plot]
w_desi_up = [(-0.727+0.067) + (-1.05+0.31)*(1-a) for a in a_plot]
w_desi_dn = [(-0.727-0.067) + (-1.05-0.27)*(1-a) for a in a_plot]
ax.fill_between(a_plot, w_desi_dn, w_desi_up, alpha=0.2, color='#ffaa00')
ax.plot(a_plot, w_desi, ':', color='#ffaa00', lw=2.5, label='DESI CPL')
ax.axhline(-0.727, color='#ff4444', ls=':', lw=1.5, alpha=0.5)
ax.set_xlabel('$a$', fontsize=14, color='white')
ax.set_ylabel('$w(a)$', fontsize=14, color='white')
ax.set_title('Equacao de Estado', fontsize=14, color='white', fontweight='bold')
ax.set_ylim(-2.5, 0)
ax.tick_params(colors='white')
ax.legend(fontsize=10, facecolor='#1a1a1a', edgecolor='#333', labelcolor='white')
ax.grid(True, alpha=0.15, color='white')
for s in ax.spines.values(): s.set_color('#333')

# [0,1] Densidades
ax = axes[0, 1]
ax.set_facecolor('#0a0a0a')
a_p2 = np.linspace(0.15, 2.0, 500)
rde_I = [OL_eff_I * a**(3*eps_I) for a in a_p2]
rdm_I = [Om_eff_I / a**3 for a in a_p2]
rde_L = [OL_L] * len(a_p2)
rdm_L = [Om_L / a**3 for a in a_p2]

ax.plot(a_p2, rde_L, '--', color='#666', lw=1.5, label=r'$\Lambda$ (LCDM)')
ax.plot(a_p2, rde_I, '-', color='#ff4444', lw=2.5, label=r'$\Lambda(a)$ IDE')
ax.plot(a_p2, rdm_L, '--', color='#4488ff', lw=1.5, label='DM (LCDM)')
ax.plot(a_p2, rdm_I, '-', color='#00ccff', lw=2.5, label='DM (IDE)')
ax.set_xlabel('$a$', fontsize=14, color='white')
ax.set_ylabel(r'$\rho/\rho_{c,0}$', fontsize=14, color='white')
ax.set_title('Evolucao das Densidades', fontsize=14, color='white', fontweight='bold')
ax.set_yscale('log')
ax.set_ylim(0.01, 100)
ax.tick_params(colors='white')
ax.legend(fontsize=9, facecolor='#1a1a1a', edgecolor='#333', labelcolor='white')
ax.grid(True, alpha=0.15, color='white')
for s in ax.spines.values(): s.set_color('#333')

# [1,0] BAO residuals
ax = axes[1, 0]
ax.set_facecolor('#0a0a0a')
residuals_L = []
residuals_I = []
z_pts_all = []
for (z, val, sig, dtype) in desi_data:
    z_pts_all.append(z)
    if dtype == 'DM_rd':
        pred_L = DM_rd(z, H0_L, Om_L, OL_L, 0.0)
        pred_I = DM_rd(z, H0_I, Om_eff_I, OL_eff_I, eps_I)
    elif dtype == 'DH_rd':
        pred_L = DH_rd(z, H0_L, Om_L, OL_L, 0.0)
        pred_I = DH_rd(z, H0_I, Om_eff_I, OL_eff_I, eps_I)
    elif dtype == 'DV_rd':
        pred_L = DV_rd(z, H0_L, Om_L, OL_L, 0.0)
        pred_I = DV_rd(z, H0_I, Om_eff_I, OL_eff_I, eps_I)
    residuals_L.append((pred_L - val) / sig)
    residuals_I.append((pred_I - val) / sig)

x = np.arange(len(desi_data))
w_bar = 0.35
ax.bar(x - w_bar/2, residuals_L, w_bar, color='#888', alpha=0.7, label=r'$\Lambda$CDM')
ax.bar(x + w_bar/2, residuals_I, w_bar, color='#00ff88', alpha=0.7, label='IDE')
ax.axhline(0, color='white', lw=0.5, alpha=0.3)
ax.set_xlabel('Ponto de dados BAO', fontsize=14, color='white')
ax.set_ylabel(r'Residual $(\hat{x}-x)/\sigma$', fontsize=14, color='white')
ax.set_title('Residuais BAO', fontsize=14, color='white', fontweight='bold')
ax.tick_params(colors='white')
ax.legend(fontsize=11, facecolor='#1a1a1a', edgecolor='#333', labelcolor='white')
ax.grid(True, alpha=0.15, color='white')
for s in ax.spines.values(): s.set_color('#333')

# [1,1] Scorecard
ax = axes[1, 1]
ax.set_facecolor('#0a0a0a')
ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis('off')
ax.text(5, 9.5, f'PONTUACAO: {score}/4', fontsize=26, 
        color='#00ff88' if score >= 3 else '#ffaa00' if score >= 2 else '#ff4444',
        fontweight='bold', ha='center')

y_pos = 8.0
for name, status, detail in results_list:
    c = '#00ff88' if any(w in status for w in ['SOBREVIVE', 'RESOLVE', 'ALIVIA', 'MELHOR', 'MUITO']) else '#ff4444'
    ax.text(1, y_pos, name, fontsize=16, color='white', va='center')
    ax.text(5, y_pos, status, fontsize=16, color=c, fontweight='bold', va='center')
    y_pos -= 1.2

ax.text(5, y_pos - 0.5, f'$w_{{eff}} = {w_eff:.3f}$', fontsize=20, 
        color='white', ha='center', va='center')
ax.text(5, y_pos - 1.5, f'$\\epsilon = {eps_I:.4f}$', fontsize=18, 
        color='#00ff88', ha='center', va='center')

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig('ide_v2_verdict.png', dpi=200, bbox_inches='tight', facecolor='#0a0a0a')
plt.close()
print(f"\nGrafico salvo: ide_v2_verdict.png")
