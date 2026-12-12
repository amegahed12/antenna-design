"""
Command-Line Interface for Project 2: Antenna Design and Simulation.

Supports:
- Interactive parameter entry
- Direct command-line arguments
- Running all Lecture 4 numerical verification examples
- Generating radiation pattern plots
"""

import argparse
from pathlib import Path

from antenna_calculator import (
    ANTENNA_PRESETS,
    calculate_antenna_parameters,
    convert_frequency_to_hz,
    format_frequency,
    format_lecture4_examples,
    format_length,
)
from radiation_patterns import generate_all_plots


def print_result(res) -> None:
    """Print formatted antenna calculation summary."""
    print("=" * 64)
    print(f"Antenna Model        : {res.antenna_name} ({res.antenna_type})")
    print(f"Operating Frequency  : {format_frequency(res.frequency_hz)}")
    print(f"Wavelength (lambda)  : {format_length(res.wavelength_m)}")
    print(f"Antenna Length (L)   : {format_length(res.antenna_length_m)}")
    print("-" * 64)
    print(f"Radiation Res. (Rr)  : {res.radiation_resistance_ohm:.2f} Ohm")
    print(f"Loss Resistance (RL) : {res.loss_resistance_ohm:.2f} Ohm")
    print(f"Efficiency (eta)     : {res.efficiency_ratio:.4f} ({res.efficiency_percent:.2f}%)")
    print(f"Directivity (D)      : {res.directivity_linear:.2f} ({res.directivity_dbi:.2f} dBi)")
    print(f"Gain (G = eta * D)   : {res.gain_linear:.2f} ({res.gain_dbi:.2f} dBi)")
    print(f"Beamwidth (HPBW/FNBW): {res.hpbw_deg:.1f} deg / {res.fnbw_deg:.1f} deg")
    print(f"Bandwidth (BW)       : {format_frequency(res.bandwidth_hz)}")
    print("-" * 64)
    print(f"RMS Current (I_rms)  : {res.current_rms_a:.2f} A")
    print(f"Radiated Power (Pr)  : {res.radiated_power_w:.2f} W")
    print(f"Loss Power (Pl)      : {res.loss_power_w:.2f} W")
    print(f"Total Input Power    : {res.input_power_w:.2f} W")
    print("=" * 64)


def run_lecture4_examples() -> None:
    """Execute and display all numerical examples from Lecture 4 slides."""
    print(f"\n{format_lecture4_examples()}\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="Project 2: Antenna Design and Simulation CLI")
    parser.add_argument("--freq", type=float, default=2.4, help="Operating frequency value (default: 2.4)")
    parser.add_argument("--unit", type=str, default="GHz", choices=["Hz", "kHz", "MHz", "GHz"], help="Frequency unit (default: GHz)")
    parser.add_argument("--rr", type=float, default=73.0, help="Radiation resistance in Ohms (default: 73.0)")
    parser.add_argument("--rl", type=float, default=5.0, help="Loss resistance in Ohms (default: 5.0)")
    parser.add_argument(
        "--type",
        dest="antenna_type",
        type=str,
        default="dipole",
        choices=list(ANTENNA_PRESETS.keys()),
        help="Antenna model type (default: dipole)",
    )
    parser.add_argument("--current", type=float, default=2.0, help="RMS current in Amperes (default: 2.0)")
    parser.add_argument("--lecture-examples", action="store_true", help="Run all Lecture 4 numerical examples")
    parser.add_argument("--plot", action="store_true", help="Generate radiation pattern plots in plots/")
    args = parser.parse_args()

    if args.lecture_examples:
        run_lecture4_examples()
    else:
        freq_hz = convert_frequency_to_hz(args.freq, args.unit)
        result = calculate_antenna_parameters(
            frequency_hz=freq_hz,
            rr_ohm=args.rr,
            rl_ohm=args.rl,
            antenna_type=args.antenna_type,
            current_rms_a=args.current,
        )
        print_result(result)

    if args.plot:
        project_root = Path(__file__).resolve().parent.parent
        generate_all_plots(project_root / "plots")
        print(f"Plots saved to: {project_root / 'plots'}")


if __name__ == "__main__":
    main()
