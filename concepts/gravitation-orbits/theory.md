# Gravitation and Orbital Motion

## 1. Newton's Law of Universal Gravitation, Fields, and Potential Energy

Any two point masses $m_1$ and $m_2$ separated by distance $r$ attract each other along the line joining their centers with a central force:

$$\vec{F}_{12} = -\frac{G m_1 m_2}{r^2}\,\hat{r}_{12}$$

The CODATA 2022 Newtonian constant of gravitation is $G = 6.67430(15) \times 10^{-11}\text{ m}^3\text{ kg}^{-1}\text{ s}^{-2}$ (relative standard uncertainty $2.2 \times 10^{-5}$). By Newton's shell theorem, any spherically symmetric mass distribution produces an exterior field identical to a point mass at its center. Because spacecraft tracking determines the product $\mu = GM$ far more precisely than laboratory experiments determine $G$ alone, modern celestial mechanics relies on IAU 2015 Resolution B3 nominal mass parameters such as $(GM)_\odot^{\mathrm{N}} = 1.3271244 \times 10^{20}\text{ m}^3\text{ s}^{-2}$ and $(GM)_{\mathrm{E}}^{\mathrm{N}} = 3.986004 \times 10^{14}\text{ m}^3\text{ s}^{-2}$.

The **gravitational field** $\vec{g}(\vec{r}) = \vec{F}/m = -(GM/r^2)\hat{r}$ imparts an acceleration independent of a test body's mass or composition—an empirical manifestation of the Weak Equivalence Principle stringently constrained by torsion-balance and atom-interferometry Eötvös experiments. Because gravity is a conservative central force, setting zero potential energy at infinite separation defines the negative **gravitational potential energy**:

$$U(r) = -\frac{G m_1 m_2}{r}$$

## 2. Center of Mass (Barycenter) and Two-Body Systems

In an isolated two-body system, both objects orbit their mutual **center of mass (barycenter)**. At separation $r$, the barycenter's distances from $m_1$ and $m_2$ are:

$$r_1 = \frac{m_2}{m_1 + m_2}\,r, \qquad r_2 = \frac{m_1}{m_1 + m_2}\,r$$

For Earth (5.97217 × 10²⁴ kg) and the Moon (0.07346 × 10²⁴ kg) at 384,400 km separation, the barycenter lies 4,670.8 km from Earth's center—still inside Earth's 6,371.0 km mean radius. By contrast, for the Sun and Jupiter at 778.5 × 10⁶ km separation, the barycenter lies 742,443 km from the Sun's center—1.067 $R_\odot^{\mathrm{N}}$, just **outside** the Sun's photosphere. This barycentric reflex wobble of host stars enables Doppler radial-velocity and astrometric exoplanet detection.

## 3. Kepler's Laws, Circular and Elliptical Orbits, and Conservation Laws

In an isolated Newtonian two-body system, conservation of total mechanical energy $E = K + U$ and orbital angular momentum $\vec{L} = \vec{r} \times \vec{p}$ yields Kepler's three laws of planetary motion:

1. **Kepler's First Law (Elliptical Orbits):** Bound orbits are ellipses with the barycenter (or primary mass when $m \ll M$) at one focus, specified by semi-major axis $a$ and eccentricity $0 \le e < 1$ (circular when $e = 0$), with closest separation (periapsis) $r_p = a(1 - e)$ and farthest separation (apoapsis) $r_a = a(1 + e)$.
2. **Kepler's Second Law (Equal Areas in Equal Times):** Because a central force exerts zero torque ($\vec{\tau} = \vec{r} \times \vec{F} = \vec{0}$), specific angular momentum $\vec{h} = \vec{r} \times \vec{v}$ is strictly conserved, keeping areal sweep rate $dA/dt = |\vec{h}|/2$ constant so bodies move fastest at periapsis and slowest at apoapsis.
3. **Kepler's Third Law (Harmonic Law, Newtonian Form):** Orbital period $T$ and semi-major axis $a$ satisfy:

$$T^2 = \frac{4\pi^2}{G(m_1 + m_2)}\,a^3$$

From mechanical energy conservation, the instantaneous relative orbital speed obeys the **vis-viva equation**:

$$v^2 = G(m_1 + m_2)\left(\frac{2}{r} - \frac{1}{a}\right)$$

For a circular orbit ($r = a$, $m \ll M$), this reduces to $v_c = \sqrt{GM/r}$. Setting total mechanical energy $E = \frac{1}{2}mv^2 - GMm/r = 0$ defines the parabolic **escape velocity** required to reach infinity with zero residual speed in vacuum:

$$v_{\mathrm{esc}} = \sqrt{\frac{2GM}{r}} = \sqrt{2}\,v_c$$

## 4. Tidal Forces (Conceptual Level)

Because gravitational acceleration diminishes as $1/r^2$, a body of finite radius $R_{\mathrm{body}}$ orbiting a massive primary experiences a stronger inward pull on its near side and a weaker pull on its far side relative to its center of mass. Subtracting the center-of-mass acceleration produces a **differential (tidal) force** scaling as $\propto G M R_{\mathrm{body}} / r^3$ that stretches the body along the line connecting both centers and compresses it transversely. Lunar and solar tidal gradients drive Earth's ocean tides, while tidal dissipation transfers Earth's rotational angular momentum into the Moon's orbit, slowing Earth's spin and causing the Moon to recede at 3.8 cm yr⁻¹. Inside a planet's **Roche limit**, tidal stretching overcomes a fluid satellite's self-gravity, preventing large moons from coalescing and contributing to planetary ring systems.

## 5. Limitations of Newtonian Models and Relativistic Corrections

Idealized two-body Newtonian mechanics omits N-body mutual planetary perturbations, non-spherical oblateness harmonics ($J_2$), atmospheric drag, radiation pressure, and **General Relativity (GR)**. In GR, gravity manifests as spacetime curvature characterized in weak fields by the dimensionless parameter $\epsilon \sim GM/(rc^2)$ (< 10⁻⁵ across the Solar System). Three key relativistic phenomena depart from Newtonian theory: first, bound orbits undergo prograde **perihelion precession** at first order given by $\Delta\varpi_{\mathrm{GR}} = \frac{6\pi GM}{a c^2 (1 - e^2)}$, which evaluates to 0.1035″ per orbit or **42.98″ per century** for Mercury ($a \approx 57.909 \times 10^9\text{ m}$, $e \approx 0.20563$) using IAU nominal $(GM)_\odot^{\mathrm{N}}$; second, starlight experiences twice the naive Newtonian deflection and radar signals incur gravitational time delay; and third, strong-field compact binaries radiate **gravitational waves**, directly detected in binary black hole mergers such as GW150914.

## 6. Worked Examples, Misconceptions, and Safety Notice

For an **idealized circular Earth orbit** at 1 au (149,597,870,700 m) using nominal $(GM)_\odot^{\mathrm{N}} = 1.3271244 \times 10^{20}\text{ m}^3\text{ s}^{-2}$, circular speed is $v_c = 29{,}784.69\text{ m s}^{-1}$ (29.785 km s⁻¹), orbital period is $T = 31{,}558{,}196\text{ s} = 365.2569\text{ days}$ (matching Earth's observed 365.256-day sidereal year to 0.0002%), and solar escape speed at 1 au is $\sqrt{2}\,v_c = 42.122\text{ km s}^{-1}$. Incorporating Earth's orbital eccentricity ($e = 0.01671022$) via the vis-viva equation gives perihelion speed 30.287 km s⁻¹ and aphelion speed 29.291 km s⁻¹, matching NASA Earth Fact Sheet values (30.29 and 29.29 km s⁻¹).

A pervasive misconception holds that astronauts in low Earth orbit float because Earth's gravity vanishes in space; in reality, at 400 km altitude gravity remains ~89% of its surface strength, and weightlessness results from continuous orbital free fall. **Safety Notice:** Every orbital equation and Python routine in this package is an **idealized educational two-body model** neglecting perturbations, oblateness, and drag, and must **never** be used as operational spacecraft navigation instructions.
