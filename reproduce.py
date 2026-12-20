"""Reproduce all analysis tables and report figures locally."""
from pathlib import Path
import argparse
import shutil
import subprocess
import sys
from run_notebooks import run_all

ROOT = Path(__file__).resolve().parent

def stage_figures():
    inputs = ROOT / "plot_inputs"
    figures = ROOT / "figures"
    inputs.mkdir(exist_ok=True)
    figures.mkdir(exist_ok=True)
    shutil.copytree(ROOT / "tem/data", inputs / "images", dirs_exist_ok=True)
    for filename in ["acquisition_metadata.csv", "TEM_projected_profiles.csv", "TEM_mode_coefficients.csv"]:
        shutil.copy2(ROOT / "tem/results" / filename, inputs / filename)
    for filename in ["Q_repetition_final.csv", "Q_model_fit.csv", "Q_pulse_arrivals.csv"]:
        shutil.copy2(ROOT / "q_switching/results" / filename, inputs / filename)
    for filename in ["mes_1.95.csv", "mes_2.05.csv"]:
        shutil.copy2(ROOT / "q_switching/data" / filename, inputs / filename)
    shutil.copy2(ROOT / "tem/figures/TEM00_gaussian_fit.pdf", figures)
    for filename in ["Q_pulse_FWHM.pdf", "Q_repetition_vs_power.pdf", "Q_pump_calibration.pdf"]:
        shutil.copy2(ROOT / "q_switching/figures" / filename, figures)
    subprocess.run([sys.executable, str(ROOT / "make_report_figures.py")], check=True)
    print(f"Paper figures saved in {figures}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--figures-only", action="store_true", help="Replot from already-generated results")
    args = parser.parse_args()
    if not args.figures_only:
        run_all()
    stage_figures()
