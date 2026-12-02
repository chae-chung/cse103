#!/usr/bin/env python3
"""
HW10 (Extra Credit) — starter stub.

For each dataset:
  - classify light vs heavy
  - estimate parameters
  - save an evidence plot
  - write results.json for the Gradescope autograder

You must write the analysis yourself (no LLM-generated code).

REQUIRED OUTPUT: results.json at the top level of your submission, e.g.

    {
      "dataset_k": {"tail": "heavy", "alpha": 2.0, "plot": "plots/dataset_k.png"},
      "dataset_m": {"tail": "light", "mean": 10.0, "std": 3.0, "plot": "plots/dataset_m.png"}
    }

  - keys: dataset_1 ... dataset_5 (exactly); dataset_k / dataset_m above
    are placeholders, and the values are made up
  - "tail": exactly "light" or "heavy"
  - light -> "mean" and "std";  heavy -> "alpha"
  - "plot" optional (path to your figure)
See README section "Required autograder output: results.json".
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Optional: import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
PLOT_DIR = ROOT / "plots"
OUT_JSON = ROOT / "results.json"


def load_dataset(path: Path) -> np.ndarray:
    return np.loadtxt(path)

# create emp ccdf
def create_ccdf(x: np.ndarray) -> np.ndarray:
    return x

# find pareto alpha
def get_alpha(x: np.ndarray) -> float:
    return 1

# plot histogram & loglog
def plot(name: str, x: np.ndarray) -> str:
    fig, axs = plt.subplots()
    # create histogram
        # plot means
        # plot +- 1 stddev lines
    # create loglog
        # create empirical CCDF tail F(X), F_X(t) = P(X>t) = 1 - P(X<t)
        # if log log is linear, add best fit line
        # else calculate tail only, add best fit line for tail


    PLOT_DIR.mkdir(parents=True, exist_ok=True)
    rel = f"plots/{name}.png"
    fig.savefig(ROOT / rel, dpi=120)
    plt.close(fig)
    plt.close(fig)
    return rel

# classify tail as light or heavy, return 0 as light, 1 as heavy
def classify_tail(name: str, x: np.ndarray) -> int:
    return 1 # heavy
    return 0 # light

# helper function, writes
def format_to_result(name: str, x: np.ndarray, tail_class: int, plot_name: str) -> dict:
    if tail_class == 1:
        # heavy
        return {
            "tail" : "heavy",
            "alpha": round(get_alpha(x), 4),
            "plot" : plot_name
        }

    # light
    return {
        "tail" : "light",
        "mean" : round(float(np.mean(x)), 4),
        "std" : round(float(np.std(x)), 4),
        "plot" : plot_name
    }


def analyze_one(name: str, x: np.ndarray) -> dict:
    """TODO: classify, estimate parameters, save a figure, return a results entry.
    Return a dict like:
      light: {"tail": "light", "mean": ..., "std": ..., "plot": "plots/....png"}
      heavy: {"tail": "heavy", "alpha": ..., "plot": "plots/....png"}
    """

    print(f"=== {name} ===  n = {len(x)}")
    # TODO: histogram and/or empirical CCDF on log-log axes
    # TODO: save plot under plots/{name}.png
    plot_name = plot(name, x)

    # TODO: decide light vs heavy
    # TODO: report mean & std (light) or alpha (heavy)
    return format_to_result(name, x, classify_tail(name, x), plot_name)


def main() -> None:
    files = sorted(DATA_DIR.glob("dataset_*.txt"))
    if not files:
        raise SystemExit(f"No dataset_*.txt found in {DATA_DIR}")

    PLOT_DIR.mkdir(parents=True, exist_ok=True)
    results = {}
    for path in files:
        name = path.stem  # dataset_1
        x = load_dataset(path)
        results[name] = analyze_one(name, x)

    OUT_JSON.write_text(json.dumps(results, indent=2) + "\n")
    print(f"Wrote {OUT_JSON}")


if __name__ == "__main__":
    main()
