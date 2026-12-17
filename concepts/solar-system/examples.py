"""Deterministic planetary bulk property calculations for Solar System & Planetary Properties.

Concept ID: astronomy.planetary.solar-system
Version: 0.1.0
Validation Level: L0 (preliminary scientific research)

Constants & Provenance:
- G_SI = 6.67430e-11 m^3 kg^-1 s^-2 (Measured, u = 1.5e-15; CODATA 2022)
- STEFAN_BOLTZMANN_SI = 5.6703744191844294e-8 W m^-2 K^-4 (Exact derived; CODATA 2022)
- Observed planetary parameters: NASA JPL SSD Planetary Physical Parameters (accessed 2026-12-17)
"""
from __future__ import annotations
import math

G_SI: float = 6.67430e-11
STEFAN_BOLTZMANN_SI: float = 5.6703744191844294e-8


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


def spherical_bulk_density_kg_m3(mass_kg: float, mean_radius_m: float) -> float:
    """Mean spherical bulk density rho = 3*M / (4*pi*R^3) [kg m^-3]."""
    M = _validate_finite(mass_kg, "mass_kg", strictly_positive=True)
    R = _validate_finite(mean_radius_m, "mean_radius_m", strictly_positive=True)
    return M / ((4.0 / 3.0) * math.pi * (R ** 3))


def newtonian_surface_gravity_m_s2(mass_kg: float, radius_m: float) -> float:
    """Spherical Newtonian surface gravity g = G*M / R^2 [m s^-2]."""
    M = _validate_finite(mass_kg, "mass_kg", strictly_positive=True)
    R = _validate_finite(radius_m, "radius_m", strictly_positive=True)
    return G_SI * M / (R * R)


def planetary_escape_velocity_m_s(mass_kg: float, radius_m: float) -> float:
    """Spherical surface escape velocity v_esc = sqrt(2*G*M / R) [m s^-1]."""
    M = _validate_finite(mass_kg, "mass_kg", strictly_positive=True)
    R = _validate_finite(radius_m, "radius_m", strictly_positive=True)
    return math.sqrt(2.0 * G_SI * M / R)


def effective_equatorial_gravity_m_s2(
    mass_kg: float,
    equatorial_radius_m: float,
    sidereal_rotation_period_s: float,
) -> float:
    """First-order effective equatorial gravity g_eff = GM/R_eq^2 - omega^2*R_eq [m s^-2]."""
    M = _validate_finite(mass_kg, "mass_kg", strictly_positive=True)
    R_eq = _validate_finite(equatorial_radius_m, "equatorial_radius_m", strictly_positive=True)
    P_rot = _validate_finite(sidereal_rotation_period_s, "sidereal_rotation_period_s", strictly_positive=True)
    omega = (2.0 * math.pi) / P_rot
    return (G_SI * M / (R_eq * R_eq)) - (omega * omega * R_eq)


def radiative_equilibrium_temperature_k(
    stellar_luminosity_w: float,
    orbital_distance_m: float,
    bond_albedo: float,
) -> float:
    """Idealized airless fast-rotator blackbody equilibrium temperature T_eq [K]."""
    L = _validate_finite(stellar_luminosity_w, "stellar_luminosity_w", strictly_positive=True)
    d = _validate_finite(orbital_distance_m, "orbital_distance_m", strictly_positive=True)
    A = _validate_finite(bond_albedo, "bond_albedo", non_negative=True)
    if A >= 1.0:
        raise ValueError("bond_albedo must satisfy 0 <= A < 1.")
    return ((L * (1.0 - A)) / (16.0 * math.pi * STEFAN_BOLTZMANN_SI * (d * d))) ** 0.25


if __name__ == "__main__":
    print(f"Earth bulk density: {spherical_bulk_density_kg_m3(5.97217e24, 6_371_008.4):.1f} kg m^-3")
    print(f"Saturn bulk density: {spherical_bulk_density_kg_m3(568.317e24, 58_232_000.0):.1f} kg m^-3")
    print(f"Earth airless T_eq (A_B=0.306): {radiative_equilibrium_temperature_k(3.828e26, 149_597_870_700.0, 0.306):.2f} K")
