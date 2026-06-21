#!/usr/bin/env python3
"""Safe repository discovery helper for Project Audit Council.

This script does not modify files, install dependencies, call external services,
or run project build/test commands. It only inspects the filesystem and prints a
summary plus suggested commands an agent may choose to run with user approval.
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
from typing import Any, Dict, Iterable, List

IGNORED_DIRS = {
    ".git", "node_modules", "vendor", "dist", "build", ".next", ".nuxt",
    ".venv", "venv", "__pycache__", "target", "bin", "obj", ".gradle",
    ".idea", ".vscode", "coverage", ".turbo", ".cache"
}

SIGNAL_FILES = {
    "node": ["package.json"],
    "python": ["pyproject.toml", "requirements.txt", "setup.py", "Pipfile"],
    "php": ["composer.json"],
    "rust": ["Cargo.toml"],
    "go": ["go.mod"],
    "java": ["pom.xml", "build.gradle", "settings.gradle"],
    "dotnet": ["*.csproj", "*.sln"],
    "docker": ["Dockerfile", "docker-compose.yml", "compose.yml"],
    "ci": [".github/workflows", ".gitlab-ci.yml", "azure-pipelines.yml"],
    "database": ["prisma/schema.prisma", "drizzle.config.ts", "knexfile.js", "migrations", "database/migrations"],
}

LOCKFILES = [
    "pnpm-lock.yaml", "package-lock.json", "yarn.lock", "bun.lockb",
    "composer.lock", "poetry.lock", "Pipfile.lock", "Cargo.lock", "go.sum"
]

ENV_FILES = [".env", ".env.local", ".env.example", ".env.sample", "example.env"]


def iter_files(root: Path, max_files: int) -> Iterable[Path]:
    count = 0
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in IGNORED_DIRS]
        for filename in filenames:
            if count >= max_files:
                return
            p = Path(dirpath) / filename
            count += 1
            yield p


def rel(root: Path, path: Path) -> str:
    try:
        return str(path.relative_to(root)).replace("\\", "/")
    except ValueError:
        return str(path)


def load_json(path: Path) -> Dict[str, Any]:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {}


def detect_package_manager(root: Path) -> str | None:
    if (root / "pnpm-lock.yaml").exists():
        return "pnpm"
    if (root / "yarn.lock").exists():
        return "yarn"
    if (root / "bun.lockb").exists():
        return "bun"
    if (root / "package-lock.json").exists():
        return "npm"
    if (root / "package.json").exists():
        return "node-unknown"
    return None


def node_scripts(root: Path) -> Dict[str, str]:
    pkg = root / "package.json"
    if not pkg.exists():
        return {}
    data = load_json(pkg)
    scripts = data.get("scripts", {})
    return scripts if isinstance(scripts, dict) else {}


def suggest_node_commands(pm: str, scripts: Dict[str, str]) -> List[str]:
    run = {
        "pnpm": "pnpm",
        "npm": "npm run",
        "yarn": "yarn",
        "bun": "bun run",
        "node-unknown": "npm run",
    }.get(pm, "npm run")
    commands: List[str] = []
    install = {
        "pnpm": "pnpm install --frozen-lockfile",
        "npm": "npm ci",
        "yarn": "yarn install --frozen-lockfile",
        "bun": "bun install --frozen-lockfile",
        "node-unknown": "npm install",
    }.get(pm)
    if install:
        commands.append(install)
    for name in ["lint", "format:check", "format", "typecheck", "check", "test", "test:ci", "build", "audit"]:
        if name in scripts:
            if pm == "npm":
                commands.append(f"npm run {name}")
            else:
                commands.append(f"{run} {name}")
    if pm == "pnpm":
        commands.append("pnpm audit")
    elif pm == "npm":
        commands.append("npm audit")
    elif pm == "yarn":
        commands.append("yarn npm audit")
    elif pm == "bun":
        commands.append("bun audit")
    return list(dict.fromkeys(commands))


def detect(root: Path, max_files: int) -> Dict[str, Any]:
    all_files = list(iter_files(root, max_files=max_files))
    rel_files = [rel(root, p) for p in all_files]

    signals: Dict[str, List[str]] = {}
    for category, patterns in SIGNAL_FILES.items():
        hits: List[str] = []
        for pattern in patterns:
            if "*" in pattern:
                hits.extend(rel(root, p) for p in root.glob(pattern))
            else:
                p = root / pattern
                if p.exists():
                    hits.append(pattern)
        if hits:
            signals[category] = sorted(set(hits))

    lockfiles = [f for f in LOCKFILES if (root / f).exists()]
    env_files = [f for f in ENV_FILES if (root / f).exists()]
    pm = detect_package_manager(root)
    scripts = node_scripts(root)

    suggested_commands: List[str] = []
    if pm:
        suggested_commands.extend(suggest_node_commands(pm, scripts))
    if (root / "composer.json").exists():
        suggested_commands.extend(["composer validate", "composer audit"])
        if (root / "artisan").exists():
            suggested_commands.append("php artisan test")
        suggested_commands.extend(["vendor/bin/phpunit", "vendor/bin/pest", "vendor/bin/phpstan analyse", "vendor/bin/pint --test"])
    if (root / "pyproject.toml").exists() or (root / "requirements.txt").exists():
        suggested_commands.extend(["pytest", "ruff check .", "mypy .", "pip-audit", "bandit -r ."])
    if (root / "Cargo.toml").exists():
        suggested_commands.extend(["cargo check", "cargo test", "cargo clippy", "cargo audit"])
    if (root / "go.mod").exists():
        suggested_commands.extend(["go test ./...", "go vet ./...", "govulncheck ./..."])

    suggested_scanners = [
        "gitleaks detect --source . --verbose",
        "semgrep scan --config auto .",
        "trivy fs .",
    ]

    important_files = [
        f for f in rel_files
        if f in {"README.md", "AGENTS.md", "CLAUDE.md", "package.json", "composer.json", "pyproject.toml", "Cargo.toml", "go.mod"}
        or f.startswith(".github/workflows/")
        or f.startswith("prisma/")
        or f.endswith("schema.prisma")
        or f.endswith("Dockerfile")
        or f in {"docker-compose.yml", "compose.yml", ".env.example"}
    ]

    return {
        "root": str(root),
        "file_count_sampled": len(rel_files),
        "signals": signals,
        "package_manager": pm,
        "node_scripts": scripts,
        "lockfiles": lockfiles,
        "env_files_present": env_files,
        "important_files": sorted(set(important_files))[:200],
        "suggested_safe_commands_to_consider": suggested_commands,
        "suggested_optional_scanners_if_installed": suggested_scanners,
        "notes": [
            "This script is read-only.",
            "Suggested commands are not executed by this script.",
            "Review commands before running them in unknown repositories."
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Safe repository discovery for Project Audit Council")
    parser.add_argument("--root", default=".", help="Repository root to inspect")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument("--max-files", type=int, default=5000, help="Maximum files to sample")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    if not root.exists() or not root.is_dir():
        raise SystemExit(f"Root is not a directory: {root}")

    result = detect(root, args.max_files)

    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        print("Project Audit Council probe")
        print(f"Root: {result['root']}")
        print(f"Package manager: {result['package_manager']}")
        print(f"Signals: {', '.join(result['signals'].keys()) or 'none'}")
        print(f"Lockfiles: {', '.join(result['lockfiles']) or 'none'}")
        print(f"Env files present: {', '.join(result['env_files_present']) or 'none'}")
        print("\nSuggested commands to consider:")
        for cmd in result["suggested_safe_commands_to_consider"]:
            print(f"  - {cmd}")
        print("\nOptional scanners if installed:")
        for cmd in result["suggested_optional_scanners_if_installed"]:
            print(f"  - {cmd}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
