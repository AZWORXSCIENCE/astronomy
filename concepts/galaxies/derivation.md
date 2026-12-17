# Mathematical Derivations: Galaxies and Large-Scale Structure

## 1. Spherical Galactic Rotation Velocity and Enclosed Mass (Approximation for Disk Galaxies)

Equating inward spherical Newtonian gravity $G M(<r)/r^2$ to circular centripetal acceleration $v_c^2 / r$ yields $v_c(r) = \sqrt{G M(<r) / r}$ and $M(<r) = v_c(r)^2 r / G$. Outside a finite luminous mass ($M(<r) = \text{const.}$), this predicts Keplerian falloff $v_c(r) \propto r^{-1/2}$; conversely, an observed flat curve ($v_c(r) = v_{\mathrm{flat}}$) requires $M(<r) = (v_{\mathrm{flat}}^2 / G)\,r \propto r$, corresponding to spherical density $\rho(r) = \frac{1}{4\pi r^2}\frac{dM}{dr} = \frac{v_{\mathrm{flat}}^2}{4\pi G r^2} \propto r^{-2}$.

## 2. Pseudo-Isothermal Spherical Halo Profile (Exact within Spherical Halo Model)

To avoid a singular central density at $r = 0$, the pseudo-isothermal halo sets $\rho(r) = \rho_0 / [1 + (r/r_c)^2]$ with core density $\rho_0$ and core radius $r_c$. Integrating $M(<r) = \int_0^r 4\pi r'^2 \rho(r')\,dr'$ with $x = r/r_c$ yields:

$$M(<r) = 4\pi \rho_0 r_c^3 \left[x - \arctan(x)\right] \implies v_c(r) = \sqrt{4\pi G \rho_0 r_c^2 \left[1 - \frac{\arctan(r/r_c)}{r/r_c}\right]}$$

This rises linearly ($v_c \propto r$) for $r \ll r_c$ and flattens asymptotically to $v_\infty = \sqrt{4\pi G \rho_0 r_c^2}$ for $r \gg r_c$.

## 3. Idealized Schwarzschild Black Hole Shadow Angular Diameter (Exact in Vacuum Schwarzschild GR)

In vacuum non-rotating Schwarzschild spacetime, gravitational light bending maps the unstable photon sphere ($r_{\mathrm{ph}} = 3GM/c^2$) to a critical impact parameter $b_c = \sqrt{27}\,GM/c^2$. Viewed from angular-diameter distance $D \gg b_c$, the apparent shadow angular diameter is:

$$\theta_{\mathrm{sh}} = \frac{2 b_c}{D} = \frac{2\sqrt{27}\,GM}{c^2 D}$$

Spin (Kerr metric) and accretion-flow radiative transfer modify real EHT ring widths slightly around this idealized vacuum baseline.
