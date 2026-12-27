# Changelog

All notable changes to **Prompt-Engineering-Collection** are documented in this file. The project follows [Semantic Versioning](https://semver.org/) for tooling, documentation, and governance while keeping the 200 published dataset directories frozen.

```mermaid
flowchart LR
    c1["Nov 2025<br/>200-Run SAST Corpus"]
    --> c2["v1.0.0 (Dec 2026)<br/>CI & Community Health"]
    --> c3["v1.1.0<br/>Pure 200-Run Corpus"]
    --> c4["v1.2.0 (Latest)<br/>Learner-Friendly Docs"]

    classDef default fill:#161b22,stroke:#30363d,stroke-width:1px,color:#e6edf3;
    classDef latest fill:#0f2922,stroke:#10b981,stroke-width:1.5px,color:#e6edf3;
    class c4 latest;
```

## [v1.2.0] - 2026-12-28

### Highlights

Reframed documentation, issue templates, and repository metadata so students, junior developers, junior AI learners, and everyday LLM users can understand and compare the 200 GPT-5 experiments in under a minute.

### Added & Optimized

- **Learner-Focused `README.md`**: Added a top-level Prompt Strategy Cheat Sheet, 30-second side-by-side Pong links, a plain-English SAST primer, and a 5-segment audience table covering students, junior developers, junior AI learners, everyday LLM users, and researchers.
- **Anti-Slop Copy Pass (`README.md`)**: Removed stiff nominalizations and cross-section repetition while preserving all 200-run metrics, Table 2/3 counts, BibTeX metadata, and honest study limits verbatim.
- **Onboarding Governance (`CONTRIBUTING.md`, `SECURITY.md`, `.github/ISSUE_TEMPLATE/`)**: Clarified beginner-safe contribution paths, sandbox warnings, and Discussions Q&A routing while keeping strict dataset immutability rules.
- **Discovery Metadata**: Updated GitHub About description to lead with the "Act as a Senior Dev" hook and expanded topics to 20 search-friendly tags for learners and developers.

### Fixed & Cleaned

- **Maintainer Portfolio Link (`README.md`)**: Replaced outdated Railway URL with the canonical Vercel site (`https://luthfiabdl.vercel.app/`).

---

## [v1.1.0] - 2026-12-27

### Highlights

Aligns the repository strictly 1:1 with the published **200-experiment** SISTEMASI paper (*Vol. 15 No. 5, pp. 1873–1885, May 2026*) by removing auxiliary game experiments and embedding the official DeepSource findings (**6,932 issues** across 7 categories).

### Added & Optimized

- **Published Paper Results (`README.md`)**: Integrated exact Table 2 category counts (6,932 total issues across 7 DeepSource categories), Table 3 severity distributions, methodology specs (GPT-5 High-Reasoning via Windsurf), and Section 5 study limitations.
- **Citation Metadata (`README.md`)**: Corrected BibTeX entry with co-author Tikaridha Hardiani, page range `1873--1885`, publication month `may`, ISSN `2540-9719`, DOI, and OJS article URL.
- **Hero Banner (`assets/hero-banner.png`)**: Updated subtitle to specify GPT-5 generated Python code quality across 200 prompting experiments (1600x686, 299.5 KB).
- **Verifier Guard (`scripts/verify_dataset.py`)**: Tightened invariants to strictly 200 experiment directories, 207 Python files (72,612 LOC, 205 valid AST), 1 empty-run directory, and explicit exclusion of auxiliary `Game-Experiments/`.

### Removed

- **Auxiliary Corpus (`Game-Experiments/`)**: Removed 18 out-of-scope game-generation directories so the repository matches only the 200 experiments evaluated in the published journal paper.

---

## [v1.0.0] - 2026-12-27

### Highlights

Established the first verified public release with an anti-slop hero banner, automated dataset integrity CI, and 100% GitHub community health governance.

### Added & Optimized

- **Hero Visual (`assets/hero-banner.png`)**: Deployed a 1600x686 Precision Industrial Instrument banner replacing cluttered SVG mockups with clean editorial typography and physical studio imagery.
- **Verification Suite (`scripts/verify_dataset.py`)**: Added a stdlib-only Python verifier auditing experiment topology, Python AST specimens, banner dimensions, bytecode hygiene, and documentation links.
- **CI Workflow (`.github/workflows/verify-dataset.yml`)**: Configured automated GitHub Actions verification on pushes and pull requests to `main`, providing live status for the README badge.
- **Community Health Suite**: Added `LICENSE` (MIT), `CODE_OF_CONDUCT.md` (Contributor Covenant v2.1), `SECURITY.md`, `CONTRIBUTING.md`, PR template, and structured GitHub Issue Forms reaching 100% community profile health.
- **Git Hygiene (`.gitignore`)**: Added Python bytecode, virtualenv, local SAST output, and OS metadata exclusions.

### Fixed & Cleaned

- **Legacy Banner Assets**: Removed superseded `assets/banner.svg` and `assets/banner-architecture.svg`.
- **Stray Bytecode Cache**: Removed committed `chess.cpython-314.pyc` cache while preserving all archival `.py` files untouched.

---

## Original Experiment Corpus Capture (Nov 2025)

### Added & Optimized

- **Prompt Strategy Series**: Archived 200 standalone GPT-5 generated Python repositories across `Zeroshot`, `Fewshot`, `CoT`, and `Rolebased` (5 complexity series x 10 runs each), including 199 `.deepsource.toml` analyzer configs and 192 `requirements.txt` manifests.
