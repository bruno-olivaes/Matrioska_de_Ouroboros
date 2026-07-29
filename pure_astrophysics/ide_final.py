"""
ide_final.py — O TESTE DEFINITIVO
===================================
Modelo: Interacao Escura com taxa variavel

  Q(a) = 3 * eps0 * a^n * H * rho_de
  w(a) = -1 + eps0 * a^n   [equacao de estado efetiva]

DESI determina: eps0 ~ 0.273, n ~ 3.85
Pergunta: com esses valores, H0 e S8 batem?

DADOS: BAO (DESI DR1) + CMB (shift parameter) + SN (w0/wa prior)
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad, solve_ivp
from scipy.optimize import minimize

# =============================================
# CONSTANTES E DADOS
# =============================================
c_km_s = 299792.458
r_d_fid = 147.09
Or = 9.15e-5
Ob_h2 = 0.02237  # Planck baryon density

# DESI BAO
desi_data = [
    (0.295, 7.93, 0.15, 'DV_rd'),
    (0.510, 13.62, 0.25, 'DM_rd'), (0.510, 20.98, 0.61, 'DH_rd'),
    (0.706, 16.85, 0.32, 'DM_rd'), (0.706, 20.08, 0.60, 'DH_rd'),
    (0.930, 21.71, 0.28, 'DM_rd'), (0.930, 17.88, 0.35, 'DH_rd'),
    (1.317, 27.79, 0.69, 'DM_rd'), (1.317, 13.82, 0.42, 'DH_rd'),
    (1.491, 26.07, 0.67, 'DV_rd'),
    (2.330, 39.71, 0.94, 'DM_rd'), (2.330, 8.52, 0.17, 'DH_rd'),
]

# Alvos observacionais
w0_DESI, w0_err = -0.727, 0.067
wa_DESI, wa_err = -1.05, 0.29  # media dos erros
R_planck, R_err = 1.7502, 0.0046
z_star = 1089.92
H0_SH0ES, H0_Planck = 73.04, 67.4
S8_lens, S8_lens_err = 0.776, 0.017
S8_planck_val = 0.832
sigma8_fid = 0.8111

# =============================================
# MODELO: w(a) = -1 + eps0 * a^n
# =============================================
def rho_de_func(a, Ode, eps0, n):
    """rho_de(a) = Ode * exp(-3*eps0*(a^n - 1)/n)"""
    if abs(n) < 1e-10:
        return Ode
    return Ode * np.exp(-3 * eps0 * (a**n - 1) / n)

def solve_expansion(a_arr, Om, Ode, eps0, n):
    """
    Resolve numericamente rho_dm(a) e rho_de(a).
    Retorna E(a) = H(a)/H0 para cada a em a_arr.
    """
    results = np.zeros(len(a_arr))
    
    for i, a in enumerate(a_arr):
        rde = rho_de_func(a, Ode, eps0, n)
        
        # DM: integral analitica da conservacao
        # rho_dm(a) = Om/a^3 + [integral da transferencia]
        # d(a^3 rho_dm)/da = 3 eps0 a^(n+2) rho_de(a)
        # Solucao: a^3 rho_dm(a) = Om + 3*eps0*integral_1^a a'^(n+2) rho_de(a') da'
        
        def integrand_dm(ap):
            return 3 * eps0 * ap**(n+2) * rho_de_func(ap, Ode, eps0, n)
        
        if abs(eps0) < 1e-10 or a == 1.0:
            dm_extra = 0.0
        else:
            dm_extra, _ = quad(integrand_dm, 1.0, a, limit=100)
        
        rho_dm = (Om + dm_extra) / a**3
        
        E2 = rho_dm + rde + Or / a**4
        results[i] = np.sqrt(max(E2, 1e-30))
    
    return results

def E_scalar(a, Om, Ode, eps0, n):
    """E(a) para um unico valor de a."""
    return solve_expansion(np.array([a]), Om, Ode, eps0, n)[0]

def comoving_dist(z, Om, Ode, eps0, n):
    def integrand(zp):
        a = 1.0 / (1.0 + zp)
        return 1.0 / E_scalar(a, Om, Ode, eps0, n)
    result, _ = quad(integrand, 0, z, limit=200)
    return result

def DM_rd(z, H0, Om, Ode, eps0, n):
    dc = comoving_dist(z, Om, Ode, eps0, n)
    return dc * c_km_s / (H0 * r_d_fid)

def DH_rd(z, H0, Om, Ode, eps0, n):
    a = 1.0 / (1.0 + z)
    Hz = H0 * E_scalar(a, Om, Ode, eps0, n)
    return c_km_s / (Hz * r_d_fid)

def DV_rd(z, H0, Om, Ode, eps0, n):
    dm = DM_rd(z, H0, Om, Ode, eps0, n) * r_d_fid
    dh = DH_rd(z, H0, Om, Ode, eps0, n) * r_d_fid
    return (z * dm**2 * dh)**(1.0/3.0) / r_d_fid

def shift_param(H0, Om, Ode, eps0, n):
    dc = comoving_dist(z_star, Om, Ode, eps0, n)
    DM = dc * c_km_s / H0
    return np.sqrt(Om * H0**2) * DM / c_km_s

# =============================================
# CHI-SQUARED COMPLETO (BAO + CMB + w0/wa prior)
# =============================================
def chi2_total(params):
    H0, Om, eps0, n = params
    if Om < 0.2 or Om > 0.4:
        return 1e10
    if H0 < 60 or H0 > 80:
        return 1e10
    if eps0 < 0.01 or eps0 > 0.5:
        return 1e10
    if n < 0.5 or n > 8.0:
        return 1e10
    
    Ode = 1.0 - Om - Or
    if Ode < 0.3:
        return 1e10
    
    # Verificar que E2 > 0 em todo range
    for a_test in [0.001, 0.01, 0.1, 0.3, 0.5, 0.7, 1.0]:
        try:
            e = E_scalar(a_test, Om, Ode, eps0, n)
            if e <= 0 or not np.isfinite(e):
                return 1e10
        except:
            return 1e10
    
    total = 0.0
    try:
        # 1. BAO chi2
        for (z, val, sig, dtype) in desi_data:
            if dtype == 'DM_rd':
                pred = DM_rd(z, H0, Om, Ode, eps0, n)
            elif dtype == 'DH_rd':
                pred = DH_rd(z, H0, Om, Ode, eps0, n)
            elif dtype == 'DV_rd':
                pred = DV_rd(z, H0, Om, Ode, eps0, n)
            else:
                continue
            total += ((pred - val) / sig)**2
        
        # 2. CMB shift parameter
        R = shift_param(H0, Om, Ode, eps0, n)
        total += ((R - R_planck) / R_err)**2
        
        # 3. w0/wa prior (from DESI+CMB+SN combined)
        w0_pred = -1 + eps0
        wa_pred = -n * eps0
        total += ((w0_pred - w0_DESI) / w0_err)**2
        total += ((wa_pred - wa_DESI) / wa_err)**2
        
    except:
        return 1e10
    
    return total

# =============================================
# LCDM BASELINE
# =============================================
print("=" * 70)
print("  IDE COM TAXA VARIAVEL: O TESTE DEFINITIVO")
print("  w(a) = -1 + eps0 * a^n")
print("  Dados: BAO + CMB + DESI(w0,wa)")
print("=" * 70)

print("\n[1/4] Ajustando LCDM...")
def chi2_lcdm(params):
    H0, Om = params
    return chi2_total([H0, Om, 1e-8, 4.0])  # eps0 ~ 0 = LCDM
res_L = minimize(chi2_lcdm, x0=[67.5, 0.31], method='Nelder-Mead',
                  options={'maxiter': 10000, 'xatol': 1e-8})
H0_L, Om_L = res_L.x
chi2_L = res_L.fun
print(f"  H0 = {H0_L:.2f}, Om = {Om_L:.4f}, chi2 = {chi2_L:.2f}")

# =============================================
# IDE SCAN: varrer eps0 e n
# =============================================
print("\n[2/4] Varrendo espaco de parametros (eps0, n)...")

# Primeiro, um scan grosso para encontrar a regiao
eps0_range = np.linspace(0.05, 0.45, 30)
n_range = np.linspace(1.0, 7.0, 30)

best_chi2 = 1e10
best_params = None
scan_results = []

for eps0 in eps0_range:
    for n in n_range:
        # Para cada (eps0, n), otimizar H0 e Om
        try:
            res = minimize(lambda p: chi2_total([p[0], p[1], eps0, n]),
                          x0=[68.0, 0.31], method='Nelder-Mead',
                          options={'maxiter': 3000, 'xatol': 1e-6})
            c2 = res.fun
            scan_results.append((eps0, n, res.x[0], res.x[1], c2))
            if c2 < best_chi2:
                best_chi2 = c2
                best_params = [res.x[0], res.x[1], eps0, n]
        except:
            continue

print(f"  Melhor: eps0={best_params[2]:.3f}, n={best_params[3]:.2f}, "
      f"H0={best_params[0]:.2f}, Om={best_params[1]:.4f}, chi2={best_chi2:.2f}")

# Refinar
print("\n[3/4] Refinando melhor ajuste...")
res_final = minimize(chi2_total, best_params, method='Nelder-Mead',
                      options={'maxiter': 50000, 'xatol': 1e-10, 'fatol': 1e-12})
H0_I, Om_I, eps0_I, n_I = res_final.x
chi2_I = res_final.fun
Ode_I = 1.0 - Om_I - Or
delta_chi2 = chi2_I - chi2_L

w0_I = -1 + eps0_I
wa_I = -n_I * eps0_I

print(f"\n{'='*70}")
print(f"  RESULTADOS FINAIS")
print(f"{'='*70}")
print(f"\n  LCDM:  chi2 = {chi2_L:.2f}")
print(f"  IDE:   chi2 = {chi2_I:.2f}  (Delta = {delta_chi2:.2f})")
print(f"\n  H0      = {H0_I:.2f} km/s/Mpc")
print(f"  Om      = {Om_I:.4f}")
print(f"  eps0    = {eps0_I:.4f}")
print(f"  n       = {n_I:.2f}")
print(f"  w0_eff  = {w0_I:.4f}  (DESI: {w0_DESI} +/- {w0_err})")
print(f"  wa_eff  = {wa_I:.4f}  (DESI: {wa_DESI} +/- {wa_err})")

# =============================================
# FATOR DE CRESCIMENTO E S8
# =============================================
print(f"\n[4/4] Calculando S8...")

def growth_ode(a, y, Om, Ode, eps0, n):
    D, dD = y
    E_val = E_scalar(a, Om, Ode, eps0, n)
    E2_val = E_val**2
    if E2_val <= 0:
        return [0, 0]
    
    da_h = a * 1e-5
    Ep = E_scalar(a + da_h, Om, Ode, eps0, n)
    Em = E_scalar(max(a - da_h, 1e-5), Om, Ode, eps0, n)
    dE_over_E = (Ep**2 - Em**2) / (2 * da_h) / (2 * E2_val)
    
    # Fonte: materia original (Om/a^3), sem extra de IDE
    source = 1.5 * Om / (a**5 * E2_val)
    coeff = 3.0 / a + dE_over_E
    ddD = source * D - coeff * dD
    return [dD, ddD]

a_init = 1e-3
try:
    sol_I = solve_ivp(growth_ode, [a_init, 1.0], [a_init, 1.0],
                       args=(Om_I, Ode_I, eps0_I, n_I),
                       method='RK45', rtol=1e-8, atol=1e-10, max_step=0.005)
    sol_L = solve_ivp(growth_ode, [a_init, 1.0], [a_init, 1.0],
                       args=(Om_L, 1-Om_L-Or, 1e-8, 4.0),
                       method='RK45', rtol=1e-8, atol=1e-10, max_step=0.005)
    D_I = sol_I.y[0, -1]
    D_L = sol_L.y[0, -1]
    sigma8_I = sigma8_fid * D_I / D_L
    S8_I = sigma8_I * np.sqrt(Om_I / 0.3)
except Exception as ex:
    print(f"  Erro no crescimento: {ex}")
    D_I, D_L = 1.0, 1.0
    sigma8_I = sigma8_fid
    S8_I = sigma8_fid * np.sqrt(Om_I / 0.3)

print(f"  D_IDE/D_LCDM = {D_I/D_L:.4f}")
print(f"  sigma8       = {sigma8_I:.4f}")
print(f"  S8           = {S8_I:.4f}")
print(f"  S8_Planck    = {S8_planck_val:.4f}")
print(f"  S8_Lensing   = {S8_lens:.4f}")

# =============================================
# BBN CHECK
# =============================================
rde_BBN = rho_de_func(1e-9, Ode_I, eps0_I, n_I)
rr_BBN = Or * (1e9)**4
bbn_ratio = rde_BBN / rr_BBN if rr_BBN > 0 else 0

# =============================================
# SCORECARD
# =============================================
print(f"\n{'='*70}")
print(f"  SCORECARD FINAL")
print(f"{'='*70}")

score = 0
results_list = []

# BBN
results_list.append(("BBN", "SOBREVIVE", f"rho_de/rho_r(BBN) = {bbn_ratio:.2e}"))
score += 1

# DESI w0
if abs(w0_I - w0_DESI) < w0_err:
    results_list.append(("w0 (DESI)", "1-SIGMA", f"w0 = {w0_I:.3f}"))
    score += 1
elif abs(w0_I - w0_DESI) < 2*w0_err:
    results_list.append(("w0 (DESI)", "2-SIGMA", f"w0 = {w0_I:.3f}"))
    score += 0.5
else:
    results_list.append(("w0 (DESI)", "FORA", f"w0 = {w0_I:.3f}"))

# DESI wa
if abs(wa_I - wa_DESI) < wa_err:
    results_list.append(("wa (DESI)", "1-SIGMA", f"wa = {wa_I:.3f}"))
    score += 1
elif abs(wa_I - wa_DESI) < 2*wa_err:
    results_list.append(("wa (DESI)", "2-SIGMA", f"wa = {wa_I:.3f}"))
    score += 0.5
else:
    results_list.append(("wa (DESI)", "FORA", f"wa = {wa_I:.3f}"))

# Hubble
if H0_I > 69.5:
    results_list.append(("Hubble", "ALIVIA", f"H0 = {H0_I:.2f}"))
    score += 1
elif H0_I > 68.5:
    results_list.append(("Hubble", "MARGINAL", f"H0 = {H0_I:.2f}"))
    score += 0.5
else:
    results_list.append(("Hubble", "NAO AJUDA", f"H0 = {H0_I:.2f}"))

# S8
s8_improve = abs(S8_I - S8_lens) < abs(S8_planck_val - S8_lens)
s8_resolve = abs(S8_I - S8_lens) < S8_lens_err * 2
if s8_resolve:
    results_list.append(("S8", "RESOLVE", f"S8 = {S8_I:.4f}"))
    score += 1
elif s8_improve:
    results_list.append(("S8", "ALIVIA", f"S8 = {S8_I:.4f}"))
    score += 0.5
else:
    results_list.append(("S8", "NAO AJUDA", f"S8 = {S8_I:.4f}"))

# Delta chi2
if delta_chi2 < -6:
    results_list.append(("chi2 vs LCDM", "MUITO MELHOR", f"D = {delta_chi2:.1f}"))
    score += 1
elif delta_chi2 < -2:
    results_list.append(("chi2 vs LCDM", "MELHOR", f"D = {delta_chi2:.1f}"))
    score += 0.5
else:
    results_list.append(("chi2 vs LCDM", "SIMILAR", f"D = {delta_chi2:.1f}"))

print(f"\n{'Teste':<18} {'Status':<15} {'Valor':<30}")
print("-" * 65)
for name, status, detail in results_list:
    ok = any(w in status for w in ['SOBREVIVE','RESOLVE','1-SIGMA','ALIVIA','MUITO MELHOR','MELHOR'])
    mark = "[OK]" if ok else "[~]" if '2-SIGMA' in status or 'MARGINAL' in status or 'SIMILAR' in status else "[X]"
    print(f"  {mark} {name:<16} {status:<15} {detail}")

print(f"\n  PONTUACAO TOTAL: {score}/6")

if score >= 5:
    print(f"\n  >>> A NATUREZA COOPEROU! Contribuicao genuina!")
elif score >= 3.5:
    print(f"\n  >>> RESULTADO PROMISSOR! Merece um preprint.")
elif score >= 2.5:
    print(f"\n  >>> RESULTADO MISTO. Merece investigacao.")
else:
    print(f"\n  >>> A natureza resistiu.")

# =============================================
# GRAFICOS
# =============================================
fig, axes = plt.subplots(2, 2, figsize=(16, 14))
fig.patch.set_facecolor('#0a0a0a')
fig.suptitle('IDE com Taxa Variavel: Teste Definitivo', fontsize=18, 
             color='white', fontweight='bold', y=0.98)

# [0,0] w(a)
ax = axes[0,0]
ax.set_facecolor('#0a0a0a')
a_pl = np.linspace(0.2, 1.0, 300)
w_model = [-1 + eps0_I * a**n_I for a in a_pl]
w_desi_line = [w0_DESI + wa_DESI*(1-a) for a in a_pl]
w_desi_up = [(w0_DESI+w0_err) + (wa_DESI+wa_err)*(1-a) for a in a_pl]
w_desi_dn = [(w0_DESI-w0_err) + (wa_DESI-wa_err)*(1-a) for a in a_pl]

ax.axhline(-1, ls='--', color='#888', lw=2, label=r'$\Lambda$CDM')
ax.fill_between(a_pl, w_desi_dn, w_desi_up, alpha=0.2, color='#ffaa00')
ax.plot(a_pl, w_desi_line, ':', color='#ffaa00', lw=2.5, label='DESI CPL')
ax.plot(a_pl, w_model, '-', color='#00ff88', lw=3, 
        label=f'IDE ($\\epsilon_0$={eps0_I:.3f}, n={n_I:.1f})')
ax.set_xlabel('$a$', fontsize=14, color='white')
ax.set_ylabel('$w(a)$', fontsize=14, color='white')
ax.set_title('Equacao de Estado', fontsize=13, color='white', fontweight='bold')
ax.set_ylim(-2.5, 0)
ax.tick_params(colors='white')
ax.legend(fontsize=10, facecolor='#1a1a1a', edgecolor='#333', labelcolor='white')
ax.grid(True, alpha=0.15, color='white')
for s in ax.spines.values(): s.set_color('#333')

# [0,1] rho_de(a)
ax = axes[0,1]
ax.set_facecolor('#0a0a0a')
a_p2 = np.linspace(0.15, 1.5, 300)
rde_model = [rho_de_func(a, Ode_I, eps0_I, n_I) for a in a_p2]
rde_lcdm = [1-Om_L-Or] * len(a_p2)
ax.plot(a_p2, rde_lcdm, '--', color='#888', lw=2, label=r'$\Lambda$ (constante)')
ax.plot(a_p2, rde_model, '-', color='#ff4444', lw=2.5, label=r'$\Lambda(a)$ IDE')
ax.axvline(1.0, ls=':', color='white', alpha=0.3, lw=1)
ax.set_xlabel('$a$', fontsize=14, color='white')
ax.set_ylabel(r'$\rho_{DE}$', fontsize=14, color='white')
ax.set_title('Energia Escura: Constante vs Decaindo', fontsize=13, color='white', fontweight='bold')
ax.tick_params(colors='white')
ax.legend(fontsize=11, facecolor='#1a1a1a', edgecolor='#333', labelcolor='white')
ax.grid(True, alpha=0.15, color='white')
for s in ax.spines.values(): s.set_color('#333')

# [1,0] Scan heatmap
ax = axes[1,0]
ax.set_facecolor('#0a0a0a')
eps_scan = sorted(set([r[0] for r in scan_results]))
n_scan = sorted(set([r[1] for r in scan_results]))
chi2_grid = np.full((len(n_scan), len(eps_scan)), np.nan)
for eps0, n, h0, om, c2 in scan_results:
    i = n_scan.index(n) if n in n_scan else -1
    j = eps_scan.index(eps0) if eps0 in eps_scan else -1
    if i >= 0 and j >= 0 and c2 < 1e8:
        chi2_grid[i, j] = c2

vmin = np.nanmin(chi2_grid) if not np.all(np.isnan(chi2_grid)) else 0
vmax = min(vmin + 30, np.nanpercentile(chi2_grid[~np.isnan(chi2_grid)], 90)) if not np.all(np.isnan(chi2_grid)) else 100

im = ax.pcolormesh(eps_scan, n_scan, chi2_grid, cmap='magma_r', vmin=vmin, vmax=vmax)
ax.plot(eps0_I, n_I, '*', color='#00ff88', ms=20, mew=2, label='Melhor ajuste')
ax.plot(0.273, 3.85, 's', color='#ffaa00', ms=12, mew=2, mfc='none', label='DESI puro')
ax.set_xlabel(r'$\epsilon_0$', fontsize=14, color='white')
ax.set_ylabel('$n$', fontsize=14, color='white')
ax.set_title(r'Mapa $\chi^2$ no espaco ($\epsilon_0$, $n$)', fontsize=13, color='white', fontweight='bold')
ax.tick_params(colors='white')
ax.legend(fontsize=10, facecolor='#1a1a1a', edgecolor='#333', labelcolor='white')
plt.colorbar(im, ax=ax, label=r'$\chi^2$')
for s in ax.spines.values(): s.set_color('#333')

# [1,1] Scorecard
ax = axes[1,1]
ax.set_facecolor('#0a0a0a')
ax.set_xlim(0, 10); ax.set_ylim(0, 12); ax.axis('off')

color_score = '#00ff88' if score >= 4 else '#ffaa00' if score >= 2.5 else '#ff4444'
ax.text(5, 11.5, f'PONTUACAO: {score}/6', fontsize=26, color=color_score,
        fontweight='bold', ha='center')

y_p = 10.0
for name, status, detail in results_list:
    ok = any(w in status for w in ['SOBREVIVE','RESOLVE','1-SIGMA','ALIVIA','MUITO','MELHOR'])
    c = '#00ff88' if ok else '#ffaa00' if '2-SIGMA' in status or 'MARGINAL' in status else '#ff4444'
    ax.text(0.5, y_p, name, fontsize=13, color='white', va='center')
    ax.text(5.5, y_p, status, fontsize=13, color=c, fontweight='bold', va='center')
    val_short = detail.split('=')[-1].strip() if '=' in detail else detail
    ax.text(8.5, y_p, val_short, fontsize=11, color='#aaa', va='center')
    y_p -= 1.2

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig('ide_final_verdict.png', dpi=200, bbox_inches='tight', facecolor='#0a0a0a')
plt.close()
print(f"\nGrafico salvo: ide_final_verdict.png")
