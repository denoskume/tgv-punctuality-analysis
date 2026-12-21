"""Rebuild the Nantes study from the archived CSV and field definitions.

Run each Python notebook in a fresh process. Only exported files persist
between steps, so a stale extract cannot hide a missing preparation step.
"""

import json
import os
import shutil
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


class AnalysisTest(unittest.TestCase):
    """Compare a clean run with the tables published in this repository."""

    def test_notebooks(self):
        """Check monthly records, period indicators and all seven chart exports."""
        notebooks = sorted((ROOT / "notebooks").glob("*.ipynb"))
        self.assertEqual(len(notebooks), 5)
        with TemporaryDirectory() as folder:
            work = Path(folder)
            shutil.copytree(ROOT / "data/raw", work / "data/raw")
            cwd = work / "notebooks"
            cwd.mkdir()
            for source in notebooks:
                book = json.loads(source.read_text(encoding="utf-8"))
                cells = ["".join(c["source"]) for c in book["cells"]
                         if c["cell_type"] == "code"]
                print(f"Running {source.name}", flush=True)
                # The notebooks use ordinary Python cells and Jupyter's display helper.
                script = cwd / (source.stem + ".py")
                script.write_text("from IPython.display import display\n" +
                                  "\n\n".join(cells), encoding="utf-8")
                subprocess.run([sys.executable, str(script)], cwd=cwd, check=True,
                               env={**os.environ, "MPLBACKEND": "Agg"}, timeout=180)

            for name, rows in [("data/processed/tgv_cleaned.csv", 18),
                               ("outputs/tables/kpi_summary.csv", 7)]:
                result = pd.read_csv(work / name)
                self.assertEqual(len(result), rows)
                # Float formatting may vary slightly across platforms.
                pd.testing.assert_frame_equal(
                    result, pd.read_csv(ROOT / name), rtol=1e-12, atol=1e-12
                )

            names = {"monthly_traffic_volume", "monthly_arrival_punctuality",
                     "monthly_delay_frequency", "monthly_delay_severity",
                     "monthly_cancellation_rate", "delay_cause_distribution",
                     "critical_month_delay_causes"}
            for name in names:
                figure = work / "outputs/figures" / f"{name}.png"
                self.assertTrue(figure.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"), name)


if __name__ == "__main__":
    unittest.main()
