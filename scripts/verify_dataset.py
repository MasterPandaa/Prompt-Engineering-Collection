#!/usr/bin/env python3
"""Deterministic integrity verifier for Prompt-Engineering-Collection.

Stdlib-only (Python 3.10+). Scans strictly the five archival dataset roots so
utility scripts in scripts/ never inflate the published dataset Python count.
Exits 0 when every check passes and 1 on any violation.
"""

from __future__ import annotations

import argparse
import ast
import json
import re
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

STRATEGY_GROUPS = ("Zeroshot", "Fewshot", "CoT", "Rolebased")
EXPECTED_SERIES = ("Series-1", "Series-2", "Series-3", "Series-4", "Series-5")
EXPECTED_GAMES = {
    "Chess": 6,
    "Pacman": 3,
    "Pong": 3,
    "Snake": 3,
    "Tetris": 3,
}
DATASET_ROOTS = STRATEGY_GROUPS + ("Game-Experiments",)

EXPECTED_TOTAL_EXPERIMENTS = 218
EXPECTED_PY_COUNT = 223
EXPECTED_VALID_AST = 221
EXPECTED_SYNTAX_SPECIMENS = {
    "Fewshot/Series-4/Fewshot3/tetris.py",
    "Zeroshot/Series-1/Zeroshot4/main.py",
}
EXPECTED_EMPTY_DIRS = {
    "Game-Experiments/Chess/zero-chess-3",
    "Game-Experiments/Pacman/zero-pacman-1",
    "Zeroshot/Series-3/Zeroshot5",
}
EXPECTED_DEEPSOURCE_TOML = 199
EXPECTED_REQUIREMENTS_TXT = 192

BANNER_PATH = ROOT / "assets" / "hero-banner.png"
EXPECTED_BANNER_SIZE = (1600, 686)
MAX_BANNER_BYTES = 512_000

DOC_FILES = ("README.md", "CONTRIBUTING.md", "SECURITY.md", "CHANGELOG.md")
FORBIDDEN_PATH_TOKENS = ("file:///", "/home/antigravity", "C:\\Users\\")


def slugify_heading(text: str) -> str:
    """Approximate GitHub Flavored Markdown heading anchor slug."""
    cleaned = re.sub(r"`([^`]*)`", r"\1", text.strip().lower())
    cleaned = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cleaned)
    cleaned = re.sub(r"[^\w\s-]", "", cleaned, flags=re.UNICODE)
    cleaned = re.sub(r"[\s]+", "-", cleaned.strip())
    return cleaned


def collect_markdown_anchors(md_text: str) -> set[str]:
    anchors: set[str] = set()
    counts: dict[str, int] = {}
    in_fence = False
    for line in md_text.splitlines():
        if line.strip().startswith(("```", "~~~")):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = re.match(r"^#{1,6}\s+(.*?)\s*#*$", line)
        if not m:
            continue
        base = slugify_heading(m.group(1))
        if not base:
            continue
        idx = counts.get(base, 0)
        counts[base] = idx + 1
        anchors.add(base if idx == 0 else f"{base}-{idx}")
    return anchors


def strip_fenced_code(md_text: str) -> str:
    out: list[str] = []
    in_fence = False
    for line in md_text.splitlines():
        if line.strip().startswith(("```", "~~~")):
            in_fence = not in_fence
            continue
        if not in_fence:
            out.append(line)
    return "\n".join(out)


def read_png_dimensions(path: Path) -> tuple[int, int]:
    data = path.read_bytes()
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{path} is not a valid PNG file")
    ihdr_len, ihdr_type = struct.unpack(">I4s", data[8:16])
    if ihdr_type != b"IHDR" or ihdr_len != 13:
        raise ValueError(f"{path} has malformed PNG IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def verify_all() -> dict:
    errors: list[str] = []

    # 1. Dataset topology
    topology: dict[str, int] = {}
    experiment_dirs: list[Path] = []
    for group in STRATEGY_GROUPS:
        gpath = ROOT / group
        count = 0
        if not gpath.is_dir():
            errors.append(f"Missing strategy directory: {group}")
            continue
        for series in EXPECTED_SERIES:
            spath = gpath / series
            if not spath.is_dir():
                errors.append(f"Missing series directory: {group}/{series}")
                continue
            exps = sorted(d for d in spath.iterdir() if d.is_dir())
            if len(exps) != 10:
                errors.append(f"Expected 10 experiments in {group}/{series}, found {len(exps)}")
            experiment_dirs.extend(exps)
            count += len(exps)
        topology[group] = count

    game_root = ROOT / "Game-Experiments"
    game_count = 0
    if not game_root.is_dir():
        errors.append("Missing directory: Game-Experiments")
    else:
        for game, expected in EXPECTED_GAMES.items():
            gp = game_root / game
            if not gp.is_dir():
                errors.append(f"Missing game directory: Game-Experiments/{game}")
                continue
            exps = sorted(d for d in gp.iterdir() if d.is_dir())
            if len(exps) != expected:
                errors.append(
                    f"Expected {expected} experiments in Game-Experiments/{game}, found {len(exps)}"
                )
            experiment_dirs.extend(exps)
            game_count += len(exps)
    topology["Game-Experiments"] = game_count

    total_experiments = sum(topology.values())
    if total_experiments != EXPECTED_TOTAL_EXPERIMENTS:
        errors.append(
            f"Expected {EXPECTED_TOTAL_EXPERIMENTS} experiment directories, found {total_experiments}"
        )

    # 2. Python files, LOC, AST validity, empty dirs
    py_files: list[Path] = []
    ds_count = 0
    req_count = 0
    for rname in DATASET_ROOTS:
        rpath = ROOT / rname
        if not rpath.is_dir():
            continue
        py_files.extend(sorted(rpath.rglob("*.py")))
        ds_count += sum(1 for _ in rpath.rglob(".deepsource.toml"))
        req_count += sum(1 for _ in rpath.rglob("requirements.txt"))

    if len(py_files) != EXPECTED_PY_COUNT:
        errors.append(f"Expected {EXPECTED_PY_COUNT} dataset .py files, found {len(py_files)}")

    valid_ast = 0
    syntax_specimens: set[str] = set()
    total_loc = 0
    for pf in py_files:
        text = pf.read_text(encoding="utf-8", errors="replace")
        total_loc += len(text.splitlines())
        try:
            ast.parse(text)
            valid_ast += 1
        except SyntaxError:
            syntax_specimens.add(pf.relative_to(ROOT).as_posix())

    if valid_ast != EXPECTED_VALID_AST:
        errors.append(f"Expected {EXPECTED_VALID_AST} valid Python AST files, found {valid_ast}")
    if syntax_specimens != EXPECTED_SYNTAX_SPECIMENS:
        errors.append(
            f"Syntax-error specimens mismatch: expected {sorted(EXPECTED_SYNTAX_SPECIMENS)}, "
            f"found {sorted(syntax_specimens)}"
        )

    empty_dirs = {
        d.relative_to(ROOT).as_posix()
        for d in experiment_dirs
        if not any(d.rglob("*.py"))
    }
    if empty_dirs != EXPECTED_EMPTY_DIRS:
        errors.append(
            f"Empty experiment directories mismatch: expected {sorted(EXPECTED_EMPTY_DIRS)}, "
            f"found {sorted(empty_dirs)}"
        )

    # 3. Config inventory
    if ds_count != EXPECTED_DEEPSOURCE_TOML:
        errors.append(f"Expected {EXPECTED_DEEPSOURCE_TOML} .deepsource.toml files, found {ds_count}")
    if req_count != EXPECTED_REQUIREMENTS_TXT:
        errors.append(f"Expected {EXPECTED_REQUIREMENTS_TXT} requirements.txt files, found {req_count}")

    # 4. Hero banner check
    banner_info: dict[str, object] = {"exists": BANNER_PATH.is_file()}
    if not BANNER_PATH.is_file():
        errors.append("Missing hero banner: assets/hero-banner.png")
    else:
        b_bytes = BANNER_PATH.stat().st_size
        bw, bh = read_png_dimensions(BANNER_PATH)
        banner_info.update({"width": bw, "height": bh, "bytes": b_bytes})
        if (bw, bh) != EXPECTED_BANNER_SIZE:
            errors.append(f"Expected banner size {EXPECTED_BANNER_SIZE}, found {(bw, bh)}")
        if b_bytes >= MAX_BANNER_BYTES:
            errors.append(f"Banner size {b_bytes} bytes exceeds limit {MAX_BANNER_BYTES}")

    # 5. Stray bytecode check across entire repository (excluding .git)
    stray_bytecode = sorted(
        p.relative_to(ROOT).as_posix()
        for p in ROOT.rglob("*")
        if ".git" not in p.parts and (p.name == "__pycache__" or p.suffix in {".pyc", ".pyo"})
    )
    if stray_bytecode:
        errors.append(f"Stray bytecode artifacts found: {stray_bytecode}")

    # 6. Documentation integrity checks
    broken_links: list[str] = []
    forbidden_hits: list[str] = []
    broken_anchors: list[str] = []

    for doc_name in DOC_FILES:
        doc_path = ROOT / doc_name
        if not doc_path.is_file():
            errors.append(f"Missing required documentation file: {doc_name}")
            continue
        raw_text = doc_path.read_text(encoding="utf-8")
        for token in FORBIDDEN_PATH_TOKENS:
            if token in raw_text:
                forbidden_hits.append(f"{doc_name}: contains '{token}'")

        prose = strip_fenced_code(raw_text)
        md_targets = re.findall(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)", prose)
        html_targets = re.findall(r'(?:src|href)=["\']([^"\']+)["\']', prose)
        anchors = collect_markdown_anchors(raw_text) if doc_name == "README.md" else set()

        for target in md_targets + html_targets:
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            if target.startswith("#"):
                if doc_name == "README.md":
                    slug = target[1:]
                    if slug not in anchors:
                        broken_anchors.append(f"{doc_name}: {target}")
                continue
            rel = target.split("#", 1)[0]
            if not rel:
                continue
            resolved = (doc_path.parent / rel).resolve()
            if not resolved.exists():
                broken_links.append(f"{doc_name}: {target}")

    errors.extend(f"Forbidden local path in {h}" for h in forbidden_hits)
    errors.extend(f"Broken relative link in {b}" for b in broken_links)
    errors.extend(f"Broken internal anchor in {a}" for a in broken_anchors)

    return {
        "ok": len(errors) == 0,
        "topology": topology,
        "total_experiments": total_experiments,
        "python_files": len(py_files),
        "valid_ast": valid_ast,
        "syntax_specimens": sorted(syntax_specimens),
        "empty_dirs": sorted(empty_dirs),
        "total_loc": total_loc,
        "deepsource_toml": ds_count,
        "requirements_txt": req_count,
        "banner": banner_info,
        "stray_bytecode_count": len(stray_bytecode),
        "broken_links_count": len(broken_links) + len(broken_anchors),
        "forbidden_path_hits": len(forbidden_hits),
        "errors": errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify Prompt-Engineering-Collection integrity.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output instead of summary text.")
    args = parser.parse_args()

    report = verify_all()

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print("Prompt-Engineering-Collection Verification Summary")
        print("-" * 52)
        for group, count in report["topology"].items():
            print(f"  {group:<20} {count:>3} experiment directories")
        print(f"  {'Total Experiments':<20} {report['total_experiments']:>3}")
        print(f"  {'Python Files':<20} {report['python_files']:>3} ({report['total_loc']:,} LOC)")
        print(
            f"  {'AST Validity':<20} {report['valid_ast']:>3} valid / "
            f"{len(report['syntax_specimens'])} archival syntax specimens"
        )
        print(f"  {'Empty Run Dirs':<20} {len(report['empty_dirs']):>3} archival directories")
        print(f"  {'.deepsource.toml':<20} {report['deepsource_toml']:>3}")
        print(f"  {'requirements.txt':<20} {report['requirements_txt']:>3}")
        b = report["banner"]
        if b.get("exists"):
            print(
                f"  {'Hero Banner':<20} {b['width']}x{b['height']} px "
                f"({b['bytes'] / 1024:.1f} KB)"
            )
        print("-" * 52)

        if report["ok"]:
            print(
                f"PASS: {report['total_experiments']} experiment directories, "
                f"{report['python_files']} Python files "
                f"({report['valid_ast']} valid AST, "
                f"{len(report['syntax_specimens'])} archival syntax specimens), "
                f"{report['broken_links_count']} broken doc links, "
                f"{report['stray_bytecode_count']} stray bytecode files."
            )
        else:
            print("FAIL:")
            for err in report["errors"]:
                print(f"  - {err}")

    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
