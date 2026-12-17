# Stellar Properties and Evolution

## 1. Star Formation, Protostars, and Hydrostatic Equilibrium

Stars originate inside cold (10–30 K) molecular clouds when a dense clump exceeds its **Jeans mass**, allowing inward self-gravity to overcome internal pressure support. As the clump fragments and collapses, gravitational potential energy heats the interior, forming an opaque contracting **protostar** fed by a circumstellar disk. Contraction halts once central temperatures exceed ~10⁷ K (for the Sun's standard interior model, central temperature 1.571 × 10⁷ K and density 1.622 × 10⁵ kg m⁻³), igniting sustained core **hydrogen fusion** (requiring an initial mass ≥ 0.08 $M_\odot$; lower-mass bodies become brown dwarfs).

A mature star maintains **hydrostatic equilibrium**, in which the outward internal pressure gradient balances inward self-gravity at every radial layer $r$:

$$\frac{dP}{dr} = -\frac{G M(r)\,\rho(r)}{r^2}$$

At a conceptual astrophysical level, core fusion converts four protons into one helium-4 nucleus (chiefly via the proton–proton chain in Sun-like and cooler stars and the CNO cycle in hotter cores > 1.3 $M_\odot$). Because helium-4 has ~0.7% less mass than four free protons, the mass deficit powers stellar radiation via $E = \Delta m c^2$. For the nominal Sun ($L_\odot^{\mathrm{N}} = 3.828 \times 10^{26}\text{ W}$), radiation carries away mass-equivalent energy at $dm/dt = L/c^2 = 4.259 \times 10^9\text{ kg s}^{-1}$ (consuming roughly 6.1 × 10¹¹ kg s⁻¹ of core hydrogen).

## 2. Blackbody Radiation, Luminosity, and Effective Temperature

An idealized **blackbody** absorbs all incident light and emits a thermal spectrum determined uniquely by its temperature $T$. Two exact relationships derive from Planck's law using exact CODATA 2022 constants ($\sigma = 5.670374419\ldots \times 10^{-8}\text{ W m}^{-2}\text{ K}^{-4}$ and $b = 2.897771955\ldots \times 10^{-3}\text{ m K}$):

$$L = 4\pi R^2 \sigma T_{\mathrm{eff}}^4, \qquad \lambda_{\max} = \frac{b}{T}$$

The **Stefan–Boltzmann law** defines a star's **effective temperature** $T_{\mathrm{eff}}$ as the temperature of an equivalent blackbody sphere of identical radius $R$ and bolometric luminosity $L$; real stellar photospheres depart from pure blackbodies because atomic/molecular absorption lines and continuous opacity reshape emergent spectra. **Wien's displacement law** links peak wavelength per unit wavelength $\lambda_{\max}$ inversely to temperature: the nominal Sun (5772 K) peaks at 502.0 nm (visible green-blue), whereas hotter Sirius A (9940 K) peaks in the near-ultraviolet at 291.5 nm.

## 3. Stellar Spectra, OBAFGKM Classification, and the Hertzsprung–Russell Diagram

Photons leaving a star's photosphere traverse cooler atmospheric gas, imprinting dark **absorption lines** diagnostic of temperature and ionization state. Organized by Annie Jump Cannon and refined in the Morgan–Keenan (MK) system, stellar spectra are classified by **decreasing temperature**—not primarily by elemental composition—into seven main classes **O, B, A, F, G, K, M** (subdivided 0–9, with cooler brown-dwarf classes L, T, Y):

| Spectral Class | Apparent Color | Approx. $T_{\mathrm{eff}}$ (K) | Dominant Absorption Features | Main-Sequence Mass ($M_\odot$) | Approx. Main-Sequence Fraction |
| :--- | :--- | :--- | :--- | :--- | :--- |
| O | Blue | ≥ 30,000 | Ionized & neutral He, weak H | ≥ 16 | ~0.00003% |
| B | Blue-white | 10,000–30,000 | Neutral He, strong H | 2.1–16 | ~0.13% |
| A | White | 7,500–10,000 | Strongest H Balmer lines, weak Ca II | 1.4–2.1 | ~0.6% |
| F | Yellow-white | 6,000–7,500 | Strong H & Ca II, ionized metals | 1.04–1.4 | ~3% |
| G | Yellow | 5,200–6,000 | Weaker H, strong Ca II & metals (Sun = G2 V) | 0.8–1.04 | ~7.6% |
| K | Orange | 3,700–5,200 | Very weak H, strong neutral metals | 0.45–0.8 | ~12% |
| M | Red | 2,400–3,700 | Strong neutral metals & TiO molecular bands | 0.08–0.45 | ~76% |

*Source synthesis:* OpenStax *Astronomy 2e* Sec. 17.3 and Pecaut & Mamajek (2013) with typical main-sequence census distributions. MK **luminosity classes** (I supergiants, III giants, V main-sequence dwarfs) distinguish stellar radii through pressure broadening of spectral lines. Plotting luminosity against inverted temperature produces the **Hertzsprung–Russell (H–R) diagram**, mapped across over a billion stars by ESA Gaia (Gaia Collaboration / Babusiaux et al. 2018): ~90% of stars lie on the diagonal **main sequence**, evolved **red giants** and **supergiants** sit at upper right (cool yet enormous), and compact **white dwarfs** cluster at lower left (hot yet tiny).

## 4. Dependence of Stellar Evolution on Initial Mass and Compact Remnants

A single star's **initial mass** dictates its luminosity, nuclear lifetime, and final remnant. Across intermediate main-sequence masses, luminosity obeys an empirical power law $L / L_\odot \approx (M / M_\odot)^{3.5}$, causing main-sequence lifetime to drop steeply with mass:

$$\tau_{\mathrm{MS}} \propto \frac{M}{L} \approx 10\,\mathrm{Gyr}\left(\frac{M}{M_\odot}\right)^{-2.5}$$

Consequently, a 10 $M_\odot$ star exhausts core hydrogen in ~32 Myr, whereas a 0.5 $M_\odot$ star lasts >50 Gyr—longer than the universe's current 13.8 Gyr age.

Stars with initial masses of roughly 0.08–8 $M_\odot$ evolve off the main sequence into **red giants** after core hydrogen exhaustion, ignite core helium fusion (triple-alpha process into carbon and oxygen) above ~0.5 $M_\odot$, shed their outer envelopes as planetary nebulae, and leave Earth-sized carbon–oxygen **white dwarfs** (such as Sirius B, $R \approx 0.0084\,R_\odot$) supported by quantum **electron degeneracy pressure**. Relativistic electron degeneracy imposes the **Chandrasekhar limit** of ~1.4 $M_\odot$ for an ideal non-rotating white dwarf (Chandrasekhar 1931).

High-mass stars (≳ 8 $M_\odot$) expand into **red and blue supergiants**, fusing progressively heavier nuclei up to an inert iron-group core whose fusion absorbs rather than releases energy. Gravitational core collapse triggers a **core-collapse supernova**, dispersing heavy elements and leaving either a **neutron star** (radius ~10–12 km, supported by neutron degeneracy and repulsive nuclear forces, observed in high-mass millisecond pulsars such as PSR J0740+6620 via general-relativistic pulsar timing) or—above the maximum mass supportable by dense nuclear matter (the Tolman–Oppenheimer–Volkoff limit)—a **stellar-mass black hole** bounded by an event horizon (non-rotating Schwarzschild radius $R_s = 2GM/c^2 \approx 2.953\,\mathrm{km}\,(M/M_\odot)$). Stellar-mass black holes are confirmed via X-ray binaries, gravitational-wave mergers (LIGO/Virgo GW150914: $36^{+5}_{-4}\,M_\odot + 29^{+4}_{-4}\,M_\odot \to 62^{+4}_{-4}\,M_\odot$), and Gaia astrometric dormant binaries (Gaia BH3 at $32.70 \pm 0.82\,M_\odot$ plus 23 newly reported dormant black holes up to ~37 $M_\odot$ in Gaia DR4).

## 5. Worked Examples, Misconceptions, and Model Limitations

For **Sirius A** (interferometric radius $1.711 \pm 0.014\,R_\odot$ and widely adopted effective temperature 9940 K), Stefan–Boltzmann yields $L = 9.856 \times 10^{27}\text{ W} = 25.75\,L_\odot^{\mathrm{N}}$ (closely matching its ~25.4 $L_\odot$ measured luminosity within parameter rounding) and Wien's peak wavelength 291.5 nm. For **synthetic teaching archetypes**, a red giant ($50\,R_\odot^{\mathrm{N}}$, 3500 K) emits $338.0\,L_\odot^{\mathrm{N}}$ (peak 827.9 nm), while a white dwarf ($0.01\,R_\odot^{\mathrm{N}}$, 25,000 K) emits $0.0352\,L_\odot^{\mathrm{N}}$ (peak 115.9 nm).

Beginners often assume red stars are hotter than blue stars (everyday faucet color coding reverses thermal physics; Wien's law proves blue stars are far hotter) or that spectral classes reflect different bulk compositions (stars are predominantly hydrogen and helium; temperature controls atomic ionization and line visibility). Simplified single-star evolution models omit binary mass transfer (crucial for Type Ia supernovae and binary systems like Sirius A/B), stellar rotation, magnetic braking, mass-loss winds, and metallicity variations.
