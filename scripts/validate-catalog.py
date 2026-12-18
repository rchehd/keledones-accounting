#!/usr/bin/env python3
"""Statically validate the Claude Code and Codex catalogs."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = "keledones-accounting"
CLAUDE = ".claude-plugin/marketplace.json"
CODEX = ".agents/plugins/marketplace.json"
PLUGIN_NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SHA = re.compile(r"^[0-9a-f]{40}$")
INSTALLATION = {"AVAILABLE", "INSTALLED_BY_DEFAULT", "NOT_AVAILABLE"}
AUTHENTICATION = {"ON_INSTALL", "ON_USE"}
SEMVER = re.compile(r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?$")


def text(value):
    return isinstance(value, str) and bool(value.strip())


def read_json(relative):
    try:
        data = json.loads((ROOT / relative).read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        return None, [f"{relative}: {error}"]

    if not isinstance(data, dict):
        return None, [f"{relative}: expected a JSON object"]

    if data.get("name") != NAME:
        return data, [f"{relative}: name must be {NAME!r}"]

    return data, []


def check_path(label, path):
    parts = Path(path).parts

    if Path(path).is_absolute() or ".." in parts or path.startswith("./"):
        return [f"{label}: path must be relative without '..' or a leading './'"]

    return []


def manifest_version(path):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        return None, f"{path.relative_to(ROOT)}: {error}"

    return (data.get("version") if isinstance(data, dict) else None), None


def check_local_source(label, source, version):
    parts = Path(source).parts
    directory = (ROOT / source).resolve()

    if Path(source).is_absolute() or ".." in parts or not source.startswith("./"):
        return [f"{label}: local source must start with './' and contain no '..'"]

    if not directory.is_dir() or ROOT not in directory.parents:
        return [f"{label}: local source {source} must be a directory inside the repository"]

    if not isinstance(version, str) or not SEMVER.match(version):
        return [f"{label}: version must be semver for a local source"]

    errors = []
    manifests = [directory / ".claude-plugin" / "plugin.json", directory / "plugin.json"]

    for index, manifest in enumerate(manifests):
        if index and not manifest.exists():
            continue

        found, problem = manifest_version(manifest)

        if problem:
            errors.append(f"{label}: {problem}")
        elif found != version:
            errors.append(f"{label}: {manifest.relative_to(ROOT)} version {found!r} differs from entry version {version!r}")

    return errors


def check_source(label, source, version=None):
    if isinstance(source, str):
        return check_local_source(label, source, version)

    if not isinstance(source, dict):
        return [f"{label}: source must be an object or a './' path string"]

    kind = source.get("source")
    url = source.get("url")
    path = source.get("path")
    errors = []

    if kind not in ("git-subdir", "url"):
        errors.append(f"{label}: source.source must be 'git-subdir' or 'url'")

    if not text(url) or not url.startswith("https://") or not url.endswith(".git"):
        errors.append(f"{label}: source.url must be an https:// URL ending in .git")

    if kind == "git-subdir" and not text(path):
        errors.append(f"{label}: source.path is required for git-subdir")
    elif path is not None:
        errors += check_path(label, path) if text(path) else [f"{label}: source.path must be a non-empty string"]

    if "ref" in source and not text(source["ref"]):
        errors.append(f"{label}: source.ref must be a non-empty string")

    if "sha" in source and not (isinstance(source["sha"], str) and SHA.match(source["sha"])):
        errors.append(f"{label}: source.sha must be 40 lowercase hex characters")

    return errors


def check_entry(client, entry, seen):
    name = entry.get("name") if isinstance(entry, dict) else None
    label = f"{client}: {name}"

    if not isinstance(entry, dict):
        return [f"{client}: plugin entries must be objects"]

    errors = []

    if not isinstance(name, str) or not PLUGIN_NAME.match(name):
        errors.append(f"{client}: invalid plugin name {name!r}")
    elif name in seen:
        errors.append(f"{label}: duplicate name")
    seen.add(name)

    errors += check_source(label, entry.get("source"), entry.get("version"))

    if client == "claude" and not text(entry.get("description")):
        errors.append(f"{label}: description is required")

    if client == "codex":
        errors += check_policy(label, entry)

    return errors


def check_policy(label, entry):
    policy = entry.get("policy")
    policy = policy if isinstance(policy, dict) else {}
    errors = []

    if policy.get("installation") not in INSTALLATION:
        errors.append(f"{label}: policy.installation must be one of {sorted(INSTALLATION)}")

    if policy.get("authentication") not in AUTHENTICATION:
        errors.append(f"{label}: policy.authentication must be one of {sorted(AUTHENTICATION)}")

    if not text(entry.get("category")):
        errors.append(f"{label}: category must be a non-empty string")

    return errors


def check_catalog(client, data):
    plugins = data.get("plugins")
    errors = []

    if client == "claude" and not text((data.get("owner") or {}).get("name")):
        errors.append(f"{client}: owner.name must be a non-empty string")

    if client == "codex" and not text((data.get("interface") or {}).get("displayName")):
        errors.append(f"{client}: interface.displayName must be a non-empty string")

    if not isinstance(plugins, list):
        return errors + [f"{client}: plugins must be a list"]

    seen = set()

    for entry in plugins:
        errors += check_entry(client, entry, seen)

    return errors


def sources(data):
    plugins = data.get("plugins")
    entries = [entry for entry in plugins if isinstance(entry, dict)] if isinstance(plugins, list) else []

    return {entry.get("name"): entry.get("source") for entry in entries}


def versions(data):
    plugins = data.get("plugins")
    entries = [entry for entry in plugins if isinstance(entry, dict)] if isinstance(plugins, list) else []

    return {entry.get("name"): entry.get("version") for entry in entries}


def cross_check(claude, codex):
    left, right = sources(claude), sources(codex)

    if set(left) != set(right):
        return [f"catalogs list different plugins: {sorted(map(str, left))} vs {sorted(map(str, right))}"]

    errors = [f"{name}: source differs between the catalogs" for name in left if left[name] != right[name]]
    one, two = versions(claude), versions(codex)

    return errors + [f"{name}: version differs between the catalogs" for name in left if one[name] != two[name]]


def main():
    errors = []
    data = {}

    for client, relative in (("claude", CLAUDE), ("codex", CODEX)):
        data[client], problems = read_json(relative)
        errors += problems

        if data[client] is not None:
            errors += check_catalog(client, data[client])

    if data["claude"] is not None and data["codex"] is not None:
        errors += cross_check(data["claude"], data["codex"])

    for error in errors:
        print(f"FAIL: {error}")

    if errors:
        return 1

    print("PASS: " + (", ".join(sorted(sources(data["claude"]))) or "no plugins listed"))

    return 0


if __name__ == "__main__":
    sys.exit(main())
