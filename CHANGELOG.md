# Changelog

All notable changes to **Prompt-Engineering-Collection** are documented in this file. The project follows [Semantic Versioning](https://semver.org/) for tooling, documentation, and release packaging while preserving the 218 archival dataset directories unchanged.

```mermaid
flowchart LR
    c1["Nov 2025<br/>200-Run SAST Corpus"]
    --> c2["Oct 2026<br/>Game-Experiments (+18)"]
    --> c3["v1.0.0 (Dec 2026)<br/>Verified Public Release"]

    classDef default fill:#161b22,stroke:#30363d,stroke-width:1px,color:#e6edf3;
    classDef latest fill:#0f2922,stroke:#10b981,stroke-width:1.5px,color:#e6edf3;
    class c3 latest;
```

## [v1.0.0] - 2026-12-27

### Highlights

Establishes the first verified public release of **Prompt-Engineering-Collection** with an anti-slop hero banner, automated dataset integrity CI, and 100% GitHub community health governance.

### Added & Optimized

- **Hero Visual (`assets/hero-banner.png`)**: Deployed a 1600x686 Precision Industrial Instrument banner (300.2 KB), replacing cluttered SVG mockups with clean editorial typography and physical studio imagery.
- **Verification Suite (`scripts/verify_dataset.py`)**: Added a stdlib-only Python verifier auditing all 218 directories, 223 Python files, AST specimens, banner dimensions, bytecode hygiene, and documentation links with deterministic exit codes.
- **CI Workflow (`.github/workflows/verify-dataset.yml`)**: Configured automated GitHub Actions verification on pushes and pull requests to `main`, providing live machine-checked status for the README badge.
- **Community Health Suite**: Added `LICENSE` (MIT), `CODE_OF_CONDUCT.md` (Contributor Covenant v2.1), `SECURITY.md`, `CONTRIBUTING.md`, PR template, and structured GitHub Issue Forms to reach 100% community profile health.
- **README Overhaul (`README.md`)**: Rewrote documentation in consistent English with verified per-strategy metrics, a native Mermaid evaluation pipeline, runnable quickstart commands, explicit archival caveats, and BibTeX citation.
- **Git Hygiene (`.gitignore`)**: Added Python bytecode, virtualenv, local SAST output, and OS metadata exclusions to prevent future repository pollution.

### Fixed & Cleaned

- **Legacy Banner Assets**: Removed superseded `assets/banner.svg` and `assets/banner-architecture.svg` to eliminate outdated duplicate visuals.
- **Stray Bytecode Cache**: Removed `Game-Experiments/Chess/few-chess-1/__pycache__/chess.cpython-314.pyc` while preserving the original `chess.py` dataset file untouched.

---

## Pre-Release Repository Consolidation (Oct 2026)

### Added & Optimized

- **Game-Experiments Archive**: Merged 18 archived game-generation repositories across Chess, Pacman, Pong, Snake, and Tetris with preserved git histories, expanding the consolidated corpus from 200 to 218 experiment directories.
- **Primary SAST Documentation**: Published initial repository organization tables and citation metadata for *SISTEMASI: Jurnal Sistem Informasi*, Vol. 15 No. 5 (2026), DOI `10.32520/stmsi.v15i5.6395`.

---

## Original Experiment Corpus Capture (Nov 2025)

### Added & Optimized

- **Prompt Strategy Series**: Archived 200 standalone LLM-generated Python repositories across `Zeroshot`, `Fewshot`, `CoT`, and `Rolebased` (5 complexity series x 10 runs each), including 199 `.deepsource.toml` analyzer configs and 192 `requirements.txt` manifests.
