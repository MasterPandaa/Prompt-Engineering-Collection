# Contributing

Thank you for helping make **Prompt-Engineering-Collection** clearer and easier to reuse for students, junior developers, and researchers.

## Dataset Immutability Rule

All 200 experiment directories across `Zeroshot/`, `Fewshot/`, `CoT/`, and `Rolebased/` are a frozen archival snapshot tied to the published paper *SAST Implementation for Evaluating LLM-Generated Code Quality using Prompt Engineering* (Abdillah & Hardiani, *SISTEMASI: Jurnal Sistem Informasi*, Vol. 15 No. 5, pp. 1873–1885, May 2026, DOI `10.32520/stmsi.v15i5.6395`).

- **Do not edit, reformat, or fix** any of the 207 archival `.py` files, including the 2 raw GPT-5 syntax-error specimens (`Zeroshot/Series-1/Zeroshot4/main.py` and `Fewshot/Series-4/Fewshot3/tetris.py`).
- **Do not populate or delete** the 1 archival empty-run directory (`Zeroshot/Series-3/Zeroshot5`).
- Changing those files breaks comparison with the published DeepSource counts (6,932 issues).

## Welcome Contributions

- Beginner-friendly walkthroughs, annotated reading guides, or glossary improvements for students and junior developers.
- Reproducible cross-tool SAST scripts or parsers (for Bandit, Semgrep, SonarQube, or Ruff) placed outside the 4 dataset folders.
- Documentation clarity fixes, citation updates, or improvements to `scripts/verify_dataset.py` and `.github/workflows/verify-dataset.yml`.

## Pull Request Workflow

1. Fork the repository and create a branch from `main` (e.g., `docs/clarify-scanner-flags` or `feat/semgrep-runner`).
2. Keep changes focused. Leave out local scan outputs (`sast-report.json`), `__pycache__/`, and virtual environments.
3. Run the verification script locally before committing:

```bash
python3 scripts/verify_dataset.py
```

4. Confirm it exits with code `0` and paste its summary output into your pull request description.
5. Open a pull request against `main` using the PR checklist.

## Commit Style

Use short Conventional Commits prefixes (`docs:`, `feat:`, `fix:`, `chore:`, `ci:`).

## Code of Conduct

All contributors follow [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
