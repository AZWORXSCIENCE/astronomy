"""Deterministic introductory calculations for Astronomical Scales and Distances.

Concept ID: astronomy.fundamentals.scales-distances
Version: 0.1.0
Validation Level: L0 (preliminary scientific research)

Constants & Provenance:
- SPEED_OF_LIGHT_M_S = 299_792_458.0 m s^-1 (Exact; BIPM 9th SI Brochure v4.01, 2026; CODATA 2022)
- ASTRONOMICAL_UNIT_M = 149_597_870_700.0 m (Exact; IAU 2012 Resolution B2)
- JULIAN_YEAR_S = 31_557_600.0 s (Exact: 365.25 * 86_400 s; IAU Measuring the Universe)
- LIGHT_YEAR_M = 9_460_730_472_580_800.0 m (Exact: c * JULIAN_YEAR_S; IAU)
- PARSEC_IN_AU = 648_000.0 / math.pi (Exact small-angle definition; IAU 2015 Resolution B2 Note 4)
- PARSEC_M = PARSEC_IN_AU * ASTRONOMICAL_UNIT_M (Derived exact definition; ~3.085677581491367e16 m)
"""
from __future__ import annotations
import math

SPEED_OF_LIGHT_M_S: float = 299_792_458.0
ASTRONOMICAL_UNIT_M: float = 149_597_870_700.0
JULIAN_YEAR_S: float = 31_557_600.0
LIGHT_YEAR_M: float = SPEED_OF_LIGHT_M_S * JULIAN_YEAR_S
ARCSEC_PER_RAD: float = 648_000.0 / math.pi
PARSEC_IN_AU: float = 648_000.0 / math.pi
PARSEC_M: float = PARSEC_IN_AU * ASTRONOMICAL_UNIT_M

UNIT_TO_METERS: dict[str, float] = {
    "m": 1.0,
    "km": 1_000.0,
    "au": ASTRONOMICAL_UNIT_M,
    "ly": LIGHT_YEAR_M,
    "pc": PARSEC_M,
    "kpc": 1_000.0 * PARSEC_M,
    "Mpc": 1_000_000.0 * PARSEC_M,
}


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


def convert_distance(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a non-negative astronomical length between supported units."""
    val = _validate_finite(value, "value", non_negative=True)
    if from_unit not in UNIT_TO_METERS:
        raise ValueError(f"Unsupported from_unit: {from_unit!r}.")
    if to_unit not in UNIT_TO_METERS:
        raise ValueError(f"Unsupported to_unit: {to_unit!r}.")
    return (val * UNIT_TO_METERS[from_unit]) / UNIT_TO_METERS[to_unit]


def light_travel_time_s(distance_m: float) -> float:
    """Vacuum light-travel time t = d / c [s] in static Euclidean space."""
    d = _validate_finite(distance_m, "distance_m", non_negative=True)
    return d / SPEED_OF_LIGHT_M_S


def parallax_to_distance_pc(parallax_arcsec: float) -> float:
    """Heliocentric distance d_pc = 1 / p_arcsec [pc] in the IAU small-angle parallax regime."""
    p = _validate_finite(parallax_arcsec, "parallax_arcsec", strictly_positive=True)
    if p >= 3600.0:
        raise ValueError("parallax_arcsec must be < 3600 arcsec (1 deg) for small-angle stellar parallax validity.")
    return 1.0 / p


def angular_diameter_rad(linear_diameter_m: float, distance_m: float, exact: bool = True) -> float:
    """Angular diameter [rad]: exact 2*atan(D/(2d)) or small-angle D/d."""
    D = _validate_finite(linear_diameter_m, "linear_diameter_m", strictly_positive=True)
    d = _validate_finite(distance_m, "distance_m", strictly_positive=True)
    if not isinstance(exact, bool):
        raise TypeError("exact must be a boolean.")
    if exact:
        return 2.0 * math.atan(D / (2.0 * d))
    return D / d


def distance_modulus_to_absolute_magnitude(apparent_mag: float, distance_pc: float) -> float:
    """Dust-free absolute magnitude M = m - 5*log10(d_pc) + 5 [mag]."""
    m = _validate_finite(apparent_mag, "apparent_mag")
    d_pc = _validate_finite(distance_pc, "distance_pc", strictly_positive=True)
    return m - 5.0 * math.log10(d_pc) + 5.0


def flux_ratio_from_magnitudes(m1: float, m2: float) -> float:
    """Flux ratio F1 / F2 = 10^(-0.4 * (m1 - m2)) on Pogson's scale."""
    mag1 = _validate_finite(m1, "m1")
    mag2 = _validate_finite(m2, "m2")
    diff = mag1 - mag2
    if abs(diff) > 700.0:
        raise ValueError("|m1 - m2| exceeds bounded float64 computation limit (700 mag).")
    return 10.0 ** (-0.4 * diff)


if __name__ == "__main__":
    # Observed benchmark: Proxima Centauri (Gaia DR3 p = 0.7680665 arcsec)
    d_prox_pc = parallax_to_distance_pc(0.7680665)
    d_prox_ly = convert_distance(d_prox_pc, "pc", "ly")
    print(f"Observed Proxima Centauri: d = {d_prox_pc:.5f} pc ({d_prox_ly:.4f} ly)")
    # Nominal benchmark: 1 au light-travel time
    print(f"Nominal 1 au light-travel time: {light_travel_time_s(ASTRONOMICAL_UNIT_M):.3f} s")
    # Synthetic teaching example
    print(f"Synthetic star (m=8.5, d=100 pc): M = {distance_modulus_to_absolute_magnitude(8.5, 100.0):.2f} mag")
