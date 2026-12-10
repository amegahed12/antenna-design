"""
Radiation Pattern Visualization Module.

Generates publication-quality polar radiation pattern plots for:
1. Half-wave dipole (Elevation figure-8 and Azimuth omnidirectional circle)
2. Omnidirectional antenna (Azimuth 360-degree pattern in linear and dB scales)
3. Directional Yagi-Uda antenna (Main lobe, side lobes, back lobe, and HPBW)
4. Radiation efficiency curve highlighting Lecture 4 Scenarios A and B
"""

from pathlib import Path
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


NAVY = "#1B365D"
TEAL = "#008080"
CORAL = "#C84B31"
AMBER = "#B45309"
SLATE = "#475569"
LIGHT_BG = "#F8FAFC"


def _to_db_clipped(linear_power: np.ndarray, floor_db: float = -30.0) -> np.ndarray:
    """Convert normalized linear power pattern to dB with a display floor."""
    safe = np.maximum(linear_power, 10.0 ** (floor_db / 10.0))
    return 10.0 * np.log10(safe)


def compute_dipole_elevation(theta_rad: np.ndarray) -> np.ndarray:
    """
    Normalized field/power pattern for a half-wave dipole in the elevation plane.
    E(theta) = |cos((pi/2) * cos(theta)) / sin(theta)|, P_norm = E^2.
    """
    sin_t = np.sin(theta_rad)
    field = np.zeros_like(theta_rad, dtype=float)
    mask = np.abs(sin_t) > 1.0e-8
    field[mask] = np.abs(np.cos(0.5 * np.pi * np.cos(theta_rad[mask])) / sin_t[mask])
    power = field ** 2
    max_val = np.max(power)
    return power / max_val if max_val > 0 else power


def compute_directional_pattern(phi_rad: np.ndarray) -> np.ndarray:
    """
    Normalized directional pattern (Yagi-Uda style) with a narrow main lobe at 0 deg,
    minor side lobes, and a suppressed back lobe near 180 deg.
    """
    wrapped = np.arctan2(np.sin(phi_rad), np.cos(phi_rad))
    main_lobe = np.exp(-((wrapped) ** 2) / (2.0 * (0.34 ** 2)))
    side_lobe_pos = 0.14 * np.exp(-((wrapped - 1.15) ** 2) / (2.0 * (0.22 ** 2)))
    side_lobe_neg = 0.14 * np.exp(-((wrapped + 1.15) ** 2) / (2.0 * (0.22 ** 2)))
    back_lobe = 0.06 * np.exp(-((np.abs(wrapped) - np.pi) ** 2) / (2.0 * (0.28 ** 2)))
    power = main_lobe + side_lobe_pos + side_lobe_neg + back_lobe
    return power / np.max(power)


def plot_dipole_pattern(output_path: Path) -> Path:
    """Generate side-by-side Elevation (figure-8) and Azimuth (circle) plots for a half-wave dipole."""
    theta = np.linspace(0.0, 2.0 * np.pi, 1000)
    elev_power = compute_dipole_elevation(theta)
    elev_db = _to_db_clipped(elev_power, floor_db=-30.0)
    azim_db = np.zeros_like(theta)

    fig, axes = plt.subplots(1, 2, figsize=(11, 5.2), subplot_kw={"projection": "polar"})
    fig.patch.set_facecolor("white")

    ax_el = axes[0]
    ax_el.set_facecolor(LIGHT_BG)
    ax_el.set_theta_zero_location("N")
    ax_el.set_theta_direction(-1)
    ax_el.plot(theta, elev_db, color=NAVY, linewidth=2.2)
    ax_el.fill(theta, elev_db, color=NAVY, alpha=0.15)
    ax_el.set_ylim(-30, 0)
    ax_el.set_yticks([-30, -20, -10, 0])
    ax_el.set_yticklabels(["-30 dB", "-20 dB", "-10 dB", "0 dB"], fontsize=8, color=SLATE)
    ax_el.set_title("Elevation Plane (Vertical Cut: Figure-8)\nNulls at 0 deg and 180 deg", pad=16, fontsize=11, fontweight="bold", color=NAVY)
    ax_el.grid(True, linestyle="--", alpha=0.5)

    ax_az = axes[1]
    ax_az.set_facecolor(LIGHT_BG)
    ax_az.set_theta_zero_location("N")
    ax_az.set_theta_direction(-1)
    ax_az.plot(theta, azim_db, color=TEAL, linewidth=2.4)
    ax_az.fill(theta, azim_db, color=TEAL, alpha=0.14)
    ax_az.set_ylim(-30, 0)
    ax_az.set_yticks([-30, -20, -10, 0])
    ax_az.set_yticklabels(["-30 dB", "-20 dB", "-10 dB", "0 dB"], fontsize=8, color=SLATE)
    ax_az.set_title("Azimuth Plane (Horizontal Cut: Circle)\nUniform 360 deg Coverage (Gain = 2.15 dBi)", pad=16, fontsize=11, fontweight="bold", color=TEAL)
    ax_az.grid(True, linestyle="--", alpha=0.5)

    fig.suptitle("Half-Wave Dipole Radiation Pattern (Normalized Polar dB Scale)", fontsize=13, fontweight="bold", color="#0F172A", y=0.99)
    plt.tight_layout(rect=[0, 0, 1, 0.93])
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return output_path


def plot_omni_pattern(output_path: Path) -> Path:
    """Generate omnidirectional radiation pattern comparing linear normalized scale and dB scale."""
    phi = np.linspace(0.0, 2.0 * np.pi, 1000)
    ideal_lin = np.ones_like(phi)
    practical_db = -0.3 + 0.3 * np.cos(4.0 * phi)

    fig, axes = plt.subplots(1, 2, figsize=(11, 5.5), subplot_kw={"projection": "polar"})
    fig.patch.set_facecolor("white")

    ax1 = axes[0]
    ax1.set_facecolor(LIGHT_BG)
    ax1.set_theta_zero_location("N")
    ax1.set_theta_direction(-1)
    ax1.plot(phi, ideal_lin, color=TEAL, linewidth=2.4)
    ax1.fill(phi, ideal_lin, color=TEAL, alpha=0.16)
    ax1.set_ylim(0, 1.15)
    ax1.set_yticks([0.25, 0.5, 0.75, 1.0])
    ax1.set_yticklabels(["0.25", "0.50", "0.75", "1.00"], fontsize=8, color=SLATE)
    ax1.set_title("Linear Normalized Pattern\nEqual Horizontal Radiation", pad=16, fontsize=11, fontweight="bold", color=TEAL)
    ax1.grid(True, linestyle="--", alpha=0.5)

    ax2 = axes[1]
    ax2.set_facecolor(LIGHT_BG)
    ax2.set_theta_zero_location("N")
    ax2.set_theta_direction(-1)
    ax2.plot(phi, np.zeros_like(phi), color=NAVY, linestyle="--", linewidth=1.6, label="Ideal Reference (0 dB)")
    ax2.plot(phi, practical_db, color=CORAL, linewidth=2.2, label="Practical Whip (+/-0.3 dB ripple)")
    ax2.fill(phi, practical_db, color=CORAL, alpha=0.10)
    ax2.set_ylim(-30, 2)
    ax2.set_yticks([-30, -20, -10, 0])
    ax2.set_yticklabels(["-30 dB", "-20 dB", "-10 dB", "0 dB"], fontsize=8, color=SLATE)
    ax2.set_title("Decibel (dB) Polar Plot\nComparison Against 0 dB Outer Ring", pad=16, fontsize=11, fontweight="bold", color=NAVY)
    ax2.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), fontsize=8.5, frameon=True)
    ax2.grid(True, linestyle="--", alpha=0.5)

    fig.suptitle("Omnidirectional Antenna Azimuth Pattern (360 deg Horizontal Coverage)", fontsize=13, fontweight="bold", color="#0F172A", y=0.98)
    plt.tight_layout(rect=[0, 0.06, 1, 0.93])
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return output_path


def plot_directional_pattern(output_path: Path) -> Path:
    """Generate directional Yagi-Uda radiation pattern with cleanly placed lobe callouts."""
    phi = np.linspace(0.0, 2.0 * np.pi, 1200)
    power = compute_directional_pattern(phi)
    power_db = _to_db_clipped(power, floor_db=-30.0)

    half_mask = (phi >= 0.0) & (phi <= np.pi / 2.0)
    idx_3db = np.argmin(np.abs(power_db[half_mask] - (-3.0)))
    theta_3db_rad = phi[half_mask][idx_3db]
    hpbw_deg = 2.0 * np.degrees(theta_3db_rad)

    fig = plt.figure(figsize=(8.0, 6.4))
    fig.patch.set_facecolor("white")
    ax = fig.add_subplot(111, projection="polar")
    ax.set_facecolor(LIGHT_BG)
    ax.set_theta_zero_location("N")
    ax.set_theta_direction(-1)

    ax.plot(phi, power_db, color=CORAL, linewidth=2.3, label="Directional Pattern (dB)")
    ax.fill(phi, power_db, color=CORAL, alpha=0.18)

    ax.plot([theta_3db_rad, theta_3db_rad], [-30, 0], color=NAVY, linestyle=":", linewidth=1.6, label=f"HPBW (-3 dB) = {hpbw_deg:.1f} deg")
    ax.plot([2 * np.pi - theta_3db_rad, 2 * np.pi - theta_3db_rad], [-30, 0], color=NAVY, linestyle=":", linewidth=1.6)

    # Clean boxed annotations placed inside open polar regions with zero rim overlap
    ax.annotate(
        "Main Lobe\n(0 dB Peak)",
        xy=(0.0, -2.5),
        xytext=(np.radians(300), -5.0),
        ha="center",
        fontsize=8.5,
        fontweight="bold",
        color=NAVY,
        bbox={"boxstyle": "round,pad=0.28", "facecolor": "white", "edgecolor": NAVY, "alpha": 0.92},
        arrowprops={"arrowstyle": "->", "color": NAVY, "lw": 1.3},
    )
    ax.annotate(
        "Side Lobe",
        xy=(1.15, -8.5),
        xytext=(np.radians(110), -6.5),
        ha="center",
        fontsize=8.5,
        fontweight="bold",
        color=TEAL,
        bbox={"boxstyle": "round,pad=0.25", "facecolor": "white", "edgecolor": TEAL, "alpha": 0.92},
        arrowprops={"arrowstyle": "->", "color": TEAL, "lw": 1.3},
    )
    ax.annotate(
        "Back Lobe",
        xy=(np.pi, -12.5),
        xytext=(np.radians(220), -8.5),
        ha="center",
        fontsize=8.5,
        fontweight="bold",
        color=AMBER,
        bbox={"boxstyle": "round,pad=0.25", "facecolor": "white", "edgecolor": AMBER, "alpha": 0.92},
        arrowprops={"arrowstyle": "->", "color": AMBER, "lw": 1.3},
    )

    ax.set_ylim(-30, 0)
    ax.set_yticks([-30, -20, -10, 0])
    ax.set_yticklabels(["-30 dB", "-20 dB", "-10 dB", "0 dB"], fontsize=8.5, color=SLATE)
    ax.set_rlabel_position(35)
    ax.set_title("Directional Antenna Radiation Pattern (Yagi-Uda Model)\nMain Lobe, Side Lobes, Back Lobe, and -3 dB Beamwidth", pad=18, fontsize=11.5, fontweight="bold", color="#0F172A")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.10), ncol=2, fontsize=9, frameon=True)
    ax.grid(True, linestyle="--", alpha=0.5)

    plt.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return output_path


def plot_efficiency_curve(output_path: Path) -> Path:
    """Plot radiation efficiency vs. radiation resistance for fixed RL = 10 Ohms (Lecture 4 Slide 52)."""
    rr = np.linspace(1.0, 100.0, 400)
    rl_fixed = 10.0
    eta_pct = (rr / (rr + rl_fixed)) * 100.0

    fig, ax = plt.subplots(figsize=(8.2, 4.8))
    fig.patch.set_facecolor("white")
    ax.set_facecolor(LIGHT_BG)

    ax.plot(rr, eta_pct, color=NAVY, linewidth=2.4, label=r"Efficiency $\eta = R_r / (R_r + R_L)$ with $R_L = 10\,\Omega$")
    ax.scatter([50.0], [83.333], color=TEAL, s=85, zorder=5, label="Lecture 4 Scenario A: Rr = 50 Ohm (83.3%)")
    ax.scatter([10.0], [50.0], color=CORAL, s=85, zorder=5, label="Lecture 4 Scenario B: Rr = 10 Ohm (50.0%)")

    ax.annotate(
        "Scenario A (High Efficiency)\nRr = 50 Ohm, RL = 10 Ohm\nPr = 200 W, Pl = 40 W (83.3%)",
        xy=(50.0, 83.333),
        xytext=(56.0, 62.0),
        fontsize=8.5,
        bbox={"boxstyle": "round,pad=0.35", "facecolor": "white", "edgecolor": TEAL, "alpha": 0.95},
        arrowprops={"arrowstyle": "->", "color": TEAL, "lw": 1.4},
    )
    ax.annotate(
        "Scenario B (Low Efficiency)\nRr = 10 Ohm, RL = 10 Ohm\nPr = 40 W, Pl = 40 W (50.0%)",
        xy=(10.0, 50.0),
        xytext=(22.0, 32.0),
        fontsize=8.5,
        bbox={"boxstyle": "round,pad=0.35", "facecolor": "white", "edgecolor": CORAL, "alpha": 0.95},
        arrowprops={"arrowstyle": "->", "color": CORAL, "lw": 1.4},
    )

    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.set_xlabel(r"Radiation Resistance $R_r$ ($\Omega$)", fontsize=10.5, fontweight="bold", color="#0F172A")
    ax.set_ylabel("Radiation Efficiency (%)", fontsize=10.5, fontweight="bold", color="#0F172A")
    ax.set_title("Antenna Radiation Efficiency vs. Radiation Resistance (Fixed RL = 10 Ohm)", fontsize=12, fontweight="bold", color="#0F172A", pad=12)
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend(loc="lower right", fontsize=8.5, frameon=True)

    plt.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return output_path


def generate_all_plots(output_dir: Path) -> None:
    """Generate all four project plots into the specified directory."""
    output_dir.mkdir(parents=True, exist_ok=True)
    plot_dipole_pattern(output_dir / "dipole_radiation_pattern.png")
    plot_omni_pattern(output_dir / "omni_radiation_pattern.png")
    plot_directional_pattern(output_dir / "directional_radiation_pattern.png")
    plot_efficiency_curve(output_dir / "efficiency_comparison.png")


if __name__ == "__main__":
    project_root = Path(__file__).resolve().parent.parent
    generate_all_plots(project_root / "plots")
    print("Generated all radiation pattern and efficiency plots in plots/.")
