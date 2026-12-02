# Publishable Multi-Agent Research Pipeline (Claude Code + Gemini CLI + LaTeX)

An end-to-end, reproducible research architecture that enforces **pre-registration**, **verified BibTeX curation**, **deterministic artifact generation**, **dual-agent adversarial auditing (Claude + Gemini)**, and **automated IMRaD LaTeX compilation**.

## Architecture Overview

```text
claude-research-template-v3/
├── CLAUDE.md                        # Epistemic & publication rules for Claude Code
├── GEMINI.md                        # Reviewer #2 cross-model audit rules for Gemini CLI
├── init-research.sh                 # One-command bootstrapper for any repository
├── run-pipeline.sh                  # End-to-end verification, Gemini audit & PDF compiler
├── .claude/
│   ├── settings.json                # Guardrails + automatic Bash command audit log
│   └── commands/
│       ├── lock-protocol.md         # /lock-protocol    — Phase 1: Pre-register hypotheses & controls
│       ├── curate-lit.md            # /curate-lit       — Phase 2: Verify primary sources & references.bib
│       ├── log-evidence.md          # /log-evidence     — Phase 3: Deterministic scripts, tables & figures
│       ├── red-team.md              # /red-team         — Phase 4: Fresh-context internal falsification
│       ├── draft-paper.md           # /draft-paper      — Phase 5: Structured IMRaD LaTeX assembly
│       └── audit-citations.md       # /audit-citations  — Phase 6: Automated provenance verification
├── docs/
│   ├── 00-protocol.md               # Locked research protocol & falsification rules
│   ├── 01-evidence-log.md           # Append-only empirical ledger (EV-XXX)
│   ├── 02-falsification.md          # Internal red-team adjudication log
│   └── 03-cross-model-audit.md      # Independent Gemini CLI peer review report
├── scripts/
│   ├── reproduce_all.py             # Single-command experimental pipeline runner
│   └── verify_manuscript.py         # Automated BibTeX, artifact & EV-XXX provenance checker
├── artifacts/
│   ├── literature_cache.json        # Verified primary citation metadata & abstract snippets
│   ├── tables/                      # Programmatically generated .tex tables
│   ├── figures/                     # Programmatically generated 300-DPI / vector figures
│   └── command-history.log          # Immutable UTC Bash execution trail
└── paper/
    ├── main.tex                     # Master LaTeX manuscript
    ├── references.bib               # Verified BibTeX bibliography
    └── sections/                    # Modular IMRaD sections (01-abstract.tex .. 07-conclusion.tex)
```

## 6-Phase Publication Workflow

1. **Bootstrap:** `bash init-research.sh /path/to/project`
2. **Phase 1 — Lock Protocol:** Enter Plan Mode (`Shift + Tab` twice) in `claude` and run `/lock-protocol <RQ>`. Review `docs/00-protocol.md` and `git commit` before running experiments.
3. **Phase 2 — Curate Literature:** Run `/curate-lit <domain>` to verify DOIs/arXiv IDs into `artifacts/literature_cache.json` and `paper/references.bib`.
4. **Phase 3 — Execute & Log Results:** Run `/log-evidence <experiment>` to generate raw JSONs, `.tex` tables (`artifacts/tables/`), vector figures (`artifacts/figures/`), and `EV-XXX` entries in `docs/01-evidence-log.md`.
5. **Phase 4 — Internal Red-Team:** Run `/clear` then `/red-team` to attack scripts, check for leakage/p-hacking, and adjudicate `EV-XXX` claims in `docs/02-falsification.md`.
6. **Phase 5 — Draft Structured Paper:** Run `/draft-paper` to assemble `paper/sections/*.tex` with inline `% [EV-XXX]` provenance tags and `\cite{}` keys.
7. **Phase 6 — Cross-Model Audit & PDF Build:** Run `bash run-pipeline.sh` to re-run all scripts, verify zero broken citations/numbers, trigger Gemini CLI's independent review (`docs/03-cross-model-audit.md`), and compile `paper/main.pdf`.
