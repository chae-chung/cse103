# HW10 (Extra Credit) — Distinguishing light and heavy tails

CSE 103 · Fall 2026 · Programming assignment (Gradescope)

**Release:** Wed Nov 25, 2026 (when HW9 is due)  
**Due:** Wed Dec 2, 2026, 11:59pm (one week after HW9)  
**Points:** **36** (same max as one regular homework)  
**Submission:** **Gradescope only** — do **not** submit on PrairieLearn.

This assignment is **optional extra credit**. Skipping it does not hurt your
homework average. Points you earn are added on top and do **not** enter the
“drop lowest homework” pool for HW1–HW9.

---

## Learning goal

You have five unlabeled real-valued datasets. Some come from a **light-tailed**
distribution (e.g. Normal, Exponential, Uniform). Some come from a **Pareto /
power-law** (heavy-tailed) distribution.

For each dataset you will:

1. Decide whether it is **light** or **heavy**.
2. Estimate parameters:
   - **Light:** sample **mean** and **standard deviation** (optionally guess the family).
   - **Heavy:** estimate the Pareto exponent \(\alpha\) (and state any \(x_{\min}\) / tail window you used).
3. Give **evidence**:
   - **Light** → a **histogram**.
   - **Heavy** → a **log-log plot** of the empirical CCDF (survival function),
     ideally with a fitted line of slope \(-\hat\alpha\).

This connects to lecture Ch.10: light tails look fine on a histogram; Pareto
tails show up as an approximately straight line on a log-log CCDF.

### Example plots (read these before you start)

The figure below uses **synthetic demos** (not your five datasets). Top row:
histograms with **mean** (solid) and **mean ± std** (dashed). Bottom row:
empirical **CCDFs on log-log axes**, with a slope reference line.

![Example: Normal vs Pareto on histogram and log-log CCDF](examples/example_plots.png)

What to notice:

- **Normal (light):** the histogram is concentrated; mean/std are meaningful.
  On log-log, the CCDF **bends down** (decays faster than any power law)—a
  straight slope only fits a small piece of the far tip, not the whole curve.
- **Pareto (heavy):** the histogram has a long right spike (we clipped the
  horizontal axis for readability); sample std is large. On log-log, the CCDF
  is close to a **straight line** with slope \(-\alpha\).

Use the **same two plot types** on each assignment dataset, then choose which
one is the convincing piece of evidence for your classification.

---

## Academic integrity — no LLMs

You must **write the program and report yourself**, without the aid of an LLM
(ChatGPT, Copilot, Claude, Gemini, Cursor agent, etc.) for code, plots, or
prose. Discussion with classmates about ideas is fine; sharing code is not.

Include the signed honor statement from `templates/report_template.md` in your report.

---

## What you are given

```
heavy_light_tails/
  README.md                 ← this handout
  examples/example_plots.png  ← sample histogram + log-log figures
  data/
    dataset_1.txt … dataset_5.txt   ← one number per line
  templates/
    analyze.py              ← stub only
    results.schema.json     ← example results.json shape
    report_template.md
```

Each `dataset_k.txt` has about \(10^4\) i.i.d. samples.

---

## Suggested diagnostic workflow

```
load data → plot histogram
         → plot empirical CCDF on log-log axes
         → if log-log CCDF is roughly linear for large x → heavy (fit α)
         → otherwise → light (report mean & std)
```

Useful reminders:

- Empirical CCDF: \(\widehat{\bar F}(x) = \#\{X_i > x\}/n\). Prefer this over a
  PDF histogram when judging the **tail** on log-log axes.
- For Pareto-like data, \(\log \widehat{\bar F}(x)\) vs \(\log x\) is roughly
  linear with slope \(-\alpha\) in the tail. Fit only over a **tail window**
  (ignore the body); report the window.
- For light tails, sample mean and std are ordinary summaries. For heavy tails,
  sample mean/std can be unstable — that instability is itself a clue.
- Do **not** rely on a black-box library function that “detects Pareto.” Your
  code should make the plots and estimates transparent.

Recommended tools: Python with `numpy` and `matplotlib`. Other languages are
fine if your plots and numbers are clear.

---

## Required autograder output: `results.json`

Your code must write a file **`results.json`** (top level of the submission)
with one object per dataset. Example shape — `dataset_k` / `dataset_m` stand
for real keys such as `dataset_2`, and the labels and numbers are made up (see
also `templates/results.schema.json`):

```json
{
  "dataset_k": {
    "tail": "heavy",
    "alpha": 2.0,
    "plot": "plots/dataset_k.png"
  },
  "dataset_m": {
    "tail": "light",
    "mean": 10.0,
    "std": 3.0,
    "plot": "plots/dataset_m.png"
  }
}
```

Rules:

- Keys must be exactly `dataset_1` … `dataset_5` (one per dataset).
- `"tail"` is exactly `"light"` or `"heavy"`.
- Light → include `"mean"` and `"std"` (sample estimates).
- Heavy → include `"alpha"` (Pareto exponent estimate).
- `"plot"` is optional; include the path to your figure, e.g. `plots/dataset_1.png`.

Tolerances used by the autograder: mean/std within **15%** of the reference;
\(\alpha\) within **±0.3**.

**When you see your score:** before the due date Gradescope shows only a
0-point **format check** of `results.json` plus the plot-file and code checks.
Classification and parameter results (and your total) appear **after the due
date**, so make sure the format check passes before you stop.

Common errors on Gradescope:

- **"Missing results.json"** — the file must be named exactly `results.json` and sit at the top level of your upload.
- **"not valid JSON"** — check for missing commas, unmatched braces, or single quotes (JSON requires double quotes).
- **"no entry named 'dataset_k'"** — use exactly `dataset_1` … `dataset_5` as keys.

---

## What to submit on Gradescope

Upload a zip (or multiple files) containing:

1. **`results.json`** (required for autograding).
2. **Plot images** under `plots/` (e.g. `plots/dataset_1.png` …).
3. **Your code** (e.g. completed `analyze.py`).
4. A **PDF report** (use `templates/report_template.md`) with honor statement
   and short justifications — staff add **2 manual points** for the honor
   statement after the autograder runs.

Do **not** submit via PrairieLearn.

---

## Grading (36 points total)

| Component | Points | How |
|-----------|--------|-----|
| Correct light vs heavy (×5) | 14 | Autograded |
| Parameter accuracy | 9 | Autograded |
| Evidence plot files present (×5) | 9 | Autograded (file exists; staff may spot-check quality) |
| Analysis code present | 2 | Autograded |
| Honor statement in PDF | 2 | Manual |

Partial credit: wrong classification → no parameter points for that dataset.

---

## Files staff will not give you

Ground-truth labels and parameters live only in the instructor folder and are
not part of the student handout.
