#!/usr/bin/env python3
"""Regenerate the API notes of every package in watch.json.

For each package: the newest listed stable version's API (sourceapi.md), one section per version with
what changed (CHANGES.md), and what the Microsoft Learn pages say next to that
(microsoftlearnmcpdocumentation.md). RefTrace reads the packages; this script only arranges its output.
Standard library only. Run it from anywhere: python3 scripts/update.py
"""
from __future__ import annotations

import argparse
from http.client import HTTPException
import json
import os
import re
import shlex
import subprocess
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEARN_MCP = "https://learn.microsoft.com/api/mcp"
IDENTIFIER = re.compile(r"\.?[A-Za-z_][A-Za-z0-9_]*")
VERSION = re.compile(r"(?<![\w.])\d+\.\d+\.\d+(?:-[A-Za-z][A-Za-z0-9]*(?:\.[A-Za-z0-9]+)*)?(?![\w]|\.\d)")
SECTION = re.compile(r"^## (\S+) \(", re.MULTILINE)


class UpdateError(RuntimeError):
    pass


# ---- RefTrace -------------------------------------------------------------------------------------

def ref_command() -> list[str]:
    """The pinned RefTrace of this repository, or the command in REF (for a build that isn't released)."""
    raw = os.environ.get("REF", "").strip()
    parts = shlex.split(raw) if raw else ["dotnet", "tool", "run", "ref", "--"]
    if not parts:
        return ["dotnet", "tool", "run", "ref", "--"]
    parts[0] = os.path.expanduser(parts[0])
    return parts


def ref(*arguments: str) -> str:
    result = subprocess.run([*ref_command(), *arguments], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    if result.returncode != 0:
        raise UpdateError(f"ref {' '.join(arguments)} failed ({result.returncode}): {(result.stderr or result.stdout).strip()}")
    return result.stdout


def ref_json(*arguments: str) -> dict:
    result = subprocess.run([*ref_command(), *arguments, "--json"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    try:
        report = json.loads(result.stdout)
    except json.JSONDecodeError as error:
        raise UpdateError(f"ref {' '.join(arguments)} printed no JSON: {(result.stderr or result.stdout).strip()}") from error
    if not isinstance(report, dict):
        raise UpdateError(f"ref {' '.join(arguments)} returned non-object JSON: {type(report).__name__}")
    if report.get("kind") == "error":
        data = report.get("data") or {}
        raise UpdateError(f"ref {' '.join(arguments)}: {data.get('code', 'error')}: {data.get('message', '')}")
    if result.returncode != 0:
        raise UpdateError(f"ref {' '.join(arguments)} failed ({result.returncode}): {(result.stderr or result.stdout).strip()}")
    if "data" not in report:
        raise UpdateError(f"ref {' '.join(arguments)} returned no data field")
    return report["data"]


def package_arguments(entry: dict) -> list[str]:
    arguments = []
    if entry.get("source"):
        arguments += ["--source", entry["source"]]
    if entry.get("prerelease"):
        arguments.append("--prerelease")
    return arguments


# ---- Names ----------------------------------------------------------------------------------------

def simple_name(metadata_name: str) -> str:
    """System.CommandLine.Option`1 -> Option; Outer+Inner`2 -> Inner."""
    return metadata_name.rsplit(".", 1)[-1].rsplit("+", 1)[-1].split("`", 1)[0]


def api_names(api: dict) -> dict[str, set[str]]:
    """The type and member names a reader would write in code."""
    types: set[str] = set()
    members: set[str] = set()
    namespaces: set[str] = set()
    for assembly in api["assemblies"]:
        for declared in assembly["types"]:
            types.add(simple_name(declared["name"]))
            namespaces.update(declared["name"].split("+", 1)[0].split(".")[:-1])
            for member in declared["members"]:
                name = member["name"]
                if name not in (".ctor", ".cctor", "value__") and not name.startswith("op_"):
                    members.add(name)
    return {"types": types, "members": members, "namespaces": namespaces}


def record_names(last_seen: dict, names: dict[str, set[str]], version: str) -> None:
    """last_seen maps each name to the newest tracked version that still has it."""
    for kind in ("types", "members"):
        table = last_seen.setdefault(kind, {})
        for name in names[kind]:
            table[name] = version


def retired_names(last_seen: dict, current: str, ambiguous: set[str]) -> dict[str, dict[str, str]]:
    """Names an older tracked version had and the current one lacks, without the ambiguous ones."""
    return {kind: {name: version for name, version in sorted(last_seen.get(kind, {}).items())
                   if version != current and name not in ambiguous}
            for kind in ("types", "members")}


def ambiguous_names(current: dict[str, set[str]], base: dict[str, set[str]]) -> set[str]:
    """Names a sample may use without meaning the retired API: any type, member or namespace part of
    the .NET base library (`Count`, `WriteLine`, `Console`), and the namespace parts of the package."""
    return base["types"] | base["members"] | base["namespaces"] | current["namespaces"]


_base_names: dict[str, set[str]] | None = None


def base_library_names() -> dict[str, set[str]]:
    global _base_names
    if _base_names is None:
        _base_names = api_names(ref_json("api", "Microsoft.NETCore.App.Ref"))
    return _base_names


# ---- CHANGES.md -----------------------------------------------------------------------------------

def changes_header(package: str) -> str:
    return (f"# {package}: API changes by version\n\n"
            "Newest first. Each section compares a version with the one tracked before it, by the declared\n"
            "public and protected API of the framework folder named in the section. A version that changes\n"
            "nothing there says so. To learn what is new since your training data, read the sections published\n"
            "after your training cutoff. Generated by `scripts/update.py`; don't edit by hand.\n")


def demote(markdown: str) -> list[str]:
    """Drop the document title and move every heading one level down, leaving code blocks alone."""
    lines, fenced = [], False
    for line in markdown.rstrip("\n").split("\n")[1:]:
        if line.startswith("```"):
            fenced = not fenced
        lines.append("#" + line if not fenced and line.startswith("#") else line)
    return lines


def change_section(package: str, version: str, published: str | None, previous: str, comparison: str) -> str:
    title = f"## {version} ({'published ' + published[:10] if published else 'publish date not recorded'}), since {previous}"
    return "\n".join([title, *demote(comparison)]).rstrip("\n") + "\n"


def first_section(version: str, published: str | None) -> str:
    return (f"## {version} ({'published ' + published[:10] if published else 'publish date not recorded'})\n\n"
            "First tracked version; nothing older to compare with.\n")


def split_sections(text: str) -> list[str]:
    starts = [match.start() for match in SECTION.finditer(text)]
    return [text[start:end].rstrip("\n") + "\n" for start, end in zip(starts, starts[1:] + [len(text)])]


def tracked_versions(text: str) -> list[str]:
    return SECTION.findall(text)


# ---- Microsoft Learn ------------------------------------------------------------------------------

def http(url: str, *, data: bytes | None = None, headers: dict[str, str]) -> str:
    request = urllib.request.Request(url, data=data, headers={"User-Agent": "dotnet-api-notes", **headers})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                return response.read().decode("utf-8")
        except UnicodeDecodeError as error:
            raise UpdateError(f"{url}: non-UTF-8 response: {error}") from error
        except (urllib.error.URLError, TimeoutError, HTTPException, ConnectionError) as error:
            status = getattr(error, "code", None)
            if attempt == 2 or (status is not None and status not in (429, 500, 502, 503, 504)):
                raise UpdateError(f"{url}: {error}") from error
            time.sleep(2 * (attempt + 1))
    raise AssertionError("unreachable")


def learn_text(url: str, page_characters: int) -> str:
    """The page as the Microsoft Learn MCP server hands it to an agent (tool microsoft_docs_fetch).

    The server has answered with a short or empty text for a page that exists (seen 2026-11-29 from a
    GitHub runner). Facts taken from such an answer would replace good notes with empty ones, so an answer
    much shorter than the page's own Markdown is asked for again and then refused.
    """
    text = ""
    for attempt in range(4):
        text = learn_answer(url)
        if complete_answer(text, page_characters):
            return text
        time.sleep(5 * (attempt + 1))
    raise UpdateError(f"Microsoft Learn MCP returned {len(text)} characters for {url}, whose page has "
                      f"{page_characters}; nothing was written. The answer began: {text[:200]!r}")


def complete_answer(text: str, page_characters: int) -> bool:
    return len(text) >= max(200, page_characters // 2)


def learn_answer(url: str) -> str:
    call = {"jsonrpc": "2.0", "id": 1, "method": "tools/call",
            "params": {"name": "microsoft_docs_fetch", "arguments": {"url": url}}}
    answer = http(LEARN_MCP, data=json.dumps(call).encode(),
                  headers={"Content-Type": "application/json", "Accept": "application/json, text/event-stream"})
    payloads = [line[5:].strip() for line in answer.splitlines() if line.startswith("data:")] or [answer]
    for payload in payloads:
        try:
            message = json.loads(payload)
        except json.JSONDecodeError:
            continue
        result = message.get("result")
        if result and not result.get("isError"):
            return "\n".join(part.get("text", "") for part in result["content"] if part.get("type") == "text").replace("\r\n", "\n")
        if message.get("error") or result:
            raise UpdateError(f"Microsoft Learn MCP refused {url}: {payload[:300]}")
    raise UpdateError(f"Microsoft Learn MCP gave no result for {url}")


def learn_metadata(url: str) -> tuple[dict[str, str], int]:
    """Front matter of the page's Markdown form (title, updated_at, ms.date, git_commit_id, ...) and the
    length of its body, which tells a complete MCP answer from a cut one."""
    text = http(url, headers={"Accept": "text/markdown"})
    if not text.startswith("---\n") or "\n---\n" not in text:
        raise UpdateError(f"{url} returned no Markdown front matter")
    front, body = text[4:].split("\n---\n", 1)
    metadata = {}
    for line in front.splitlines():
        key, separator, value = line.partition(":")
        if separator and key and not key.startswith((" ", "-")):
            metadata[key.strip()] = value.strip().strip("'\"")
    if "updated_at" not in metadata:
        raise UpdateError(f"{url} names no updated_at date; nothing was written")
    return metadata, len(body)


def code_identifiers(markdown: str) -> set[str]:
    """Identifiers in fenced code and inline code. A leading dot marks a member access."""
    found: set[str] = set()
    for block in re.findall(r"```.*?```", markdown, flags=re.DOTALL):
        found.update(IDENTIFIER.findall(block))
    for span in re.findall(r"`([^`\n]+)`", re.sub(r"```.*?```", "", markdown, flags=re.DOTALL)):
        found.update(IDENTIFIER.findall(span))
    return found


def page_facts(markdown: str, current: dict[str, set[str]], retired: dict[str, dict[str, str]]) -> dict:
    identifiers = code_identifiers(markdown)
    plain = {identifier.lstrip(".") for identifier in identifiers}
    accessed = {identifier[1:] for identifier in identifiers if identifier.startswith(".")}
    return {
        # A type name can stand anywhere; a member name counts only where it is accessed with a dot.
        "types": sorted(plain & current["types"]),
        "members": sorted(accessed & current["members"]),
        "retired": dict(sorted({**{name: version for name, version in retired["types"].items() if name in plain},
                                **{name: version for name, version in retired["members"].items()
                                   if name in accessed and name not in current["types"]}}.items())),
        "versions": sorted(set(VERSION.findall(markdown))),
    }


def days_between(earlier: str, later: str) -> int:
    def parse(value: str) -> datetime:
        return datetime.fromisoformat(value[:19])
    return (parse(later) - parse(earlier)).days


def learn_document(package: str, version: str, published: str | None, pages: list[dict]) -> str:
    def code_list(names) -> str:
        return ", ".join(f"`{name}`" for name in names) if names else "none"

    lines = [
        f"# {package}: what Microsoft Learn says",
        "",
        f"Compared with {package} {version}" + (f", published {published[:10]}" if published else "") + ".",
        "The page text comes from the Microsoft Learn MCP server (`microsoft_docs_fetch`), which is what an agent",
        "gets when it asks Learn. The names are matched mechanically in each page's code samples and inline",
        "code against the package's public API in [sourceapi.md](sourceapi.md): a retired name is one an older",
        "tracked version had and this version doesn't. A retired name that the .NET base library (package",
        "Microsoft.NETCore.App.Ref) also has, or that is part of a namespace, is left out: a sample may mean that.",
        "Check the usage before you rely on a match.",
        "Generated by `scripts/update.py`; don't edit by hand.",
        "",
        "| Page | Last updated | Relative to this version | Retired names in its code |",
        "| --- | --- | --- | --- |",
    ]
    for page in pages:
        lines.append(f"| [{page['title']}]({page['url']}) | {page['updated'][:10] or 'not recorded'} | {page['age']} | {len(page['retired'])} |")
    for page in pages:
        commit_note = ""
        if page["commit"]:
            commit_short = page["commit"][:10]
            commit_note = (f"; source commit [{commit_short}]({page['commit_url']})"
                           if page["commit_url"] else f"; source commit `{commit_short}`")
        lines += ["", f"## {page['title']}", "", f"- Page: {page['url']}",
                  f"- Last updated: {page['updated'][:10] or 'not recorded'}"
                  + (f"; `ms.date` {page['ms_date'][:10]}" if page["ms_date"] else "")
                  + commit_note,
                  f"- Relative to this version: {page['age']}",
                  f"- Version numbers in the text: {code_list(page['versions'])}",
                  "- Names in its code that this version no longer has: "
                  + (", ".join(f"`{name}` (last in {last})" for name, last in page["retired"].items()) or "none"),
                  f"- Package types in its code ({len(page['types'])}): {code_list(page['types'])}",
                  f"- Package members in its code ({len(page['members'])}): {code_list(page['members'])}"]
    return "\n".join(lines) + "\n"


def read_learn_page(url: str, published: str | None, current: dict[str, set[str]], retired: dict) -> dict:
    metadata, page_characters = learn_metadata(url)
    facts = page_facts(learn_text(url, page_characters), current, retired)
    updated = metadata.get("updated_at", "")
    if updated and published:
        days = days_between(updated, published)
        span = f"{abs(days)} day{'' if abs(days) == 1 else 's'}"
        age = (f"updated {span} before it was published" if days > 0
               else f"updated {span} after it was published" if days < 0 else "updated the day it was published")
    else:
        age = "not known"
    title = metadata.get("title", url).removesuffix(" | Microsoft Learn").removesuffix(" - .NET")
    return {"url": url, "title": title, "updated": updated, "ms_date": metadata.get("ms.date", ""),
            "commit": metadata.get("git_commit_id", ""), "commit_url": metadata.get("gitcommit", ""), "age": age, **facts}


# ---- One package ----------------------------------------------------------------------------------

def build_version_chain(history: list[str], existing_tracked: list[str], current: str) -> list[str]:
    """Chronological, deduplicated list of versions to rebuild: watch.json history, any previously tracked
    versions from CHANGES.md (oldest first), and the current version."""
    chain: list[str] = []
    seen: set[str] = set()
    for step in (*history, *reversed(existing_tracked), current):
        if step not in seen:
            seen.add(step)
            chain.append(step)
    return chain


def update_package(entry: dict, *, rebuild: bool, skip_learn: bool = False) -> list[str]:
    """Returns one line per thing that changed, for the pull request."""
    package = entry["id"]
    folder = ROOT / "packages" / package
    changes_path, names_path, api_path = folder / "CHANGES.md", folder / "names.json", folder / "sourceapi.md"
    extra = package_arguments(entry)

    newest = ref_json("api", package, *extra)
    version, published = newest["package"]["version"], newest["package"].get("published")
    prior_changes = changes_path.read_text(encoding="utf-8") if changes_path.exists() else ""
    prior_tracked = tracked_versions(prior_changes)
    last_seen = {} if rebuild or not names_path.exists() else json.loads(names_path.read_text(encoding="utf-8"))
    summary: list[str] = []

    if rebuild or not prior_tracked:
        # First run or rebuild: walk watch.json history plus every previously tracked version so intermediate
        # releases recorded in CHANGES.md are never dropped by a RefTrace pin bump.
        chain = build_version_chain(entry.get("history", []), prior_tracked, version)
        sections, previous = [], None
        for step in chain:
            api = newest if step == version else ref_json("api", package, step, *extra)
            record_names(last_seen, api_names(api), step)
            sections.append(first_section(step, api["package"].get("published")) if previous is None
                            else change_section(package, step, api["package"].get("published"), previous,
                                                ref("api", package, step, "--since", previous, *extra)))
            previous = step
        sections.reverse()
        summary.append(f"{package}: tracked from {chain[0]} to {version}")
    elif prior_tracked[0] != version:
        record_names(last_seen, api_names(newest), version)
        sections = [change_section(package, version, published, prior_tracked[0],
                                   ref("api", package, version, "--since", prior_tracked[0], *extra)), *split_sections(prior_changes)]
        summary.append(f"{package} {version} (was {prior_tracked[0]})")
    else:
        sections = split_sections(prior_changes)

    changes_text = changes_header(package) + "\n" + "\n".join(sections)
    names_text = json.dumps({kind: dict(sorted(last_seen.get(kind, {}).items())) for kind in ("types", "members")},
                            indent=2) + "\n"
    api_text = ref("api", package, version, *extra)

    learn_path = folder / "microsoftlearnmcpdocumentation.md"
    learn_before: str | None = None
    learn_after: str | None = None
    if not skip_learn:
        current = api_names(newest)
        retired = retired_names(last_seen, version, ambiguous_names(current, base_library_names()))
        pages = [read_learn_page(url, published, current, retired) for url in entry.get("learn", [])]
        learn_before = learn_path.read_text(encoding="utf-8") if learn_path.exists() else None
        learn_after = learn_document(package, version, published, pages)

    # Write only after every RefTrace and Learn fetch has succeeded so a transient error leaves files consistent.
    folder.mkdir(parents=True, exist_ok=True)
    write(changes_path, changes_text)
    write(names_path, names_text)
    write(api_path, api_text)
    if learn_after is not None:
        write(learn_path, learn_after)
        if learn_before is not None and learn_before != learn_after and not summary:
            summary.append(f"{package}: Microsoft Learn pages changed")
    return summary


def write(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8", newline="\n")


def lost_names(before: Path, after: Path) -> list[str]:
    """The type and member names in before/<package>/names.json that after/<package>/names.json lacks.

    A rebuild with a newer RefTrace reads the same package versions, so it may word a declaration
    differently but should not lose a name; a lost name means that RefTrace read less of a package."""
    lost = []
    for old in sorted(before.glob("*/names.json")):
        new = after / old.parent.name / "names.json"
        previous = json.loads(old.read_text(encoding="utf-8"))
        current = json.loads(new.read_text(encoding="utf-8")) if new.exists() else {}
        for kind in ("types", "members"):
            lost += [f"{old.parent.name}: {kind[:-1]} {name}"
                     for name in sorted(set(previous.get(kind, {})) - set(current.get(kind, {})))]
    return lost


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    parser.add_argument("--package", help="Only this package ID from watch.json.")
    parser.add_argument("--rebuild", action="store_true", help="Rebuild CHANGES.md and names.json across watch.json history and previously tracked versions.")
    parser.add_argument("--skip-learn", action="store_true", help="Only regenerate RefTrace outputs (CHANGES.md, names.json, sourceapi.md) without fetching Microsoft Learn.")
    parser.add_argument("--summary", type=Path, help="Write the pull request title (first line) and body to this file.")
    parser.add_argument("--lost-names", type=Path, metavar="DIR",
                        help="Only compare: list the names that DIR (an earlier copy of packages/) has and packages/ lacks; exit 1 if any.")
    arguments = parser.parse_args()

    if arguments.lost_names:
        lost = lost_names(arguments.lost_names, ROOT / "packages")
        for line in lost:
            print(f"lost {line}")
        return 1 if lost else 0

    watch = json.loads((ROOT / "watch.json").read_text(encoding="utf-8"))
    entries = [entry for entry in watch["packages"] if arguments.package in (None, entry["id"])]
    if not entries:
        print(f"watch.json has no package '{arguments.package}'.", file=sys.stderr)
        return 2
    summary: list[str] = []
    try:
        for entry in entries:
            summary += update_package(entry, rebuild=arguments.rebuild, skip_learn=arguments.skip_learn)
    except UpdateError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    for line in summary:
        print(line)
    if arguments.summary:
        title = summary[0] if len(summary) == 1 else f"API notes: {len(summary)} updates" if summary else "API notes: regenerated"
        write(arguments.summary, "\n".join([title, "", *(f"- {line}" for line in summary),
                                            "", "Generated by `scripts/update.py` with the RefTrace version pinned in `dotnet-tools.json`."]) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
