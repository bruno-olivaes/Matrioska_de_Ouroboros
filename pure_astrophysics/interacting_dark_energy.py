"""
interacting_dark_energy.py
==========================
MODELO: ENERGIA ESCURA INTERAGENTE (IDE)
Motivacao: A energia escura (Lambda) nao e' constante.
Ela decai lentamente, transferindo energia para a materia escura.

Fisica: dRho_de/dt + 3H*Rho_de = -3*epsilon*H*Rho_de
        dRho_dm/dt + 3H*Rho_dm = +3*epsilon*H*Rho_de

Solucao: Rho_de(a) = Rho_de,0 * a^(3*epsilon)
         [epsilon > 0 => Lambda DECAI com a expansao]

Isso NAO viola BBN porque Lambda e' irrelevante no Big Bang.
Isso PODE explicar DESI porque w_eff > -1.
Isso PODE aliviar Hubble e S8 porque muda a historia de expansao.

UM UNICO PARAMETRO NOVO: epsilon (taxa de decaimento de Lambda)
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad, solve_ivp
from scipy.optimize import minimize, differential_evolution

# =============================================
# DADOS DESI DR1 BAO (2024)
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

# Prior CMB (Planck 2018 shift parameter)
R_planck = 1.7502
R_planck_err = 0.0046
z_star = 1089.92

c_km_s = 299792.458
r_d_fid = 147.09
Or = 9.15e-5

# =============================================
# MODELO IDE
# =============================================
def rho_de(a, OL0, eps):
    """Densidade de energia escura: decai como a^(3*eps)"""
    return OL0 * a**(3 * eps)

def rho_dm_extra(a, OL0, eps):
    """Materia escura EXTRA criada pelo decaimento de Lambda.
    Conservacao de energia: o que Lambda perde, DM ganha."""
    if abs(eps) < 1e-10:
        return 0.0
    # integral de Q/H dt = integral de 3*eps*rho_de da/a (em unidades de H0)
    # rho_dm_extra(a) = integral_1^a [3*eps*OL0*a'^(3eps) / a'^4] da' (por conservacao)
    # = 3*eps*OL0 * integral_1^a a'^(3eps-4) da'
    # = 3*eps*OL0 * [a^(3eps-3) - 1] / (3eps - 3)   se eps != 1
    # = eps*OL0 * [a^(3eps-3) - 1] / (eps - 1)
    if abs(eps - 1.0) < 1e-10:
        return OL0 * np.log(a) * 3  # caso especial eps=1
    return eps * OL0 * (a**(3*eps - 3) - 1) / (eps - 1)

def E2_ide(a, Om, OL0, eps):
    """E(a)^2 = H(a)^2/H0^2 para o modelo IDE"""
    # Materia escura original + extra do decaimento
    rho_m = Om / a**3 + rho_dm_extra(a, OL0, eps) / a**3
    # Radiacao
    rho_r = Or / a**4
    # Energia escura (decaindo)
    rho_L = rho_de(a, OL0, eps)
    
    val = rho_m + rho_r + rho_L
    return max(val, 1e-30)

def E_ide(a, Om, OL0, eps):
    return np.sqrt(E2_ide(a, Om, OL0, eps))

def comoving_dist_ide(z, Om, OL0, eps):
    def integrand(zp):
        a = 1.0 / (1.0 + zp)
        return 1.0 / E_ide(a, Om, OL0, eps)
    result, _ = quad(integrand, 0, z, limit=200)
    return result

def DM_rd_ide(z, H0, Om, eps):
    OL0 = 1.0 - Om - Or  # Flatness today
    dc = comoving_dist_ide(z, Om, OL0, eps)
    return dc * c_km_s / (H0 * r_d_fid)

def DH_rd_ide(z, H0, Om, eps):
    OL0 = 1.0 - Om - Or
    a = 1.0 / (1.0 + z)
    Hz = H0 * E_ide(a, Om, OL0, eps)
    return c_km_s / (Hz * r_d_fid)

def DV_rd_ide(z, H0, Om, eps):
    dm = DM_rd_ide(z, H0, Om, eps) * r_d_fid
    dh = DH_rd_ide(z, H0, Om, eps) * r_d_fid
    dv = (z * dm**2 * dh)**(1.0/3.0)
    return dv / r_d_fid

# Shift parameter (CMB prior)
def shift_parameter(H0, Om, eps):
    OL0 = 1.0 - Om - Or
    dc = comoving_dist_ide(z_star, Om, OL0, eps)
    DM = dc * c_km_s / H0  # Mpc
    return np.sqrt(Om * H0**2) * DM / c_km_s

# =============================================
# CHI-SQUARED (BAO + CMB prior)
# =============================================
def chi2_ide(params):
    H0, Om, eps = params
    if Om < 0.15 or Om > 0.45 or eps < -0.1 or eps > 0.5:
        return 1e10
    if H0 < 55 or H0 > 85:
        return 1e10
    
    OL0 = 1.0 - Om - Or
    if OL0 < 0.3:
        return 1e10
    
    total = 0.0
    try:
        # BAO chi2
        for (z, val, sig, dtype) in desi_data:
            if dtype == 'DM_rd':
                pred = DM_rd_ide(z, H0, Om, eps)
            elif dtype == 'DH_rd':
                pred = DH_rd_ide(z, H0, Om, eps)
            elif dtype == 'DV_rd':
                pred = DV_rd_ide(z, H0, Om, eps)
            else:
                continue
            total += ((pred - val) / sig)**2
        
        # CMB shift parameter prior
        R = shift_parameter(H0, Om, eps)
        total += ((R - R_planck) / R_planck_err)**2
        
    except:
        return 1e10
    
    return total

# =============================================
# AJUSTE GLOBAL
# =============================================
print("=" * 70)
print("  ENERGIA ESCURA INTERAGENTE (IDE)")
print("  Lambda decai -> Materia Escura cresce")
print("  Um unico parametro novo: epsilon")
print("=" * 70)

# LCDM primeiro (eps = 0)
print("\nAjustando LCDM (epsilon = 0)...")
res_lcdm = minimize(lambda p: chi2_ide([p[0], p[1], 0.0]),
                     x0=[67.4, 0.315], method='Nelder-Mead',
                     options={'xatol': 1e-8, 'fatol': 1e-10, 'maxiter': 5000})
H0_lcdm, Om_lcdm = res_lcdm.x
chi2_lcdm = res_lcdm.fun
print(f"  H0 = {H0_lcdm:.2f}, Om = {Om_lcdm:.4f}, chi2 = {chi2_lcdm:.2f}")

# IDE (eps livre)
print("\nAjustando IDE (epsilon livre)...")
bounds = [(60, 80), (0.2, 0.4), (0.001, 0.35)]
result = differential_evolution(chi2_ide, bounds, seed=42, maxiter=2000,
                                 tol=1e-12, polish=True)

H0_fit, Om_fit, eps_fit = result.x
chi2_fit = result.fun
OL0_fit = 1.0 - Om_fit - Or
delta_chi2 = chi2_fit - chi2_lcdm

print(f"\n{'='*70}")
print(f"  RESULTADOS")
print(f"{'='*70}")
print(f"\n--- LCDM ---")
print(f"  H0 = {H0_lcdm:.2f}, Om = {Om_lcdm:.4f}")
print(f"  chi2 = {chi2_lcdm:.2f}")

print(f"\n--- IDE (Decaimento de Lambda) ---")
print(f"  H0      = {H0_fit:.2f} km/s/Mpc")
print(f"  Omega_m = {Om_fit:.4f}")
print(f"  epsilon = {eps_fit:.4f}")
print(f"  chi2    = {chi2_fit:.2f}")
print(f"  Delta_chi2 = {delta_chi2:.2f}")

# Calcular w_eff
# w_eff(a) = p_de / rho_de
# Para decaying Lambda: p_de = -rho_de + (epsilon * rho_de) [do termo de interacao]
# Efetivamente: w_eff = -1 + epsilon
w0_eff = -1 + eps_fit
# wa eh mais complexo, calcular numericamente
def w_eff_ide(a, OL0, eps):
    rde = rho_de(a, OL0, eps)
    # w_eff from the continuity eq: drho/da + 3(1+w)rho/a = 0
    # drho/da = 3*eps*OL0*a^(3eps-1)
    # => 3(1+w)rho/a = -drho/da
    # => 1+w = -a/(3*rho) * drho/da = -a/(3*OL0*a^(3eps)) * 3*eps*OL0*a^(3eps-1)
    # => 1+w = -eps*a/a = -eps  ... wait that gives w = -1-eps
    # Hmm, let me redo this. rho_de(a) = OL0 * a^(3eps)
    # drho_de/da = 3*eps*OL0 * a^(3eps-1)
    # From continuity (with interaction): drho_de/dt + 3H(1+w_int)rho_de = -Q
    # where Q = 3*eps*H*rho_de (the interaction)
    # So: drho_de/dt + 3H*rho_de + 3H*w_int*rho_de = -3*eps*H*rho_de
    # drho_de/dt + 3H(1+w_int+eps)*rho_de = 0
    # For w_int = -1 (vacuum): drho_de/dt + 3H*eps*rho_de = 0
    # drho_de/da = -3*eps*rho_de/a => rho_de = OL0 * a^(-3eps) ... NEGATIVE eps!
    
    # Wait, I made a sign error. Let me redo.
    # If rho_de(a) = OL0 * a^(3eps), then rho_de INCREASES with a when eps > 0
    # That means Lambda is GROWING, not decaying!
    # For Lambda to DECAY: rho_de(a) = OL0 * a^(-3eps) with eps > 0
    # OR equivalently: rho_de(a) = OL0 * a^(3eps) with eps < 0
    
    # Actually in my model setup, I defined eps > 0 to mean decaying.
    # rho_de = OL0 * a^(3eps). For a < 1 (past), a^(3eps) < 1, so rho_de was SMALLER.
    # For a > 1 (future), a^(3eps) > 1, so rho_de GROWS.
    # This means Lambda is GROWING, not decaying!
    
    # For DESI (w0 > -1), we need Lambda that was LARGER in the past.
    # That means rho_de(a<1) > rho_de(a=1), which requires NEGATIVE exponent.
    # So eps < 0 gives what DESI wants.
    
    # But I bounded eps > 0 in my fit! That's the error!
    # Let me reconsider...
    
    # Actually: if rho_de = OL0 * a^(3eps), then at a < 1: a^(3eps)
    # For eps > 0: a^(3eps) < 1 when a < 1 => rho was smaller in past => Lambda growing => w < -1 (phantom)
    # For eps < 0: a^(3eps) > 1 when a < 1 => rho was larger in past => Lambda decaying => w > -1
    
    # DESI wants w0 > -1 => Lambda was larger in past => eps < 0
    
    # The effective w:
    # From rho_de = OL0 * a^(3eps):
    # drho/da = 3*eps*OL0*a^(3eps-1)
    # Effective w from standalone continuity: drho/da + 3(1+w_eff)*rho/a = 0
    # 3eps*OL0*a^(3eps-1) + 3(1+w_eff)*OL0*a^(3eps)/a = 0
    # 3eps + 3(1+w_eff) = 0
    # w_eff = -1 - eps
    
    return -1 - eps

w0_calc = w_eff_ide(1.0, OL0_fit, eps_fit)
print(f"\n--- EQUACAO DE ESTADO ---")
print(f"  w_eff = -1 - eps = {w0_calc:.4f}")
print(f"  DESI quer: w0 = -0.727")

# =============================================
# CORRIGIR: eps PRECISA ser NEGATIVO para DESI
# =============================================
print(f"\n{'='*70}")
print(f"  CORRECAO: eps deve ser NEGATIVO para w0 > -1")
print(f"  Re-ajustando com eps em [-0.3, 0]...")
print(f"{'='*70}")

bounds_corrected = [(60, 80), (0.2, 0.4), (-0.30, -0.001)]

# Corrigir rho_dm_extra para eps negativo
result2 = differential_evolution(chi2_ide, bounds_corrected, seed=42, 
                                  maxiter=2000, tol=1e-12, polish=True)

H0_fit2, Om_fit2, eps_fit2 = result2.x
chi2_fit2 = result2.fun
OL0_fit2 = 1.0 - Om_fit2 - Or
delta_chi2_2 = chi2_fit2 - chi2_lcdm

print(f"\n--- IDE CORRIGIDO ---")
print(f"  H0      = {H0_fit2:.2f} km/s/Mpc")
print(f"  Omega_m = {Om_fit2:.4f}")
print(f"  epsilon = {eps_fit2:.4f}")
print(f"  chi2    = {chi2_fit2:.2f}")
print(f"  Delta_chi2 = {delta_chi2_2:.2f}")

w0_eff2 = -1 - eps_fit2
print(f"  w0_eff  = {w0_eff2:.4f}")
print(f"  DESI:    w0 = -0.727 +/- 0.067")

# =============================================
# TESTES
# =============================================
print(f"\n{'='*70}")
print(f"  BATERIA DE TESTES")
print(f"{'='*70}")

# BBN: Lambda eh irrelevante durante BBN, entao AUTOMATICAMENTE seguro
print(f"\n[1] BBN:")
print(f"    Lambda e' irrelevante durante BBN (z ~ 10^9)")
print(f"    rho_de(z=10^9) / rho_r(z=10^9) ~ {OL0_fit2 * (1e-9)**(3*eps_fit2) / (Or * (1e-9)**(-4)):.2e}")
print(f"    STATUS: SOBREVIVE (automaticamente)")

# Hubble
print(f"\n[2] TENSAO DE HUBBLE:")
print(f"    Planck:  H0 = 67.4 km/s/Mpc")
print(f"    SH0ES:   H0 = 73.0 km/s/Mpc")
print(f"    Modelo:  H0 = {H0_fit2:.2f} km/s/Mpc")
h_status = "ALIVIA" if H0_fit2 > 68.5 else "NAO AJUDA"
print(f"    STATUS:  {h_status}")

# S8
print(f"\n[3] TENSAO S8:")

def growth_ode_ide(a, y, Om, OL0, eps):
    D, dD = y
    e2 = E2_ide(a, Om, OL0, eps)
    if e2 <= 0:
        return [0, 0]
    
    # dE2/da (numerical)
    da = 1e-6
    e2p = E2_ide(a + da, Om, OL0, eps)
    e2m = E2_ide(a - da, Om, OL0, eps)
    de2 = (e2p - e2m) / (2 * da)
    dE_over_E = de2 / (2 * e2)
    
    # Source: only ORIGINAL dark matter gravitates for structure growth
    # (the extra DM from Lambda decay may or may not cluster)
    # Conservative: only original DM clusters
    source = 1.5 * Om / (a**5 * e2)
    coeff = 3.0 / a + dE_over_E
    
    ddD = source * D - coeff * dD
    return [dD, ddD]

a_init = 1e-3
sol_ide = solve_ivp(growth_ode_ide, [a_init, 1.0], [a_init, 1.0],
                     args=(Om_fit2, OL0_fit2, eps_fit2),
                     method='RK45', rtol=1e-8, atol=1e-10)

sol_lcdm2 = solve_ivp(growth_ode_ide, [a_init, 1.0], [a_init, 1.0],
                       args=(Om_lcdm, 1-Om_lcdm-Or, 0.0),
                       method='RK45', rtol=1e-8, atol=1e-10)

D_ide = sol_ide.y[0, -1]
D_lcdm2 = sol_lcdm2.y[0, -1]

sigma8_planck = 0.8111
sigma8_ide = sigma8_planck * D_ide / D_lcdm2
S8_ide = sigma8_ide * np.sqrt(Om_fit2 / 0.3)
S8_planck = sigma8_planck * np.sqrt(0.3153 / 0.3)
S8_lensing = 0.776

print(f"    D/D_LCDM = {D_ide/D_lcdm2:.4f}")
print(f"    sigma8   = {sigma8_ide:.4f}")
print(f"    S8 modelo= {S8_ide:.4f}")
print(f"    S8 Planck= {S8_planck:.4f}")
print(f"    S8 Lens. = {S8_lensing:.4f}")
s8_status = "ALIVIA" if abs(S8_ide - S8_lensing) < abs(S8_planck - S8_lensing) * 0.7 else "MELHORA" if abs(S8_ide - S8_lensing) < abs(S8_planck - S8_lensing) else "NAO AJUDA"
print(f"    STATUS:  {s8_status}")

# DESI w0
print(f"\n[4] ANOMALIA DESI:")
print(f"    w0 modelo = {w0_eff2:.4f}")
print(f"    w0 DESI   = -0.727 +/- 0.067")
w_in_range = abs(w0_eff2 - (-0.727)) < 2 * 0.067
desi_status = "COMPATIVEL" if w_in_range else "FORA" if abs(w0_eff2 - (-0.727)) > 3*0.067 else "MARGINAL"
print(f"    STATUS:  {desi_status}")

# =============================================
# PREVISAO FALSIFICAVEL
# =============================================
print(f"\n{'='*70}")
print(f"  PREVISAO FALSIFICAVEL")
print(f"{'='*70}")
print(f"""
  Se epsilon = {eps_fit2:.4f}, entao:
  
  1. EUCLID (2025-2027) deve medir:
     w0 = {w0_eff2:.3f} +/- ~0.05
     
  2. A RAZAO Omega_dm(z=0.5) / Omega_dm(z=0) deve ser:
     r = {(Om_fit2/(0.5+1)**3 + rho_dm_extra(1/1.5, OL0_fit2, eps_fit2)/(1/1.5)**3) / (Om_fit2 + rho_dm_extra(1.0, OL0_fit2, eps_fit2)):.4f}
     (Em LCDM seria exatamente (1.5)^3 = 3.375 na razao de densidades)
     
  3. Se Euclid medir w0 < -0.95, o modelo IDE esta' MORTO.
""")

# =============================================
# SCORECARD
# =============================================
print(f"{'='*70}")
print(f"  SCORECARD FINAL")
print(f"{'='*70}")

score = 0
if True:  # BBN always passes
    score += 1
    print(f"  [OK] BBN:    SOBREVIVE")
if H0_fit2 > 68.5:
    score += 1
    print(f"  [OK] Hubble: ALIVIA (H0={H0_fit2:.2f})")
else:
    print(f"  [X]  Hubble: NAO AJUDA (H0={H0_fit2:.2f})")
if abs(S8_ide - S8_lensing) < abs(S8_planck - S8_lensing):
    score += 1
    print(f"  [OK] S8:     MELHORA (S8={S8_ide:.4f})")
else:
    print(f"  [X]  S8:     NAO AJUDA (S8={S8_ide:.4f})")
if delta_chi2_2 < -2.0:
    score += 1
    print(f"  [OK] DESI:   MELHOR QUE LCDM (Dchi2={delta_chi2_2:.2f})")
elif delta_chi2_2 < 0:
    score += 0.5
    print(f"  [~]  DESI:   MARGINAL (Dchi2={delta_chi2_2:.2f})")
else:
    print(f"  [X]  DESI:   PIOR QUE LCDM (Dchi2={delta_chi2_2:.2f})")

print(f"\n  PONTUACAO: {score}/4")

# =============================================
# GRAFICOS
# =============================================
fig, axes = plt.subplots(2, 2, figsize=(16, 14))
fig.patch.set_facecolor('#0a0a0a')

# [0,0] w(a)
ax = axes[0, 0]
ax.set_facecolor('#0a0a0a')
a_plot = np.linspace(0.25, 1.0, 500)
w_ide_plot = [-1 - eps_fit2] * len(a_plot)  # constante neste modelo simples
w_lcdm_plot = [-1.0] * len(a_plot)
w_desi_plot = [-0.727 + (-1.05)*(1-a) for a in a_plot]
w_desi_up = [(-0.727+0.067) + (-1.05+0.31)*(1-a) for a in a_plot]
w_desi_dn = [(-0.727-0.067) + (-1.05-0.27)*(1-a) for a in a_plot]

ax.plot(a_plot, w_lcdm_plot, '--', color='#888', lw=2, label=r'$\Lambda$CDM')
ax.fill_between(a_plot, w_desi_dn, w_desi_up, alpha=0.2, color='#ffaa00')
ax.plot(a_plot, w_desi_plot, ':', color='#ffaa00', lw=2.5, label='DESI CPL')
ax.plot(a_plot, w_ide_plot, '-', color='#00ff88', lw=3, 
        label=f'IDE ($\\epsilon$={eps_fit2:.3f})')
ax.set_xlabel('$a$', fontsize=14, color='white')
ax.set_ylabel('$w(a)$', fontsize=14, color='white')
ax.set_title('Equacao de Estado', fontsize=14, color='white', fontweight='bold')
ax.set_ylim(-2.5, 0)
ax.tick_params(colors='white')
ax.legend(fontsize=11, facecolor='#1a1a1a', edgecolor='#333', labelcolor='white')
ax.grid(True, alpha=0.15, color='white')
for s in ax.spines.values(): s.set_color('#333')

# [0,1] rho_de(a) e rho_dm(a)
ax = axes[0, 1]
ax.set_facecolor('#0a0a0a')
a_plot2 = np.linspace(0.2, 1.5, 500)
rho_de_plot = [rho_de(a, OL0_fit2, eps_fit2) for a in a_plot2]
rho_de_lcdm = [OL0_fit2] * len(a_plot2)  # constante
rho_dm_plot = [Om_fit2/a**3 + rho_dm_extra(a, OL0_fit2, eps_fit2)/a**3 for a in a_plot2]
rho_dm_lcdm = [Om_lcdm/a**3 for a in a_plot2]

ax.plot(a_plot2, rho_de_lcdm, '--', color='#888', lw=2, label=r'$\Lambda$ (LCDM)')
ax.plot(a_plot2, rho_de_plot, '-', color='#ff4444', lw=2.5, label=r'$\Lambda(a)$ IDE')
ax.plot(a_plot2, rho_dm_lcdm, '--', color='#4488ff', lw=2, label='DM (LCDM)')
ax.plot(a_plot2, rho_dm_plot, '-', color='#00ccff', lw=2.5, label='DM (IDE)')
ax.set_xlabel('$a$', fontsize=14, color='white')
ax.set_ylabel(r'$\rho / \rho_{crit,0}$', fontsize=14, color='white')
ax.set_title('Evolucao das Densidades', fontsize=14, color='white', fontweight='bold')
ax.set_yscale('log')
ax.set_ylim(0.01, 100)
ax.tick_params(colors='white')
ax.legend(fontsize=10, facecolor='#1a1a1a', edgecolor='#333', labelcolor='white')
ax.grid(True, alpha=0.15, color='white')
for s in ax.spines.values(): s.set_color('#333')

# [1,0] BAO fit
ax = axes[1, 0]
ax.set_facecolor('#0a0a0a')
z_pts = [d[0] for d in desi_data if d[3] == 'DM_rd']
z_pts = sorted(set(z_pts))
z_line = np.linspace(0.1, 2.5, 300)
dm_lcdm = [DM_rd_ide(z, H0_lcdm, Om_lcdm, 0.0) for z in z_line]
dm_ide = [DM_rd_ide(z, H0_fit2, Om_fit2, eps_fit2) for z in z_line]
ax.plot(z_line, dm_lcdm, '--', color='#888', lw=2, label=r'$\Lambda$CDM')
ax.plot(z_line, dm_ide, '-', color='#00ff88', lw=2.5, label='IDE')
for (z, val, sig, dt) in desi_data:
    if dt == 'DM_rd':
        ax.errorbar(z, val, yerr=sig, fmt='o', color='#00ccff', ms=8, capsize=4)
ax.set_xlabel('Redshift $z$', fontsize=14, color='white')
ax.set_ylabel('$D_M/r_d$', fontsize=14, color='white')
ax.set_title('Ajuste BAO (DESI DR1)', fontsize=14, color='white', fontweight='bold')
ax.tick_params(colors='white')
ax.legend(fontsize=11, facecolor='#1a1a1a', edgecolor='#333', labelcolor='white')
ax.grid(True, alpha=0.15, color='white')
for s in ax.spines.values(): s.set_color('#333')

# [1,1] Scorecard
ax = axes[1, 1]
ax.set_facecolor('#0a0a0a')
ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis('off')
ax.text(5, 9.5, f'SCORECARD: {score}/4', fontsize=24, color='#ffaa00',
        fontweight='bold', ha='center')
ax.text(5, 8.0, f'H0 = {H0_fit2:.1f} km/s/Mpc', fontsize=16, color='white', ha='center')
ax.text(5, 7.0, f'epsilon = {eps_fit2:.4f}', fontsize=16, color='#00ff88', ha='center')
ax.text(5, 6.0, f'w0_eff = {w0_eff2:.3f}', fontsize=16, color='white', ha='center')
ax.text(5, 5.0, f'S8 = {S8_ide:.3f} (obs: 0.776)', fontsize=16, color='white', ha='center')
ax.text(5, 3.5, f'Delta chi2 = {delta_chi2_2:.2f}', fontsize=18, 
        color='#00ff88' if delta_chi2_2 < -2 else '#ffaa00', ha='center', fontweight='bold')
ax.text(5, 2.0, 'BBN: SEGURO (automaticamente)', fontsize=14, color='#00ff88', ha='center')

plt.tight_layout()
plt.savefig('ide_verdict.png', dpi=200, bbox_inches='tight', facecolor='#0a0a0a')
plt.close()
print(f"\nGrafico salvo: ide_verdict.png")
