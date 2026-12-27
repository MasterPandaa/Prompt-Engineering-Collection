# Contributing

Thank you for helping improve the reproducibility and tooling around **Prompt-Engineering-Collection**.

## Dataset Immutability Rule

All 218 experiment directories across `Zeroshot/`, `Fewshot/`, `CoT/`, `Rolebased/`, and `Game-Experiments/` are an immutable archival snapshot linked to the published study in *SISTEMASI: Jurnal Sistem Informasi*, Vol. 15 No. 5 (2026), DOI `10.32520/stmsi.v15i5.6395`.

- **Do not edit, reformat, or fix** any of the 223 archival `.py` files, including the 2 raw LLM syntax-error specimens (`Zeroshot/Series-1/Zeroshot4/main.py` and `Fewshot/Series-4/Fewshot3/tetris.py`).
- **Do not populate or delete** the 3 archival empty-run directories (`Zeroshot/Series-3/Zeroshot5`, `Game-Experiments/Chess/zero-chess-3`, `Game-Experiments/Pacman/zero-pacman-1`).
- Altering dataset contents invalidates comparability with the published empirical findings.

## Welcome Contributions

- Reproducible SAST evaluation harnesses or parser scripts (for Bandit, Semgrep, Ruff, or DeepSource).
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
