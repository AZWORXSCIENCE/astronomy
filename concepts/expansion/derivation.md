# Mathematical Derivations: Cosmology and Cosmic Expansion

## 1. Cosmological Redshift and Exact FLRW Scale Factor Relation (Exact in FLRW Metric)

Along a radial null geodesic ($ds^2 = 0$) in the FLRW metric $ds^2 = -c^2 dt^2 + a(t)^2 [d\chi^2 + S_k(\chi)^2 d\Omega^2]$, successive wave crests emitted at $t_{\mathrm{emit}}$ and $t_{\mathrm{emit}} + \delta t_{\mathrm{emit}}$ traverse identical comoving coordinate $\chi = \int_{t_{\mathrm{emit}}}^{t_0} c\,dt / a(t)$, enforcing $\delta t_{\mathrm{emit}} / a(t_{\mathrm{emit}}) = \delta t_0 / a(t_0)$. Since $\lambda = c\,\delta t$:

$$1 + z \equiv \frac{\lambda_{\mathrm{obs}}}{\lambda_{\mathrm{emit}}} = \frac{a(t_0)}{a(t_{\mathrm{emit}})}$$

## 2. Low-Redshift Hubble–Lemaître Linear Approximation and Error Bound (Approximation for $z \ll 1$)

In flat ($\Omega_K = 0$) FLRW cosmology, $H(z) = H_0 E(z)$ with $E(z) = \sqrt{\Omega_{r,0}(1+z)^4 + \Omega_{m,0}(1+z)^3 + \Omega_{\Lambda,0}}$, yielding exact comoving and luminosity distances:

$$d_C(z) = \frac{c}{H_0}\int_0^z \frac{dz'}{E(z')}, \qquad d_L(z) = (1 + z)\,d_C(z)$$

Expanding around $t_0$ using deceleration parameter $q_0 = \frac{1}{2}\Omega_{m,0} - \Omega_{\Lambda,0} \approx -0.527$ (Planck flat ΛCDM) yields $E(z)^{-1} = 1 - (1 + q_0)z + \mathcal{O}(z^2)$, so:

$$d_C(z) = \frac{c z}{H_0}\left[1 - \frac{1 + q_0}{2}z + \mathcal{O}(z^2)\right], \qquad d_L(z) = \frac{c z}{H_0}\left[1 + \frac{1 - q_0}{2}z + \mathcal{O}(z^2)\right]$$

Truncating at first order recovers the **low-redshift linear approximation** $d \approx cz / H_0$, with second-order relative errors $\approx -0.24\,z$ for $d_C$ (~2.4% at $z = 0.1$) and $\approx +0.76\,z$ for $d_L$ (~7.6% at $z = 0.1$).

## 3. Critical Density and Characteristic Hubble Time (Exact within Flat Friedmann Equation)

Setting spatial curvature $k = 0$ in the Friedmann equation $H^2 = \frac{8\pi G}{3}\rho - \frac{kc^2}{a^2}$ yields $\rho_{c,0} = \frac{3H_0^2}{8\pi G}$ (dimensions $[\mathrm{kg\,m}^{-3}]$). Dividing $H_0 = 67.36\text{ km s}^{-1}\text{ Mpc}^{-1}$ by $1\text{ Mpc} / 1\text{ km} = 3.085677581 \times 10^{19}$ gives $H_0 = 2.18299 \times 10^{-18}\text{ s}^{-1}$ and Hubble time $t_H = 1/H_0 = 14.516\text{ Gyr}$, whereas the exact flat-ΛCDM age integral $t_0 = H_0^{-1}\int_0^\infty [(1+z)E(z)]^{-1}\,dz$ evaluates to 13.795 Gyr (matching Planck Table 2's 13.797 ± 0.023 Gyr).
