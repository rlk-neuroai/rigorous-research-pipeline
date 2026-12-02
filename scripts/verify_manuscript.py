#!/usr/bin/env python3
"""
Programmatic Provenance & Citation Verifier.
Checks that:
1. Every \cite{key} in paper/**/*.tex exists in paper/references.bib and artifacts/literature_cache.json.
2. Every \input{...} and \includegraphics{...} file in paper/**/*.tex exists on disk.
3. Every % [EV-XXX] pointer in paper/**/*.tex maps to a VERIFIED or QUALIFIED entry in docs/01-evidence-log.md.
"""
import json
import re
import sys
from pathlib import Path


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    paper_dir = repo_root / "paper"
    bib_file = paper_dir / "references.bib"
    lit_cache_file = repo_root / "artifacts" / "literature_cache.json"
    evidence_log_file = repo_root / "docs" / "01-evidence-log.md"

    errors = []
    warnings = []

    # 1. Load BibTeX keys
    bib_text = bib_file.read_text(encoding="utf-8") if bib_file.exists() else ""
    bib_keys = set(re.findall(r"@\w+\s*\{\s*([^,\s]+)\s*,", bib_text))

    # 2. Load literature cache keys
    lit_keys = set()
    if lit_cache_file.exists():
        lit_data = json.loads(lit_cache_file.read_text(encoding="utf-8"))
        lit_keys = set(lit_data.get("entries", {}).keys())

    # 3. Load Evidence Log statuses
    ev_statuses = {}
    if evidence_log_file.exists():
        ev_text = evidence_log_file.read_text(encoding="utf-8")
        blocks = re.split(r"###\s+\[(EV-\d+)\]", ev_text)
        for i in range(1, len(blocks), 2):
            ev_id = blocks[i]
            body = blocks[i + 1]
            m = re.search(r"\*\*Status:\*\*\s*`([A-Z]+)`", body)
            ev_statuses[ev_id] = m.group(1) if m else "UNKNOWN"

    # 4. Scan all .tex files
    tex_files = sorted(paper_dir.rglob("*.tex"))
    cited_keys = set()

    for tex_path in tex_files:
        content = tex_path.read_text(encoding="utf-8")
        rel = tex_path.relative_to(repo_root)

        # Check \cite{...}
        for match in re.finditer(r"\cite[a-zA-Z]*\{([^}]+)\}", content):
            for key in [k.strip() for k in match.group(1).split(",")]:
                cited_keys.add(key)
                if key not in bib_keys:
                    errors.append(f"[{rel}] Missing BibTeX entry for \cite{{{key}}}")
                if key not in lit_keys:
                    errors.append(f"[{rel}] Citation '{key}' not verified in artifacts/literature_cache.json")

        # Check \input{...} and \includegraphics{...}
        for match in re.finditer(r"\(?:input|includegraphics(?:\[[^\]]*\])?)\{([^}]+)\}", content):
            target = match.group(1).strip()
            resolved = (tex_path.parent / target).resolve()
            if not resolved.exists() and not resolved.with_suffix(".tex").exists():
                errors.append(f"[{rel}] Missing included artifact/file: {target}")

        # Check % [EV-XXX] pointers
        for match in re.finditer(r"%\s*\[(EV-\d+)\]", content):
            ev_id = match.group(1)
            status = ev_statuses.get(ev_id)
            if status is None:
                errors.append(f"[{rel}] References unknown evidence ID [{ev_id}]")
            elif status == "PROVISIONAL":
                errors.append(f"[{rel}] References un-audited PROVISIONAL evidence [{ev_id}] — run /red-team first")
            elif status == "REFUTED":
                errors.append(f"[{rel}] References REFUTED evidence [{ev_id}] as a positive finding")

    unused_bib = bib_keys - cited_keys
    for key in sorted(unused_bib):
        warnings.append(f"[paper/references.bib] Unused BibTeX entry: {key}")

    print("=== Manuscript Provenance & Citation Audit ===")
    for w in warnings:
        print(f"WARNING: {w}")
    for e in errors:
        print(f"ERROR:   {e}")

    if errors:
        print(f"
FAILED with {len(errors)} error(s).")
        return 1

    print("
PASSED: All citations, artifacts, and evidence pointers verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
