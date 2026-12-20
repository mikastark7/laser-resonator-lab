"""Run Python code cells in order, in each notebook's own directory."""
from pathlib import Path
import json
import os
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
NOTEBOOKS = [
    ROOT / "part_a" / "LabC_part_A.ipynb",
    ROOT / "tem" / "TEM_analysis_v3.ipynb",
    ROOT / "q_switching" / "Q_switching_analysis_final.ipynb",
]

def run_all():
    env = dict(os.environ, MPLBACKEND="Agg", OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")
    for notebook in NOTEBOOKS:
        print(f"Running {notebook.relative_to(ROOT)}", flush=True)
        subprocess.run([sys.executable, str(Path(__file__).resolve()), "--single", str(notebook)],
                       cwd=notebook.parent, env=env, check=True)

def run_one(path):
    from IPython.display import display
    ns = {"__name__": "__main__", "__file__": str(path), "display": display}
    for i, cell in enumerate(json.loads(path.read_text(encoding="utf-8"))["cells"]):
        if cell["cell_type"] == "code":
            exec(compile("".join(cell["source"]), f"{path.name}:cell{i}", "exec"), ns)

if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--single":
        run_one(Path(sys.argv[2]))
    else:
        run_all()
