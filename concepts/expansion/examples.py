"""Deterministic introductory cosmology and low-redshift expansion calculations.

Concept ID: astronomy.cosmology.expansion
Version: 0.1.0
Validation Level: L0 (preliminary scientific research)

Constants & Provenance:
- SPEED_OF_LIGHT_KM_S = 299_792.458 km s^-1 (Exact; BIPM 9th SI Brochure v4.01, 2026)
- MEGAPARSEC_KM = 1e6 * (648_000 / pi) * 149_597_870.7 km (Exact from IAU 2012 B2 & 2015 B2)
- JULIAN_YEAR_S = 31_557_600.0 s (Exact; IAU)
- G_SI = 6.67430e-11 m^3 kg^-1 s^-2 (Measured, u = 1.5e-15; CODATA 2022)
- Model-dependent H0 benchmarks (NOT universal constants):
  - Planck 2018 VI Table 2 (flat Lambda-CDM, TT,TE,EE+lowE+lensing): H0 = 67.36 +/- 0.54 km s^-1 Mpc^-1
  - SH0ES 2022 (Riess et al., Cepheids + SNe Ia): H0 = 73.04 +/- 1.04 km s^-1 Mpc^-1
"""
from __future__ import annotations
import math

SPEED_OF_LIGHT_KM_S: float = 299_792.458
ASTRONOMICAL_UNIT_M: float = 149_597_870_700.0
PARSEC_M: float = (648_000.0 / math.pi) * ASTRONOMICAL_UNIT_M
MEGAPARSEC_KM: float = 1.0e3 * PARSEC_M
JULIAN_YEAR_S: float = 31_557_600.0
G_SI: float = 6.67430e-11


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


def scale_factor_from_redshift(z: float) -> float:
    """Exact FLRW scale factor ratio a(t_emit)/a(t_0) = 1 / (1 + z) for z >= 0."""
    z_val = _validate_finite(z, "z", non_negative=True)
    return 1.0 / (1.0 + z_val)


def cosmological_redshift_from_wavelengths(lambda_obs_m: float, lambda_emit_m: float) -> float:
    """Observed redshift z = (lambda_obs - lambda_emit) / lambda_emit."""
    l_obs = _validate_finite(lambda_obs_m, "lambda_obs_m", strictly_positive=True)
    l_emit = _validate_finite(lambda_emit_m, "lambda_emit_m", strictly_positive=True)
    return (l_obs - l_emit) / l_emit


def hubble_constant_to_si(h0_km_s_mpc: float) -> float:
    """Convert H0 from km s^-1 Mpc^-1 to SI s^-1."""
    h0 = _validate_finite(h0_km_s_mpc, "h0_km_s_mpc", strictly_positive=True)
    return h0 / MEGAPARSEC_KM


def hubble_time_gyr(h0_km_s_mpc: float) -> float:
    """Characteristic Hubble time t_H = 1 / H0 [Gyr] (scale estimate, NOT exact Lambda-CDM age)."""
    h0_si = hubble_constant_to_si(h0_km_s_mpc)
    return (1.0 / h0_si) / (1.0e9 * JULIAN_YEAR_S)


def low_redshift_distance_mpc(z: float, h0_km_s_mpc: float, max_z: float = 0.1) -> float:
    """Low-redshift linear Hubble-Lemaitre approximation d ~= c*z / H0 [Mpc] bounded to z <= max_z."""
    z_val = _validate_finite(z, "z", non_negative=True)
    h0 = _validate_finite(h0_km_s_mpc, "h0_km_s_mpc", strictly_positive=True)
    mz = _validate_finite(max_z, "max_z", strictly_positive=True)
    if z_val > mz:
        raise ValueError(f"z={z_val} exceeds low-redshift linear validity bound max_z={mz}.")
    return (SPEED_OF_LIGHT_KM_S * z_val) / h0


def critical_density_kg_m3(h0_km_s_mpc: float) -> float:
    """Flat-universe Friedmann critical density rho_c,0 = 3*H0^2 / (8*pi*G) [kg m^-3]."""
    h0_si = hubble_constant_to_si(h0_km_s_mpc)
    return (3.0 * (h0_si ** 2)) / (8.0 * math.pi * G_SI)


def flat_lcdm_comoving_distance_mpc(
    z: float,
    h0_km_s_mpc: float,
    omega_m: float,
    omega_r: float = 0.0,
    steps: int = 1000,
) -> float:
    """Bounded composite Simpson integration of flat-LambdaCDM comoving distance d_C(z) [Mpc]."""
    z_val = _validate_finite(z, "z", non_negative=True)
    h0 = _validate_finite(h0_km_s_mpc, "h0_km_s_mpc", strictly_positive=True)
    om = _validate_finite(omega_m, "omega_m", non_negative=True)
    orad = _validate_finite(omega_r, "omega_r", non_negative=True)
    if isinstance(steps, bool) or not isinstance(steps, int) or steps < 2 or steps > 20000 or steps % 2 != 0:
        raise ValueError("steps must be an even integer in [2, 20000].")
    if om + orad > 1.0:
        raise ValueError("For flat Lambda-CDM with non-negative Omega_Lambda, omega_m + omega_r must be <= 1.")
    if z_val > 100.0:
        raise ValueError("z exceeds bounded educational integration limit (100.0).")
    if z_val == 0.0:
        return 0.0
    ol = 1.0 - om - orad

    def inv_e(zp: float) -> float:
        one_p_z = 1.0 + zp
        return 1.0 / math.sqrt(orad * (one_p_z ** 4) + om * (one_p_z ** 3) + ol)

    dz = z_val / steps
    acc = inv_e(0.0) + inv_e(z_val)
    for i in range(1, steps):
        weight = 4.0 if (i % 2 == 1) else 2.0
        acc += weight * inv_e(i * dz)
    integral = acc * (dz / 3.0)
    return (SPEED_OF_LIGHT_KM_S / h0) * integral


if __name__ == "__main__":
    print(f"Planck H0=67.36: t_H = {hubble_time_gyr(67.36):.3f} Gyr, rho_c = {critical_density_kg_m3(67.36):.3e} kg m^-3")
    print(f"Low-z linear at z=0.1: {low_redshift_distance_mpc(0.1, 67.36):.2f} Mpc vs exact d_C = {flat_lcdm_comoving_distance_mpc(0.1, 67.36, 0.3153):.2f} Mpc")
    print(f"Flat Lambda-CDM d_C at z=1.0: {flat_lcdm_comoving_distance_mpc(1.0, 67.36, 0.3153):.2f} Mpc")
