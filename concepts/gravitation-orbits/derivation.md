# Mathematical Derivations: Gravitation and Orbital Motion

## 1. Circular Orbital Speed and Kepler's Third Law (Exact within Two-Body Circular Newtonian Model)

Consider an isolated two-body system of masses $m_1$ and $m_2$ moving in circular orbits of radii $r_1$ and $r_2$ about their mutual barycenter at constant separation $r = r_1 + r_2$ and angular frequency $\omega = 2\pi / T$. From $m_1 r_1 = m_2 r_2$, we obtain $r_1 = \frac{m_2}{m_1 + m_2} r$ and $r_2 = \frac{m_1}{m_1 + m_2} r$. Applying Newton's second law to $m_2$ with gravity supplying centripetal acceleration $\omega^2 r_2$:

$$\frac{G m_1 m_2}{r^2} = m_2 \left(\frac{2\pi}{T}\right)^2 \frac{m_1}{m_1 + m_2}\,r$$

Canceling $m_1 m_2 > 0$ yields the exact Newtonian form of Kepler's third law (generalizing identically to elliptical orbits with $r \to a$):

$$T^2 = \frac{4\pi^2}{G(m_1 + m_2)}\,a^3$$

Dimensional check: $[\mathrm{m}^3] / ([\mathrm{m}^3\mathrm{kg}^{-1}\mathrm{s}^{-2}][\mathrm{kg}]) = [\mathrm{s}^2]$. In the test-particle limit $m_2 \ll m_1$, setting $GMm/r^2 = m v_c^2 / r$ yields $v_c = \sqrt{GM/r}$.

## 2. Escape Velocity and Vis-Viva Equation from Energy Conservation (Exact within Isolated Point-Mass Model)

For $m \ll M$ under conservative potential $U(r) = -GMm/r$, mechanical energy $E = \frac{1}{2}mv^2 - GMm/r$ is constant. Setting $E = 0$ (minimum energy to reach $r \to \infty$ with $v_\infty = 0$) gives:

$$\frac{1}{2} m v_{\mathrm{esc}}^2 - \frac{GMm}{r} = 0 \implies v_{\mathrm{esc}} = \sqrt{\frac{2GM}{r}} = \sqrt{2}\,v_c$$

For a bound ellipse with periapsis $r_p = a(1-e)$ and apoapsis $r_a = a(1+e)$, angular momentum conservation ($r_p v_p = r_a v_a$) combined with energy conservation ($\frac{1}{2}v_p^2 - \mu/r_p = \frac{1}{2}v_a^2 - \mu/r_a$, where $\mu = G(m_1 + m_2)$) yields constant specific energy $\mathcal{E} = -\mu/(2a)$. Equating $\frac{1}{2}v^2 - \mu/r = -\mu/(2a)$ gives the exact vis-viva equation:

$$v^2 = \mu\left(\frac{2}{r} - \frac{1}{a}\right)$$

## 3. First-Order General Relativistic Perihelion Advance (Weak-Field Approximation)

In static spherical Schwarzschild spacetime, the radial effective potential adds an extra $-GML^2/(c^2 m^2 r^3)$ term beyond Newtonian gravity. Perturbative integration to first order in $\epsilon = GM / (a c^2 (1 - e^2)) \ll 1$ gives the non-closing periapsis advance per revolution:

$$\Delta\varpi_{\mathrm{GR}} = \frac{6\pi GM}{a c^2 (1 - e^2)} \qquad \text{(Weak-field GR approximation, } \epsilon \ll 1\text{)}$$

Dimensional check: $[\mathrm{m}^3\mathrm{s}^{-2}] / ([\mathrm{m}][\mathrm{m}^2\mathrm{s}^{-2}]) = 1$ (dimensionless radians).
