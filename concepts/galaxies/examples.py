"""Deterministic simplified galactic rotation and enclosed-mass calculations.

Concept ID: astronomy.extragalactic.galaxies
Version: 0.1.0
Validation Level: L0 (preliminary scientific research)

Constants & Provenance:
- G_SI = 6.67430e-11 m^3 kg^-1 s^-2 (Measured, u = 1.5e-15; CODATA 2022)
- GM_SUN_NOMINAL = 1.3271244e20 m^3 s^-2 (Nominal; IAU 2015 Resolution B3)
- M_SUN_DERIVED_KG = GM_SUN_NOMINAL / G_SI (~1.988409871e30 kg)
- PARSEC_M = (648_000.0 / math.pi) * 149_597_870_700.0 m (IAU 2012 B2 & 2015 B2)
- JULIAN_YEAR_S = 31_557_600.0 s (Exact; IAU)
"""
from __future__ import annotations
import math

G_SI: float = 6.67430e-11
GM_SUN_NOMINAL: float = 1.3271244e20
M_SUN_DERIVED_KG: float = GM_SUN_NOMINAL / G_SI
ASTRONOMICAL_UNIT_M: float = 149_597_870_700.0
PARSEC_M: float = (648_000.0 / math.pi) * ASTRONOMICAL_UNIT_M
KILOPARSEC_M: float = 1_000.0 * PARSEC_M
JULIAN_YEAR_S: float = 31_557_600.0
SPEED_OF_LIGHT_M_S: float = 299_792_458.0


def _validate_finite(value: float, name: str, strictly_positive: bool = False) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}.")
    val = float(value)
    if not math.isfinite(val):
        raise ValueError(f"{name} must be finite, got {value!r}.")
    if strictly_positive and val <= 0.0:
        raise ValueError(f"{name} must be strictly positive (> 0), got {val}.")
    return val


def spherical_enclosed_mass_kg(circular_speed_m_s: float, radius_m: float) -> float:
    """Enclosed Newtonian mass M(<r) = v_c^2 * r / G [kg] assuming spherical symmetry."""
    v = _validate_finite(circular_speed_m_s, "circular_speed_m_s", strictly_positive=True)
    r = _validate_finite(radius_m, "radius_m", strictly_positive=True)
    return (v * v * r) / G_SI


def keplerian_circular_speed_m_s(enclosed_mass_kg: float, radius_m: float) -> float:
    """Keplerian circular speed v_c(r) = sqrt(G * M(<r) / r) [m s^-1]."""
    M = _validate_finite(enclosed_mass_kg, "enclosed_mass_kg", strictly_positive=True)
    r = _validate_finite(radius_m, "radius_m", strictly_positive=True)
    return math.sqrt((G_SI * M) / r)


def galactic_orbital_period_myr(radius_kpc: float, circular_speed_km_s: float) -> float:
    """Circular galactic orbital period T = 2*pi*r / v_c [Myr]."""
    r_kpc = _validate_finite(radius_kpc, "radius_kpc", strictly_positive=True)
    v_kms = _validate_finite(circular_speed_km_s, "circular_speed_km_s", strictly_positive=True)
    period_s = (2.0 * math.pi * (r_kpc * KILOPARSEC_M)) / (v_kms * 1_000.0)
    return period_s / (1.0e6 * JULIAN_YEAR_S)


def isothermal_halo_speed_m_s(radius_m: float, core_density_kg_m3: float, core_radius_m: float) -> float:
    """Circular speed for pseudo-isothermal spherical halo rho(r) = rho_0 / (1 + (r/r_c)^2) [m s^-1]."""
    r = _validate_finite(radius_m, "radius_m", strictly_positive=True)
    rho0 = _validate_finite(core_density_kg_m3, "core_density_kg_m3", strictly_positive=True)
    rc = _validate_finite(core_radius_m, "core_radius_m", strictly_positive=True)
    x = r / rc
    m_enc = 4.0 * math.pi * rho0 * (rc ** 3) * (x - math.atan(x))
    return math.sqrt((G_SI * m_enc) / r)


def schwarzschild_shadow_diameter_uas(mass_solar: float, distance_pc: float) -> float:
    """Idealized Schwarzschild black hole shadow angular diameter [microarcseconds]."""
    M_sol = _validate_finite(mass_solar, "mass_solar", strictly_positive=True)
    D_pc = _validate_finite(distance_pc, "distance_pc", strictly_positive=True)
    r_g = (M_sol * GM_SUN_NOMINAL) / (SPEED_OF_LIGHT_M_S ** 2)
    theta_rad = (2.0 * math.sqrt(27.0) * r_g) / (D_pc * PARSEC_M)
    return theta_rad * (648_000.0 / math.pi) * 1.0e6


if __name__ == "__main__":
    m_mw = spherical_enclosed_mass_kg(229_000.0, 8.277 * KILOPARSEC_M)
    print(f"Milky Way spherical M(<8.277 kpc) = {m_mw / M_SUN_DERIVED_KG:.3e} M_sun")
    print(f"Milky Way Galactic year = {galactic_orbital_period_myr(8.277, 229.0):.2f} Myr")
    print(f"Sgr A* idealized Schwarzschild shadow = {schwarzschild_shadow_diameter_uas(4.297e6, 8277.0):.2f} uas")
