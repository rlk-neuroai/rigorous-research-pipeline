# 02 — Internal Adversarial Falsification Log

> **Rule:** Populated exclusively during `/red-team` in a clean `/clear` context window. Every flaw, sensitivity test, and counter-example must be recorded transparently.

---

## Adjudication Summary
| Evidence ID | Claim Summary | Verdict | Sensitivity / Vulnerability Note |
| :--- | :--- | :--- | :--- |
| `EV-001` | [Summary] | `VERIFIED` / `QUALIFIED` / `REFUTED` | [Note] |

---

## Detailed Audit Entries

### Audit of [EV-001]
- **Line-by-Line Code & Statistical Audit:** [Findings from inspecting `scripts/...`]
- **Raw Artifact Verification:** [Exact match check against `artifacts/...`]
- **Counter-Example / Ablation Stress Test:**
  ```bash
  python3 scripts/audit_ev001.py
  ```
- **Ruling & Required Manuscript Qualification:** [Exact conditions required in `05-results.tex` and `06-discussion.tex`.]
