# Project 2: Antenna Design and Simulation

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
project2-antenna-design/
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
│   └── diagrams/
│       ├── antenna_types_overview.png
│       └── equivalent_circuit.png
└── report/
    └── main.tex                # Uncompiled LaTeX report (LuaLaTeX compatible with Arabic names)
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

## Compiling the LaTeX Report

The report source is located in `report/main.tex` and is intentionally left uncompiled. Because the cover page includes Arabic team member names via `fontspec` and `babel`, compile using **LuaLaTeX** (locally or on Overleaf by setting **Menu -> Compiler -> LuaLaTeX**):

```bash
cd report
lualatex main.tex
lualatex main.tex
```
