"""
Responsive Cross-Platform Tkinter GUI for Project 2: Antenna Design and Simulation.

Works cleanly on Linux (Fedora/Wayland/X11), Windows, and macOS with full window
resizing, adaptive layout weights, readable cross-platform fonts, and scrollbars.
"""

from pathlib import Path
import platform
import tkinter as tk
from tkinter import font as tkfont
from tkinter import messagebox, ttk

from antenna_calculator import (
    ANTENNA_PRESETS,
    calculate_antenna_parameters,
    calculate_bandwidth,
    calculate_photon_rate,
    convert_frequency_to_hz,
    format_frequency,
    format_length,
)
from radiation_patterns import generate_all_plots


class AntennaSimulatorApp:
    """Responsive desktop GUI wrapper around the antenna calculation and plotting engine."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Project 2: Antenna Design and Simulation")
        self.root.resizable(True, True)

        self._configure_style()
        self._build_ui()
        self._fit_window_to_screen()

    def _configure_style(self) -> None:
        """Apply a crisp, cross-platform ttk theme and readable font sizes."""
        style = ttk.Style(self.root)
        available_themes = style.theme_names()
        if platform.system() == "Linux" and "clam" in available_themes:
            style.theme_use("clam")
        elif "vista" in available_themes:
            style.theme_use("vista")
        elif "aqua" in available_themes:
            style.theme_use("aqua")

        # Use Tkinter's native cross-platform named fonts so Linux/macOS/Windows all scale cleanly
        self.base_font = tkfont.nametofont("TkDefaultFont").copy()
        self.base_font.configure(size=11)

        self.heading_font = tkfont.nametofont("TkDefaultFont").copy()
        self.heading_font.configure(size=15, weight="bold")

        self.subhead_font = tkfont.nametofont("TkDefaultFont").copy()
        self.subhead_font.configure(size=10)

        self.mono_font = tkfont.nametofont("TkFixedFont").copy()
        self.mono_font.configure(size=10)

        style.configure(".", font=self.base_font)
        style.configure("TLabel", font=self.base_font, padding=(2, 2))
        style.configure("TButton", font=self.base_font, padding=(12, 6))
        style.configure("TEntry", font=self.base_font, padding=(4, 4))
        style.configure("TCombobox", font=self.base_font, padding=(4, 4))
        style.configure("TLabelframe.Label", font=(self.base_font.cget("family"), 11, "bold"))

    def _build_ui(self) -> None:
        """Build a fully responsive grid-based interface."""
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)

        container = ttk.Frame(self.root, padding=16)
        container.grid(row=0, column=0, sticky="nsew")
        container.columnconfigure(0, weight=1)
        container.rowconfigure(3, weight=1)  # Output area expands with window height

        # Header
        header_frame = ttk.Frame(container)
        header_frame.grid(row=0, column=0, sticky="ew", pady=(0, 12))
        header_frame.columnconfigure(0, weight=1)

        ttk.Label(
            header_frame,
            text="Antenna Design and Simulation Calculator",
            font=self.heading_font,
        ).grid(row=0, column=0, sticky="w")

        ttk.Label(
            header_frame,
            text="Mobile Communication Systems (Lecture 4)",
            font=self.subhead_font,
        ).grid(row=1, column=0, sticky="w", pady=(2, 0))

        # Input Form
        form = ttk.LabelFrame(container, text="Input Parameters", padding=12)
        form.grid(row=1, column=0, sticky="ew", pady=(0, 12))
        form.columnconfigure(0, weight=0)
        form.columnconfigure(1, weight=1)
        form.columnconfigure(2, weight=0)

        # Row 0: Frequency + Unit
        ttk.Label(form, text="Operating Frequency:").grid(row=0, column=0, sticky="w", padx=(0, 12), pady=5)
        self.freq_var = tk.StringVar(value="2.4")
        ttk.Entry(form, textvariable=self.freq_var).grid(row=0, column=1, sticky="ew", padx=(0, 8), pady=5)
        self.unit_var = tk.StringVar(value="GHz")
        ttk.Combobox(
            form,
            textvariable=self.unit_var,
            values=["Hz", "kHz", "MHz", "GHz"],
            width=8,
            state="readonly",
        ).grid(row=0, column=2, sticky="e", pady=5)

        # Row 1: Antenna Type
        ttk.Label(form, text="Antenna Type:").grid(row=1, column=0, sticky="w", padx=(0, 12), pady=5)
        self.type_var = tk.StringVar(value="dipole")
        ttk.Combobox(
            form,
            textvariable=self.type_var,
            values=list(ANTENNA_PRESETS.keys()),
            state="readonly",
        ).grid(row=1, column=1, columnspan=2, sticky="ew", pady=5)

        # Row 2: Radiation Resistance Rr
        ttk.Label(form, text="Radiation Resistance Rr (Ohm):").grid(row=2, column=0, sticky="w", padx=(0, 12), pady=5)
        self.rr_var = tk.StringVar(value="50")
        ttk.Entry(form, textvariable=self.rr_var).grid(row=2, column=1, columnspan=2, sticky="ew", pady=5)

        # Row 3: Loss Resistance RL
        ttk.Label(form, text="Loss Resistance RL (Ohm):").grid(row=3, column=0, sticky="w", padx=(0, 12), pady=5)
        self.rl_var = tk.StringVar(value="10")
        ttk.Entry(form, textvariable=self.rl_var).grid(row=3, column=1, columnspan=2, sticky="ew", pady=5)

        # Row 4: RMS Current
        ttk.Label(form, text="RMS Current I_rms (A):").grid(row=4, column=0, sticky="w", padx=(0, 12), pady=5)
        self.curr_var = tk.StringVar(value="2.0")
        ttk.Entry(form, textvariable=self.curr_var).grid(row=4, column=1, columnspan=2, sticky="ew", pady=5)

        # Action Buttons (evenly distributed across full width)
        btn_frame = ttk.Frame(container)
        btn_frame.grid(row=2, column=0, sticky="ew", pady=(0, 12))
        for col in range(3):
            btn_frame.columnconfigure(col, weight=1)

        ttk.Button(
            btn_frame,
            text="Calculate Parameters",
            command=self.on_calculate,
        ).grid(row=0, column=0, sticky="ew", padx=(0, 6))

        ttk.Button(
            btn_frame,
            text="Lecture 4 Examples",
            command=self.on_lecture_examples,
        ).grid(row=0, column=1, sticky="ew", padx=6)

        ttk.Button(
            btn_frame,
            text="Generate Polar Plots",
            command=self.on_generate_plots,
        ).grid(row=0, column=2, sticky="ew", padx=(6, 0))

        # Output Area with Scrollbars
        out_frame = ttk.LabelFrame(container, text="Computed Antenna Characteristics", padding=10)
        out_frame.grid(row=3, column=0, sticky="nsew")
        out_frame.columnconfigure(0, weight=1)
        out_frame.rowconfigure(0, weight=1)

        self.output_text = tk.Text(
            out_frame,
            height=14,
            wrap="none",
            font=self.mono_font,
            state="disabled",
            padx=8,
            pady=8,
        )
        y_scroll = ttk.Scrollbar(out_frame, orient="vertical", command=self.output_text.yview)
        x_scroll = ttk.Scrollbar(out_frame, orient="horizontal", command=self.output_text.xview)
        self.output_text.configure(yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set)

        self.output_text.grid(row=0, column=0, sticky="nsew")
        y_scroll.grid(row=0, column=1, sticky="ns")
        x_scroll.grid(row=1, column=0, sticky="ew")

        self.on_calculate()

    def _fit_window_to_screen(self) -> None:
        """Size window comfortably for HiDPI/Linux/Windows/macOS screens without clipping."""
        self.root.update_idletasks()
        req_w = self.root.winfo_reqwidth() + 48
        req_h = self.root.winfo_reqheight() + 48

        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()

        target_w = min(max(820, req_w), int(screen_w * 0.90))
        target_h = min(max(680, req_h), int(screen_h * 0.88))

        min_w = min(max(620, req_w - 80), target_w)
        min_h = min(max(500, req_h - 80), target_h)

        pos_x = max(0, (screen_w - target_w) // 2)
        pos_y = max(0, (screen_h - target_h) // 2)

        self.root.minsize(min_w, min_h)
        self.root.geometry(f"{target_w}x{target_h}+{pos_x}+{pos_y}")

    def _set_output(self, text: str) -> None:
        self.output_text.configure(state="normal")
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert("1.0", text)
        self.output_text.configure(state="disabled")

    def on_calculate(self) -> None:
        try:
            freq_hz = convert_frequency_to_hz(float(self.freq_var.get()), self.unit_var.get())
            rr = float(self.rr_var.get())
            rl = float(self.rl_var.get())
            current = float(self.curr_var.get())
            res = calculate_antenna_parameters(
                frequency_hz=freq_hz,
                rr_ohm=rr,
                rl_ohm=rl,
                antenna_type=self.type_var.get(),
                current_rms_a=current,
            )
        except Exception as exc:
            messagebox.showerror("Input Error", str(exc))
            return

        lines = [
            f"Antenna Model        : {res.antenna_name}",
            f"Operating Frequency  : {format_frequency(res.frequency_hz)}",
            f"Wavelength (lambda)  : {format_length(res.wavelength_m)}",
            f"Antenna Length (L)   : {format_length(res.antenna_length_m)}",
            "-" * 58,
            f"Radiation Resistance : {res.radiation_resistance_ohm:.2f} Ohm",
            f"Loss Resistance      : {res.loss_resistance_ohm:.2f} Ohm",
            f"Efficiency (eta)     : {res.efficiency_ratio:.4f} ({res.efficiency_percent:.2f}%)",
            f"Directivity (D)      : {res.directivity_linear:.2f} ({res.directivity_dbi:.2f} dBi)",
            f"Gain (G = eta * D)   : {res.gain_linear:.2f} ({res.gain_dbi:.2f} dBi)",
            f"Beamwidth (HPBW)     : {res.hpbw_deg:.1f} deg (FNBW: {res.fnbw_deg:.1f} deg)",
            f"Est. Bandwidth (BW)  : {format_frequency(res.bandwidth_hz)}",
            "-" * 58,
            f"RMS Current (I_rms)  : {res.current_rms_a:.2f} A",
            f"Power (Pr / Pl / Pin): {res.radiated_power_w:.2f} W / {res.loss_power_w:.2f} W / {res.input_power_w:.2f} W",
        ]
        self._set_output("\n".join(lines))

    def on_lecture_examples(self) -> None:
        """Display all Lecture 4 numerical verification examples in the output pane."""
        n_a = calculate_photon_rate(1.0, 1.0e9)
        n_b = calculate_photon_rate(1.0, 10.0e9)
        scen_a = calculate_antenna_parameters(1.0e9, 50.0, 10.0, "dipole", 2.0)
        scen_b = calculate_antenna_parameters(1.0e9, 10.0, 10.0, "dipole", 2.0)
        bw = calculate_bandwidth(700.0e6, 2.5e9)

        lines = [
            "=== Lecture 4 Numerical Verification Examples ===",
            "",
            "[Slide 11] Photon Rate at P = 1 W:",
            f"  1 GHz  -> N_A = {n_a:.3e} photons/s",
            f"  10 GHz -> N_B = {n_b:.3e} photons/s (Ratio: {n_a / n_b:.1f}x)",
            "",
            "[Slides 26-27] Wavelength and Physical Antenna Lengths:",
        ]
        for label, fval, unit in [
            ("AM Radio", 1.0, "MHz"),
            ("VHF Broadcast", 100.0, "MHz"),
            ("UHF / Mobile", 1.0, "GHz"),
            ("Wi-Fi (2.4 GHz)", 2.4, "GHz"),
        ]:
            f_hz = convert_frequency_to_hz(fval, unit)
            full_r = calculate_antenna_parameters(f_hz, 73.0, 0.0, "full_wave_dipole")
            half_r = calculate_antenna_parameters(f_hz, 73.0, 0.0, "dipole")
            qtr_r = calculate_antenna_parameters(f_hz, 36.5, 0.0, "monopole")
            lines.append(
                f"  {label:16s} ({fval:g} {unit}): lambda={full_r.wavelength_m:.4g} m | "
                f"Full={full_r.antenna_length_m:.4g} m | Half={half_r.antenna_length_m:.4g} m | "
                f"Quarter={qtr_r.antenna_length_m:.5g} m"
            )

        lines.extend(
            [
                "",
                "[Slide 52] Radiation Efficiency Scenarios (I_rms = 2 A):",
                f"  Scenario A (Rr=50, RL=10): Pr={scen_a.radiated_power_w:.0f} W, Pl={scen_a.loss_power_w:.0f} W, Pin={scen_a.input_power_w:.0f} W, eta={scen_a.efficiency_percent:.1f}%",
                f"  Scenario B (Rr=10, RL=10): Pr={scen_b.radiated_power_w:.0f} W, Pl={scen_b.loss_power_w:.0f} W, Pin={scen_b.input_power_w:.0f} W, eta={scen_b.efficiency_percent:.1f}%",
                "",
                f"[Slide 53] Bandwidth (FL = 700 MHz, FH = 2.5 GHz): BW = {format_frequency(bw)}",
            ]
        )
        self._set_output("\n".join(lines))

    def on_generate_plots(self) -> None:
        project_root = Path(__file__).resolve().parent.parent
        out_dir = project_root / "plots"
        generate_all_plots(out_dir)
        messagebox.showinfo("Plots Generated", f"Radiation pattern plots saved to:\n{out_dir}")


def main() -> None:
    root = tk.Tk()
    AntennaSimulatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
