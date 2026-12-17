# Mathematical Derivations: Stellar Properties and Evolution

## 1. Stefan–Boltzmann Luminosity and Radius Inversion (Exact by Definition of $T_{\mathrm{eff}}$)

Integrating Planck's spectral radiance $B_\lambda(T) = \frac{2hc^2}{\lambda^5}[\exp(hc/(\lambda k_B T)) - 1]^{-1}$ over all wavelengths and outward hemisphere solid angles yields surface flux $F_{\mathrm{surf}} = \sigma T^4$, where $\sigma = \frac{2\pi^5 k_B^4}{15 h^3 c^2}$ (exact CODATA 2022). Multiplying by spherical area $4\pi R^2$ gives:

$$L = 4\pi R^2 \sigma T_{\mathrm{eff}}^4 \implies R = \sqrt{\frac{L}{4\pi \sigma T_{\mathrm{eff}}^4}}$$

Using IAU 2015 nominal values, $4\pi (R_\odot^{\mathrm{N}})^2 \sigma (T_{\mathrm{eff},\odot}^{\mathrm{N}})^4 = 3.827991 \times 10^{26}\text{ W}$, matching $L_\odot^{\mathrm{N}} = 3.828 \times 10^{26}\text{ W}$ to $2.4 \times 10^{-6}$ relative.

## 2. Wien's Displacement Law from Planck's Spectrum (Exact for Ideal Blackbody $B_\lambda$)

Setting $\partial B_\lambda / \partial \lambda = 0$ with $x = hc / (\lambda k_B T)$ yields $(5 - x)e^x = 5$, solved by the principal Lambert $W$ branch $x_{\mathrm{Wien}} = 5 + W_0(-5e^{-5}) \approx 4.965114231744276$:

$$\lambda_{\max} = \frac{hc}{k_B x_{\mathrm{Wien}}\,T} = \frac{b}{T}, \qquad b = 2.8977719551851727 \times 10^{-3}\,\mathrm{m\,K}$$

Note that the peak of spectral radiance per unit frequency $B_\nu(T)$ satisfies $(3 - y)e^y = 3$ and does not lie at $c / \lambda_{\max}$.

## 3. Hydrostatic Equilibrium of a Spherical Shell (Exact within Static Spherical Newtonian Model)

For a spherical shell at radius $r$ of thickness $dr$, area $A$, and mass $dm = \rho(r)\,A\,dr$ enclosing mass $M(r)$, balancing net radial pressure force $-[dP/dr]\,A\,dr$ against inward self-gravity $G M(r)\,dm / r^2$ gives:

$$\frac{dP}{dr} = -\frac{G M(r)\,\rho(r)}{r^2}$$

## 4. Empirical Main-Sequence Lifetime Scaling (Order-of-Magnitude Approximation)

With core fuel fraction $f_{\mathrm{core}} \approx 0.10$ and hydrogen-to-helium fusion mass efficiency $\eta \approx 0.007$, nuclear reservoir $E_{\mathrm{nuc}} \approx \eta f_{\mathrm{core}} M c^2$ gives $\tau_{\mathrm{MS}} \approx E_{\mathrm{nuc}} / L \propto M / L$. Combining with the approximate empirical mass–luminosity power law $L / L_\odot \approx (M / M_\odot)^\alpha$ ($\alpha \approx 3.5$ over ~0.5–20 $M_\odot$) yields $\tau_{\mathrm{MS}} \approx \tau_\odot (M / M_\odot)^{1 - \alpha}$ with $\tau_\odot \approx 10\text{ Gyr}$.
