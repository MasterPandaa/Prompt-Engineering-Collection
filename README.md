<div align="center">
  <a href="https://github.com/MasterPandaa/Prompt-Engineering-Collection">
    <img src="assets/hero-banner.png" alt="Prompt-Engineering-Collection — Empirical SAST Evaluation of GPT-5 Generated Python Code" width="100%" />
  </a>

  <br /><br />

  <p><strong>Empirical dataset of 200 GPT-5 generated Python programs across four prompting strategies, evaluated with DeepSource SAST across 7 quality categories.</strong></p>

  <p>
    <a href="#quickstart"><b>Quickstart</b></a> &nbsp;&bull;&nbsp;
    <a href="#key-findings"><b>Key Findings</b></a> &nbsp;&bull;&nbsp;
    <a href="#dataset-matrix"><b>Dataset Matrix</b></a> &nbsp;&bull;&nbsp;
    <a href="#evaluation-pipeline"><b>Pipeline</b></a> &nbsp;&bull;&nbsp;
    <a href="#limitations-and-safety"><b>Limitations &amp; Safety</b></a> &nbsp;&bull;&nbsp;
    <a href="#citation"><b>Citation</b></a> &nbsp;&bull;&nbsp;
    <a href="#contributing"><b>Contributing</b></a>
  </p>

  <p>
    <a href="https://github.com/MasterPandaa/Prompt-Engineering-Collection/actions/workflows/verify-dataset.yml"><img src="https://github.com/MasterPandaa/Prompt-Engineering-Collection/actions/workflows/verify-dataset.yml/badge.svg" alt="CI" /></a>
    <a href="#dataset-matrix"><img src="https://img.shields.io/badge/Dataset-200%20Experiments-0f766e.svg?style=flat-square" alt="Dataset: 200 Experiments" /></a>
    <a href="#key-findings"><img src="https://img.shields.io/badge/SAST%20Issues-6%2C932%20Analyzed-334155.svg?style=flat-square" alt="SAST Issues: 6,932 Analyzed" /></a>
    <a href="https://doi.org/10.32520/stmsi.v15i5.6395"><img src="https://img.shields.io/badge/Journal-SISTEMASI%20(Sinta%203)-1f6feb.svg?style=flat-square" alt="Journal: SISTEMASI (Sinta 3)" /></a>
    <a href="https://doi.org/10.32520/stmsi.v15i5.6395"><img src="https://img.shields.io/badge/DOI-10.32520%2Fstmsi.v15i5.6395-475569.svg?style=flat-square" alt="DOI: 10.32520/stmsi.v15i5.6395" /></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-2ea44f.svg?style=flat-square" alt="License: MIT" /></a>
  </p>
</div>

---

## Overview

**Prompt-Engineering-Collection** archives the exact **200 experiment repositories** (**207 Python files**, **72,612 LOC**) evaluated in the peer-reviewed paper *SAST Implementation for Evaluating LLM-Generated Code Quality using Prompt Engineering* by **Muhammad Luthfi Abdillah** and **Tikaridha Hardiani**, published in **SISTEMASI: Jurnal Sistem Informasi**, Vol. 15, No. 5, pp. 1873–1885 (May 2026), accredited **Sinta 3** ([DOI: 10.32520/stmsi.v15i5.6395](https://doi.org/10.32520/stmsi.v15i5.6395)).

- **Model & Environment:** OpenAI **GPT-5 (High-Reasoning)** accessed via **Windsurf** (September–November 2025) using default platform inference parameters.
- **Experimental Design:** **4 prompting strategies** (`Zero-shot`, `Few-shot`, `Chain-of-Thought`, `Role-based`) &times; **5 standalone Python/Pygame desktop games** (`Pong`, `Snake`, `Pacman`, `Tetris`, `Chess`) &times; **10 iterations** = **200 repositories**.
- **Static Analyzer:** **DeepSource** across **7 non-functional code quality categories**: `Secrets`, `Bug risk`, `Anti-pattern`, `Security`, `Performance`, `Style`, and `Documentation` (**6,932 total issues detected**).

---

## Who Is This For?

| Audience | Primary Use Case | Entry Point |
| :--- | :--- | :--- |
| **AppSec & SAST Researchers** | Replicate DeepSource findings or benchmark alternative scanners (Bandit, Semgrep, SonarQube) across identical LLM-generated Python repos. | [Key Findings](#key-findings) & [Quickstart](#quickstart) |
| **Prompt Engineering Evaluators** | Study how instruction framing alters defect volume, severity trade-offs, and structural anti-patterns under controlled tasks. | [Dataset Matrix](#dataset-matrix) |
| **Software Engineering Educators** | Demonstrate real static-analysis auditing workflows on AI-generated Pygame applications without hand-crafted toy bugs. | [`Zeroshot/`](Zeroshot/), [`Fewshot/`](Fewshot/), [`CoT/`](CoT/), [`Rolebased/`](Rolebased/) |

---

## Why This Corpus Exists

| Friction Point | Without This Corpus | With Prompt-Engineering-Collection |
| :--- | :--- | :--- |
| **Prompt comparability** | Ad-hoc snippets mix unrelated tasks, masking how prompting technique changes code quality. | Four prompting paradigms executed across the exact same five Pygame tasks (`10` iterations per tier, `200` balanced runs). |
| **Reproducibility** | Published evaluations omit raw outputs, preventing independent re-scans with newer rulesets. | Complete raw GPT-5 Python outputs with preserved git history, `199` `.deepsource.toml` configs, and `192` `requirements.txt` manifests. |
| **Corpus drift** | Formatting fixes or auxiliary repos silently skew counts relative to the published paper. | Read-only 200-run corpus enforced by [`scripts/verify_dataset.py`](scripts/verify_dataset.py) and live GitHub Actions CI. |
| **Failure transparency** | Broken LLM generations are quietly dropped, hiding realistic generation defects. | `2` raw syntax-error specimens and `1` empty-run directory are preserved and explicitly documented in [Limitations and Safety](#limitations-and-safety). |

---

## Key Findings

The tables below reproduce the published **DeepSource** results across the 200-experiment corpus (*SISTEMASI*, Vol. 15 No. 5, pp. 1878–1881, Tables 2 & 3).

### Total DeepSource Issues by Category (Table 2 — 6,932 Issues)

| Prompt Strategy | Secrets | Bug Risk | Anti-pattern | Security | Performance | Style | Documentation | Total |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Zero-shot** | 0 | 3 | 158 | **0** | 51 | 787 | 715 | 1,714 |
| **Few-shot** | 0 | 4 | **139** | 1 | **13** | 470 | 701 | **1,328** |
| **Chain-of-Thought** | 0 | 6 | 186 | 11 | 18 | **468** | **685** | 1,374 |
| **Role-based** | 0 | 6 | 207 | 1 | 67 | 1,065 | 1,170 | 2,516 |
| **Total** | **0** | **19** | **690** | **13** | **149** | **2,790** | **3,271** | **6,932** |

### Severity Distribution (Table 3)

| Prompt Strategy | Critical | Major | Minor |
| :--- | :---: | :---: | :---: |
| **Zero-shot** | **1** | 141 | 1,572 |
| **Few-shot** | 3 | **114** | **1,211** |
| **Chain-of-Thought** | 5 | 157 | 1,222 |
| **Role-based** | **1** | 179 | 2,336 |

*Note: Table 3 reproduces the exact published figures from the SISTEMASI paper (p. 1881).*

### Summary Takeaways

- **Few-shot as production baseline:** Produced the lowest overall issue volume (**1,328 / 6,932**), leading in Anti-pattern (**139**) and Performance (**13**) with the fewest Major (**114**) and Minor (**1,211**) findings — while still requiring CI/CD SAST gating due to **3 Critical** issues.
- **Zero-shot security conservatism:** Achieved **0 Security** issues, lowest **Bug Risk (3)**, and **1 Critical** issue because direct instructions produced straightforward implementations that avoided risky APIs.
- **Chain-of-Thought severity trade-off:** Achieved the best **Style (468)** and **Documentation (685)** scores, yet triggered the highest **Security (11)** and **Critical (5)** counts (including `eval()`, unvalidated `pickle`, weak `random.random()`, and pathfinding crash `PYL-E1130`).
- **Role-based verbosity overhead:** Assigning a "Senior Python Game Developer" persona generated the highest total volume (**2,516 issues**, 36.3% of all findings), dominated by **Style (1,065**, e.g., `FLK-E501`), **Documentation (1,170)**, and **Performance (67**, e.g., `PYL-R0201`), despite only **1 Critical** issue.

---

## Dataset Matrix

All counts below are verified automatically on every push by [`scripts/verify_dataset.py`](scripts/verify_dataset.py).

### Breakdown by Prompting Strategy

| Strategy Directory | Experiment Dirs | Python Files | Total LOC | `.deepsource.toml` | `requirements.txt` | Prompt Framing |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| [`Zeroshot/`](Zeroshot/) | 50 | 49 | 17,951 | 49 | 48 | Direct instruction without examples or persona |
| [`Fewshot/`](Fewshot/) | 50 | 50 | 16,719 | 50 | 49 | Guided with 2–3 reference Pygame code snippets |
| [`CoT/`](CoT/) | 50 | 50 | 17,639 | 50 | 45 | Step-by-step Chain-of-Thought reasoning plan |
| [`Rolebased/`](Rolebased/) | 50 | 58 | 20,303 | 50 | 50 | Persona framing ("Senior Python Game Developer") |
| **Total** | **200** | **207** | **72,612** | **199** | **192** | **205 valid Python 3 AST · 2 archival syntax specimens** |

### Task Complexity Tiers

| Series Folder | Target Application (Pygame) | Runs per Strategy | Total Runs |
| :--- | :--- | :---: | :---: |
| `Series-1/` | Pong | 10 | 40 |
| `Series-2/` | Snake | 10 | 40 |
| `Series-3/` | Pacman | 10 | 40 |
| `Series-4/` | Tetris | 10 | 40 |
| `Series-5/` | Chess | 10 | 40 |

### Codebase at a Glance

```text
Prompt-Engineering-Collection/
├── assets/
│   └── hero-banner.png                 # 1600x686 hero banner (299.5 KB)
├── Zeroshot/                           # Series-1..5 (50 experiment dirs, 49 .py)
├── Fewshot/                            # Series-1..5 (50 experiment dirs, 50 .py)
├── CoT/                                # Series-1..5 (50 experiment dirs, 50 .py)
├── Rolebased/                          # Series-1..5 (50 experiment dirs, 58 .py)
├── scripts/
│   └── verify_dataset.py               # Stdlib-only dataset, AST, banner, and link verifier
├── .github/
│   ├── workflows/verify-dataset.yml    # Automated CI verification on push/PR to main
│   ├── ISSUE_TEMPLATE/                 # Structured bug/feature forms + Discussions router
│   └── PULL_REQUEST_TEMPLATE.md        # Dataset immutability and verifier checklist
├── CHANGELOG.md                        # Release history and corpus alignment timeline
├── CODE_OF_CONDUCT.md                  # Contributor Covenant v2.1
├── CONTRIBUTING.md                     # Immutability rule and PR workflow
├── LICENSE                             # MIT License
├── SECURITY.md                         # Scope distinction for archival samples vs. tooling
└── README.md
```

---

## Evaluation Pipeline

```mermaid
flowchart LR
    A["4 Prompt Strategies<br/>(Zero / Few / CoT / Role)"]
    --> B["GPT-5 High-Reasoning<br/>(5 Pygame Tasks x 10 Runs)"]
    --> C["200 Python Repos<br/>(207 Files, 72.6k LOC)"]
    --> D["DeepSource SAST<br/>(7 Quality Categories)"]
    --> E["6,932 Issues &<br/>Severity Analysis"]

    classDef default fill:#161b22,stroke:#30363d,stroke-width:1px,color:#e6edf3;
    classDef gate fill:#0f2922,stroke:#10b981,stroke-width:1.5px,color:#e6edf3;
    class D gate;
```

---

## Quickstart

Verify the 200-run corpus integrity in under 10 seconds with Python 3.10+ (no external packages required):

```bash
git clone https://github.com/MasterPandaa/Prompt-Engineering-Collection.git
cd Prompt-Engineering-Collection
python3 scripts/verify_dataset.py
# => PASS: 200 experiment directories, 207 Python files (205 valid AST, 2 archival syntax specimens), 0 broken doc links, 0 stray bytecode files.
```

Emit machine-readable verification metrics:

```bash
python3 scripts/verify_dataset.py --json
```

### Optional: Cross-Tool Replication (Bandit / Semgrep)

The published baseline used DeepSource (via `.deepsource.toml` configs inside 199 of the 200 runs). To replicate cross-tool SAST analysis locally with Bandit as suggested in the paper's future-work section:

```bash
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install bandit
bandit -r Zeroshot Fewshot CoT Rolebased -f json -o sast-report.json
```

---

## Limitations and Safety

### Archival Corpus Caveats

- **Preserved syntax errors (2 files):** Two raw GPT-5 outputs remain unedited because they capture real generation failures: `Zeroshot/Series-1/Zeroshot4/main.py` (line 23) and `Fewshot/Series-4/Fewshot3/tetris.py` (line 98). AST-based scanners should handle parse errors gracefully.
- **Preserved empty-run directory (1 dir):** `Zeroshot/Series-3/Zeroshot5` contains `.deepsource.toml` and `.gitattributes` only, with no `.py` file.
- **Execution safety:** Treat all 207 archival Python files as untrusted LLM-generated code. Inspect them statically or run them only inside isolated containers or sandboxes.

### Published Study Limitations (Paper Section 5)

- **Language & domain scope:** Evaluates standalone Python/Pygame desktop games exclusively; findings may not generalize directly to Java, JavaScript, C++, web backends, or authenticated API services.
- **Single SAST analyzer:** Primary results rely solely on DeepSource; SonarQube, Semgrep, or Bandit may flag different patterns or severity levels.
- **Single LLM & default platform settings:** Code was generated exclusively by GPT-5 (High-Reasoning) through Windsurf with undocumented default inference parameters (`temperature`, `top-p`, `max tokens`), limiting deterministic re-generation.
- **Static analysis only:** Dynamic runtime testing and functional correctness validation were outside the study's scope.

<details>
<summary><strong>FAQ: Common Replication Questions</strong></summary>

<br />

- **Why are there 207 Python files across 200 experiment directories?** Several `Rolebased/Series-5/` Chess runs split implementations into modular files (`__init__.py`, `board.py`, etc.) inside one experiment directory (`58` files across `50` dirs), while `Zeroshot/Series-3/Zeroshot5` has no `.py` file (`49` files across `50` dirs).
- **Why was `Game-Experiments/` removed in `v1.1.0`?** Those 18 auxiliary game repositories were outside the published 200-run DeepSource evaluation; removing them aligns this repository strictly 1:1 with the SISTEMASI paper.
- **Should I run `black`, `ruff --fix`, or patch syntax errors before scanning?** No. Modifying archival samples breaks reproducibility against the published findings. Keep edits confined to external scripts or tooling.

</details>

---

## Citation

If you use this dataset in academic work or benchmark evaluations, please cite:

```bibtex
@article{abdillah2026sast,
  title={SAST Implementation for Evaluating LLM-Generated Code Quality using Prompt Engineering},
  author={Abdillah, Muhammad Luthfi and Hardiani, Tikaridha},
  journal={SISTEMASI: Jurnal Sistem Informasi},
  volume={15},
  number={5},
  pages={1873--1885},
  month={may},
  year={2026},
  issn={2540-9719},
  doi={10.32520/stmsi.v15i5.6395},
  url={https://sistemasi.ftik.unisi.ac.id/index.php/stmsi/article/view/6395}
}
```

---

## Contributing

Contributions, cross-tool replication scripts, and issue reports are warmly welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request so archival dataset immutability is preserved. For security issues in repository scripts or workflows, see [SECURITY.md](SECURITY.md). Release history lives in [CHANGELOG.md](CHANGELOG.md), and community standards follow [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

---

## License & Maintainer

Distributed under the **MIT License**. See [LICENSE](LICENSE) for full terms.

Maintained by **Muhammad Luthfi Abdillah** ([@MasterPandaa](https://github.com/MasterPandaa)) &bull; [Portfolio](https://portofolio-luthfi.up.railway.app) &bull; [LinkedIn](https://www.linkedin.com/in/luthfiabdl/) &bull; [Kaggle](https://www.kaggle.com/pandaa12) &bull; [Email](mailto:luthfiabd.14@gmail.com)

*Disclaimer: Prompt-Engineering-Collection is an independent open-source academic corpus and is not officially affiliated with or endorsed by OpenAI, Windsurf, DeepSource, Bandit, or Semgrep.*
