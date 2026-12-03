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

from scipy.stats import pareto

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


# create empirical ccdf
def create_ccdf(x: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    sorted_x = np.sort(x)
    n = len(sorted_x)
    f = (n - np.arange(1, n + 1)) / n
    return sorted_x, f

# find pareto alpha with a = log(F)/-log(x)
def get_alpha(x: np.ndarray, f:np.ndarray) -> float:
    a, intercept = np.polyfit(np.log(x), np.log(f), 1)
    a = float(-a)
    return a

# plot histogram & loglog
def plot(name: str, x: np.ndarray, desc: dict) -> str:
    # TODO: histogram and/or empirical CCDF on log-log axes
    fig = plt.figure(figsize=(11, 4.5))
    axs = fig.subplots(1, 2)

    # create empirical CCDF tail F(X), F_X(t) = P(X>t) = 1 - P(X<t)
    sorted_x, f = create_ccdf(x)
    mask = f > 0
    # create loglog
    axs[1].loglog(sorted_x[mask], f[mask], color="red", markersize=2, marker='o', linestyle="none",
                  label="empirical ccdf")
    axs[1].grid(True, which="both")
    axs[1].set_title(f"{name}: log-log CCDF")
    axs[1].set_xlabel("x")
    axs[1].set_ylabel("empirical CCDF F(X)")
    # calculation coefficient of correlation
    coef = abs(np.corrcoef(np.log(sorted_x[mask]), np.log(f[mask]))[0, 1])
    # if log log is linear, add best fit line
    if coef >= 0.99:
        # heavy
        desc["tail"] = 1
        desc["alpha"] = get_alpha(sorted_x[mask], f[mask])
    # TODO: else calculate tail only, add best fit line for tail
    else:
        desc["tail"] = 0

    axs[1].legend(fontsize=8)

    # create histogram
    axs[0].hist(x, bins=60, density=True, color="blue", alpha=0.7)
    # limit heavy tails to not include the heavy left skew
    if desc["tail"] == 1:
        axs[0].set_xlim(np.percentile(x, [1,99]))
    # plot means
    axs[0].axvline(desc["mean"], color="k", lw=2, label=f"mean = {desc["mean"]:.3g}")
    axs[0].set_title(f"{name}: histogram")
    axs[0].set_xlabel("x")
    axs[0].set_ylabel("density")
    # plot +- 1 stddev lines
    axs[0].axvline(desc["mean"] - desc["std"], color="gray", ls="--", label=f"mean ± std (std={desc["std"]:.3g})")
    axs[0].axvline(desc["mean"] + desc["std"], color="gray", ls="--")

    axs[0].legend(fontsize=8)

    PLOT_DIR.mkdir(parents=True, exist_ok=True)
    rel = f"plots/{name}.png"
    fig.tight_layout()
    fig.savefig(ROOT / rel, dpi=120)
    plt.close(fig)
    return rel


# helper function, writes
def format_to_result(name: str, x: np.ndarray, desc: dict, plot_name: str) -> dict:
    # TODO: decide light vs heavy
    if desc["tail"] == 1:
        # heavy
        return {
            "tail": "heavy",
            "alpha": round(desc["alpha"], 4),
            "plot": plot_name
        }

    # light
    return {
        "tail": "light",
        "mean": round(desc["mean"], 4),
        "std": round(desc["std"], 4),
        "plot": plot_name
    }


def analyze_one(name: str, x: np.ndarray) -> dict:
    """TODO: classify, estimate parameters, save a figure, return a results entry.
    Return a dict like:
      light: {"tail": "light", "mean": ..., "std": ..., "plot": "plots/....png"}
      heavy: {"tail": "heavy", "alpha": ..., "plot": "plots/....png"}
    """

    print(f"=== {name} ===  n = {len(x)}")
    desc = {
        "mean": np.mean(x),
        "std": np.std(x),
        "min": np.min(x)
    }
    plot_name = plot(name, x, desc)

    return format_to_result(name, x, desc, plot_name)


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
