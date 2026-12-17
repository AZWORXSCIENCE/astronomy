# Mathematical Derivations: Solar System and Planetary Properties

## 1. Spherical Bulk Density and Newtonian Surface Gravity (Exact within Spherical Model)

Modeling a planet of mass $M$ as a sphere of volumetric mean radius $R$ with volume $V = \frac{4}{3}\pi R^3$ yields $\bar{\rho} = M/V = \frac{3M}{4\pi R^3}$ (dimensions $[\mathrm{kg\,m}^{-3}]$). By Newton's shell theorem, the exterior surface gravitational field of a spherical mass is $g = GM/R^2$ (dimensions $[\mathrm{m\,s}^{-2}]$).

## 2. First-Order Effective Equatorial Gravity (Approximation)

At the equator of a sphere rotating with sidereal period $P_{\mathrm{rot}}$ and angular speed $\omega = 2\pi / P_{\mathrm{rot}}$, outward centrifugal acceleration $\omega^2 R_{\mathrm{eq}}$ opposes inward Newtonian gravity:

$$g_{\mathrm{eff,eq}} \approx \frac{GM}{R_{\mathrm{eq}}^2} - \left(\frac{2\pi}{P_{\mathrm{rot}}}\right)^2 R_{\mathrm{eq}}$$

This is a **first-order approximation** because rapid rotation also produces polar flattening and a quadrupole gravitational harmonic $J_2$ contributing $\frac{3}{2} J_2 GM / R_{\mathrm{eq}}^2$ at the equator.

## 3. Airless Fast-Rotator Radiative Equilibrium Temperature (Idealized Model)

At distance $d$ from a star of luminosity $L_\star$, incident stellar flux is $F_\star = L_\star / (4\pi d^2)$. A sphere of radius $R_p$ and Bond albedo $A_B$ absorbs power across its circular cross-section $\pi R_p^2$:

$$P_{\mathrm{abs}} = (1 - A_B)\,\pi R_p^2\,\frac{L_\star}{4\pi d^2} = \frac{L_\star (1 - A_B) R_p^2}{4 d^2}$$

Assuming fast rotation distributes heat uniformly over the full spherical area $4\pi R_p^2$ with unit infrared emissivity, Stefan–Boltzmann emission radiates $P_{\mathrm{emit}} = 4\pi R_p^2 \sigma T_{\mathrm{eq}}^4$. Equating $P_{\mathrm{abs}} = P_{\mathrm{emit}}$ cancels $R_p^2$:

$$T_{\mathrm{eq}} = \left[\frac{L_\star (1 - A_B)}{16\pi\sigma d^2}\right]^{1/4}$$

Dimensional check: $([\mathrm{W}] / ([\mathrm{W\,m}^{-2}\mathrm{K}^{-4}][\mathrm{m}^2]))^{1/4} = [\mathrm{K}]$. Real planetary temperatures depart whenever greenhouse opacity, slow/synchronous rotation, or internal heat flux is significant.
