# Mathematical Derivations: Astronomical Scales and Distances

## 1. Exact Astronomical Unit Conversions (Exact within IAU/SI Definitions)

Combining the BIPM defining constant $c = 299{,}792{,}458\text{ m s}^{-1}$ with the exact IAU Julian year $t_{\mathrm{J}} = 365.25 \times 86{,}400\text{ s} = 31{,}557{,}600\text{ s}$ yields the exact SI length of a light-year:

$$1\,\mathrm{ly} = c \cdot t_{\mathrm{J}} = 299{,}792{,}458 \times 31{,}557{,}600\,\mathrm{m} = 9{,}460{,}730{,}472{,}580{,}800\,\mathrm{m}$$

Dimensional check: $[\mathrm{m\,s}^{-1}][\mathrm{s}] = [\mathrm{m}]$.

For the parsec, since $1\text{ rad} = (180/\pi)^\circ = (180 \times 3600 / \pi)'' = (648{,}000/\pi)''$, requiring a 1 au baseline to subtend $1'' = (\pi / 648{,}000)\text{ rad}$ under IAU 2015 Resolution B2 Note 4 gives:

$$1\,\mathrm{pc} = \frac{1\,\mathrm{au}}{\pi / 648{,}000} = \frac{648{,}000}{\pi}\,\mathrm{au} \approx 206{,}264.806247\,\mathrm{au}$$

Multiplying by $1\text{ au} = 149{,}597{,}870{,}700\text{ m}$ yields $1\text{ pc} \approx 3.085677581491367 \times 10^{16}\text{ m}$, and dividing by $1\text{ ly}$ yields $1\text{ pc} \approx 3.261563777\text{ ly}$. Compared against the tangent formulation $d_{\tan} = 1\,\mathrm{au} / \tan(1'')$, the IAU small-angle parsec differs by only 241.76 km (relative difference 7.83 × 10⁻¹²), matching the leading cubic term $(1'')^2/3$ in $\tan x = x + x^3/3 + \mathcal{O}(x^5)$.

## 2. Angular Size: Exact Geometry vs. Small-Angle Approximation

Bisecting the isosceles triangle formed by an observer at distance $d$ viewing a perpendicular linear diameter $D$ yields two right triangles with opposite side $D/2$ and adjacent side $d$, giving $\tan(\theta/2) = D/(2d)$:

$$\theta_{\mathrm{exact}} = 2\arctan\!\left(\frac{D}{2d}\right) \qquad \text{(Exact Euclidean geometry for perpendicular chord } D\text{)}$$

Expanding $\arctan(u) = u - u^3/3 + \mathcal{O}(u^5)$ for $u = D/(2d) \ll 1$ gives:

$$\theta_{\mathrm{exact}} = 2\left[\frac{D}{2d} - \frac{1}{3}\left(\frac{D}{2d}\right)^3 + \dots\right] = \frac{D}{d}\left[1 - \frac{1}{12}\left(\frac{D}{d}\right)^2 + \dots\right]$$

Thus $\theta_{\mathrm{approx}} = D/d$ is a **first-order small-angle approximation** whose relative error scales as $\approx \theta^2 / 12$, remaining 0.0025% at 1°, 0.25% at 10°, and reaching 1.03% at 20°.

## 3. Stellar Parallax Relation and Uncertainty Propagation (Approximation)

From the Sun–Earth–star right triangle with baseline 1 au and heliocentric distance $d$, $\tan(p_{\mathrm{rad}}) = (1\,\mathrm{au})/d$. Because stellar parallaxes satisfy $p < 1'' \approx 4.85 \times 10^{-6}\text{ rad}$, $\tan(p_{\mathrm{rad}}) = p_{\mathrm{rad}}$ to better than 1 part in $10^{11}$. Converting $p_{\mathrm{rad}} = p_{\mathrm{arcsec}}(\pi / 648{,}000)$ gives:

$$d = \frac{1\,\mathrm{au}}{p_{\mathrm{arcsec}}(\pi / 648{,}000)} = \frac{1}{p_{\mathrm{arcsec}}}\left(\frac{648{,}000}{\pi}\,\mathrm{au}\right) = \frac{1}{p_{\mathrm{arcsec}}}\,\mathrm{pc}$$

Differentiating $d = p^{-1}$ gives first-order uncertainty propagation valid only when $\sigma_p / p \ll 1$:

$$\sigma_d \approx \left|\frac{\partial d}{\partial p}\right|\sigma_p = \frac{\sigma_p}{p^2} \implies \frac{\sigma_d}{d} \approx \frac{\sigma_p}{p}$$

## 4. Distance Modulus Derivation (Exact within Dust-Free Inverse-Square Model)

For an isotropic radiator of luminosity $L$, flux obeys $F(d) = L / (4\pi d^2)$, so comparing distance $d_{\mathrm{pc}}$ against the 10 pc reference gives $F / F_{10} = (10\,\mathrm{pc} / d_{\mathrm{pc}})^2$. Substituting into Pogson's scale $m - M = -2.5\log_{10}(F / F_{10})$ yields:

$$m - M = -2.5\log_{10}\!\left(\frac{10\,\mathrm{pc}}{d_{\mathrm{pc}}}\right)^2 = 5\log_{10}\!\left(\frac{d_{\mathrm{pc}}}{10\,\mathrm{pc}}\right) = 5\log_{10}(d_{\mathrm{pc}}) - 5$$
