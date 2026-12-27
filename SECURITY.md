# Security Policy

## Scope Distinction

This repository archives raw LLM-generated Python programs strictly for empirical Static Application Security Testing (SAST) research.

- **Archival LLM Dataset Samples (`Zeroshot/`, `Fewshot/`, `CoT/`, `Rolebased/`, `Game-Experiments/`)**: Bugs, insecure patterns, syntax errors, and static-analysis findings inside these 218 directories are intentional, preserved research artifacts. Please **do not** open vulnerability reports for findings inside the dataset samples. Inspect them statically or execute them only inside isolated sandboxes.
- **Repository Tooling & Automation (`scripts/`, `.github/workflows/`)**: Security issues in verification scripts, GitHub Actions workflows, or repository automation are in scope for disclosure.

## Supported Versions

| Version / Path | Supported |
| :--- | :---: |
| `v1.0.x` (`scripts/`, `.github/`) | Yes |
| Archival dataset directories (218 runs) | Read-only snapshot |

## Reporting a Vulnerability

If you discover a security issue in repository tooling or CI workflows, please report it privately through [GitHub Security Advisories](https://github.com/MasterPandaa/Prompt-Engineering-Collection/security/advisories/new) rather than opening a public issue.

- Do not include exploit payloads targeting third-party services.
- Include the affected file path, reproduction steps, and expected impact.
- Maintainer contact: `luthfiabd.14@gmail.com` (target initial acknowledgement within 72 hours).
