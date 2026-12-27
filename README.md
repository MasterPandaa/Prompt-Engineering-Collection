<div align="center">
  <a href="https://github.com/MasterPandaa/Prompt-Engineering-Collection">
    <img src="assets/hero-banner.png" alt="Prompt-Engineering-Collection — Empirical SAST Benchmarks for LLM-Generated Code" width="100%" />
  </a>

  <br /><br />

  <p><strong>Empirical dataset of 218 LLM-generated Python experiments across four prompting strategies for reproducible SAST security benchmarking.</strong></p>

  <p>
    <a href="#quickstart"><b>Quickstart</b></a> &nbsp;&bull;&nbsp;
    <a href="#dataset-matrix"><b>Dataset Matrix</b></a> &nbsp;&bull;&nbsp;
    <a href="#evaluation-pipeline"><b>Pipeline</b></a> &nbsp;&bull;&nbsp;
    <a href="#caveats-and-safety"><b>Caveats</b></a> &nbsp;&bull;&nbsp;
    <a href="#citation"><b>Citation</b></a> &nbsp;&bull;&nbsp;
    <a href="#contributing"><b>Contributing</b></a>
  </p>

  <p>
    <a href="https://github.com/MasterPandaa/Prompt-Engineering-Collection/actions/workflows/verify-dataset.yml"><img src="https://github.com/MasterPandaa/Prompt-Engineering-Collection/actions/workflows/verify-dataset.yml/badge.svg" alt="CI" /></a>
    <a href="#dataset-matrix"><img src="https://img.shields.io/badge/Dataset-218%20Experiments-0f766e.svg?style=flat-square" alt="Dataset: 218 Experiments" /></a>
    <a href="https://doi.org/10.32520/stmsi.v15i5.6395"><img src="https://img.shields.io/badge/Journal-SISTEMASI%20(Sinta%203)-1f6feb.svg?style=flat-square" alt="Journal: SISTEMASI (Sinta 3)" /></a>
    <a href="https://doi.org/10.32520/stmsi.v15i5.6395"><img src="https://img.shields.io/badge/DOI-10.32520%2Fstmsi.v15i5.6395-334155.svg?style=flat-square" alt="DOI: 10.32520/stmsi.v15i5.6395" /></a>
    <a href="#quickstart"><img src="https://img.shields.io/badge/Python-3.10%2B-3776ab.svg?style=flat-square" alt="Python 3.10+" /></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-2ea44f.svg?style=flat-square" alt="License: MIT" /></a>
  </p>
</div>

---

## Overview

**Prompt-Engineering-Collection** consolidates **218 raw LLM-generated experiment directories** containing **223 Python files (79,717 LOC)** organized for reproducible Static Application Security Testing (SAST) evaluation.

It accompanies the peer-reviewed paper *SAST Implementation for Evaluating LLM-Generated Code Quality using Prompt Engineering*, published in **SISTEMASI: Jurnal Sistem Informasi**, Vol. 15 No. 5 (2026), accredited **Sinta 3** ([DOI: 10.32520/stmsi.v15i5.6395](https://doi.org/10.32520/stmsi.v15i5.6395)).

---

## Who Is This For?

| Audience | Primary Use Case | Entry Point |
| :--- | :--- | :--- |
| **AppSec & SAST Researchers** | Benchmark false-positive/false-negative behavior and OWASP/CWE rule density across controlled LLM outputs. | [`Zeroshot/`](Zeroshot/), [`Fewshot/`](Fewshot/), [`CoT/`](CoT/), [`Rolebased/`](Rolebased/) |
| **Prompt Engineering Evaluators** | Compare structural code security and completeness across zero-shot, few-shot, Chain-of-Thought, and role-based prompts. | [Dataset Matrix](#dataset-matrix) |
| **Software Engineering Educators** | Demonstrate static-analysis auditing workflows on realistic AI-generated Python games without hand-crafting synthetic bugs. | [Quickstart](#quickstart) |

---

## Why This Corpus Exists

| Friction Point | Without This Corpus | With Prompt-Engineering-Collection |
| :--- | :--- | :--- |
| **Prompt comparability** | Ad-hoc snippets mix unrelated tasks, preventing fair comparison across prompting strategies. | Four prompting paradigms repeated across identical five-tier game tasks (`10` runs per tier, `200` primary runs + `18` extra game experiments). |
| **Reproducibility** | Published papers cite private code samples that cannot be re-scanned with newer SAST rulesets. | Complete raw Python outputs committed with preserved git history, `199` `.deepsource.toml` configs, and `192` `requirements.txt` manifests. |
| **Corpus drift** | Accidental edits or formatting fixes silently invalidate benchmark comparisons. | Read-only archival rule enforced by [`scripts/verify_dataset.py`](scripts/verify_dataset.py) and live GitHub Actions CI. |
| **Data transparency** | Failed LLM generations are quietly dropped, hiding real failure modes in code generation studies. | `2` raw syntax-error specimens and `3` empty-run directories are preserved and explicitly documented under [Caveats and Safety](#caveats-and-safety). |

---

## Dataset Matrix

All counts below are verified automatically on every push by [`scripts/verify_dataset.py`](scripts/verify_dataset.py).

### Breakdown by Prompting Strategy

| Strategy Directory | Experiment Dirs | Python Files | Total LOC | `.deepsource.toml` | `requirements.txt` | Description |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| [`Zeroshot/`](Zeroshot/) | 50 | 49 | 17,951 | 49 | 48 | Direct task instruction without examples or persona framing |
| [`Fewshot/`](Fewshot/) | 50 | 50 | 16,719 | 50 | 49 | Input-output demonstration pairs preceding the target prompt |
| [`CoT/`](CoT/) | 50 | 50 | 17,639 | 50 | 45 | Step-by-step Chain-of-Thought reasoning guidance |
| [`Rolebased/`](Rolebased/) | 50 | 58 | 20,303 | 50 | 50 | Explicit secure-engineer system persona framing |
| [`Game-Experiments/`](Game-Experiments/) | 18 | 16 | 7,105 | 0 | 0 | Consolidated auxiliary runs (`Chess`: 6, `Pacman`: 3, `Pong`: 3, `Snake`: 3, `Tetris`: 3) |
| **Total** | **218** | **223** | **79,717** | **199** | **192** | **221 valid Python 3 AST · 2 archival syntax-error specimens** |

### Complexity Tiers (Primary 200 Runs)

| Series Folder | Target Application | Runs per Strategy | Total Primary Runs |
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
│   └── hero-banner.png                 # 1600x686 hero banner (300.2 KB)
├── Zeroshot/                           # Series-1..5 (50 experiment dirs, 49 .py)
├── Fewshot/                            # Series-1..5 (50 experiment dirs, 50 .py)
├── CoT/                                # Series-1..5 (50 experiment dirs, 50 .py)
├── Rolebased/                          # Series-1..5 (50 experiment dirs, 58 .py)
├── Game-Experiments/                   # Chess (6), Pacman (3), Pong (3), Snake (3), Tetris (3)
├── scripts/
│   └── verify_dataset.py               # Stdlib-only dataset, AST, banner, and link verifier
├── .github/
│   ├── workflows/verify-dataset.yml    # Automated CI verification on push/PR to main
│   ├── ISSUE_TEMPLATE/                 # Structured bug/feature forms + Discussions router
│   └── PULL_REQUEST_TEMPLATE.md        # Dataset immutability and verifier checklist
├── CHANGELOG.md                        # Release history and corpus consolidation timeline
├── CODE_OF_CONDUCT.md                  # Contributor Covenant v2.1
├── CONTRIBUTING.md                     # Immutability rule and PR workflow
├── LICENSE                             # MIT License
├── SECURITY.md                         # Scope distinction for archival LLM samples vs. tooling
└── README.md
```

---

## Evaluation Pipeline

```mermaid
flowchart LR
    A["Prompt Strategies<br/>(Zero / Few / CoT / Role)"]
    --> B["5 Complexity Tiers<br/>(Pong to Chess)"]
    --> C["218 Generated Repos<br/>(223 Python Files)"]
    --> D["SAST Scanners<br/>(DeepSource / Bandit / Semgrep)"]
    --> E["OWASP & CWE<br/>Security Analysis"]

    classDef default fill:#161b22,stroke:#30363d,stroke-width:1px,color:#e6edf3;
    classDef gate fill:#0f2922,stroke:#10b981,stroke-width:1.5px,color:#e6edf3;
    class D gate;
```

---

## Quickstart

Verify the dataset integrity in under 10 seconds with Python 3.10+ (no external packages required):

```bash
git clone https://github.com/MasterPandaa/Prompt-Engineering-Collection.git
cd Prompt-Engineering-Collection
python3 scripts/verify_dataset.py
# => PASS: 218 experiment directories, 223 Python files (221 valid AST, 2 archival syntax specimens), 0 broken doc links, 0 stray bytecode files.
```

To emit machine-readable verification output:

```bash
python3 scripts/verify_dataset.py --json
```

### Optional: Run a Local SAST Scan

This repository stores the raw corpus and does not ship scanner binaries or precomputed `sast-report.json` exports. To scan the four primary strategies locally with Bandit:

```bash
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install bandit
bandit -r Zeroshot Fewshot CoT Rolebased -f json -o sast-report.json
```

---

## Caveats and Safety

- **Preserved syntax errors (2 files):** Two raw LLM outputs intentionally remain unedited because they capture authentic generation failures: `Zeroshot/Series-1/Zeroshot4/main.py` (line 23) and `Fewshot/Series-4/Fewshot3/tetris.py` (line 98). AST-based scanners should handle parse errors gracefully.
- **Preserved empty-run directories (3 dirs):** `Zeroshot/Series-3/Zeroshot5`, `Game-Experiments/Chess/zero-chess-3`, and `Game-Experiments/Pacman/zero-pacman-1` contain configuration/metadata files only and no `.py` file.
- **Execution safety:** Treat all 223 archival Python files as untrusted LLM-generated code. Inspect them statically or run them only inside isolated containers or sandboxes.
- **Dataset scope:** Only the 200 primary runs include `.deepsource.toml` configs (199 files) and `requirements.txt` manifests (192 files). The 18 `Game-Experiments/` directories are archived game-generation repositories without DeepSource config files.

<details>
<summary><strong>FAQ: Common Replication Questions</strong></summary>

<br />

- **Why are `Rolebased/` files 58 instead of 50?** Several `Rolebased/Series-5/` Chess generations split code into modular files (`__init__.py`, `board.py`, etc.) inside a single experiment directory.
- **Should I run `black`, `ruff --fix`, or patch syntax errors before scanning?** No. Formatting or fixing archival samples breaks reproducibility against the published study. Keep edits confined to external scripts or tooling.
- **Where are the original paper metrics?** Published tables, methodology, and statistical findings appear in *SISTEMASI: Jurnal Sistem Informasi*, Vol. 15 No. 5 (2026), available via [DOI: 10.32520/stmsi.v15i5.6395](https://doi.org/10.32520/stmsi.v15i5.6395).

</details>

---

## Citation

If you use this corpus in academic work or benchmark evaluations, please cite:

```bibtex
@article{abdillah2026sast,
  title={SAST Implementation for Evaluating LLM-Generated Code Quality using Prompt Engineering},
  author={Abdillah, Muhammad Luthfi},
  journal={SISTEMASI: Jurnal Sistem Informasi},
  volume={15},
  number={5},
  year={2026},
  doi={10.32520/stmsi.v15i5.6395}
}
```

---

## Contributing

Contributions, reproduction scripts, and issue reports are warmly welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request so archival dataset immutability is preserved. For security issues in repository scripts or workflows, see [SECURITY.md](SECURITY.md). Release history lives in [CHANGELOG.md](CHANGELOG.md), and community standards follow [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

---

## License & Maintainer

Distributed under the **MIT License**. See [LICENSE](LICENSE) for full terms.

Maintained by **Muhammad Luthfi Abdillah** ([@MasterPandaa](https://github.com/MasterPandaa)) &bull; [Portfolio](https://portofolio-luthfi.up.railway.app) &bull; [LinkedIn](https://www.linkedin.com/in/luthfiabdl/) &bull; [Kaggle](https://www.kaggle.com/pandaa12) &bull; [Email](mailto:luthfiabd.14@gmail.com)

*Disclaimer: Prompt-Engineering-Collection is an independent open-source academic corpus and is not officially affiliated with or endorsed by DeepSource, Bandit, Semgrep, or any LLM provider.*
