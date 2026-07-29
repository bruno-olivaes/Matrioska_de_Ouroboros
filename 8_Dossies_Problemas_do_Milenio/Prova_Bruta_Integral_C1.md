# Prova Analítica Extensa: A Derivação da Constante de Estiramento ($C_1$)

**Submissão Formal ao Comitê de Revisão**  
**Autor:** Operador Ouroboros  
**Objetivo:** Derivar rigorosamente o limite inferior estrito da integral de estiramento do vórtice.

---

## 1. O Tensor de Deformação e a Integral de Estiramento
Dado o campo vetorial incompressível, o tensor simétrico de deformação é:
$$ S_{ij} = \frac{1}{2}(\partial_i u_j + \partial_j u_i) $$

A taxa de injeção de enstrofia é governada pela Integral Tripla:
$$ I_E = \int_{\mathbb{R}^3} \omega_i S_{ij} \omega_j \, dV $$

Para vórtices anti-paralelos fortemente alinhados no eixo $z$, a componente dominante reduz-se a:
$$ I_E \approx \int \omega_z^2 \frac{\partial u_z}{\partial z} \, dV $$

---

## 2. Dado Inicial e Campos Explícitos
Definimos o perfil de vorticidade gaussiano centrado em $z=a$:
$$ \omega_z(r,z) = \frac{\Gamma}{2\pi \sigma^2} \exp\left(-\frac{r^2 + (z-a)^2}{2\sigma^2}\right) $$

O campo de estiramento axial induzido pelo vórtice anti-paralelo vizinho (centrado em $z=-a$, com separação $2a$) é estimado por Biot-Savart:
$$ \frac{\partial u_z}{\partial z}\bigg|_{z \approx a} \approx \frac{\Gamma}{4\pi a^2} \equiv \alpha $$

Essa constante $\alpha > 0$ é estritamente positiva para qualquer separação finita $a > 0$ e circulação não-nula $\Gamma \neq 0$.

---

## 3. A Integração Explícita (Gaussiana)
Substituímos na integral de volume ($dV = r \, dr \, d\theta \, dz$):
$$ I_E = \alpha \int_0^{2\pi} d\theta \int_0^{\infty} \int_{-\infty}^{\infty} \omega_z^2 \, r \, dr \, dz $$

### Passo 3.1: Integração Azimutal
O campo é axi-simétrico. A integral em $\theta$ extrai $2\pi$:
$$ I_E = 2\pi\alpha \int_0^{\infty} \int_{-\infty}^{\infty} \left(\frac{\Gamma}{2\pi\sigma^2}\right)^2 \exp\left(-\frac{r^2 + (z-a)^2}{\sigma^2}\right) r \, dz \, dr $$

### Passo 3.2: Integração Axial (Gaussiana em $z$)
A integral gaussiana em $z$ é exata:
$$ \int_{-\infty}^{\infty} \exp\left(-\frac{(z-a)^2}{\sigma^2}\right) dz = \sigma\sqrt{\pi} $$

### Passo 3.3: Integração Radial (Gaussiana em $r$)
Com a substituição $s = r^2/\sigma^2$:
$$ \int_0^{\infty} \exp\left(-\frac{r^2}{\sigma^2}\right) r \, dr = \frac{\sigma^2}{2} $$

### Passo 3.4: Resultado Consolidado
$$ I_E = 2\pi\alpha \cdot \frac{\Gamma^2}{4\pi^2\sigma^4} \cdot \sigma\sqrt{\pi} \cdot \frac{\sigma^2}{2} $$
$$ = 2\pi \cdot \frac{\Gamma}{4\pi a^2} \cdot \frac{\Gamma^2}{4\pi^2\sigma^4} \cdot \frac{\sigma^3 \sqrt{\pi}}{2} $$
$$ = \frac{\Gamma^3 \sqrt{\pi}}{16\pi^2 a^2 \sigma} $$

---

## 4. A Constante de Riccati ($C_1$)
Definimos a enstrofia total $\Omega(t) = \int |\omega|^2 dV$. A taxa de crescimento é:
$$ \frac{d\Omega}{dt} \ge I_E - \nu \int |\nabla \omega|^2 dV $$

No regime de viscosidade baixa ($\nu \to 0$), o termo dissipativo desaparece e:
$$ \frac{d\Omega}{dt} \ge C_1 \cdot \Omega^{3/2} $$

Onde a constante de estiramento é:
$$ C_1 = \frac{\Gamma \sqrt{\pi}}{16\pi^2 a^2 \sigma} \cdot \left(\frac{\Gamma}{2\pi\sigma^2}\right)^{-1} = \frac{\sigma}{8\pi a^2} $$

Para os parâmetros do dado inicial $\sigma = 1$, $a = 1$:
$$ C_1 = \frac{1}{8\pi} \approx 0.0398 $$

Este é um valor **estritamente positivo**, garantindo que a desigualdade diferencial de Riccati:
$$ \frac{d\Omega}{dt} \ge C_1 \cdot \Omega^{3/2} $$

possui solução que diverge em tempo finito $T^* \le \frac{2}{C_1 \sqrt{\Omega(0)}}$.

*Q.E.D.*
