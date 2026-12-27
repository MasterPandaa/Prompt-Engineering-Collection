# Security Policy

## Scope Distinction

This repository stores raw GPT-5 generated Python games so students, developers, and researchers can study AI code quality and Static Application Security Testing (SAST).

- **Archival LLM Dataset Samples (`Zeroshot/`, `Fewshot/`, `CoT/`, `Rolebased/`)**: Bugs, insecure patterns (`eval()`, weak randomness, unvalidated `pickle`), and syntax errors inside these 200 folders are preserved research data. Please **do not** report them as security vulnerabilities. Inspect them statically or run them only inside isolated containers or sandboxes.
- **Repository Tooling & Automation (`scripts/`, `.github/workflows/`)**: Security issues in verification scripts, GitHub Actions workflows, or repo automation are in scope for private reporting.

## Supported Versions

| Version / Path | Supported |
| :--- | :---: |
| `v1.x` (`scripts/`, `.github/`) | Yes |
| Archival dataset directories (200 runs) | Read-only snapshot |

## Reporting a Vulnerability

If you spot a security issue in repository scripts or CI workflows, report it privately via [GitHub Security Advisories](https://github.com/MasterPandaa/Prompt-Engineering-Collection/security/advisories/new) instead of opening a public issue.

- Do not include exploit payloads targeting third-party services.
- Include the file path, steps to reproduce, and expected impact.
- Maintainer contact: `luthfiabd.14@gmail.com` (target initial acknowledgement within 72 hours).
