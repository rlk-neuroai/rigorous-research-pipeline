# Web-First Setup Guide (`claude.ai/code` & Claude Projects)

You can initiate and run this entire publishable research pipeline directly from your browser without touching a local terminal.

---

## Path A: Full Agentic Pipeline via `claude.ai/code` (Recommended)

`claude.ai/code` clones a GitHub repository into an isolated Anthropic-managed cloud VM, runs Python/LaTeX/Bash scripts, and pushes branches back to GitHub for review.

### Step 1: Turn This Folder Into a GitHub Template Repository
1. Create a new repository on GitHub (e.g., `rigorous-research-template`) and push the contents of this archive to `main`.
2. In GitHub: go to **Settings → General** and check **Template repository**.
3. For every new research project, click **Use this template → Create a new repository** right in your browser.

### Step 2: Connect `claude.ai/code`
1. Open `https://claude.ai/code` in your browser and connect your GitHub account (install the Claude GitHub App on your account/org so it can access your private research repos).
2. Select your newly created repository and branch (`main`) from the repository selector at the bottom of the prompt box.
3. Optional Cloud Environment setup: If your project needs extra Python packages (`scipy`, `matplotlib`, `pandas`, `statsmodels`) or `texlive`, add a setup command in your cloud environment settings (e.g., `pip install numpy pandas scipy matplotlib statsmodels`).

### Step 3: Execute the 6-Phase Workflow in the Browser
- **Phase 1 — Pre-Registration (Select `Plan` permission mode in the web dropdown):**
  > `Run /lock-protocol: [State your Research Question, dataset/repo target, and hypotheses]`
  Review the generated `docs/00-protocol.md` diff in the web UI, approve it, and merge/commit it to `main` so your protocol is locked.
- **Phase 2 — Verified Literature & BibTeX (Switch to `Auto` or `Accept edits` mode):**
  > `Run /curate-lit: [Your research domain and key topics]`
- **Phase 3 — Experiments, Tables & Figures:**
  > `Run /log-evidence: [Specific experiment or analysis to execute]`
  Claude Code on the web will write scripts in `scripts/`, execute them on the cloud VM, generate `.tex` tables and `.png`/`.pdf` figures in `artifacts/`, log `EV-XXX` in `docs/01-evidence-log.md`, and push a branch.
- **Phase 4 — Internal Red-Team (Start a NEW web session on that branch):**
  Start a fresh session on the same repository/branch (equivalent to `/clear`) and run:
  > `Run /red-team`
- **Phase 5 — Draft Structured Paper:**
  > `Run /draft-paper`
- **Phase 6 — Provenance Check & Cross-Model Audit:**
  > `Run /audit-citations`
  GitHub Actions (`.github/workflows/research-audit.yml`) automatically runs `scripts/verify_manuscript.py` on every push/PR to block broken citations or unverified `PROVISIONAL` claims.

*(Optional)* If you ever want to pull the cloud branch down to your local machine later, click **Open in → Terminal** in `claude.ai/code` or run `claude --teleport`.

---

## Path B: Pure `claude.ai` Chat / Claude Projects Setup (No GitHub Required)

If you want to start strictly inside a standard `claude.ai` Project using Claude's built-in Python code execution sandbox:
1. Enable **Code execution and file creation** in **Settings → Capabilities**.
2. Create a new **Claude Project** in the web sidebar.
3. Paste the contents of `CLAUDE.md` into the Project's **Custom Instructions**.
4. Upload `docs/00-protocol.md`, `docs/01-evidence-log.md`, `docs/02-falsification.md`, `paper/main.tex`, `paper/references.bib`, and `scripts/verify_manuscript.py` into **Project Knowledge**.
5. Start your first chat in the Project with:
   > `Phase 1 (Plan Mode): Draft docs/00-protocol.md for the following research question: [Insert RQ]. Do not run analysis code until I approve the protocol.`
