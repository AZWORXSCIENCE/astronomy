"""Deterministic idealized Newtonian two-body orbital calculations.

Concept ID: astronomy.mechanics.gravitation-orbits
Version: 0.1.0
Validation Level: L0 (preliminary scientific research)
Safety Notice: Educational idealized Newtonian models only; NOT operational spacecraft navigation instructions.

Constants & Provenance:
- G_SI = 6.67430e-11 m^3 kg^-1 s^-2 (Measured, u = 1.5e-15; CODATA 2022)
- SPEED_OF_LIGHT_M_S = 299_792_458.0 m s^-1 (Exact; BIPM 9th SI Brochure v4.01, 2026)
- GM_SUN_NOMINAL = 1.3271244e20 m^3 s^-2 (Nominal; IAU 2015 Resolution B3)
- GM_EARTH_NOMINAL = 3.986004e14 m^3 s^-2 (Nominal; IAU 2015 Resolution B3)
"""
from __future__ import annotations
import math

G_SI: float = 6.67430e-11
SPEED_OF_LIGHT_M_S: float = 299_792_458.0
GM_SUN_NOMINAL: float = 1.3271244e20
GM_EARTH_NOMINAL: float = 3.986004e14


def _validate_finite(
    value: float,
    name: str,
    strictly_positive: bool = False,
    non_negative: bool = False,
) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}.")
    val = float(value)
    if not math.isfinite(val):
        raise ValueError(f"{name} must be finite, got {value!r}.")
    if strictly_positive and val <= 0.0:
        raise ValueError(f"{name} must be strictly positive (> 0), got {val}.")
    if non_negative and val < 0.0:
        raise ValueError(f"{name} must be non-negative (>= 0), got {val}.")
    return val


def gravitational_force_n(m1_kg: float, m2_kg: float, separation_m: float) -> float:
    """Magnitude of Newtonian gravitational force F = G * m1 * m2 / r^2 [N]."""
    m1 = _validate_finite(m1_kg, "m1_kg", strictly_positive=True)
    m2 = _validate_finite(m2_kg, "m2_kg", strictly_positive=True)
    r = _validate_finite(separation_m, "separation_m", strictly_positive=True)
    return G_SI * m1 * m2 / (r * r)


def barycenter_distance_from_m1_m(m1_kg: float, m2_kg: float, separation_m: float) -> float:
    """Distance of two-body center of mass from m1: r1 = r * m2 / (m1 + m2) [m]."""
    m1 = _validate_finite(m1_kg, "m1_kg", strictly_positive=True)
    m2 = _validate_finite(m2_kg, "m2_kg", strictly_positive=True)
    r = _validate_finite(separation_m, "separation_m", non_negative=True)
    return r * m2 / (m1 + m2)


def circular_orbital_speed_m_s(gm_m3_s2: float, radius_m: float) -> float:
    """Circular orbital speed v_c = sqrt(mu / r) [m s^-1]."""
    mu = _validate_finite(gm_m3_s2, "gm_m3_s2", strictly_positive=True)
    r = _validate_finite(radius_m, "radius_m", strictly_positive=True)
    return math.sqrt(mu / r)


def orbital_period_s(gm_m3_s2: float, semi_major_axis_m: float) -> float:
    """Newtonian Kepler's third law period T = 2*pi*sqrt(a^3 / mu) [s]."""
    mu = _validate_finite(gm_m3_s2, "gm_m3_s2", strictly_positive=True)
    a = _validate_finite(semi_major_axis_m, "semi_major_axis_m", strictly_positive=True)
    return 2.0 * math.pi * math.sqrt((a ** 3) / mu)


def vis_viva_speed_m_s(gm_m3_s2: float, radius_m: float, semi_major_axis_m: float) -> float:
    """Elliptical orbital speed v = sqrt(mu * (2/r - 1/a)) [m s^-1] for bound orbits (0 < r < 2a)."""
    mu = _validate_finite(gm_m3_s2, "gm_m3_s2", strictly_positive=True)
    r = _validate_finite(radius_m, "radius_m", strictly_positive=True)
    a = _validate_finite(semi_major_axis_m, "semi_major_axis_m", strictly_positive=True)
    if r >= 2.0 * a:
        raise ValueError("For a bound elliptical orbit (a > 0), radius_m must satisfy 0 < r < 2*a.")
    return math.sqrt(mu * ((2.0 / r) - (1.0 / a)))


def escape_speed_m_s(gm_m3_s2: float, radius_m: float) -> float:
    """Parabolic escape speed v_esc = sqrt(2 * mu / r) [m s^-1]."""
    mu = _validate_finite(gm_m3_s2, "gm_m3_s2", strictly_positive=True)
    r = _validate_finite(radius_m, "radius_m", strictly_positive=True)
    return math.sqrt(2.0 * mu / r)


def gr_perihelion_precession_rad_per_orbit(gm_m3_s2: float, semi_major_axis_m: float, eccentricity: float) -> float:
    """First-order GR periapsis advance per orbit: dphi = 6*pi*mu / (a * c^2 * (1 - e^2)) [rad]."""
    mu = _validate_finite(gm_m3_s2, "gm_m3_s2", strictly_positive=True)
    a = _validate_finite(semi_major_axis_m, "semi_major_axis_m", strictly_positive=True)
    e = _validate_finite(eccentricity, "eccentricity", non_negative=True)
    if e >= 1.0:
        raise ValueError("eccentricity must satisfy 0 <= e < 1 for a bound elliptical orbit.")
    return (6.0 * math.pi * mu) / (a * (SPEED_OF_LIGHT_M_S ** 2) * (1.0 - e * e))


if __name__ == "__main__":
    a_1au = 149_597_870_700.0
    print(f"Idealized circular Earth orbit at 1 au: v_c = {circular_orbital_speed_m_s(GM_SUN_NOMINAL, a_1au)/1000:.3f} km/s")
    print(f"Idealized orbital period at 1 au: T = {orbital_period_s(GM_SUN_NOMINAL, a_1au)/86400:.4f} days")
    dphi_merc = gr_perihelion_precession_rad_per_orbit(GM_SUN_NOMINAL, 57.909e9, 0.20563069)
    arcsec_per_century = dphi_merc * (648_000.0 / math.pi) * (100.0 / 0.2408467)
    print(f"Mercury first-order GR precession: {arcsec_per_century:.2f} arcsec/century")
