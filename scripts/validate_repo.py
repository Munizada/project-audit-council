#!/usr/bin/env python3
"""Validate the public packaging of Project Audit Council."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO_URL = "https://github.com/Munizada/project-audit-council"
PROFILE_URL = "https://github.com/Munizada"
ISSUES_URL = f"{REPO_URL}/issues"
SECURITY_URL = f"{REPO_URL}/security"
VERSION = "0.1.0"

REQUIRED_FILES = [
    ".agents/plugins/marketplace.json",
    ".claude-plugin/marketplace.json",
    ".claude-plugin/plugin.json",
    ".codex-plugin/plugin.json",
    ".github/CODEOWNERS",
    ".github/workflows/release.yml",
    ".github/workflows/validate.yml",
    ".github/ISSUE_TEMPLATE/bug_report.yml",
    ".github/ISSUE_TEMPLATE/compatibility_report.yml",
    ".github/ISSUE_TEMPLATE/config.yml",
    ".github/ISSUE_TEMPLATE/feature_request.yml",
    ".github/pull_request_template.md",
    "AGENTS.md",
    "CHANGELOG.md",
    "CLAUDE.md",
    "CODE_OF_CONDUCT.md",
    "CONTRIBUTING.md",
    "LICENSE",
    "README.md",
    "SECURITY.md",
    "assets/banner.svg",
    "assets/icon.svg",
    "assets/social-preview.svg",
    "docs/ARCHITECTURE.md",
    "docs/COMPATIBILITY.md",
    "docs/DEVELOPMENT.md",
    "docs/GITHUB_PUBLISHING.md",
    "docs/INSTALLATION.md",
    "docs/RELEASING.md",
    "docs/releases/v0.1.0.md",
    "examples/sample-report-skeleton.md",
    "examples/usage.md",
    "plugins/project-audit-council/.codex-plugin/plugin.json",
    "plugins/project-audit-council/skills/project-audit-council/SKILL.md",
    "scripts/build_release.py",
    "scripts/install-claude.ps1",
    "scripts/install-claude.sh",
    "scripts/install-codex.ps1",
    "scripts/install-codex.sh",
    "skills/project-audit-council/SKILL.md",
    "skills/project-audit-council/references/report-template.md",
    "skills/project-audit-council/references/severity-model.md",
    "skills/project-audit-council/scripts/audit_probe.py",
]

TEXT_EXTENSIONS = {
    ".json",
    ".md",
    ".ps1",
    ".py",
    ".sh",
    ".svg",
    ".txt",
    ".yaml",
    ".yml",
}
PLACEHOLDER_RE = re.compile(
    r"YOUR_GITHUB_USERNAME|YOUR_USERNAME|YOUR_NAME|SEU_USUARIO|SEU_USUARIO_GITHUB|REPOSITORY_OWNER",
    re.IGNORECASE,
)
ABSOLUTE_PATH_RE = re.compile(r"C:\\Users\\|/Users/|/home/[^/]+/")
PERSONAL_EMAIL_RE = re.compile(r"adagagagaqw@yahoo\.com", re.IGNORECASE)
SENSITIVE_NAME_RE = re.compile(
    r"(^|[\\/])(\.env(\..+)?" r"|id_rsa|credentials\.json|secrets\..+|.+\.(pem|key|p12|pfx))$",
    re.IGNORECASE,
)

failures: list[str] = []
warnings: list[str] = []
passes: list[str] = []


def fail(message: str) -> None:
    failures.append(message)


def warn(message: str) -> None:
    warnings.append(message)


def ok(message: str) -> None:
    passes.append(message)


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def load_json(path: Path) -> dict:
    return json.loads(read_text(path))


def iter_text_files() -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if ".git" in path.parts or "dist" in path.parts:
            continue
        if path.suffix.lower() in TEXT_EXTENSIONS or path.name in {"LICENSE"}:
            files.append(path)
    return files


def check_required_files() -> None:
    missing = [item for item in REQUIRED_FILES if not (ROOT / item).exists()]
    if missing:
        for item in missing:
            fail(f"Missing required file: {item}")
    else:
        ok("Required files exist")


def check_json_files() -> None:
    json_files = sorted(ROOT.rglob("*.json"))
    for path in json_files:
        if "dist" in path.parts:
            continue
        try:
            json.loads(read_text(path))
        except json.JSONDecodeError as exc:
            fail(f"Invalid JSON in {rel(path)}: {exc}")
    ok("JSON files parse successfully")


def check_codex_manifest() -> None:
    path = ROOT / ".codex-plugin/plugin.json"
    data = load_json(path)
    required = {"name", "version", "description", "skills", "author", "homepage", "repository", "license"}
    missing = required - data.keys()
    if missing:
        fail(f".codex-plugin/plugin.json missing fields: {sorted(missing)}")
        return
    if data["name"] != "project-audit-council":
        fail(".codex-plugin/plugin.json name must be project-audit-council")
    if data["version"] != VERSION:
        fail(".codex-plugin/plugin.json version mismatch")
    if data["skills"] != "./skills/":
        fail(".codex-plugin/plugin.json skills must point to ./skills/")
    if data["homepage"] != REPO_URL or data["repository"] != REPO_URL:
        fail(".codex-plugin/plugin.json must use the Munizada repository URLs")
    if data["license"] != "MIT":
        fail(".codex-plugin/plugin.json license must be MIT")
    author = data.get("author", {})
    if author.get("name") != "Munizada" or author.get("url") != PROFILE_URL:
        fail(".codex-plugin/plugin.json author must point to Munizada")
    ok("Codex plugin manifest looks correct")


def check_claude_plugin_manifest() -> None:
    path = ROOT / ".claude-plugin/plugin.json"
    data = load_json(path)
    required = {"name", "displayName", "version", "description", "author", "homepage", "repository", "license"}
    missing = required - data.keys()
    if missing:
        fail(f".claude-plugin/plugin.json missing fields: {sorted(missing)}")
        return
    if data["name"] != "project-audit-council":
        fail(".claude-plugin/plugin.json name must be project-audit-council")
    if data["displayName"] != "Project Audit Council":
        fail(".claude-plugin/plugin.json displayName mismatch")
    if data["version"] != VERSION:
        fail(".claude-plugin/plugin.json version mismatch")
    if data["homepage"] != REPO_URL or data["repository"] != REPO_URL:
        fail(".claude-plugin/plugin.json must use the Munizada repository URLs")
    author = data.get("author", {})
    if author.get("name") != "Munizada" or author.get("url") != PROFILE_URL:
        fail(".claude-plugin/plugin.json author must point to Munizada")
    if "email" in author:
        fail(".claude-plugin/plugin.json must not expose a public author email")
    ok("Claude Code plugin manifest looks correct")


def check_marketplaces() -> None:
    claude_path = ROOT / ".claude-plugin/marketplace.json"
    claude = load_json(claude_path)
    if claude.get("name") != "project-audit-council":
        fail(".claude-plugin/marketplace.json name must be project-audit-council")
    if claude.get("owner", {}).get("name") != "Munizada":
        fail(".claude-plugin/marketplace.json owner must be Munizada")
    plugins = claude.get("plugins", [])
    if len(plugins) != 1:
        fail(".claude-plugin/marketplace.json must expose exactly one plugin")
    else:
        plugin = plugins[0]
        if plugin.get("name") != "project-audit-council":
            fail(".claude-plugin/marketplace.json plugin name mismatch")
        if plugin.get("source") != "./":
            fail(".claude-plugin/marketplace.json plugin source must be ./")
        if plugin.get("repository") != REPO_URL:
            fail(".claude-plugin/marketplace.json repository mismatch")
    codex_path = ROOT / ".agents/plugins/marketplace.json"
    codex = load_json(codex_path)
    if codex.get("name") != "project-audit-council":
        fail(".agents/plugins/marketplace.json name must be project-audit-council")
    if codex.get("interface", {}).get("displayName") != "Project Audit Council":
        fail(".agents/plugins/marketplace.json displayName mismatch")
    codex_plugins = codex.get("plugins", [])
    if len(codex_plugins) != 1:
        fail(".agents/plugins/marketplace.json must expose exactly one plugin")
    else:
        plugin = codex_plugins[0]
        source = plugin.get("source", {})
        policy = plugin.get("policy", {})
        if plugin.get("name") != "project-audit-council":
            fail(".agents/plugins/marketplace.json plugin name mismatch")
        if source.get("source") != "local" or source.get("path") != "./plugins/project-audit-council":
            fail(".agents/plugins/marketplace.json must use local source path ./plugins/project-audit-council")
        if policy.get("installation") not in {"AVAILABLE", "INSTALLED_BY_DEFAULT"}:
            fail(".agents/plugins/marketplace.json policy.installation must be documented")
        if policy.get("authentication") != "ON_INSTALL":
            fail(".agents/plugins/marketplace.json policy.authentication must be ON_INSTALL")
    ok("Marketplace manifests look correct")


def check_packaged_codex_copy() -> None:
    root_manifest = read_text(ROOT / ".codex-plugin/plugin.json")
    packaged_manifest = read_text(ROOT / "plugins/project-audit-council/.codex-plugin/plugin.json")
    if root_manifest != packaged_manifest:
        fail("Packaged Codex manifest differs from the canonical root manifest")
    root_skill = read_text(ROOT / "skills/project-audit-council/SKILL.md")
    packaged_skill = read_text(ROOT / "plugins/project-audit-council/skills/project-audit-council/SKILL.md")
    if root_skill != packaged_skill:
        fail("Packaged Codex SKILL.md differs from the canonical skill")
    ok("Packaged Codex plugin copy matches the canonical manifest and skill")


def check_skill() -> None:
    path = ROOT / "skills/project-audit-council/SKILL.md"
    text = read_text(path)
    lines = text.splitlines()
    if len(lines) >= 500:
        fail("skills/project-audit-council/SKILL.md must stay under 500 lines")
    if not text.startswith("---\n"):
        fail("SKILL.md must start with YAML frontmatter")
        return
    frontmatter_end = text.find("\n---\n", 4)
    if frontmatter_end == -1:
        fail("SKILL.md frontmatter must be closed")
        return
    frontmatter = text[4:frontmatter_end]
    if "name:" not in frontmatter or "description:" not in frontmatter:
        fail("SKILL.md frontmatter must include name and description")
    references = [
        "references/severity-model.md",
        "references/evidence-standard.md",
        "references/command-policy.md",
        "references/audit-phases.md",
        "references/security-checklist.md",
        "references/business-logic-abuse.md",
        "references/backend-api-checklist.md",
        "references/frontend-checklist.md",
        "references/database-checklist.md",
        "references/dependency-supply-chain.md",
        "references/devops-production-checklist.md",
        "references/architecture-checklist.md",
        "references/report-template.md",
    ]
    for ref in references:
        if ref not in text:
            fail(f"SKILL.md does not reference {ref}")
    ok("SKILL.md frontmatter, size, and references look correct")


def check_placeholders_and_paths() -> None:
    placeholder_hits = []
    path_hits = []
    email_hits = []
    for path in iter_text_files():
        if rel(path) == "scripts/validate_repo.py":
            continue
        text = read_text(path)
        if PLACEHOLDER_RE.search(text):
            placeholder_hits.append(rel(path))
        if ABSOLUTE_PATH_RE.search(text):
            path_hits.append(rel(path))
        if PERSONAL_EMAIL_RE.search(text):
            email_hits.append(rel(path))
    if placeholder_hits:
        fail(f"Placeholder text remains in: {placeholder_hits}")
    else:
        ok("No placeholder text remains")
    if path_hits:
        fail(f"Absolute local paths found in public files: {path_hits}")
    else:
        ok("No local absolute paths found in public files")
    if email_hits:
        fail(f"Personal email found in public files: {email_hits}")
    else:
        ok("No personal email found in public files")


def check_sensitive_files() -> None:
    hits = []
    for path in ROOT.rglob("*"):
        if path.is_file() and SENSITIVE_NAME_RE.search(str(path.relative_to(ROOT)).replace("\\", "/")):
            if path.name == ".env.example":
                continue
            hits.append(rel(path))
    if hits:
        fail(f"Sensitive file names present in repository: {hits}")
    else:
        ok("No forbidden secret-like files found")


def check_codeowners_and_license() -> None:
    codeowners = read_text(ROOT / ".github/CODEOWNERS").strip()
    if codeowners != "* @Munizada":
        fail(".github/CODEOWNERS must contain '* @Munizada'")
    license_text = read_text(ROOT / "LICENSE")
    if "MIT License" not in license_text or "2026 Munizada" not in license_text:
        fail("LICENSE must be MIT with 2026 Munizada copyright")
    ok("CODEOWNERS and LICENSE look correct")


def check_readme() -> None:
    text = read_text(ROOT / "README.md")
    required_sections = [
        "# Project Audit Council",
        "## Quick Start",
        "## Why Project Audit Council?",
        "## What It Audits",
        "## How the Council Works",
        "## Audit Modes",
        "## Installation",
        "## Usage",
        "## Example Prompts",
        "## Evidence Standard",
        "## Safety Model",
        "## Report Output",
        "## Repository Structure",
        "## Validation",
        "## Compatibility",
        "## Roadmap",
        "## Contributing",
        "## Security",
        "## License",
        "## Disclaimer",
    ]
    missing = [section for section in required_sections if section not in text]
    if missing:
        fail(f"README missing sections: {missing}")
    required_urls = [REPO_URL, PROFILE_URL, SECURITY_URL, ISSUES_URL, f"{REPO_URL}/releases", f"{REPO_URL}/releases/latest"]
    if any(url not in text for url in required_urls):
        fail("README must include the canonical repository, profile, issues, releases, latest release, and security URLs")
    ok("README sections and URLs look correct")


def check_internal_links() -> None:
    missing: list[str] = []
    link_re = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    for path in ROOT.rglob("*.md"):
        text = read_text(path)
        for target in link_re.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            clean = target.split("#", 1)[0]
            if not clean:
                continue
            linked = (path.parent / clean).resolve()
            if not linked.exists():
                missing.append(f"{rel(path)} -> {target}")
    if missing:
        fail(f"Broken relative markdown links: {missing}")
    else:
        ok("Relative markdown links resolve")


def check_release_notes_and_workflows() -> None:
    changelog = read_text(ROOT / "CHANGELOG.md")
    if f"## [0.1.0] - 2026-06-20" not in changelog:
        fail("CHANGELOG.md must include the 0.1.0 entry with the current date")
    validate = read_text(ROOT / ".github/workflows/validate.yml")
    required_validate = [
        "workflow_dispatch:",
        "python scripts/validate_repo.py",
        "python -m compileall scripts skills/project-audit-council/scripts",
        "python skills/project-audit-council/scripts/audit_probe.py --root . --json",
    ]
    for item in required_validate:
        if item not in validate:
            fail(f"validate.yml missing: {item}")
    release = read_text(ROOT / ".github/workflows/release.yml")
    required_release = [
        "tags:",
        "python scripts/validate_repo.py",
        "python scripts/build_release.py",
        "gh release create",
        "GITHUB_TOKEN",
    ]
    for item in required_release:
        if item not in release:
            fail(f"release.yml missing: {item}")
    ok("Release notes and workflows include the expected commands")


def check_optional_pngs() -> None:
    for name in ["assets/icon.png", "assets/social-preview.png"]:
        if (ROOT / name).exists():
            ok(f"{name} exists")
        else:
            warn(f"{name} not present; SVG fallback will be used")


def main() -> int:
    check_required_files()
    check_json_files()
    check_codex_manifest()
    check_claude_plugin_manifest()
    check_marketplaces()
    check_packaged_codex_copy()
    check_skill()
    check_placeholders_and_paths()
    check_sensitive_files()
    check_codeowners_and_license()
    check_readme()
    check_internal_links()
    check_release_notes_and_workflows()
    check_optional_pngs()

    for message in passes:
        print(f"[PASS] {message}")
    for message in warnings:
        print(f"[WARN] {message}")
    for message in failures:
        print(f"[FAIL] {message}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
