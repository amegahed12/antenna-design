# Antenna Design and Simulation

A Python toolkit and LaTeX technical report for designing, calculating, and visualizing fundamental antenna models (Dipole, Monopole, Loop, Yagi-Uda, and Microstrip Patch) based on **Mobile Communication Systems (Lecture 4)** at the Computer Science Department, Suez Canal University.

## Supervision

- **Instructor:** Dr. Hasan Al-Mahdi
- **Teaching Assistant:** TA. Merhan Hesham

## Team Members

| Name | Section |
| :--- | :---: |
| عبدالرحمن مجاهد اسليم سالم | 2 |
| أسامة محمد علي حسين | 1 |
| زياد أحمد فتحي | 2 |
| محمد صلاح محمد محمد | 3 |
| محمد ياسر زكي | 3 |
| يوسف خالد رضا حسين | 3 |
| احمد يوسف أبوالوفا عطية | 1 |

## Repository Structure

```text
antenna-design/
├── README.md
├── requirements.txt
├── .gitignore
├── src/
│   ├── __init__.py
│   ├── antenna_calculator.py   # Core physics engine (wavelength, length, gain, directivity, efficiency, beamwidth, BW)
│   ├── radiation_patterns.py   # Polar radiation pattern & efficiency plot generator
│   ├── antenna_diagrams.py     # Schematic diagrams for the 5 antenna types and equivalent circuit
│   ├── cli.py                  # Command-line interface & Lecture 4 verification runner
│   └── gui.py                  # Responsive cross-platform Tkinter desktop GUI
├── tests/
│   └── test_antenna_calculator.py
├── plots/
│   ├── dipole_radiation_pattern.png
│   ├── omni_radiation_pattern.png
│   ├── directional_radiation_pattern.png
│   └── efficiency_comparison.png
├── assets/
│   ├── diagrams/
│   │   ├── antenna_types_overview.png
│   │   └── equivalent_circuit.png
│   └── screenshots/
│       ├── gui_calculator.png
│       ├── gui_lecture4_examples.png
│       └── gui_antenna_types.png
└── report/
    ├── main.tex                # LaTeX report source (LuaLaTeX compatible with Arabic names)
    └── report.pdf              # Compiled Project 2 PDF report (6-8 pages)
```

## Setup and Installation

Requires Python 3.9 or later.

```bash
pip install -r requirements.txt
```

## Usage

### 1. Run Antenna Calculations via CLI

```bash
python src/cli.py --freq 2.4 --unit GHz --rr 50 --rl 10 --type dipole --current 2.0
```

Supported `--type` values: `dipole`, `full_wave_dipole`, `monopole`, `patch`, `loop`, `yagi`, `isotropic`.

### 2. Verify All Lecture 4 Numerical Examples

```bash
python src/cli.py --lecture-examples
```

Verifies Slides 11, 26–27, 41, 49, 52, and 53. *(Note: Lecture 4 Slide 27 prints doubled lengths for 2.4 GHz Wi-Fi; the toolkit evaluates the exact $L = k\lambda$ values of $0.125\text{ m}$, $0.0625\text{ m}$, and $0.03125\text{ m}$.)*

### 3. Regenerate Radiation Pattern Plots and Diagrams

```bash
python src/radiation_patterns.py
python src/antenna_diagrams.py
```

### 4. Launch the Desktop GUI (Tkinter)

```bash
python src/gui.py
```

### 5. Run Automated Unit Tests

```bash
python -m unittest discover -s tests -v
```

## Program Screenshots

### Interactive Antenna Calculator (2.4 GHz Half-Wave Dipole, Scenario A)
![GUI Calculator](assets/screenshots/gui_calculator.png)

### Lecture 4 Numerical Verification View
![GUI Lecture 4 Examples](assets/screenshots/gui_lecture4_examples.png)

### Supported Antenna Models Selector
![GUI Antenna Types](assets/screenshots/gui_antenna_types.png)

## Compiling the LaTeX Report

A compiled PDF report is tracked at `report/report.pdf`. To recompile `report/main.tex` locally (or on Overleaf by setting **Menu -> Compiler -> LuaLaTeX**), use **LuaLaTeX** so `fontspec` and `babel` render the Arabic team member names correctly:

```bash
cd report
lualatex -jobname=report main.tex
lualatex -jobname=report main.tex
```
