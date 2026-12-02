#!/usr/bin/env bash
set -euo pipefail

# Phase 6: Full Verification, External Gemini CLI Audit & LaTeX Compilation
TIMESTAMP="$(date -u +"%Y-%m-%dT%H:%M:%SZ")"
echo "=========================================================="
echo "[$TIMESTAMP] Running Publication Pipeline Verification"
echo "=========================================================="

echo "[1/4] Regenerating deterministic experimental artifacts..."
python3 scripts/reproduce_all.py

echo "[2/4] Verifying manuscript citations, tables, figures & EV pointers..."
python3 scripts/verify_manuscript.py

echo "[3/4] Running independent cross-model peer audit via Gemini CLI..."
if command -v gemini >/dev/null 2>&1; then
  PROMPT="Read GEMINI.md and follow every instruction strictly. Inspect docs/00-protocol.md, docs/01-evidence-log.md, docs/02-falsification.md, artifacts/literature_cache.json, paper/references.bib, paper/main.tex, all files in paper/sections/, scripts/, and artifacts/. Perform a rigorous, hostile journal peer review (Reviewer #2). Verify every statistic against raw artifacts, every citation against references.bib and literature_cache.json, and every script for statistical/logical bugs. Output the complete Markdown review following GEMINI.md (Timestamp: $TIMESTAMP)."
  gemini -p "$PROMPT" > docs/03-cross-model-audit.md
  echo "Cross-model audit written to: docs/03-cross-model-audit.md"
else
  echo "WARNING: 'gemini' CLI not found in PATH. Skipping external cross-model audit."
  echo "Install via: npm install -g @google/gemini-cli"
fi

echo "[4/4] Compiling LaTeX manuscript (paper/main.tex -> paper/main.pdf)..."
if command -v pdflatex >/dev/null 2>&1; then
  (
    cd paper
    pdflatex -interaction=nonstopmode main.tex >/dev/null
    bibtex main >/dev/null || true
    pdflatex -interaction=nonstopmode main.tex >/dev/null
    pdflatex -interaction=nonstopmode main.tex >/dev/null
  )
  echo "Compiled publication PDF: paper/main.pdf"
else
  echo "WARNING: 'pdflatex' not installed. LaTeX source is ready in paper/main.tex."
fi

echo "=========================================================="
echo "Pipeline complete. Review docs/03-cross-model-audit.md & paper/main.pdf."
echo "=========================================================="
