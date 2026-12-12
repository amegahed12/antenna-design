"""
Antenna Design and Simulation Calculator.

Implements core electromagnetic and antenna parameter calculations based on
Mobile Communication Systems Lecture 4 (Prof. Dr. Hassan Al-Mahdi, Suez Canal University).
"""

from dataclasses import dataclass
import math
from typing import Dict, Optional

SPEED_OF_LIGHT = 3.0e8  # m/s (vacuum approximation used in Lecture 4)
PLANCK_CONSTANT = 6.62607015e-34  # J*s


@dataclass(frozen=True)
class AntennaPreset:
    """Standard theoretical reference parameters for common antenna types."""

    name: str
    length_factor: float  # k in L = k * lambda (effective for patch via eps_eff)
    default_rr: float  # Typical radiation resistance (Ohms)
    directivity_linear: float  # Theoretical directivity (linear)
    hpbw_deg: float  # Typical Half-Power Beamwidth (degrees)
    fnbw_deg: float  # Typical First-Null Beamwidth (degrees)
    fractional_bw: float  # Typical fractional bandwidth (BW / f0)
    description: str


ANTENNA_PRESETS: Dict[str, AntennaPreset] = {
    "dipole": AntennaPreset(
        name="Half-Wave Dipole",
        length_factor=0.5,
        default_rr=73.0,
        directivity_linear=1.64,
        hpbw_deg=78.0,
        fnbw_deg=180.0,
        fractional_bw=0.10,
        description="Omnidirectional in azimuth with figure-8 elevation pattern.",
    ),
    "full_wave_dipole": AntennaPreset(
        name="Full-Wave Dipole",
        length_factor=1.0,
        default_rr=200.0,
        directivity_linear=2.41,
        hpbw_deg=47.0,
        fnbw_deg=180.0,
        fractional_bw=0.08,
        description="Full-wavelength dipole with narrower elevation beamwidth.",
    ),
    "monopole": AntennaPreset(
        name="Quarter-Wave Monopole",
        length_factor=0.25,
        default_rr=36.5,
        directivity_linear=3.28,
        hpbw_deg=78.0,
        fnbw_deg=180.0,
        fractional_bw=0.10,
        description="Vertical whip over an ideal ground plane radiating in upper hemisphere.",
    ),
    "patch": AntennaPreset(
        name="Microstrip Patch",
        length_factor=0.5,
        default_rr=50.0,
        directivity_linear=5.0,
        hpbw_deg=70.0,
        fnbw_deg=160.0,
        fractional_bw=0.04,
        description="Low-profile planar antenna widely used in WLAN and GPS devices.",
    ),
    "loop": AntennaPreset(
        name="Small Loop Antenna",
        length_factor=0.1,
        default_rr=10.0,
        directivity_linear=1.5,
        hpbw_deg=90.0,
        fnbw_deg=180.0,
        fractional_bw=0.02,
        description="Compact closed-loop radiator with toroidal radiation pattern.",
    ),
    "yagi": AntennaPreset(
        name="Yagi-Uda Directional Array",
        length_factor=0.5,
        default_rr=50.0,
        directivity_linear=10.0,
        hpbw_deg=45.0,
        fnbw_deg=100.0,
        fractional_bw=0.06,
        description="High-directivity parasitic array with reflector, driven element, and directors.",
    ),
    "isotropic": AntennaPreset(
        name="Isotropic Reference",
        length_factor=0.0,
        default_rr=50.0,
        directivity_linear=1.0,
        hpbw_deg=360.0,
        fnbw_deg=360.0,
        fractional_bw=1.0,
        description="Ideal theoretical point source radiating equally in all directions.",
    ),
}


@dataclass
class AntennaResult:
    """Computed electrical and physical characteristics of an antenna model."""

    antenna_type: str
    antenna_name: str
    frequency_hz: float
    wavelength_m: float
    antenna_length_m: float
    radiation_resistance_ohm: float
    loss_resistance_ohm: float
    efficiency_ratio: float
    efficiency_percent: float
    directivity_linear: float
    directivity_dbi: float
    gain_linear: float
    gain_dbi: float
    hpbw_deg: float
    fnbw_deg: float
    bandwidth_hz: float
    current_rms_a: float
    radiated_power_w: float
    loss_power_w: float
    input_power_w: float


def convert_frequency_to_hz(value: float, unit: str) -> float:
    """Convert a frequency value with unit (Hz, kHz, MHz, GHz) to Hz."""
    multipliers = {
        "hz": 1.0,
        "khz": 1.0e3,
        "mhz": 1.0e6,
        "ghz": 1.0e9,
    }
    key = unit.strip().lower()
    if key not in multipliers:
        raise ValueError(f"Unsupported frequency unit '{unit}'. Use Hz, kHz, MHz, or GHz.")
    if value <= 0:
        raise ValueError("Frequency must be strictly positive.")
    return value * multipliers[key]


def calculate_wavelength(frequency_hz: float) -> float:
    """Compute free-space wavelength lambda = c / f in meters."""
    if frequency_hz <= 0:
        raise ValueError("Frequency must be strictly positive.")
    return SPEED_OF_LIGHT / frequency_hz


def calculate_antenna_length(
    wavelength_m: float,
    antenna_type: str = "dipole",
    substrate_er: float = 4.4,
) -> float:
    """Compute physical antenna length L from wavelength and antenna type."""
    key = antenna_type.strip().lower()
    if key not in ANTENNA_PRESETS:
        raise ValueError(f"Unknown antenna type '{antenna_type}'.")
    preset = ANTENNA_PRESETS[key]
    if key == "patch":
        if substrate_er < 1.0:
            raise ValueError("Substrate relative permittivity must be >= 1.0.")
        # Approximate effective permittivity for a microstrip patch on FR-4 / dielectric
        eps_eff = (substrate_er + 1.0) / 2.0
        return wavelength_m / (2.0 * math.sqrt(eps_eff))
    return preset.length_factor * wavelength_m


def calculate_efficiency(rr_ohm: float, rl_ohm: float) -> float:
    """Compute radiation efficiency eta = Rr / (Rr + RL)."""
    if rr_ohm < 0 or rl_ohm < 0:
        raise ValueError("Resistances Rr and RL must be non-negative.")
    total = rr_ohm + rl_ohm
    if total == 0:
        raise ValueError("Sum of Rr and RL must be strictly positive.")
    return rr_ohm / total


def linear_to_db(value: float) -> float:
    """Convert a positive linear power ratio to decibels: 10 * log10(value)."""
    if value <= 0:
        raise ValueError("Linear gain or directivity must be strictly positive for dB conversion.")
    return 10.0 * math.log10(value)


def db_to_linear(db_value: float) -> float:
    """Convert a decibel power value to a linear ratio: 10 ** (db_value / 10)."""
    return 10.0 ** (db_value / 10.0)


def calculate_bandwidth(f_low_hz: float, f_high_hz: float) -> float:
    """Compute operating bandwidth BW = F_H - F_L in Hz."""
    if f_low_hz <= 0 or f_high_hz <= 0:
        raise ValueError("Boundary frequencies must be strictly positive.")
    if f_high_hz < f_low_hz:
        raise ValueError("Upper frequency F_H must be greater than or equal to F_L.")
    return f_high_hz - f_low_hz


def calculate_photon_rate(power_w: float, frequency_hz: float) -> float:
    """Compute photon transmission rate N = P / (h * f) in photons per second."""
    if power_w < 0 or frequency_hz <= 0:
        raise ValueError("Power must be non-negative and frequency must be positive.")
    return power_w / (PLANCK_CONSTANT * frequency_hz)


def calculate_antenna_parameters(
    frequency_hz: float,
    rr_ohm: float,
    rl_ohm: float,
    antenna_type: str = "dipole",
    current_rms_a: float = 2.0,
    f_low_hz: Optional[float] = None,
    f_high_hz: Optional[float] = None,
    substrate_er: float = 4.4,
) -> AntennaResult:
    """Compute all required antenna parameters for a given design specification."""
    key = antenna_type.strip().lower()
    if key not in ANTENNA_PRESETS:
        valid = ", ".join(ANTENNA_PRESETS.keys())
        raise ValueError(f"Unknown antenna type '{antenna_type}'. Valid types: {valid}")
    if current_rms_a < 0:
        raise ValueError("RMS current must be non-negative.")

    preset = ANTENNA_PRESETS[key]
    wavelength = calculate_wavelength(frequency_hz)
    length = calculate_antenna_length(wavelength, key, substrate_er=substrate_er)
    eta = calculate_efficiency(rr_ohm, rl_ohm)

    directivity_lin = preset.directivity_linear
    directivity_dbi = linear_to_db(directivity_lin)

    gain_lin = eta * directivity_lin
    gain_dbi = linear_to_db(gain_lin) if gain_lin > 0 else float("-inf")

    if f_low_hz is not None and f_high_hz is not None:
        bw_hz = calculate_bandwidth(f_low_hz, f_high_hz)
    else:
        bw_hz = frequency_hz * preset.fractional_bw

    p_rad = (current_rms_a ** 2) * rr_ohm
    p_loss = (current_rms_a ** 2) * rl_ohm
    p_in = p_rad + p_loss

    return AntennaResult(
        antenna_type=key,
        antenna_name=preset.name,
        frequency_hz=frequency_hz,
        wavelength_m=wavelength,
        antenna_length_m=length,
        radiation_resistance_ohm=rr_ohm,
        loss_resistance_ohm=rl_ohm,
        efficiency_ratio=eta,
        efficiency_percent=eta * 100.0,
        directivity_linear=directivity_lin,
        directivity_dbi=directivity_dbi,
        gain_linear=gain_lin,
        gain_dbi=gain_dbi,
        hpbw_deg=preset.hpbw_deg,
        fnbw_deg=preset.fnbw_deg,
        bandwidth_hz=bw_hz,
        current_rms_a=current_rms_a,
        radiated_power_w=p_rad,
        loss_power_w=p_loss,
        input_power_w=p_in,
    )


def format_frequency(freq_hz: float) -> str:
    """Format frequency cleanly with appropriate SI prefix."""
    if freq_hz >= 1.0e9:
        return f"{freq_hz / 1.0e9:.3g} GHz"
    if freq_hz >= 1.0e6:
        return f"{freq_hz / 1.0e6:.3g} MHz"
    if freq_hz >= 1.0e3:
        return f"{freq_hz / 1.0e3:.3g} kHz"
    return f"{freq_hz:.3g} Hz"


def format_length(length_m: float) -> str:
    """Format physical length in meters and centimeters when small."""
    if length_m < 1.0:
        return f"{length_m:.4f} m ({length_m * 100.0:.2f} cm)"
    return f"{length_m:.3f} m"


def format_lecture4_examples() -> str:
    """Run and format all numerical verification examples from Lecture 4 slides."""
    lines = ["=== Lecture 4 Numerical Verification Examples ===", ""]

    # Slide 11: Photon rate at P = 1 W
    n_a = calculate_photon_rate(1.0, 1.0e9)
    n_b = calculate_photon_rate(1.0, 10.0e9)
    lines.extend(
        [
            "[Slide 11] Photon Rate at P = 1 W:",
            f"  f_A = 1 GHz  -> N_A = {n_a:.3e} photons/s",
            f"  f_B = 10 GHz -> N_B = {n_b:.3e} photons/s (Ratio: {n_a / n_b:.1f}x)",
            "",
            "[Slides 26-27] Wavelength & Physical Antenna Lengths:",
        ]
    )

    cases = [
        ("AM Radio (1 MHz)", 1.0, "MHz"),
        ("VHF (100 MHz)", 100.0, "MHz"),
        ("UHF (1 GHz)", 1.0, "GHz"),
        ("Wi-Fi (2.4 GHz)*", 2.4, "GHz"),
    ]
    for label, freq_val, unit in cases:
        f_hz = convert_frequency_to_hz(freq_val, unit)
        full_r = calculate_antenna_parameters(f_hz, 73.0, 0.0, "full_wave_dipole")
        half_r = calculate_antenna_parameters(f_hz, 73.0, 0.0, "dipole")
        qtr_r = calculate_antenna_parameters(f_hz, 36.5, 0.0, "monopole")
        lines.append(
            f"  {label:17s}: lam={full_r.wavelength_m:g} m | "
            f"Full={full_r.antenna_length_m:g} m | "
            f"Half={half_r.antenna_length_m:g} m | "
            f"Qtr={qtr_r.antenna_length_m:g} m"
        )
    lines.append("  *Exact formula L=k*lam (Slide 27 lists 0.25/0.125/0.0625 m).")
    lines.append("")

    # Slide 41: Relative power dB scale
    db_parts = [f"{db} dB={db_to_linear(db) * 100:g}%" for db in (0, -10, -20, -30, -40)]
    lines.extend(
        [
            "[Slide 41] Relative Power dB Scale:",
            "  " + ", ".join(db_parts),
            "",
        ]
    )

    # Slide 49: Reference gain profiles
    lines.extend(
        [
            "[Slide 49] Reference Gain Profiles:",
            f"  Isotropic (G=1): {linear_to_db(1.0):.0f} dBi | "
            f"Dipole (G=1.64): {linear_to_db(1.64):.2f} dBi | "
            f"Dish (G=1000): {linear_to_db(1000.0):.0f} dBi",
            "",
        ]
    )

    # Slide 52: Radiation efficiency scenarios (I_rms = 2 A)
    scen_a = calculate_antenna_parameters(1.0e9, rr_ohm=50.0, rl_ohm=10.0, antenna_type="dipole", current_rms_a=2.0)
    scen_b = calculate_antenna_parameters(1.0e9, rr_ohm=10.0, rl_ohm=10.0, antenna_type="dipole", current_rms_a=2.0)
    lines.extend(
        [
            "[Slide 52] Radiation Efficiency Scenarios (I_rms = 2 A):",
            f"  Scenario A (Rr=50, RL=10): Pr={scen_a.radiated_power_w:.0f} W, "
            f"Pl={scen_a.loss_power_w:.0f} W, Pin={scen_a.input_power_w:.0f} W, "
            f"eta={scen_a.efficiency_percent:.1f}%",
            f"  Scenario B (Rr=10, RL=10): Pr={scen_b.radiated_power_w:.0f} W, "
            f"Pl={scen_b.loss_power_w:.0f} W, Pin={scen_b.input_power_w:.0f} W, "
            f"eta={scen_b.efficiency_percent:.1f}%",
            "",
        ]
    )

    # Slide 53: Bandwidth example
    bw = calculate_bandwidth(700.0e6, 2.5e9)
    lines.append(f"[Slide 53] Bandwidth (FL=700 MHz, FH=2.5 GHz): BW = {format_frequency(bw)}")
    return "\n".join(lines)
