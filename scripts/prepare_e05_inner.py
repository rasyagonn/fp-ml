"""Buat prediksi inner-validation E05 dengan menjalankan ulang notebook tim."""

import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

import pandas as pd


ROOT = Path(__file__).resolve().parent.parent
NOTEBOOKS_DIR = ROOT / "notebooks"
DATA_PATH = ROOT / "data" / "data_final.csv"
RESULTS_DIR = ROOT / "results"
NOTEBOOKS = [
    "E01_Baseline_Forecasting.ipynb",
    "E02_Lag_Based_Forecasting.ipynb",
    "E03_Advanced_Feature_Engineering.ipynb",
    "E04_Individual_Model_Optimization.ipynb",
]
KEYS = ["forecast_origin", "target_timestamp", "target_variable", "horizon_minutes"]


def run_notebooks(work_dir, replacements=None):
    """Jalankan cell kode di folder terisolasi, dengan urutan notebook tim."""
    environment = os.environ.copy()
    environment.update(MPLBACKEND="Agg", PYTHONUTF8="1")
    for notebook in NOTEBOOKS:
        cells = json.loads((NOTEBOOKS_DIR / notebook).read_bytes())["cells"]
        source = "\n\n".join("".join(cell["source"]) for cell in cells if cell["cell_type"] == "code")
        # Magic Jupyter ini hanya mengatur cara grafik ditampilkan.
        source = source.replace("%matplotlib inline", "")
        if replacements and not notebook.startswith("E04"):
            for original, replacement in replacements.items():
                if original not in source:
                    raise ValueError(f"Validasi jumlah baris berubah di {notebook}: {original}")
                source = source.replace(original, replacement)

        print(f"Menjalankan {notebook}", flush=True)
        subprocess.run(
            [sys.executable, "-u", "-"], input="from IPython.display import display\n\n" + source,
            text=True, encoding="utf-8", cwd=work_dir, env=environment, check=True,
        )


def prepare_inner_predictions():
    data = pd.read_csv(DATA_PATH)
    assert set(data["split"]) == {"train", "validation"}
    inner_data = data.loc[data["split"].eq("train")].copy()
    origins = pd.to_datetime(inner_data["timestamp"])
    assert origins.is_monotonic_increasing and origins.is_unique
    boundary = int(0.8 * len(inner_data))
    inner_start = origins.iloc[boundary]
    inner_validation = origins.ge(inner_start)
    inner_data.loc[inner_validation, "split"] = "validation"

    # Sisihkan label train yang baru terukur setelah inner-validation dimulai.
    flags = [column for column in inner_data if column.startswith("eligible_")]
    for flag in flags:
        horizon = flag.rsplit("_t", 1)[1]
        target_times = pd.to_datetime(inner_data[f"target_timestamp_t{horizon}"])
        crosses_boundary = ~inner_validation & target_times.ge(inner_start)
        inner_data.loc[crosses_boundary, flag] = False
    pair_count = int(inner_data.loc[inner_validation, flags].to_numpy().sum())
    print(f"Inner-validation mulai {inner_start} · {pair_count:,} pasangan", flush=True)

    # Notebook E01–E03 masih mengecek ukuran development penuh secara eksplisit.
    # Ganti hanya tiga konstanta ukuran pada salinan yang dijalankan.
    replacements = {
        "nrows=20_316": f"nrows={len(inner_data)}",
        "len(train) == 16_731 and len(validation) == 3_585":
            f"len(train) == {boundary} and len(validation) == {len(inner_data) - boundary}",
        "== 31_668 and": f"== {pair_count} and",
    }
    with TemporaryDirectory(prefix="fiscycle_e05_inner_") as folder:
        work_dir = Path(folder)
        (work_dir / "data").mkdir()
        (work_dir / "results").mkdir()
        inner_data.to_csv(work_dir / "data" / "data_final.csv", index=False)
        run_notebooks(work_dir, replacements)

        parts = []
        reference = None
        for number in range(1, 5):
            experiment = f"E{number:02d}"
            predictions = pd.read_csv(work_dir / "results" / f"{experiment}_predictions.csv")
            assert predictions["experiment"].eq(experiment).all()
            assert predictions["split"].eq("validation").all()
            assert len(predictions) == pair_count and not predictions.duplicated(KEYS).any()
            actual = predictions.set_index(KEYS)["actual"].sort_index()
            if reference is None:
                reference = actual
            else:
                pd.testing.assert_series_equal(actual, reference)
            predictions["split"] = "inner_validation"
            parts.append(predictions)

    output = RESULTS_DIR / "E05_inner_predictions.csv"
    output.parent.mkdir(exist_ok=True)
    pd.concat(parts, ignore_index=True).to_csv(output, index=False)
    print(f"Prediksi inner-validation disimpan di {output}")


if __name__ == "__main__":
    prepare_inner_predictions()
