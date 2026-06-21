#!/usr/bin/env python3
"""Validate the Project Audit Council repository and packaged copies."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Iterable

ROOT = Path(__file__).resolve().parents[1]
REPO_URL = "https://github.com/Munizada/project-audit-council"
PROFILE_URL = "https://github.com/Munizada"
ISSUES_URL = f"{REPO_URL}/issues"
SECURITY_URL = f"{REPO_URL}/security"
SKILL_ROOT = ROOT / "skills" / "project-audit-council"
PACKAGED_CODEX_ROOT = ROOT / "plugins" / "project-audit-council"
PACKAGED_CODEX_SKILL_ROOT = PACKAGED_CODEX_ROOT / "skills" / "project-audit-council"
PACKAGED_CODEX_MANIFEST = PACKAGED_CODEX_ROOT / ".codex-plugin" / "plugin.json"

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
IGNORED_PARTS = {".git", "dist", "__pycache__"}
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
MARKDOWN_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")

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


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def iter_repo_files(base: Path = ROOT) -> Iterable[Path]:
    for path in sorted(base.rglob("*")):
        if not path.is_file():
            continue
        if any(part in IGNORED_PARTS for part in path.parts):
            continue
        yield path


def iter_text_files() -> Iterable[Path]:
    for path in iter_repo_files():
        if path.suffix.lower() in TEXT_EXTENSIONS or path.name == "LICENSE":
            yield path


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        raise ValueError("missing opening YAML frontmatter delimiter")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError("missing closing YAML frontmatter delimiter")
    raw = text[4:end]
    frontmatter: dict[str, str] = {}
    for line in raw.splitlines():
        if not line.strip():
            continue
        if ":" not in line:
            raise ValueError(f"invalid frontmatter line: {line!r}")
        key, value = line.split(":", 1)
        frontmatter[key.strip()] = value.strip()
    return frontmatter, text[end + 5 :]


def check_required_files() -> None:
    required_files = [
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
        "scripts/sync_packaging.py",
        "skills/project-audit-council/SKILL.md",
        "skills/project-audit-council/references/report-template.md",
        "skills/project-audit-council/references/severity-model.md",
        "skills/project-audit-council/scripts/audit_probe.py",
        "tests/test_audit_probe.py",
        "tests/test_build_release.py",
        "tests/test_validate_repo.py",
        "tests/test_eval_dataset.py",
        "tests/test_benchmark_manifest.py",
        "tests/test_installers.py",
        "evals/dataset.json",
        "evals/README.md",
        "evals/rubric.md",
        "benchmark/README.md",
        "benchmark/manifest.json",
        "scripts/run_validation_suite.py",
    ]
    missing = [item for item in required_files if not (ROOT / item).exists()]
    if missing:
        for item in missing:
            fail(f"Missing required file: {item}")
    else:
        ok("Required files exist")


def check_json_files() -> None:
    invalid: list[str] = []
    for path in sorted(ROOT.rglob("*.json")):
        if any(part in IGNORED_PARTS for part in path.parts):
            continue
        try:
            json.loads(read_text(path))
        except json.JSONDecodeError as exc:
            invalid.append(f"{rel(path)}: {exc}")
    if invalid:
        for item in invalid:
            fail(f"Invalid JSON: {item}")
    else:
        ok("JSON files parse successfully")


def load_version() -> str:
    return load_json(ROOT / ".codex-plugin" / "plugin.json")["version"]


def check_codex_manifest(version: str) -> None:
    path = ROOT / ".codex-plugin" / "plugin.json"
    data = load_json(path)
    required = {"name", "version", "description", "skills", "author", "homepage", "repository", "license"}
    missing = required - data.keys()
    if missing:
        fail(f".codex-plugin/plugin.json missing fields: {sorted(missing)}")
        return
    if data["name"] != "project-audit-council":
        fail(".codex-plugin/plugin.json name must be project-audit-council")
    if data["version"] != version:
        fail(".codex-plugin/plugin.json version mismatch")
    if data["skills"] != "./skills/":
        fail(".codex-plugin/plugin.json skills must point to ./skills/")
    if data["homepage"] != REPO_URL or data["repository"] != REPO_URL:
        fail(".codex-plugin/plugin.json must use the canonical repository URLs")
    if data["license"] != "MIT":
        fail(".codex-plugin/plugin.json license must be MIT")
    author = data.get("author", {})
    if author.get("name") != "Munizada" or author.get("url") != PROFILE_URL:
        fail(".codex-plugin/plugin.json author must point to Munizada")
    ok("Codex plugin manifest looks correct")


def check_claude_plugin_manifest(version: str) -> None:
    path = ROOT / ".claude-plugin" / "plugin.json"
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
    if data["version"] != version:
        fail(".claude-plugin/plugin.json version mismatch")
    if data["homepage"] != REPO_URL or data["repository"] != REPO_URL:
        fail(".claude-plugin/plugin.json must use the canonical repository URLs")
    author = data.get("author", {})
    if author.get("name") != "Munizada" or author.get("url") != PROFILE_URL:
        fail(".claude-plugin/plugin.json author must point to Munizada")
    if "email" in author:
        fail(".claude-plugin/plugin.json must not expose a public author email")
    ok("Claude Code plugin manifest looks correct")


def check_marketplaces(version: str) -> None:
    claude = load_json(ROOT / ".claude-plugin" / "marketplace.json")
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
        if plugin.get("version") != version:
            fail(".claude-plugin/marketplace.json plugin version must match the canonical plugin version")

    codex = load_json(ROOT / ".agents" / "plugins" / "marketplace.json")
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


def compare_trees(canonical: Path, packaged: Path, label: str) -> None:
    canonical_files = {
        file.relative_to(canonical).as_posix(): file
        for file in iter_repo_files(canonical)
    }
    packaged_files = {
        file.relative_to(packaged).as_posix(): file
        for file in iter_repo_files(packaged)
    }
    missing = sorted(set(canonical_files) - set(packaged_files))
    extra = sorted(set(packaged_files) - set(canonical_files))
    different = sorted(
        relative
        for relative in set(canonical_files).intersection(packaged_files)
        if sha256(canonical_files[relative]) != sha256(packaged_files[relative])
    )
    for relative in missing:
        fail(f"{label} is missing packaged file: {relative}")
    for relative in extra:
        fail(f"{label} contains extra packaged file: {relative}")
    for relative in different:
        fail(f"{label} differs from canonical content: {relative}")
    if not (missing or extra or different):
        ok(f"{label} matches the canonical tree recursively")


def check_packaged_codex_copy() -> None:
    if read_text(ROOT / ".codex-plugin" / "plugin.json") != read_text(PACKAGED_CODEX_MANIFEST):
        fail("Packaged Codex manifest differs from the canonical root manifest")
    compare_trees(SKILL_ROOT, PACKAGED_CODEX_SKILL_ROOT, "Packaged Codex skill tree")


def check_skill() -> None:
    path = SKILL_ROOT / "SKILL.md"
    text = read_text(path)
    if len(text.splitlines()) >= 500:
        fail("skills/project-audit-council/SKILL.md must stay under 500 lines")
        return
    try:
        frontmatter, body = parse_frontmatter(text)
    except ValueError as exc:
        fail(f"SKILL.md frontmatter error: {exc}")
        return
    name = frontmatter.get("name", "")
    description = frontmatter.get("description", "")
    if name != path.parent.name:
        fail("SKILL.md name must match the directory name project-audit-council")
    if not description.strip():
        fail("SKILL.md description must not be empty")
    if len(description) > 320:
        fail("SKILL.md description must stay concise enough for implicit invocation and progressive disclosure")

    required_paths = [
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
        "scripts/audit_probe.py",
        "templates/fix-followup-prompt.md",
    ]
    for relative_path in required_paths:
        if relative_path not in text:
            fail(f"SKILL.md does not reference {relative_path}")
        elif not (SKILL_ROOT / relative_path).exists():
            fail(f"SKILL.md references a missing file: {relative_path}")

    if "Use Project Audit Council" not in body:
        warn("SKILL.md does not include an explicit user-facing invocation example")
    ok("SKILL.md frontmatter, size, and references look correct")


def check_placeholders_and_paths() -> None:
    placeholder_hits = []
    path_hits = []
    email_hits = []
    for path in iter_text_files():
        relative = rel(path)
        if relative == "scripts/validate_repo.py":
            continue
        if relative.startswith("docs/superpowers/"):
            continue
        text = read_text(path)
        if PLACEHOLDER_RE.search(text):
            placeholder_hits.append(relative)
        if ABSOLUTE_PATH_RE.search(text):
            path_hits.append(relative)
        if PERSONAL_EMAIL_RE.search(text):
            email_hits.append(relative)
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
    for path in iter_repo_files():
        relative = path.relative_to(ROOT).as_posix()
        if SENSITIVE_NAME_RE.search(relative):
            if path.name == ".env.example":
                continue
            hits.append(relative)
    if hits:
        fail(f"Sensitive file names present in repository: {hits}")
    else:
        ok("No forbidden secret-like files found")


def check_codeowners_and_license() -> None:
    codeowners = read_text(ROOT / ".github" / "CODEOWNERS").strip()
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
    for path in sorted(ROOT.rglob("*.md")):
        if any(part in IGNORED_PARTS for part in path.parts):
            continue
        for target in MARKDOWN_LINK_RE.findall(read_text(path)):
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


def check_release_notes_and_workflows(version: str) -> None:
    changelog = read_text(ROOT / "CHANGELOG.md")
    if f"## [{version}] - 2026-06-20" not in changelog:
        fail("CHANGELOG.md must include the current public release entry")
    validate = read_text(ROOT / ".github" / "workflows" / "validate.yml")
    for item in [
        "workflow_dispatch:",
        "python scripts/run_validation_suite.py",
    ]:
        if item not in validate:
            fail(f"validate.yml missing: {item}")
    release = read_text(ROOT / ".github" / "workflows" / "release.yml")
    for item in [
        "tags:",
        "python scripts/run_validation_suite.py",
        "python scripts/build_release.py",
        "gh release create",
        "GITHUB_TOKEN",
    ]:
        if item not in release:
            fail(f"release.yml missing: {item}")
    ok("Release notes and workflows include the expected commands")


def check_examples_and_evals() -> None:
    for path in [
        ROOT / "examples" / "auto-invocation.md",
        ROOT / "examples" / "explicit-invocation.md",
        ROOT / "examples" / "full-audit-example.md",
        ROOT / "examples" / "diff-audit-example.md",
        ROOT / "examples" / "skeptical-review-example.md",
        ROOT / "examples" / "synthetic-benchmark-report.md",
    ]:
        if not path.exists():
            fail(f"Missing example file: {rel(path)}")

    dataset = load_json(ROOT / "evals" / "dataset.json")
    cases = dataset.get("cases", [])
    if len(cases) < 15:
        fail("evals/dataset.json must contain at least 15 cases")
    ids = [case.get("id") for case in cases]
    if len(ids) != len(set(ids)):
        fail("evals/dataset.json must use unique case IDs")
    valid_outcomes = {"activate", "do_not_activate", "ambiguous"}
    for case in cases:
        case_id = case.get("id", "<unknown>")
        if not isinstance(case.get("id"), str) or not case["id"].strip():
            fail("Every eval case must have a non-empty string id")
        if not isinstance(case.get("prompt"), str) or not case["prompt"].strip():
            fail(f"Eval case must have a non-empty prompt: {case_id}")
        if case.get("expectedActivation") not in valid_outcomes:
            fail(f"Eval case has unsupported expectedActivation: {case_id}")
    outcomes = {case.get("expectedActivation") for case in cases}
    if outcomes != valid_outcomes:
        fail("evals/dataset.json must include activate, do_not_activate, and ambiguous cases")

    benchmark = load_json(ROOT / "benchmark" / "manifest.json")
    benchmark_cases = benchmark.get("cases", [])
    if not benchmark_cases:
        fail("benchmark/manifest.json must define at least one fixture case")
    for case in benchmark_cases:
        fixture = case.get("fixture")
        if not isinstance(fixture, str) or not fixture.strip():
            fail(f"Benchmark case missing fixture path: {case.get('id', '<unknown>')}")
            continue
        fixture_root = ROOT / "benchmark" / fixture
        if not fixture_root.exists():
            fail(f"Benchmark fixture path does not exist: benchmark/{fixture}")
        if not case.get("expected_findings"):
            fail(f"Benchmark case missing expected findings: {case.get('id', '<unknown>')}")
            continue
        for finding in case["expected_findings"]:
            finding_file = finding.get("file")
            if not isinstance(finding_file, str) or not (fixture_root / finding_file).exists():
                fail(f"Benchmark expected finding references missing file: {case.get('id', '<unknown>')} -> {finding_file}")

    ok("Examples, evals, and benchmark files look correct")


def check_optional_pngs() -> None:
    for name in ["assets/icon.png", "assets/social-preview.png"]:
        if (ROOT / name).exists():
            ok(f"{name} exists")
        else:
            warn(f"{name} not present; SVG fallback will be used")


def main() -> int:
    version = load_version()
    check_required_files()
    check_json_files()
    check_codex_manifest(version)
    check_claude_plugin_manifest(version)
    check_marketplaces(version)
    check_packaged_codex_copy()
    check_skill()
    check_placeholders_and_paths()
    check_sensitive_files()
    check_codeowners_and_license()
    check_readme()
    check_internal_links()
    check_release_notes_and_workflows(version)
    check_examples_and_evals()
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
