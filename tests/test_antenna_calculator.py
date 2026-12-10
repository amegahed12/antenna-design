"""Unit tests verifying Lecture 4 numerical examples and antenna calculations."""

import math
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from antenna_calculator import (
    calculate_antenna_parameters,
    calculate_bandwidth,
    calculate_photon_rate,
    calculate_wavelength,
    convert_frequency_to_hz,
    linear_to_db,
)


class TestLecture4Examples(unittest.TestCase):
    """Verify every numerical example from WN-Lecture-4.pdf."""

    def test_slide11_photon_rate_ratio(self) -> None:
        n_a = calculate_photon_rate(1.0, 1.0e9)
        n_b = calculate_photon_rate(1.0, 10.0e9)
        self.assertAlmostEqual(n_a / n_b, 10.0, places=6)

    def test_slide26_am_radio_1mhz(self) -> None:
        f = convert_frequency_to_hz(1.0, "MHz")
        self.assertAlmostEqual(calculate_wavelength(f), 300.0, places=4)
        dipole = calculate_antenna_parameters(f, 73.0, 0.0, "dipole")
        monopole = calculate_antenna_parameters(f, 36.5, 0.0, "monopole")
        self.assertAlmostEqual(dipole.antenna_length_m, 150.0, places=4)
        self.assertAlmostEqual(monopole.antenna_length_m, 75.0, places=4)

    def test_slide26_vhf_100mhz(self) -> None:
        f = convert_frequency_to_hz(100.0, "MHz")
        self.assertAlmostEqual(calculate_wavelength(f), 3.0, places=4)
        dipole = calculate_antenna_parameters(f, 73.0, 0.0, "dipole")
        monopole = calculate_antenna_parameters(f, 36.5, 0.0, "monopole")
        self.assertAlmostEqual(dipole.antenna_length_m, 1.5, places=4)
        self.assertAlmostEqual(monopole.antenna_length_m, 0.75, places=4)

    def test_slide27_uhf_1ghz_and_wifi_2_4ghz(self) -> None:
        f_uhf = convert_frequency_to_hz(1.0, "GHz")
        dipole_uhf = calculate_antenna_parameters(f_uhf, 73.0, 0.0, "dipole")
        self.assertAlmostEqual(dipole_uhf.wavelength_m, 0.30, places=4)
        self.assertAlmostEqual(dipole_uhf.antenna_length_m, 0.15, places=4)

        f_wifi = convert_frequency_to_hz(2.4, "GHz")
        dipole_wifi = calculate_antenna_parameters(f_wifi, 73.0, 0.0, "dipole")
        monopole_wifi = calculate_antenna_parameters(f_wifi, 36.5, 0.0, "monopole")
        self.assertAlmostEqual(dipole_wifi.wavelength_m, 0.125, places=5)
        self.assertAlmostEqual(dipole_wifi.antenna_length_m, 0.0625, places=5)
        self.assertAlmostEqual(monopole_wifi.antenna_length_m, 0.03125, places=5)

    def test_slide49_gain_profiles(self) -> None:
        self.assertAlmostEqual(linear_to_db(1.0), 0.0, places=2)
        self.assertAlmostEqual(linear_to_db(1.64), 2.15, places=2)
        self.assertAlmostEqual(linear_to_db(1000.0), 30.0, places=2)

    def test_slide52_efficiency_scenarios(self) -> None:
        scen_a = calculate_antenna_parameters(1.0e9, rr_ohm=50.0, rl_ohm=10.0, antenna_type="dipole", current_rms_a=2.0)
        self.assertAlmostEqual(scen_a.radiated_power_w, 200.0, places=4)
        self.assertAlmostEqual(scen_a.loss_power_w, 40.0, places=4)
        self.assertAlmostEqual(scen_a.input_power_w, 240.0, places=4)
        self.assertAlmostEqual(scen_a.efficiency_percent, 83.3333, places=2)

        scen_b = calculate_antenna_parameters(1.0e9, rr_ohm=10.0, rl_ohm=10.0, antenna_type="dipole", current_rms_a=2.0)
        self.assertAlmostEqual(scen_b.radiated_power_w, 40.0, places=4)
        self.assertAlmostEqual(scen_b.loss_power_w, 40.0, places=4)
        self.assertAlmostEqual(scen_b.input_power_w, 80.0, places=4)
        self.assertAlmostEqual(scen_b.efficiency_percent, 50.0, places=2)

    def test_slide53_bandwidth(self) -> None:
        bw = calculate_bandwidth(700.0e6, 2.5e9)
        self.assertAlmostEqual(bw, 1.8e9, places=1)


if __name__ == "__main__":
    unittest.main()
