# Contributing

Thank you for helping improve the reproducibility and tooling around **Prompt-Engineering-Collection**.

## Dataset Immutability Rule

All 200 experiment directories across `Zeroshot/`, `Fewshot/`, `CoT/`, and `Rolebased/` are an immutable archival snapshot linked to the published study *SAST Implementation for Evaluating LLM-Generated Code Quality using Prompt Engineering* (Abdillah & Hardiani, *SISTEMASI: Jurnal Sistem Informasi*, Vol. 15 No. 5, pp. 1873–1885, May 2026, DOI `10.32520/stmsi.v15i5.6395`).

- **Do not edit, reformat, or fix** any of the 207 archival `.py` files, including the 2 raw GPT-5 syntax-error specimens (`Zeroshot/Series-1/Zeroshot4/main.py` and `Fewshot/Series-4/Fewshot3/tetris.py`).
- **Do not populate or delete** the 1 archival empty-run directory (`Zeroshot/Series-3/Zeroshot5`).
- Altering dataset contents invalidates comparability with the published DeepSource findings (6,932 issues).

## Welcome Contributions

- Reproducible cross-tool SAST evaluation harnesses or parser scripts (for Bandit, Semgrep, SonarQube, or Ruff).
- Documentation clarifications, citation metadata fixes, and academic replication guides.
- Improvements to `scripts/verify_dataset.py` or `.github/workflows/verify-dataset.yml`.

## Pull Request Workflow

1. Fork the repository and create a branch from `main` (e.g., `docs/clarify-scanner-flags` or `feat/semgrep-runner`).
2. Keep changes focused and exclude local scan outputs (`sast-report.json`), `__pycache__/`, or virtual environments.
3. Run the deterministic verification suite locally before committing:

```bash
python3 scripts/verify_dataset.py
```

4. Ensure the verifier exits with code `0` and paste its summary output into your pull request description.
5. Open a pull request against `main` using the PR checklist.

## Commit Style

Use concise Conventional Commits prefixes (`docs:`, `feat:`, `fix:`, `chore:`, `ci:`).

## Code of Conduct

All contributors are expected to follow [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
