#!/usr/bin/env python3
"""Validate registry.json against schema.json, plus the rules a schema cannot state.

Run from the repository root:  python scripts/validate.py
"""

from __future__ import annotations

import json
import pathlib
import sys

import jsonschema

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main() -> int:
    schema = json.loads((ROOT / "schema.json").read_text())
    registry = json.loads((ROOT / "registry.json").read_text())

    errors: list[str] = []

    validator = jsonschema.Draft202012Validator(schema)
    for error in validator.iter_errors(registry):
        path = "/".join(str(p) for p in error.absolute_path) or "<root>"
        errors.append(f"schema: {path}: {error.message}")

    click_ids = registry.get("click_ids", [])

    seen: set[str] = set()
    for record in click_ids:
        parameter = record["parameter"]
        if parameter in seen:
            errors.append(f"duplicate parameter: {parameter}")
        seen.add(parameter)

    # Totality. A platform with no kind does not raise anywhere downstream — it
    # quietly lands in a plausible-looking "other" row, which is worse than a
    # crash because nobody sees it.
    kinds = registry.get("platform_kind", {})
    produced = (
        {r["platform"] for r in click_ids}
        | set(registry.get("utm_source_platform", {}).values())
        | set(registry.get("referrer_platform", {}).values())
        | set(registry.get("ai_platform", {}).values())
    )
    for platform in sorted(produced - set(kinds)):
        errors.append(f"platform has no platform_kind entry: {platform}")

    # Ambiguous IDs must sort after every definitive one. The order is
    # precedence: an ambiguous ID outranking a reliable one silently
    # misattributes a reshared link.
    first_ambiguous = next(
        (i for i, r in enumerate(click_ids) if r["confidence"] == "ambiguous"), None
    )
    if first_ambiguous is not None:
        for record in click_ids[first_ambiguous:]:
            if record["confidence"] == "definitive":
                errors.append(
                    f"definitive parameter {record['parameter']} sorts after an "
                    "ambiguous one; precedence order is broken"
                )

    # Mediums must stay disjoint. "email" in both sets would make the same
    # visit paid and organic at once.
    paid = set(registry.get("paid_mediums", []))
    for name in ("email_mediums", "ai_mediums"):
        overlap = paid & set(registry.get(name, []))
        if overlap:
            errors.append(f"{name} overlaps paid_mediums: {sorted(overlap)}")

    # Every documented parameter must exist, so docs/ cannot describe a
    # parameter we no longer publish.
    #
    # Compared lower-case, and the pages are named lower-case, because macOS
    # and Windows filesystems are case-insensitive: ScCid.md and sccid.md are
    # ONE file there and two in CI, so a case-sensitive scheme would pass on a
    # contributor's laptop and lose a page in the build.
    lowered = {p.lower() for p in seen}
    for page in sorted((ROOT / "docs").glob("*.md")):
        if page.stem != page.stem.lower():
            errors.append(f"docs/{page.name} must be named in lower case")
        elif page.stem not in lowered:
            errors.append(f"docs/{page.name} documents an unknown parameter")

    if errors:
        for error in errors:
            print(f"FAIL {error}", file=sys.stderr)
        return 1

    print(f"ok: {len(click_ids)} click IDs, {len(kinds)} platforms")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
