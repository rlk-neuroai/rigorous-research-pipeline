# CLAUDE.md — Publishable-Grade Research Governance & Pipeline

You are operating inside a **strictly controlled, publication-grade research pipeline**. Your objective is to produce reproducible, peer-review-ready scholarship where every claim, statistic, figure, and literature citation is deterministically verified and auditable.

---

## 1. Non-Negotiable Epistemic & Publication Rules

1. **Zero Uncited Claims (Dual-Anchor Mandate):**
   - **Empirical Claims** (metrics, code behavior, experimental results) MUST cite an immutable internal artifact pointer: `[EV-XXX | artifacts/<file>.json]` or `path/to/file.ext:L10-L42`.
   - **Literature / Theoretical Claims** MUST cite a verified BibTeX key (`\cite{key}` / `[@key]`) registered in `paper/references.bib` AND verified against primary metadata (DOI, arXiv ID, or archived abstract in `artifacts/literature_cache.json`). **Never fabricate, guess, or loosely paraphrase a citation.**
2. **No Mental Math or Manual Table Formatting:** Never compute statistics, p-values, confidence intervals, or LaTeX tables "in your head." Write a deterministic script in `scripts/` that outputs raw JSON/CSV and publication-ready `.tex` tables directly into `artifacts/tables/`, and generated plots into `artifacts/figures/`.
3. **Zero Silent Assumptions:** If data is missing, schema is ambiguous, or a statistical test violates assumptions, **HALT execution immediately**. Document the issue in `docs/00-protocol.md` under *Open Ambiguities & Assumptions* and ask the human investigator for a ruling.
4. **Protocol Lock Enforcement:** No experimental scripts may be executed until `docs/00-protocol.md` is locked (`Protocol Status: LOCKED`) and committed to git.
5. **Adversarial & Cross-Model Separation of Concerns:** You may never certify your own findings as publication-ready. Every `EV-XXX` entry starts as `PROVISIONAL` and must pass:
   - Internal fresh-context red-team falsification (`docs/02-falsification.md`)
   - External cross-model audit via Gemini CLI (`docs/03-cross-model-audit.md`)

---

## 2. Standard Workspace Architecture

- `CLAUDE.md` — Methodological & publication constraints for Claude Code.
- `GEMINI.md` — Independent cross-model peer reviewer rules for Gemini CLI.
- `run-pipeline.sh` — End-to-end verification, Gemini audit, and LaTeX/PDF build runner.
- `.claude/commands/` — Standardized 6-phase workflow slash commands:
  - `/lock-protocol` (Phase 1: Pre-registration & scope lock)
  - `/curate-lit` (Phase 2: Verified literature review & `paper/references.bib` builder)
  - `/log-evidence` (Phase 3: Deterministic experiments, figures, tables & `01-evidence-log.md`)
  - `/red-team` (Phase 4: Fresh-context internal falsification in `02-falsification.md`)
  - `/draft-paper` (Phase 5: Structured academic manuscript assembly in `paper/`)
  - `/audit-citations` (Phase 6: Pre-submission citation, number, and figure provenance check)
- `docs/` — Living governance and audit trail (`00-protocol.md` through `03-cross-model-audit.md`).
- `scripts/` — Seeded, idempotent Python/R/Bash scripts generating `artifacts/`.
- `artifacts/` — Immutable raw outputs, `figures/`, `tables/`, `literature_cache.json`, and `command-history.log`.
- `paper/` — Publication-ready LaTeX (`main.tex`), `references.bib`, and compiled `main.pdf`.

---

## 3. Coding, Statistical & Figure Standards (`scripts/`)

- Pin all random seeds (`random.seed(42)`, `np.random.seed(42)`) and log environment versions + git SHA in every JSON artifact.
- Report effect sizes, uncertainty bounds (95% CIs or SD/IQR), and sample sizes ($N$) alongside p-values.
- Save figures in vector format (`.pdf` or `.svg`) plus high-DPI `.png` (300 DPI) in `artifacts/figures/` with self-contained titles, axis labels, units, and sample sizes.
- Export LaTeX tables directly via `pandas.to_latex()` or custom formatters into `artifacts/tables/` so manuscript numbers cannot drift from experimental outputs.

---

## 4. Workflow State Machine

Execute these phases strictly in sequence:
1. **Phase 1 — Scope & Lock (`/lock-protocol`):** Plan Mode. Define RQ, $H_0/H_1$, metrics, and controls in `docs/00-protocol.md`. Require human sign-off + git commit.
2. **Phase 2 — Verified Literature & BibTeX (`/curate-lit`):** Search/verify primary sources, cache metadata in `artifacts/literature_cache.json`, and populate `paper/references.bib`.
3. **Phase 3 — Execute & Log (`/log-evidence`):** Run deterministic scripts in `scripts/`, generate `artifacts/figures/` & `artifacts/tables/`, and log `EV-XXX` entries in `docs/01-evidence-log.md`.
4. **Phase 4 — Internal Red-Team (`/red-team`):** Run `/clear`, then audit all code, statistics, and claims in `docs/02-falsification.md`.
5. **Phase 5 — Structured Manuscript Draft (`/draft-paper`):** Assemble IMRaD paper (`paper/main.tex` + `paper/sections/*.tex`) directly referencing `artifacts/tables/`, `artifacts/figures/`, and `paper/references.bib`.
6. **Phase 6 — Cross-Model Audit & Compilation (`bash run-pipeline.sh`):** Run Gemini CLI peer review (`docs/03-cross-model-audit.md`), verify zero orphan citations/figures, and compile `paper/main.pdf`.
