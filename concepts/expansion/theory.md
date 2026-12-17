# Cosmology and Cosmic Expansion

## 1. Foundations of Physical Cosmology and the Cosmological Principle

Physical cosmology applies General Relativity, statistical thermodynamics, and nuclear/particle physics to the structure and evolution of the universe. Its central symmetry assumption—the **Cosmological Principle**—posits that, averaged over sufficiently large scales, the universe is statistically **homogeneous** (same average density everywhere) and **isotropic** (same average properties in all directions). This principle is a large-scale **approximation**: stars, galaxies, filaments, and voids are strongly clustered on megaparsec scales, transitioning to statistical homogeneity above ~80–100 $h^{-1}$ Mpc in deep galaxy redshift surveys such as WiggleZ (Scrimgeour et al. 2012). Under this symmetry, Einstein's field equations yield the **Friedmann–Lemaître–Robertson–Walker (FLRW)** spacetime metric governed by a single time-dependent dimensionless **cosmic scale factor** $a(t)$ normalized to $a(t_0) = 1$ today.

## 2. Metric Expansion, Cosmological Redshift, and the Hubble–Lemaître Law

In FLRW spacetime, proper separation between comoving galaxies scales as $D(t) = a(t)\,\chi$. **Cosmic expansion is the metric stretching of space itself**, not galaxies flying outward through pre-existing static space from a central point. Gravitationally or electromagnetically bound structures—atoms, planets, stars, galaxies, and bound galaxy clusters—decouple from the cosmic Hubble flow and do not expand internally.

As photons propagate across expanding space, their wavelengths stretch proportionally with $a(t)$, creating **cosmological redshift** $z$:

$$1 + z \equiv \frac{\lambda_{\mathrm{obs}}}{\lambda_{\mathrm{emit}}} = \frac{a(t_0)}{a(t_{\mathrm{emit}})}$$

Differentiating $D(t) = a(t)\,\chi$ yields the exact velocity–distance law $v_{\mathrm{rec}}(t) = H(t)\,D(t)$ where $H(t) \equiv \dot{a}/a$. Honoring both Georges Lemaître's 1927 relativistic prediction (English translation 1931) and Edwin Hubble's 1929 observational velocity–distance correlation, **IAU 2018 Resolution B4** recommends naming this relation the **Hubble–Lemaître law**. In the **low-redshift approximation** ($z \ll 1$) where $v \approx cz$ and local peculiar velocities are small:

$$v \approx H_0 d \implies d \approx \frac{c z}{H_0}$$

This linear relation breaks down rapidly beyond $z \approx 0.1$ because $H(z)$ evolves while light travels across expanding space: under Planck 2018 flat-ΛCDM parameters, $d_{\mathrm{lin}} = cz/H_0$ already deviates from exact comoving distance $d_C(z)$ by 2.47% (and from luminosity distance $d_L(z) = (1+z)d_C(z)$ by 6.85%) at $z = 0.1$, reaching 30.8% and 34.6% at $z = 1.0$. Because recession speed reflects metric expansion rather than local motion through space, galaxies beyond the Hubble distance ($c/H_0 \approx 4.45\text{ Gpc}$) recede faster than $c$ without violating Special Relativity (Davis & Lineweaver 2004), and the comoving radius of the **observable universe** (particle horizon) reaches ~14.15 Gpc (~46.1 billion light-years; diameter ~92.3 Gly), well beyond $c\,t_0 \approx 13.8\text{ Gly}$.

## 3. Big Bang Pillars: CMB, Primordial Nucleosynthesis, and Cosmic History

The hot **Big Bang cosmological model** rests on convergent observational evidence. Beyond cosmic expansion itself, Penzias & Wilson (1965) discovered the isotropic **Cosmic Microwave Background (CMB)** at 4080 MHz, subsequently characterized as a near-ideal blackbody at $T_0 = 2.7255 \pm 0.0006\text{ K}$ ($\lambda_{\max} = 1.063\text{ mm}$; Fixsen 2009). Released at **recombination** ($z_* = 1089.92 \pm 0.25$, ~380,000 years after the Big Bang, when plasma cooled to ~3000 K and became transparent), the CMB preserves tiny ~10⁻⁵ temperature fluctuations that seeded subsequent structure formation.

During the first few minutes (**Big Bang Nucleosynthesis**, BBN), hot primordial protons and neutrons fused conceptually into ~75% hydrogen-1 and ~24.5% helium-4 by mass (standard observational mass fraction $Y_p = 0.245 \pm 0.003$), plus trace deuterium, ³He, and ⁷Li. Primordial helium-4 and deuterium abundances agree tightly with the CMB-inferred baryon density, while the lower observed primordial ⁷Li abundance ("cosmological lithium problem") remains unresolved (Fields et al. 2020). Following matter–radiation equality, tiny initial perturbations grew gravitationally inside dark matter halos to form the first stars, galaxies, and the cosmic web.

## 4. Dark Matter, Dark Energy, Cosmic Acceleration, and the ΛCDM Model

High-redshift Type Ia supernova surveys (Riess et al. 1998; Perlmutter et al. 1999) revealed that distant supernovae are fainter than expected in a decelerating matter-only cosmos, establishing **late-time accelerated expansion**. In the standard six-parameter **flat ΛCDM model**, cosmic expansion follows the Friedmann equation:

$$H(z)^2 = H_0^2\left[\Omega_{r,0}(1+z)^4 + \Omega_{m,0}(1+z)^3 + \Omega_{K,0}(1+z)^2 + \Omega_{\Lambda,0}\right]$$

normalized to present critical density $\rho_{c,0} = 3H_0^2 / (8\pi G) \approx 8.52 \times 10^{-27}\text{ kg m}^{-3}$ (for $H_0 = 67.36\text{ km s}^{-1}\text{ Mpc}^{-1}$). Under **Planck 2018 VI** (Table 2, `TT,TE,EE+lowE+lensing`, base flat ΛCDM, 2020), **dark energy** (cosmological constant $\Lambda$, equation of state $w = -1$) accounts for $\Omega_{\Lambda,0} = 0.6847 \pm 0.0073$ (~68.5%); **total matter** accounts for $\Omega_{m,0} = 0.3153 \pm 0.0073$ (~31.5%, split into ~4.9% ordinary baryons $\Omega_b h^2 = 0.0224 \pm 0.0001$ and ~26.5% cold dark matter $\Omega_c h^2 = 0.120 \pm 0.001$); **radiation** contributes $\Omega_{r,0} \approx 9.2 \times 10^{-5}$ today (dominant early on); **spatial curvature** is consistent with flatness ($\Omega_{K,0} = 0.001 \pm 0.002$ with BAO); and the model-dependent **age of the universe** is $t_0 = 13.797 \pm 0.023\text{ Gyr}$ (whereas naive Hubble time $1/H_0 = 14.516\text{ Gyr}$ ignores expansion history).

## 5. Observables vs. Model-Dependent Estimates and the Hubble Tension

Direct cosmological **observables** (fluxes, spectra, angular scales, redshifts $z$) must always be distinguished from **model-dependent estimates** ($H_0$, $t_0$, $\Omega_\Lambda$, comoving distances), which depend on General Relativity and adopted cosmological models. This distinction is central to the **Hubble tension**—an ~8% (4.8–5σ) disagreement between early-universe flat-ΛCDM inferences and the local Cepheid–SN Ia distance ladder:

| Study & Reference Date | Observational Method | Model Assumptions | $H_0$ (km s⁻¹ Mpc⁻¹) | Uncertainty (68% CL) |
| :--- | :--- | :--- | :--- | :--- |
| Planck Collaboration VI (2020, Table 2) | Full-sky CMB TT,TE,EE + lowE + lensing | Base flat ΛCDM + GR | 67.36 | ±0.54 (Abstract: 67.4 ± 0.5) |
| DESI Collaboration DR2 (Oct 2025) | 3D galaxy/quasar/Lyα BAO (>30M spectra) + BBN | Flat ΛCDM + standard pre-recombination sound horizon $r_d$ | 68.51 | ±0.58 |
| CCHP (Freedman et al., June 2025) | HST + JWST TRGB calibrating 24 SN Ia hosts | Local distance ladder (JWST-only TRGB: 68.81 ± 2.33; JAGB: 67.80 ± 2.81) | 70.39 | ±1.94 (stat + sys) |
| TDCOSMO 2025 (Birrer et al., 2025) | Strong gravitational lensing time delays + Pantheon+ | Flat ΛCDM + stellar kinematics mass profile | 71.6 | +3.9 / −3.3 |
| SH0ES (Riess et al., 2022) | Geometric anchors + HST Cepheids + SNe Ia | Local 3-rung distance ladder (minimal early-universe assumptions) | 73.04 | ±1.04 (stat + sys) |

## 6. Worked Examples and Outstanding Questions in Modern Cosmology

At low redshift $z = 0.01$ ($a = 1/1.01 = 0.9901$), adopting Planck $H_0 = 67.36\text{ km s}^{-1}\text{ Mpc}^{-1}$ yields linear distance $d_{\mathrm{lin}} = (299{,}792.458 \times 0.01)/67.36 = 44.51\text{ Mpc}$, agreeing within 0.24% of the exact flat-ΛCDM comoving distance (44.40 Mpc). At $z = 1.0$ ($a = 0.5$, when the universe had half its present linear scale), the naive linear formula yields 4450.6 Mpc, far from the exact flat-ΛCDM comoving distance (3402.4 Mpc) and luminosity distance (6804.7 Mpc).

Major unresolved questions in modern cosmology include: (1) whether the 4.8–5σ Hubble tension stems from hidden measurement systematics or new early-/late-universe physics; (2) whether DESI DR2's 2–4σ preference (combined with CMB and SNe Ia) for **evolving dark energy** ($w(a) = w_0 + w_a(1 - a)$) over constant $\Lambda$ endures under future surveys; and (3) the fundamental physical nature of dark matter, dark energy, inflation, and the primordial lithium-7 discrepancy. Speculative extensions beyond ΛCDM (such as early dark energy, interacting neutrinos, or modified gravity) remain actively tested hypotheses rather than established scientific facts.
