"""Deterministic stellar radiation, luminosity, and remnant-scale calculations.

Concept ID: astronomy.stellar.stars-evolution
Version: 0.1.0
Validation Level: L0 (preliminary scientific research)

Constants & Provenance:
- STEFAN_BOLTZMANN_SI = 5.6703744191844294e-8 W m^-2 K^-4 (Exact derived; CODATA 2022)
- WIEN_B_SI = 2.8977719551851727e-3 m K (Exact derived; CODATA 2022)
- SPEED_OF_LIGHT_M_S = 299_792_458.0 m s^-1 (Exact; BIPM SI Brochure 9th ed. v4.01, 2026)
- G_SI = 6.67430e-11 m^3 kg^-1 s^-2 (Measured, u = 1.5e-15; CODATA 2022)
- R_SUN_NOMINAL_M = 6.957e8 m (Nominal; IAU 2015 Resolution B3)
- L_SUN_NOMINAL_W = 3.828e26 W (Nominal; IAU 2015 Resolution B3)
- T_EFF_SUN_NOMINAL_K = 5772.0 K (Nominal; IAU 2015 Resolution B3)
- GM_SUN_NOMINAL = 1.3271244e20 m^3 s^-2 (Nominal; IAU 2015 Resolution B3)
"""
from __future__ import annotations
import math

STEFAN_BOLTZMANN_SI: float = 5.6703744191844294e-8
WIEN_B_SI: float = 2.8977719551851727e-3
SPEED_OF_LIGHT_M_S: float = 299_792_458.0
G_SI: float = 6.67430e-11
R_SUN_NOMINAL_M: float = 6.957e8
L_SUN_NOMINAL_W: float = 3.828e26
T_EFF_SUN_NOMINAL_K: float = 5772.0
GM_SUN_NOMINAL: float = 1.3271244e20


def _validate_finite(value: float, name: str, strictly_positive: bool = False) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}.")
    val = float(value)
    if not math.isfinite(val):
        raise ValueError(f"{name} must be finite, got {value!r}.")
    if strictly_positive and val <= 0.0:
        raise ValueError(f"{name} must be strictly positive (> 0), got {val}.")
    return val


def stefan_boltzmann_luminosity_w(radius_m: float, effective_temperature_k: float) -> float:
    """Bolometric luminosity L = 4*pi*R^2*sigma*T_eff^4 [W]."""
    R = _validate_finite(radius_m, "radius_m", strictly_positive=True)
    T = _validate_finite(effective_temperature_k, "effective_temperature_k", strictly_positive=True)
    return 4.0 * math.pi * (R * R) * STEFAN_BOLTZMANN_SI * (T ** 4)


def stellar_radius_from_l_t_m(luminosity_w: float, effective_temperature_k: float) -> float:
    """Invert Stefan-Boltzmann law: R = sqrt(L / (4*pi*sigma*T_eff^4)) [m]."""
    L = _validate_finite(luminosity_w, "luminosity_w", strictly_positive=True)
    T = _validate_finite(effective_temperature_k, "effective_temperature_k", strictly_positive=True)
    return math.sqrt(L / (4.0 * math.pi * STEFAN_BOLTZMANN_SI * (T ** 4)))


def wien_peak_wavelength_m(temperature_k: float) -> float:
    """Wien's displacement law peak wavelength lambda_max = b / T [m] for B_lambda."""
    T = _validate_finite(temperature_k, "temperature_k", strictly_positive=True)
    return WIEN_B_SI / T


def mass_energy_conversion_rate_kg_s(luminosity_w: float) -> float:
    """Astrophysical radiative mass-energy rate dm/dt = L / c^2 [kg s^-1]."""
    L = _validate_finite(luminosity_w, "luminosity_w", strictly_positive=True)
    return L / (SPEED_OF_LIGHT_M_S ** 2)


def schwarzschild_radius_m(mass_kg: float) -> float:
    """Non-rotating black hole Schwarzschild radius R_s = 2*G*M / c^2 [m]."""
    M = _validate_finite(mass_kg, "mass_kg", strictly_positive=True)
    return (2.0 * G_SI * M) / (SPEED_OF_LIGHT_M_S ** 2)


def empirical_main_sequence_lifetime_gyr(
    mass_solar: float,
    alpha: float = 3.5,
    solar_ms_lifetime_gyr: float = 10.0,
) -> float:
    """Approximate main-sequence lifetime scaling tau ~ tau_sun * (M/M_sun)^(1 - alpha) [Gyr]."""
    M_sol = _validate_finite(mass_solar, "mass_solar", strictly_positive=True)
    a = _validate_finite(alpha, "alpha", strictly_positive=True)
    tau_sun = _validate_finite(solar_ms_lifetime_gyr, "solar_ms_lifetime_gyr", strictly_positive=True)
    if M_sol < 0.08 or M_sol > 150.0:
        raise ValueError("mass_solar outside physical main-sequence stellar mass range [0.08, 150] M_sun.")
    return tau_sun * (M_sol ** (1.0 - a))


if __name__ == "__main__":
    L_sirius = stefan_boltzmann_luminosity_w(1.711 * R_SUN_NOMINAL_M, 9940.0)
    print(f"Observed Sirius A: L = {L_sirius / L_SUN_NOMINAL_W:.2f} L_sun, lambda_max = {wien_peak_wavelength_m(9940.0)*1e9:.1f} nm")
    print(f"Nominal Sun: dm/dt = {mass_energy_conversion_rate_kg_s(L_SUN_NOMINAL_W):.3e} kg s^-1")
    print(f"Nominal 1 M_sun Schwarzschild radius: {schwarzschild_radius_m(GM_SUN_NOMINAL / G_SI):.2f} m")
