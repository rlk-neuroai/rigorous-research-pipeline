# 01 — Empirical Evidence Ledger

> **Rule:** Append-only ledger. Every entry must map to deterministic outputs in `artifacts/` (`*.json`, `tables/*.tex`, `figures/*.pdf`). Status begins as `PROVISIONAL` and is adjudicated during `/red-team`.

---

## Entry Schema

### [EV-001] <Concise Empirical Finding>
- **Status:** `PROVISIONAL`
- **Timestamp:** YYYY-MM-DDTHH:MM:SSZ
- **Claim / Observation:** [Exact quantitative statement with effect size, uncertainty, and $N$.]
- **Artifact Pointers:**
  - Raw Data: `artifacts/exp_01_results.json`
  - Table: `artifacts/tables/tab_01_main.tex`
  - Figure: `artifacts/figures/fig_01_comparison.pdf`
- **Reproduction Command:**
  ```bash
  python3 scripts/exp_01_main.py --seed 42 --out artifacts/exp_01_results.json
  ```
- **Caveats / Edge Cases:** [Boundary conditions or assumptions.]

---

## Logged Evidence
*(Append new entries below this line)*
