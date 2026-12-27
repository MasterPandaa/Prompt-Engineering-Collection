<div align="center">
  <a href="https://github.com/MasterPandaa/Prompt-Engineering-Collection">
    <img src="assets/hero-banner.png" alt="Prompt-Engineering-Collection: Comparing 4 prompting styles across 200 GPT-5 Python games" width="100%" />
  </a>

  <br /><br />

  <p><strong>Does telling an AI to "act as a Senior Developer" actually improve its code? We tested 4 prompting styles across 200 real GPT-5 Python games and audited all 6,932 issues.</strong></p>

  <p>
    <a href="#prompt-strategy-cheat-sheet"><b>Cheat Sheet</b></a> &nbsp;&bull;&nbsp;
    <a href="#compare-real-outputs-in-30-seconds"><b>Compare Code</b></a> &nbsp;&bull;&nbsp;
    <a href="#who-is-this-for"><b>Who Is This For</b></a> &nbsp;&bull;&nbsp;
    <a href="#full-findings"><b>Full Findings</b></a> &nbsp;&bull;&nbsp;
    <a href="#dataset-matrix"><b>Dataset Matrix</b></a> &nbsp;&bull;&nbsp;
    <a href="#quickstart"><b>Quickstart</b></a> &nbsp;&bull;&nbsp;
    <a href="#limitations-and-safety"><b>Limitations</b></a> &nbsp;&bull;&nbsp;
    <a href="#citation"><b>Citation</b></a>
  </p>

  <p>
    <a href="https://github.com/MasterPandaa/Prompt-Engineering-Collection/actions/workflows/verify-dataset.yml"><img src="https://github.com/MasterPandaa/Prompt-Engineering-Collection/actions/workflows/verify-dataset.yml/badge.svg" alt="CI" /></a>
    <a href="#dataset-matrix"><img src="https://img.shields.io/badge/Dataset-200%20Experiments-0f766e.svg?style=flat-square" alt="Dataset: 200 Experiments" /></a>
    <a href="#full-findings"><img src="https://img.shields.io/badge/SAST%20Issues-6%2C932%20Analyzed-334155.svg?style=flat-square" alt="SAST Issues: 6,932 Analyzed" /></a>
    <a href="https://doi.org/10.32520/stmsi.v15i5.6395"><img src="https://img.shields.io/badge/Journal-SISTEMASI%20(Sinta%203)-1f6feb.svg?style=flat-square" alt="Journal: SISTEMASI (Sinta 3)" /></a>
    <a href="https://doi.org/10.32520/stmsi.v15i5.6395"><img src="https://img.shields.io/badge/DOI-10.32520%2Fstmsi.v15i5.6395-475569.svg?style=flat-square" alt="DOI: 10.32520/stmsi.v15i5.6395" /></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-2ea44f.svg?style=flat-square" alt="License: MIT" /></a>
  </p>
</div>

---

## Prompt Strategy Cheat Sheet

Most prompt advice on social media repeats the same slogans without showing real code. Here is what happened when **GPT-5 (High-Reasoning)** built the exact same five Python/Pygame games (`Pong`, `Snake`, `Pacman`, `Tetris`, `Chess`) ten times per prompting style:

| Prompt Strategy | How You Prompt It | Total Issues (50 Runs) | Security / Critical | Everyday Takeaway |
| :--- | :--- | :---: | :---: | :--- |
| **Zero-shot** | Ask directly with no examples or persona. | 1,714 | **0** / **1** | Safest default for small scripts; fewer risky shortcuts. |
| **Few-shot** | Include 2-3 short reference code snippets first. | **1,328** | 1 / 3 | Cleanest overall code, with the fewest anti-patterns and slowdowns. |
| **Chain-of-Thought** | Ask for a step-by-step reasoning plan before code. | 1,374 | 11 / 5 | Clearest style and comments, yet it picked riskier patterns like `eval()` or `pickle`. |
| **Role-based** | Tell the AI: "Act as a Senior Python Game Developer." | 2,516 | 1 / **1** | Most extra code and lint noise (36.3% of all issues), mostly style and docs. |

Read that last row again. **Role-based prompting did not produce cleaner code.**

- **Want fewer bugs and cleaner structure?** Start with **Few-shot**. Give the model 2-3 small examples of the coding style you want. It hit the lowest total count (**1,328 / 6,932**), led in Anti-pattern (**139**) and Performance (**13**), and produced the fewest Major (**114**) and Minor (**1,211**) findings.
- **Want simple code that avoids risky APIs?** Try **Zero-shot**. Direct requests skipped clever tricks, scoring **0 Security** issues, the lowest **Bug Risk (3)**, and just **1 Critical** issue.
- **Like Chain-of-Thought for readable code?** Still review it. It scored best in **Style (468)** and **Documentation (685)**, but it triggered the highest **Security (11)** and **Critical (5)** counts (`eval()`, unvalidated `pickle`, weak `random.random()`, and pathfinding crash `PYL-E1130`).
- **Using "Act as a Senior Developer"?** Expect more words and more lint warnings. It generated **2,516 issues** across **20,303** lines of code, led by **Style (1,065**, e.g., `FLK-E501`), **Documentation (1,170)**, and **Performance (67**, e.g., `PYL-R0201`), even though it only had **1 Critical** issue.

Bottom line: **no prompting style makes AI code automatically safe to ship.** Always scan or review generated code before merging it into a real project.

---

## Compare Real Outputs in 30 Seconds

You do not need to clone anything or install Python to see the difference. Open these four real **Pong** implementations from `Series-1` in separate tabs and compare them side by side:

| Strategy | Direct File Link | What to Notice When Reading |
| :--- | :--- | :--- |
| **Zero-shot** | [`Zeroshot/Series-1/Zeroshot1/pong.py`](Zeroshot/Series-1/Zeroshot1/pong.py) | Straightforward script. Minimal structure, quick to scan. |
| **Few-shot** | [`Fewshot/Series-1/Fewshot1/pong_ai.py`](Fewshot/Series-1/Fewshot1/pong_ai.py) | Mirrors the reference snippet layout with cleaner `Paddle` and `Ball` classes. |
| **Chain-of-Thought** | [`CoT/Series-1/CoT1/main.py`](CoT/Series-1/CoT1/main.py) | Adds explicit constants (`MAX_SPIN`, `AI_SPEED`) and more documented logic. |
| **Role-based** | [`Rolebased/Series-1/Rolebased1/main.py`](Rolebased/Series-1/Rolebased1/main.py) | Heavier OOP abstractions (`AIController`), pause/reset features, and more boilerplate. |

Tip: once you finish Pong, try browsing `Series-5` (Chess) inside each folder to see how prompt choice behaves on a much harder multi-rule program.

---

## Who Is This For

| Audience | What You Can Do With This Repo | Start Here |
| :--- | :--- | :--- |
| **Students (CS / IT)** | See real examples of how prompt wording changes Python structure, plus cite an open peer-reviewed dataset for coursework or thesis work. | [Compare Code](#compare-real-outputs-in-30-seconds) & [Citation](#citation) |
| **Junior Developers** | Learn which AI-generated patterns trigger real static-analysis warnings (long lines, weak randomness, `eval()`, missing guards) before your next code review. | [Cheat Sheet](#prompt-strategy-cheat-sheet) & [Full Findings](#full-findings) |
| **Junior AI & Prompt Learners** | Compare Zero-shot, Few-shot, Chain-of-Thought, and Role-based prompts on identical tasks instead of guessing from cherry-picked screenshots. | [Dataset Matrix](#dataset-matrix) |
| **Everyday LLM Users** | Pick a better way to ask coding questions and understand why "write this like an expert" can backfire. | [Cheat Sheet](#prompt-strategy-cheat-sheet) |
| **Researchers & Educators** | Replicate DeepSource counts, benchmark Bandit/Semgrep/SonarQube on identical outputs, or teach live code auditing with real AI-written bugs. | [Quickstart](#quickstart) & [Limitations](#limitations-and-safety) |

---

## Why This Collection Matters

| Friction Point | Without This Collection | With Prompt-Engineering-Collection |
| :--- | :--- | :--- |
| **Viral prompt tips** | Social posts compare different tasks, hiding whether the prompt or the task changed the code. | Four prompting styles run on the exact same five Pygame games (`10` runs per game, `200` balanced repos). |
| **Missing source code** | Many AI studies report summary charts only, so beginners cannot inspect actual outputs. | Raw GPT-5 Python files preserved as generated, plus `199` `.deepsource.toml` configs and `192` `requirements.txt` files. |
| **Silent edits over time** | Formatting cleanups slowly drift counts away from published numbers. | Read-only 200-run snapshot checked automatically by [`scripts/verify_dataset.py`](scripts/verify_dataset.py) and GitHub Actions CI. |
| **Hidden AI failures** | Broken outputs get quietly deleted before publishing. | `2` raw syntax-error files and `1` empty-run folder stay intact and documented under [Limitations and Safety](#limitations-and-safety). |

---

## Full Findings

> **What is SAST?** *Static Application Security Testing* scans source code automatically without running the program. Think of it like a strict spellchecker for bugs, risky functions, slow patterns, style slips, and missing comments.

This corpus backs the peer-reviewed paper *SAST Implementation for Evaluating LLM-Generated Code Quality using Prompt Engineering* (Muhammad Luthfi Abdillah & Tikaridha Hardiani, **SISTEMASI: Jurnal Sistem Informasi**, Vol. 15, No. 5, pp. 1873–1885, May 2026, Sinta 3, [DOI: 10.32520/stmsi.v15i5.6395](https://doi.org/10.32520/stmsi.v15i5.6395)).

- **Model & Tool:** OpenAI **GPT-5 (High-Reasoning)** via **Windsurf** (September–November 2025), default platform settings.
- **Experiment Grid:** **4 prompting strategies** (`Zero-shot`, `Few-shot`, `Chain-of-Thought`, `Role-based`) &times; **5 Pygame desktop games** &times; **10 iterations** = **200 repositories** (**207 Python files**, **72,612 LOC**).
- **Scanner:** **DeepSource** across **7 categories**: `Secrets`, `Bug risk`, `Anti-pattern`, `Security`, `Performance`, `Style`, and `Documentation`.

### DeepSource Issues by Category (Table 2, 6,932 Issues)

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

*Note: Tables 2 and 3 reproduce the exact published figures from the SISTEMASI paper (pp. 1878–1881).*

### Evaluation Pipeline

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

## Dataset Matrix

Every count below is checked on every push by [`scripts/verify_dataset.py`](scripts/verify_dataset.py).

### Breakdown by Prompting Strategy

| Strategy Folder | Experiment Dirs | Python Files | Total LOC | `.deepsource.toml` | `requirements.txt` | Prompt Style |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| [`Zeroshot/`](Zeroshot/) | 50 | 49 | 17,951 | 49 | 48 | Direct request, no examples or persona |
| [`Fewshot/`](Fewshot/) | 50 | 50 | 16,719 | 50 | 49 | Guided with 2-3 Pygame reference snippets |
| [`CoT/`](CoT/) | 50 | 50 | 17,639 | 50 | 45 | Step-by-step reasoning plan before code |
| [`Rolebased/`](Rolebased/) | 50 | 58 | 20,303 | 50 | 50 | Persona prompt ("Senior Python Game Developer") |
| **Total** | **200** | **207** | **72,612** | **199** | **192** | **205 valid Python 3 AST, 2 archival syntax specimens** |

### Task Complexity Tiers

| Series Folder | Target Game (Pygame) | Runs per Strategy | Total Runs |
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
│   ├── workflows/verify-dataset.yml    # Automated CI check on push/PR to main
│   ├── ISSUE_TEMPLATE/                 # Bug/feature forms + Discussions Q&A router
│   └── PULL_REQUEST_TEMPLATE.md        # Dataset immutability and verifier checklist
├── CHANGELOG.md                        # Release timeline and version notes
├── CODE_OF_CONDUCT.md                  # Contributor Covenant v2.1
├── CONTRIBUTING.md                     # How to contribute safely
├── LICENSE                             # MIT License
├── SECURITY.md                         # Scope rules for archival samples vs. tooling
└── README.md
```

---

## Quickstart

Check that all 200 experiment folders match the published study in under 10 seconds. You only need Python 3.10+ (no extra packages).

```bash
git clone https://github.com/MasterPandaa/Prompt-Engineering-Collection.git
cd Prompt-Engineering-Collection
python3 scripts/verify_dataset.py
# => PASS: 200 experiment directories, 207 Python files (205 valid AST, 2 archival syntax specimens), 0 broken doc links, 0 stray bytecode files.
```

Want JSON output for your own scripts?

```bash
python3 scripts/verify_dataset.py --json
```

### Try Scanning With Another Tool (Bandit)

The original study scanned all repos with DeepSource (`.deepsource.toml` sits inside 199 of the 200 runs). Curious what a second scanner flags? Run Bandit locally inside a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install bandit
bandit -r Zeroshot Fewshot CoT Rolebased -f json -o sast-report.json
```

---

## Limitations and Safety

### Do Not Fix or Blindly Run Archival Code

- **2 preserved syntax errors:** Two raw GPT-5 outputs remain unedited on purpose: `Zeroshot/Series-1/Zeroshot4/main.py` (line 23) and `Fewshot/Series-4/Fewshot3/tetris.py` (line 98). Any parser you run should handle `SyntaxError` without crashing.
- **1 preserved empty run:** `Zeroshot/Series-3/Zeroshot5` contains `.deepsource.toml` and `.gitattributes` only, with no `.py` file.
- **Execution safety:** Treat all 207 archival Python files as untrusted AI-generated code. Read or scan them statically first; if you want to play a generated game, run it inside an isolated container or sandbox.

### Scope Boundaries From the Paper (Section 5)

- **One language and domain:** Only standalone Python/Pygame desktop games were tested. Results may differ for Java, JavaScript, C++, web APIs, or database-backed apps.
- **One primary scanner:** Main counts come from DeepSource alone. SonarQube, Semgrep, or Bandit use different rules and severity labels.
- **One model with default settings:** GPT-5 (High-Reasoning) ran through Windsurf with undocumented defaults (`temperature`, `top-p`, `max tokens`), so regenerating outputs will not produce byte-identical code.
- **Static checks only:** Automated gameplay testing and runtime bug checks were outside this study.

<details>
<summary><strong>FAQ: Common Beginner &amp; Replication Questions</strong></summary>

<br />

- **Are "Style" and "Documentation" issues actual bugs?** Not usually. Style warnings cover formatting or line length, while Documentation warnings point to missing docstrings. Still, they show how messy or verbose an AI output gets before cleanup.
- **Why are there 207 Python files across 200 experiment folders?** Several `Rolebased/Series-5/` Chess runs split code into multiple modules (`__init__.py`, `board.py`, etc.), giving `58` files across `50` dirs, while `Zeroshot/Series-3/Zeroshot5` has no `.py` file (`49` files across `50` dirs).
- **Can I run `black`, `ruff --fix`, or patch the 2 broken files?** Please do not commit fixes inside the four dataset folders. Changing archival samples breaks 1:1 matching with the paper. Keep experiments inside separate scripts or a personal fork.
- **Why was `Game-Experiments/` removed in `v1.1.0`?** Those 18 extra game repos sat outside the 200-run DeepSource evaluation; removing them keeps this repo strictly aligned with the published study.

</details>

---

## Citation

If this dataset helps your assignment, project, or paper, please cite:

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

Contributions, beginner guides, cross-tool scan scripts, and issue reports are warmly welcome. Ask learning or methodology questions in [GitHub Discussions](https://github.com/MasterPandaa/Prompt-Engineering-Collection/discussions). Before opening a pull request, read [CONTRIBUTING.md](CONTRIBUTING.md) so the 200 archival runs stay unchanged. Security reports for tooling belong in [SECURITY.md](SECURITY.md), release notes in [CHANGELOG.md](CHANGELOG.md), and community norms in [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

---

## License and Maintainer

Distributed under the **MIT License**. See [LICENSE](LICENSE) for full terms.

Maintained by **Muhammad Luthfi Abdillah** ([@MasterPandaa](https://github.com/MasterPandaa)) &bull; [Portfolio](https://luthfiabdl.vercel.app/) &bull; [LinkedIn](https://www.linkedin.com/in/luthfiabdl/) &bull; [Kaggle](https://www.kaggle.com/pandaa12) &bull; [Email](mailto:luthfiabd.14@gmail.com)

*Disclaimer: Prompt-Engineering-Collection is an independent open-source academic corpus and is not officially affiliated with or endorsed by OpenAI, Windsurf, DeepSource, Bandit, or Semgrep.*
