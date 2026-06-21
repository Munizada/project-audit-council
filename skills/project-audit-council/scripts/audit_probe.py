#!/usr/bin/env python3
"""Safe repository discovery helper for Project Audit Council."""

from __future__ import annotations

import argparse
import json
import os
from json import JSONDecodeError
from pathlib import Path
from typing import Any

IGNORED_DIRS = {
    ".git",
    "node_modules",
    "vendor",
    "dist",
    "build",
    ".next",
    ".nuxt",
    ".venv",
    "venv",
    "__pycache__",
    "target",
    "bin",
    "obj",
    ".gradle",
    ".idea",
    ".vscode",
    "coverage",
    ".turbo",
    ".cache",
}
LOCKFILE_TO_PM = {
    "pnpm-lock.yaml": "pnpm",
    "package-lock.json": "npm",
    "yarn.lock": "yarn",
    "bun.lockb": "bun",
    "composer.lock": "composer",
    "poetry.lock": "poetry",
    "Pipfile.lock": "pipenv",
    "Cargo.lock": "cargo",
    "go.sum": "go",
}
ENV_FILES = [".env", ".env.local", ".env.example", ".env.sample", "example.env"]
FRAMEWORK_HINTS = {
    "next": "next.js",
    "react": "react",
    "vue": "vue",
    "nuxt": "nuxt",
    "svelte": "svelte",
    "nestjs": "nestjs",
    "express": "express",
    "fastify": "fastify",
    "django": "django",
    "flask": "flask",
    "laravel": "laravel",
}
LANGUAGE_EXTENSIONS = {
    ".js": "javascript",
    ".cjs": "javascript",
    ".mjs": "javascript",
    ".ts": "typescript",
    ".tsx": "typescript",
    ".jsx": "javascript",
    ".py": "python",
    ".php": "php",
    ".go": "go",
    ".rs": "rust",
    ".java": "java",
    ".kt": "kotlin",
    ".cs": "dotnet",
    ".sql": "sql",
    ".sh": "shell",
    ".ps1": "powershell",
}


def rel(root: Path, path: Path) -> str:
    return path.relative_to(root).as_posix()


def unique_sorted(values: list[str]) -> list[str]:
    return sorted({value for value in values if value})


def parse_json_file(path: Path, root: Path, warnings: list[dict[str, str]]) -> dict[str, Any] | None:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except JSONDecodeError as exc:
        warnings.append(
            {
                "file": rel(root, path),
                "category": "invalid_json",
                "message": f"{exc.msg} at line {exc.lineno} column {exc.colno}",
            }
        )
    except OSError as exc:
        warnings.append(
            {
                "file": rel(root, path),
                "category": "read_error",
                "message": str(exc),
            }
        )
    return None


def iter_files(root: Path, max_files: int) -> tuple[list[Path], list[dict[str, str]], list[str]]:
    warnings: list[dict[str, str]] = []
    limitations: list[str] = []
    files: list[Path] = []

    def onerror(exc: OSError) -> None:
        filename = getattr(exc, "filename", None)
        warnings.append(
            {
                "file": rel(root, Path(filename)) if filename else ".",
                "category": "walk_error",
                "message": str(exc),
            }
        )

    for dirpath, dirnames, filenames in os.walk(root, topdown=True, onerror=onerror, followlinks=False):
        current = Path(dirpath)
        safe_dirnames: list[str] = []
        for dirname in sorted(dirnames):
            candidate = current / dirname
            if dirname in IGNORED_DIRS:
                continue
            if candidate.is_symlink():
                limitations.append(f"Skipped symlink directory: {rel(root, candidate)}")
                continue
            safe_dirnames.append(dirname)
        dirnames[:] = safe_dirnames

        for filename in sorted(filenames):
            if len(files) >= max_files:
                limitations.append(f"Stopped after sampling {max_files} files")
                return files, warnings, unique_sorted(limitations)
            path = current / filename
            if path.is_symlink():
                limitations.append(f"Skipped symlink file: {rel(root, path)}")
                continue
            files.append(path)
    return files, warnings, unique_sorted(limitations)


def detect_languages(files: list[Path]) -> list[str]:
    languages = [LANGUAGE_EXTENSIONS.get(path.suffix.lower(), "") for path in files]
    if any(path.name == "package.json" for path in files):
        languages.extend(["javascript"])
    if any(path.name == "pyproject.toml" for path in files):
        languages.extend(["python"])
    return unique_sorted(languages)


def detect_package_managers(root: Path, files: list[Path]) -> list[str]:
    managers = [LOCKFILE_TO_PM[path.name] for path in files if path.name in LOCKFILE_TO_PM]
    if any(path.name == "package.json" for path in files) and not managers:
        managers.append("node-unknown")
    return unique_sorted(managers)


def detect_frameworks(package_json: dict[str, Any] | None) -> list[str]:
    if not package_json:
        return []
    dependencies = {}
    for key in ("dependencies", "devDependencies", "peerDependencies", "optionalDependencies"):
        value = package_json.get(key)
        if isinstance(value, dict):
            dependencies.update(value)
    frameworks = [label for key, label in FRAMEWORK_HINTS.items() if key in dependencies]
    return unique_sorted(frameworks)


def detect_config_files(root: Path, files: list[Path]) -> list[str]:
    config_names = {
        "package.json",
        "pyproject.toml",
        "requirements.txt",
        "composer.json",
        "Cargo.toml",
        "go.mod",
        "Dockerfile",
        "docker-compose.yml",
        "compose.yml",
        "tsconfig.json",
        "next.config.js",
        "next.config.mjs",
        "next.config.ts",
    }
    return unique_sorted(
        rel(root, path)
        for path in files
        if path.name in config_names or ".github/workflows" in rel(root, path)
    )


def important_files(root: Path, files: list[Path]) -> list[str]:
    results: list[str] = []
    for path in files:
        relative = rel(root, path)
        if relative in {"README.md", "AGENTS.md", "CLAUDE.md", "package.json", "composer.json", "pyproject.toml", "Cargo.toml", "go.mod"}:
            results.append(relative)
        elif relative.startswith(".github/workflows/"):
            results.append(relative)
        elif path.name in {"Dockerfile", ".env.example", "tsconfig.json"}:
            results.append(relative)
    return unique_sorted(results)[:200]


def node_invocation(root: Path, package_root: Path, package_manager: str, name: str) -> str:
    if package_root == root:
        return f"npm run {name}" if package_manager in {"npm", "node-unknown"} else f"{package_manager} {name}"
    prefix = rel(root, package_root)
    if package_manager in {"npm", "node-unknown"}:
        return f"npm --prefix {prefix} run {name}"
    return f"{package_manager} --dir {prefix} {name}"


def classify_command(
    name: str,
    command: str,
    invocation: str,
    categories: dict[str, list[str]],
) -> None:
    normalized_name = name.lower()
    normalized_command = command.lower()

    if normalized_name == "format:check":
        categories["read_only_commands"].append(invocation)
        return
    if normalized_name == "format" or "--write" in normalized_command:
        categories["potentially_mutating_commands"].append(invocation)
        return
    if normalized_name in {"lint", "check", "test", "test:ci", "build", "typecheck"}:
        categories["verification_commands_with_local_artifacts"].append(invocation)
        return
    if "audit" in normalized_name or "audit" in normalized_command:
        categories["network_dependent_commands"].append(invocation)
        return
    if any(token in normalized_command for token in ["deploy", "publish", "release", "curl ", "invoke-webrequest", "aws ", "gh release"]):
        categories["external_service_commands"].append(invocation)
        return
    if any(token in normalized_command for token in ["migrate", "migration", "seed", "db push", "db:push"]):
        categories["potentially_mutating_commands"].append(invocation)
        return
    if any(token in normalized_command for token in ["rm -rf", "del /s", "git push --force", "git reset --hard", "drop database", "truncate "]):
        categories["destructive_or_disallowed_commands"].append(invocation)
        return
    categories["unknown_commands_requiring_review"].append(invocation)


def package_manager_for_package(root: Path, package_root: Path, package_managers: list[str]) -> str:
    if (package_root / "pnpm-lock.yaml").exists():
        return "pnpm"
    if (package_root / "package-lock.json").exists():
        return "npm"
    if (package_root / "yarn.lock").exists():
        return "yarn"
    if (package_root / "bun.lockb").exists():
        return "bun"
    if package_root == root and package_managers:
        return package_managers[0]
    return "node-unknown"


def build_command_categories(
    root: Path,
    package_managers: list[str],
    package_json_files: list[tuple[Path, dict[str, Any]]],
) -> tuple[dict[str, list[str]], list[str]]:
    categories: dict[str, list[str]] = {
        "read_only_commands": [],
        "verification_commands_with_local_artifacts": [],
        "potentially_mutating_commands": [],
        "dependency_install_commands": [],
        "network_dependent_commands": [],
        "external_service_commands": [],
        "destructive_or_disallowed_commands": [],
        "unknown_commands_requiring_review": [],
    }

    human_review_required: list[str] = []
    if not package_json_files:
        return categories, human_review_required

    for package_path, package_json in package_json_files:
        package_root = package_path.parent
        package_manager = package_manager_for_package(root, package_root, package_managers)
        package_prefix = "" if package_root == root else f"{rel(root, package_root)}: "
        install_commands = {
            "pnpm": "pnpm install --frozen-lockfile",
            "npm": "npm ci",
            "yarn": "yarn install --frozen-lockfile",
            "bun": "bun install --frozen-lockfile",
            "node-unknown": "npm install",
        }
        install = install_commands.get(package_manager)
        if install:
            install_invocation = install if package_root == root else f"{package_prefix}{install}"
            categories["dependency_install_commands"].append(install_invocation)
            human_review_required.append(f"{install_invocation} may modify dependency folders, caches, or lockfiles and requires command-policy review")

        scripts = package_json.get("scripts", {})
        if isinstance(scripts, dict):
            for name, command in sorted(scripts.items()):
                if isinstance(command, str):
                    classify_command(name, command, node_invocation(root, package_root, package_manager, name), categories)

        audit_command = None
        if package_manager == "pnpm":
            audit_command = "pnpm audit"
        elif package_manager in {"npm", "node-unknown"}:
            audit_command = "npm audit"
        elif package_manager == "yarn":
            audit_command = "yarn npm audit"
        elif package_manager == "bun":
            audit_command = "bun audit"
        if audit_command:
            categories["network_dependent_commands"].append(audit_command if package_root == root else f"{package_prefix}{audit_command}")

    if categories["verification_commands_with_local_artifacts"]:
        human_review_required.append("Verification commands such as lint, test, build, and typecheck can create local caches or build artifacts")
    if categories["unknown_commands_requiring_review"]:
        human_review_required.append("Unknown commands require manual review before execution")

    return {key: unique_sorted(value) for key, value in categories.items()}, unique_sorted(human_review_required)


def detect(root: Path, max_files: int) -> dict[str, Any]:
    files, parsing_warnings, limitations = iter_files(root, max_files=max_files)
    languages = detect_languages(files)
    package_managers = detect_package_managers(root, files)
    lockfiles = unique_sorted(path.name for path in files if path.name in LOCKFILE_TO_PM)
    env_files = unique_sorted(path.name for path in files if path.name in ENV_FILES)

    package_json_files: list[tuple[Path, dict[str, Any]]] = []
    for package_json_path in sorted(path for path in files if path.name == "package.json"):
        package_json = parse_json_file(package_json_path, root, parsing_warnings)
        if package_json is not None:
            package_json_files.append((package_json_path, package_json))
    frameworks = unique_sorted(framework for _, package_json in package_json_files for framework in detect_frameworks(package_json))
    command_categories, human_review_required = build_command_categories(root, package_managers, package_json_files)

    stack = unique_sorted(
        list(languages)
        + list(frameworks)
        + [manager for manager in package_managers if manager != "node-unknown"]
    )
    evidence = unique_sorted(
        [rel(root, path) for path in files if path.name in {"package.json", "pyproject.toml", "composer.json", "Cargo.toml", "go.mod"}]
        + lockfiles
        + env_files
    )
    limitations.extend(
        [
            "The probe is read-only and does not execute suggested commands",
            "Final command execution decisions must follow the skill command policy",
        ]
    )
    if parsing_warnings:
        human_review_required.append("Parsing warnings were recorded and should be reviewed before trusting stack detection")

    return {
        "root": str(root),
        "file_count_sampled": len(files),
        "stack": stack,
        "languages": languages,
        "package_managers": package_managers,
        "frameworks": frameworks,
        "config_files": detect_config_files(root, files),
        "important_files": important_files(root, files),
        "lockfiles": lockfiles,
        "env_files_present": env_files,
        "command_categories": command_categories,
        "parsing_warnings": parsing_warnings,
        "limitations": unique_sorted(limitations),
        "evidence": evidence,
        "human_review_required": unique_sorted(human_review_required),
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
        print(f"Stack: {', '.join(result['stack']) or 'none'}")
        print(f"Package managers: {', '.join(result['package_managers']) or 'none'}")
        print(f"Frameworks: {', '.join(result['frameworks']) or 'none'}")
        print("\nCommand categories:")
        for category, commands in result["command_categories"].items():
            print(f"  {category}:")
            for command in commands:
                print(f"    - {command}")
        if result["parsing_warnings"]:
            print("\nParsing warnings:")
            for warning in result["parsing_warnings"]:
                print(f"  - {warning['file']}: {warning['category']} - {warning['message']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
