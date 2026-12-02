---
name: rigorous-research-pipeline
description: Enforce a reproducible, falsification-driven 6-phase research pipeline across Claude Code, Gemini CLI, and GitHub. Use when starting a research project, pre-registering hypotheses, curating verified BibTeX citations, running deterministic experiments, red-teaming findings, drafting an IMRAD LaTeX manuscript, or running a cross-model peer audit.
---
# Rigorous Research Pipeline

Turn an AI coding assistant into a reproducible, auditable, falsification-driven research engine that produces publishable IMRAD manuscripts with verified provenance. Research state lives on disk in structured Markdown, seeded scripts, and raw artifacts so any agent (Claude Code, Gemini CLI, or GitHub Actions) can inspect or audit it independently.

## When to Use

- Starting a new empirical, computational, or codebase research investigation.
- Pre-registering hypotheses, metrics, and confounding controls before running code.
- Curating verified primary literature into BibTeX without fabricated citations.
- Running deterministic experiments that auto-generate tables and vector figures.
- Performing an internal red-team audit or an external cross-model peer review.
- Assembling and verifying a publishable LaTeX manuscript with CI guardrails.

## Core Epistemic Rules

- **No uncited claims:** Every empirical claim must point to a specific file path and line number, git commit SHA, DOI/URL, or raw output in `artifacts/`.
- **No mental math:** Never compute metrics or parse data in chat. Write a standalone, seeded script in `scripts/`, execute it, save raw outputs to `artifacts/`, and read from that artifact.
- **Zero silent assumptions:** If data is missing, noisy, or ambiguous, halt execution and log the ambiguity in `docs/00-protocol.md` for human resolution rather than guessing.
- **Separation of concerns:** Never validate findings in the same context window that generated them. Always clear context or invoke a separate model family for auditing.

## 6-Phase Workflow

### Phase 1: Pre-Register and Lock Protocol

Enter plan or read-only mode before running any code. Draft `docs/00-protocol.md` defining:

- Primary research question, null hypothesis ($H_0$), and alternative hypothesis ($H_1$).
- Exact evaluation metrics, statistical tests, and significance thresholds.
- Datasets, baselines, confounding variables, and explicit out-of-scope boundaries.

Require human review and a git commit (`chore: lock research protocol`) before moving to Phase 2.

### Phase 2: Curate Verified Literature

Verify every primary source (DOI, arXiv ID, authors, year, and exact abstract snippet) into `artifacts/literature_cache.json` before adding its BibTeX key to `paper/references.bib`. Never cite a paper that is not cached and verified.

### Phase 3: Deterministic Execution and Evidence Logging

Write modular, seeded scripts (`seed=42`) in `scripts/` and register them in `scripts/reproduce_all.py`. Have scripts output:

- Raw JSON metrics (including git SHA, seed, effect sizes, and confidence intervals) to `artifacts/`.
- Auto-generated LaTeX tables to `artifacts/tables/`.
- High-resolution or vector figures to `artifacts/figures/`.

Log each finding as an append-only `EV-XXX` entry in `docs/01-evidence-log.md` with its exact source pointer, reproduction command, and caveats.

### Phase 4: Fresh-Context Internal Red-Team

Wipe context (`/clear` in CLI or open a new session on the same branch) to eliminate confirmation bias. Adopt a hostile reviewer persona inspecting only `docs/00-protocol.md`, `docs/01-evidence-log.md`, `scripts/`, and `artifacts/`:

- Audit every script line-by-line for logic bugs, data leakage, sampling bias, or p-hacking.
- Cross-check logged numbers against raw files in `artifacts/`.
- Run ablation or counter-example stress tests.
- Adjudicate every `EV-XXX` entry in `docs/02-falsification.md` as `VERIFIED`, `QUALIFIED`, or `REFUTED`.

### Phase 5: Structured IMRAD Manuscript Assembly

Assemble modular LaTeX sections (`paper/sections/01-abstract.tex` through `07-conclusion.tex`) included by `paper/main.tex`:

- Include auto-generated tables via `\input{../artifacts/tables/...}` and figures via `\includegraphics{...}` rather than manual transcription.
- Tag every empirical claim with an inline `% [EV-XXX]` provenance comment.
- Restrict positive results to `VERIFIED` claims; document `QUALIFIED` boundary conditions and `REFUTED` hypotheses transparently in Discussion and Limitations.

### Phase 6: Programmatic Verification, Cross-Model Audit, and CI

Run automated verification before human sign-off:

1. Regenerate all artifacts: `python3 scripts/reproduce_all.py`
2. Verify provenance and citations: `python3 scripts/verify_manuscript.py`
3. Run an independent cross-model peer review (e.g., Gemini CLI reading `GEMINI.md` in read-only mode) and write the structured verdict (`PASS`, `CONDITIONAL PASS`, or `FAIL`) to `docs/03-cross-model-audit.md`.
4. Enforce `python3 scripts/verify_manuscript.py` in `.github/workflows/research-audit.yml` on every push and pull request.
