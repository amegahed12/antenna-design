"""
Antenna Schematic Diagrams Generator.

Creates clean, labeled technical diagrams for the Project 2 report:
1. Five required antenna types: Dipole, Monopole, Loop, Yagi-Uda, and Microstrip Patch.
2. Equivalent circuit of an antenna showing radiation resistance (Rr) and loss resistance (RL).
"""

from pathlib import Path
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle


NAVY = "#1B365D"
TEAL = "#008080"
CORAL = "#C84B31"
AMBER = "#B45309"
SLATE = "#475569"
BG = "#F8FAFC"


def _setup_schematic_ax(ax, title: str) -> None:
    ax.set_facecolor(BG)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 8)
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_edgecolor("#CBD5E1")
        spine.set_linewidth(1.1)
    ax.set_title(title, fontsize=11, fontweight="bold", color=NAVY, pad=8)


def draw_antenna_types_overview(output_path: Path) -> Path:
    """Generate a 5-panel technical diagram showing Dipole, Monopole, Loop, Yagi, and Microstrip Patch."""
    fig = plt.figure(figsize=(12.2, 7.4))
    fig.patch.set_facecolor("white")

    gs = fig.add_gridspec(2, 6, hspace=0.30, wspace=0.28)
    ax_dipole = fig.add_subplot(gs[0, 0:2])
    ax_mono = fig.add_subplot(gs[0, 2:4])
    ax_loop = fig.add_subplot(gs[0, 4:6])
    ax_yagi = fig.add_subplot(gs[1, 0:3])
    ax_patch = fig.add_subplot(gs[1, 3:6])

    # 1. Half-Wave Dipole
    _setup_schematic_ax(ax_dipole, "1. Half-Wave Dipole")
    ax_dipole.plot([4.6, 4.6], [1.6, 3.6], color=NAVY, lw=4.5, solid_capstyle="round")
    ax_dipole.plot([4.6, 4.6], [4.4, 6.4], color=NAVY, lw=4.5, solid_capstyle="round")
    ax_dipole.plot([2.2, 4.6], [4.3, 4.3], color=CORAL, lw=2.0)
    ax_dipole.plot([2.2, 4.6], [3.7, 3.7], color=CORAL, lw=2.0)
    ax_dipole.add_patch(Circle((1.8, 4.0), 0.5, fill=False, edgecolor=CORAL, lw=1.8))
    ax_dipole.text(1.8, 4.0, "RF", ha="center", va="center", fontsize=8, fontweight="bold", color=CORAL)
    ax_dipole.annotate("", xy=(5.9, 6.4), xytext=(5.9, 1.6), arrowprops={"arrowstyle": "<->", "color": TEAL, "lw": 1.6})
    ax_dipole.text(6.2, 4.0, "L = lambda/2", ha="left", va="center", fontsize=9, fontweight="bold", color=TEAL)
    ax_dipole.text(5.0, 0.7, "Center-fed two-arm radiator", ha="center", fontsize=8.5, color=SLATE)

    # 2. Quarter-Wave Monopole
    _setup_schematic_ax(ax_mono, "2. Quarter-Wave Monopole")
    ax_mono.plot([1.4, 8.6], [2.4, 2.4], color=SLATE, lw=3.0)
    for gx in np.linspace(1.8, 8.2, 11):
        ax_mono.plot([gx, gx - 0.35], [2.4, 1.9], color=SLATE, lw=1.1)
    ax_mono.plot([4.6, 4.6], [2.7, 6.3], color=NAVY, lw=4.5, solid_capstyle="round")
    ax_mono.add_patch(Circle((4.6, 2.55), 0.25, facecolor="white", edgecolor=CORAL, lw=1.8, zorder=5))
    ax_mono.annotate("", xy=(5.9, 6.3), xytext=(5.9, 2.5), arrowprops={"arrowstyle": "<->", "color": TEAL, "lw": 1.6})
    ax_mono.text(6.2, 4.4, "L = lambda/4", ha="left", va="center", fontsize=9, fontweight="bold", color=TEAL)
    ax_mono.text(5.0, 1.0, "Conducting Ground Plane", ha="center", fontsize=8.5, fontweight="bold", color=SLATE)

    # 3. Loop Antenna (gap at bottom connected to feed)
    _setup_schematic_ax(ax_loop, "3. Loop Antenna")
    theta = np.linspace(-0.42 * np.pi, 1.42 * np.pi, 300)
    r = 1.9
    lx = 5.0 + r * np.cos(theta)
    ly = 4.6 + r * np.sin(theta)
    ax_loop.plot(lx, ly, color=NAVY, lw=3.8)
    x_gap = r * np.cos(0.42 * np.pi)
    y_gap = 4.6 - r * np.sin(0.42 * np.pi)
    ax_loop.plot([5.0 - x_gap, 5.0 - x_gap], [1.7, y_gap], color=CORAL, lw=2.0)
    ax_loop.plot([5.0 + x_gap, 5.0 + x_gap], [1.7, y_gap], color=CORAL, lw=2.0)
    ax_loop.add_patch(FancyBboxPatch((4.0, 1.0), 2.0, 0.7, boxstyle="round,pad=0.1", facecolor="white", edgecolor=CORAL, lw=1.6))
    ax_loop.text(5.0, 1.35, "RF Feed", ha="center", va="center", fontsize=8.5, fontweight="bold", color=CORAL)
    ax_loop.text(5.0, 4.6, "Closed\nCurrent\nLoop", ha="center", va="center", fontsize=8.5, color=TEAL, fontweight="bold")

    # 4. Yagi-Uda Directional Array
    _setup_schematic_ax(ax_yagi, "4. Yagi-Uda Directional Array")
    ax_yagi.plot([1.2, 8.4], [4.0, 4.0], color=SLATE, lw=2.5)
    ax_yagi.plot([2.0, 2.0], [1.6, 6.4], color=NAVY, lw=4.0)
    ax_yagi.text(2.0, 0.95, "Reflector", ha="center", fontsize=8.5, fontweight="bold", color=NAVY)
    ax_yagi.plot([3.5, 3.5], [1.9, 3.7], color=CORAL, lw=4.2)
    ax_yagi.plot([3.5, 3.5], [4.3, 6.1], color=CORAL, lw=4.2)
    ax_yagi.add_patch(Circle((3.5, 4.0), 0.28, facecolor="white", edgecolor=CORAL, lw=1.8, zorder=5))
    ax_yagi.text(3.5, 1.05, "Driven\nElement", ha="center", fontsize=8.5, fontweight="bold", color=CORAL)
    for dx, half_h in [(5.0, 1.75), (6.3, 1.6), (7.6, 1.45)]:
        ax_yagi.plot([dx, dx], [4.0 - half_h, 4.0 + half_h], color=TEAL, lw=3.6)
    ax_yagi.text(6.3, 1.15, "Directors (Parasitic)", ha="center", fontsize=8.5, fontweight="bold", color=TEAL)
    ax_yagi.annotate("", xy=(9.6, 4.0), xytext=(8.5, 4.0), arrowprops={"arrowstyle": "->", "color": AMBER, "lw": 2.4})
    ax_yagi.text(8.9, 4.7, "Main Beam", ha="center", fontsize=8.5, fontweight="bold", color=AMBER)

    # 5. Microstrip Patch Antenna
    _setup_schematic_ax(ax_patch, "5. Microstrip Patch Antenna")
    ground_poly = Polygon([(1.3, 1.9), (8.4, 1.9), (9.1, 2.7), (2.0, 2.7)], closed=True, facecolor="#94A3B8", edgecolor=SLATE, lw=1.5)
    ax_patch.add_patch(ground_poly)
    sub_poly = Polygon([(1.3, 2.4), (8.4, 2.4), (9.1, 3.2), (2.0, 3.2)], closed=True, facecolor="#E2E8F0", edgecolor=SLATE, lw=1.3)
    ax_patch.add_patch(sub_poly)
    patch_poly = Polygon([(2.5, 3.4), (7.2, 3.4), (7.8, 5.5), (3.1, 5.5)], closed=True, facecolor="#D97706", edgecolor=AMBER, lw=1.8, alpha=0.90)
    ax_patch.add_patch(patch_poly)
    feed_poly = Polygon([(4.8, 2.4), (5.2, 2.4), (5.3, 3.4), (4.9, 3.4)], closed=True, facecolor="#D97706", edgecolor=AMBER, lw=1.4)
    ax_patch.add_patch(feed_poly)
    ax_patch.text(5.15, 4.45, "Radiating Patch\nL = lambda / (2 sqrt(eps_eff))", ha="center", va="center", fontsize=8.0, fontweight="bold", color="white")
    ax_patch.text(1.4, 6.2, "Dielectric Substrate + Ground Plane", ha="left", fontsize=8.5, color=SLATE, fontweight="bold")
    ax_patch.text(5.0, 1.0, "Microstrip Feed Line (WLAN / GPS)", ha="center", fontsize=8.5, color=AMBER, fontweight="bold")

    fig.suptitle("Standard Antenna Types: Physical Structure and Design Principles", fontsize=14, fontweight="bold", color="#0F172A", y=0.98)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return output_path


def draw_equivalent_circuit(output_path: Path) -> Path:
    """Generate the antenna equivalent circuit diagram (AC Source, Rr, and RL)."""
    fig, ax = plt.subplots(figsize=(8.8, 4.4))
    fig.patch.set_facecolor("white")
    ax.set_facecolor(BG)
    ax.set_xlim(0, 12.2)
    ax.set_ylim(0, 6)
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_edgecolor("#CBD5E1")
        spine.set_linewidth(1.1)

    antenna_box = FancyBboxPatch((4.8, 1.0), 6.4, 4.0, boxstyle="round,pad=0.2", facecolor="white", edgecolor=NAVY, linestyle="--", lw=1.6)
    ax.add_patch(antenna_box)
    ax.text(8.0, 4.75, "Equivalent Antenna Resistance (Rin = Rr + RL)", ha="center", fontsize=10, fontweight="bold", color=NAVY)

    # AC Source on the left with label cleanly to its left
    ax.add_patch(Circle((2.4, 2.9), 0.65, facecolor="white", edgecolor=CORAL, lw=2.2, zorder=5))
    ax.text(2.4, 2.9, "~", ha="center", va="center", fontsize=20, fontweight="bold", color=CORAL, zorder=6)
    ax.text(0.95, 2.9, "RF Source\n(AC)", ha="center", va="center", fontsize=9, fontweight="bold", color=CORAL)

    # Wiring loop
    ax.plot([2.4, 2.4], [3.55, 4.2], color=SLATE, lw=2.0)
    ax.plot([2.4, 5.5], [4.2, 4.2], color=SLATE, lw=2.0)
    ax.plot([7.1, 8.6], [4.2, 4.2], color=SLATE, lw=2.0)
    ax.plot([10.2, 10.7], [4.2, 4.2], color=SLATE, lw=2.0)
    ax.plot([10.7, 10.7], [4.2, 1.5], color=SLATE, lw=2.0)
    ax.plot([2.4, 10.7], [1.5, 1.5], color=SLATE, lw=2.0)
    ax.plot([2.4, 2.4], [1.5, 2.25], color=SLATE, lw=2.0)

    # Current arrow
    ax.annotate("", xy=(4.3, 4.2), xytext=(3.4, 4.2), arrowprops={"arrowstyle": "->", "color": CORAL, "lw": 2.2})
    ax.text(3.85, 4.55, "I_rms", ha="center", fontsize=9.5, fontweight="bold", color=CORAL)

    # Rr resistor box
    ax.add_patch(Rectangle((5.5, 3.85), 1.6, 0.7, facecolor="#CCFBF1", edgecolor=TEAL, lw=2.0, zorder=5))
    ax.text(6.3, 4.2, "Rr", ha="center", va="center", fontsize=11, fontweight="bold", color=TEAL, zorder=6)
    ax.text(6.3, 2.85, "Radiation Resistance\nPr = I_rms^2 * Rr\n(Useful EM Waves)", ha="center", fontsize=8.5, color=TEAL, fontweight="bold")

    # RL resistor box
    ax.add_patch(Rectangle((8.6, 3.85), 1.6, 0.7, facecolor="#FEE2E2", edgecolor=CORAL, lw=2.0, zorder=5))
    ax.text(9.4, 4.2, "RL", ha="center", va="center", fontsize=11, fontweight="bold", color=CORAL, zorder=6)
    ax.text(9.4, 2.85, "Loss Resistance\nPl = I_rms^2 * RL\n(Heat Loss)", ha="center", fontsize=8.5, color=CORAL, fontweight="bold")

    ax.set_title("Antenna Equivalent Circuit: Radiation Resistance vs. Loss Resistance", fontsize=12, fontweight="bold", color="#0F172A", pad=10)
    plt.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return output_path


def generate_all_diagrams(output_dir: Path) -> None:
    """Generate all schematic diagrams."""
    output_dir.mkdir(parents=True, exist_ok=True)
    draw_antenna_types_overview(output_dir / "antenna_types_overview.png")
    draw_equivalent_circuit(output_dir / "equivalent_circuit.png")


if __name__ == "__main__":
    project_root = Path(__file__).resolve().parent.parent
    generate_all_diagrams(project_root / "assets" / "diagrams")
    print("Generated all schematic diagrams in assets/diagrams/.")
