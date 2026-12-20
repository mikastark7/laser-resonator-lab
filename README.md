# Laser Resonator Lab Report

**Mika Stark and Adi Eisner — Experimental Physics Lab C, Tel Aviv University**

## Abstract
We investigated a diode-pumped Nd:YAG laser in continuous-wave and passively Q-switched operation, and measured transverse intensity profiles. The CW response was approximately linear above threshold, but absolute optical powers were overestimated by the adopted calibration. Hermite–Gaussian intensity sums represented the measured higher-order profiles better than pure nominal modes, although their coefficients are not unique measurements of mode power. The measured Q-switched repetition rate increased overall with relative pump power; the absolute rate-equation prediction was sensitive to the assumed power and excited volume. The three notebooks and plotting scripts regenerate the fit tables and every report figure.

## Repository structure

| Directory or file | Contents |
|---|---|
| `part_a/` | Original CW meter CSVs, ODR analysis notebook, fit summary and diagnostic plots. |
| `tem/` | Eight original camera frames, TEM processing and fitting notebook, parameter tables and diagnostic plots. |
| `q_switching/` | Raw oscilloscope and pump-meter CSVs, pulse timing and rate-equation notebook, result tables and diagnostic plots. |
| `figures/` | All vector PDF figures used in the report, including the conceptual setup schematic. |
| `make_report_figures.py` | Replots the numerical outputs in publication format without refitting them. |
| `run_notebooks.py`, `reproduce.py` | Reproduce all three analyses and the report plots. |

The original measurement files are included. The original CW CSVs retain their exported columns (including intermediate calculated values); the notebook uses their measured current, temperature and raw optical readings, not the exported derived powers. TEM frames are unmodified original TIFFs. Q-switch waveforms contain time (s) and voltage (V).

## Analysis scripts: inputs and outputs

| Script | Input files | Output |
|---|---|---|
| `part_a/LabC_part_A.ipynb` | `part_a/data/diode_raw.csv`, `laser_current_raw.csv`, `laser_temperature_raw.csv` | ODR fit summary, four original CW plots |
| `tem/TEM_analysis_v3.ipynb` | `tem/data/*.tiff` (eight selected frames, nominal 0–7) | TEM00 widths, projected intensity profiles, fit summaries, mode fractions, sensitivity checks and diagnostics |
| `q_switching/Q_switching_analysis_final.ipynb` | `q_switching/data/one_puls.csv`, `mes_*.csv`, `pump_calibration_original.csv` | FWHM and uncertainty, detected and inferred arrivals, timing and FFT frequency estimates, model comparison, calibration/geometry sensitivity tables |
| `make_report_figures.py` | Staged projection/arrival/result CSVs, camera images, Part A raw CSVs and fit summary | Publication-style PDFs listed below |
| `reproduce.py` | Three notebooks and their respective data | Runs all analyses, stages plotting inputs, makes all paper figures |
| `run_notebooks.py` | Python code cells of the three notebooks | Executes each analysis in a separate local directory |

## Reproduce results

Tested using Python 3.12.16 and scientific Python packages (see exact versions in `requirements.txt`). Use a clean Python 3.12 virtual environment:

```bash
python -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows PowerShell instead: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python reproduce.py
```

The notebooks are run headlessly in isolated processes. All paths are relative to the notebook directory; no external downloads, API keys, or Google Drive mounting are required. To execute interactively, open the corresponding notebook from its directory in Jupyter or Colab (with its `data/` folder available locally). To regenerate paper figures from the included analysis outputs without refitting, run `python reproduce.py --figures-only`.

Main results are in CSVs:
- `part_a/report_summary_4pct_unscaled.csv`: fit coefficients, statistical and calibration systematic errors, reduced chi-square and descriptive R².
- `tem/results/TEM00_fit_summary.csv`, `TEM_all_fit_summary.csv`, `TEM_mode_coefficients.csv`, `TEM_offset_sensitivity.csv`: fitted widths, nominal and mixture fits, and sensitivity checks.
- `q_switching/results/Q_pulse_width.csv`, `Q_repetition_final.csv`, `Q_model_fit.csv`: pulse width, pulse repetition rates and effective-threshold model.

## Figure mapping

| Report subject | PDF in `figures/` |
|---|---|
| Optical setup | `setup_schematic.pdf` |
| Diode power / current | `adi_diode.pdf` |
| CW output / pump power | `adi_cw_pump.pdf` |
| CW output / temperature | `adi_temperature.pdf` |
| TEM measured profiles, pure and mixture fits | `TEM_profiles_compact.pdf` |
| TEM fitted signal fractions | `TEM_weights_low_orders.pdf` |
| Q-switch pulse FWHM | `Q_pulse_FWHM.pdf` |
| Q-switch frequency / relative pump | `Q_repetition_vs_power.pdf` |
| Q-switch frequency / nominal pumping-rate density | `Q_repetition_vs_B_compact.pdf` |
| Supplementary direct CW current fit | `adi_cw_current.pdf` |
| Supplementary camera frames and fundamental fit | `TEM_camera_frames.pdf`, `TEM00_gaussian_fit.pdf` |
| Supplementary Q pump readings and two timing/FFT checks | `Q_pump_calibration.pdf`, `Q_205_diagnostic.pdf` |

## Interpretation and limitations
- CW power calibration uses a fixed geometric angle; only statistical uncertainty is used in the ODR fits. The calibration systematic component is propagated separately. Absolute converted powers and the optical slope efficiency are conditional.
- TEM normalized coefficients are fitted integrated-signal fractions, not independently verified modal purities. The highest orders have truncated support and physically implausible free offsets.
- Q-switch repetition rates use arrival-time cycle numbering; the 2.05 A record has inferred undetected cycles. The FFT checks the same waveform. The 1.6 W reference power and model parameters are assumptions, not independent measurements. Only one nanosecond-resolution pulse is available.
- Exploratory diagnostic plots and parameter-sensitivity outputs are retained for transparency, not all included in the report.

## Main references
T. Y. Fan and R. L. Byer, IEEE J. Quantum Electron. **24**, 895 (1988); H. Kogelnik and T. Li, Appl. Opt. **5**, 1550 (1966); B. E. A. Saleh and M. C. Teich, *Fundamentals of Photonics*, 2nd ed. (2007); X. Zhang et al., IEEE J. Quantum Electron. **33**, 2286 (1997).
