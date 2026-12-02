# 00 — Pre-Registered Research Protocol

- **Project Title:** [Insert Manuscript Title]
- **Target Venue / Format:** [e.g., NeurIPS / ICML / IEEE Transactions / Nature Methods / Working Paper]
- **Protocol Status:** `DRAFT` *(Change to `LOCKED` after human review and git commit)*
- **Date / Baseline Commit SHA:** [YYYY-MM-DD / SHA]

---

## 1. Primary Research Question
> [State the exact, falsifiable research question.]

## 2. Hypotheses & Falsification Criteria
- **Null Hypothesis ($H_0$):** [Baseline expectation; what outcome falsifies the thesis.]
- **Alternative Hypothesis ($H_1$):** [Specific, measurable outcome expected.]
- **Decision / Falsification Rule:** [Exact statistical threshold, effect size floor, or logical condition required to reject $H_0$.]

## 3. Experimental Design & Metrics
- **Datasets / Code Targets:** [Exact paths, versions, splits, and sample sizes $N$]
- **Baselines & Ablations:** [Exact competing methods or control conditions]
- **Primary Evaluation Metrics:** [Mathematical definitions, uncertainty estimators (95% CI / bootstrap), and multiple-testing corrections]

## 4. Confounding Variables & Threats to Validity
| Threat / Confounder | Type | Mitigation / Control Strategy |
| :--- | :--- | :--- |
| [e.g., Data leakage across splits] | Internal | [Strict group-wise split enforced in `scripts/prepare_data.py`] |
| [e.g., Hyperparameter tuning bias] | Construct | [Identical tuning budget across all baselines] |

## 5. Related Work Positioning
*(Populated during `/curate-lit` — contrast our design against verified entries in `paper/references.bib`)*

## 6. Open Ambiguities & Human Rulings
- *[Log any discovered ambiguities here before running experiments.]*
