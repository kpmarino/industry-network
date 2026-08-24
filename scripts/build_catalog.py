#!/usr/bin/env python3
"""Build sync/catalog.json from note frontmatter for Notion/Make."""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "sync" / "catalog.json"

SKIP_NAMES = {
    "Software Development.md",
    "Infosec.md",
    "Communities.md",
    "Events.md",
}

FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n?", re.DOTALL)


def parse_scalar(raw: str):
    text = raw.strip()
    if text in {"", "~", "null"}:
        return None
    if text in {"true", "yes"}:
        return True
    if text in {"false", "no"}:
        return False
    if (text.startswith('"') and text.endswith('"')) or (
        text.startswith("'") and text.endswith("'")
    ):
        return text[1:-1]
    return text


def parse_frontmatter(text: str) -> dict:
    match = FRONTMATTER.match(text)
    if not match:
        return {}
    data: dict = {}
    pending_key = None
    pending_list: list | None = None
    for line in match.group(1).splitlines():
        if pending_list is not None and (line.startswith("  - ") or line.startswith("\t- ")):
            pending_list.append(parse_scalar(line.split("-", 1)[1]))
            continue
        if pending_list is not None:
            data[pending_key] = pending_list if pending_list else None
            pending_key = None
            pending_list = None
        if not line.strip() or line.strip().startswith("#"):
            continue
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if value == "" or value == "[]":
            if value == "[]":
                data[key] = []
            else:
                pending_key = key
                pending_list = []
            continue
        data[key] = parse_scalar(value)
    if pending_list is not None and pending_key:
        data[pending_key] = pending_list if pending_list else None
    return data


def heading(text: str) -> str | None:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return None


def sync_id(rel: Path) -> str:
    return rel.with_suffix("").as_posix().lower().replace(" ", "-")


def collect(kind: str, folder: Path) -> list[dict]:
    rows = []
    if not folder.exists():
        return rows
    for path in sorted(folder.rglob("*.md")):
        if path.name in SKIP_NAMES:
            continue
        text = path.read_text(encoding="utf-8")
        meta = parse_frontmatter(text)
        if meta.get("type") != kind:
            continue
        rel = path.relative_to(ROOT)
        title = heading(text) or path.stem
        row = {
            "sync_id": sync_id(rel),
            "name": title,
            "path": rel.as_posix(),
            "industry": meta.get("industry"),
            "why": meta.get("why"),
            "junior_friendly": bool(meta.get("junior_friendly")),
            "website": meta.get("website"),
            "linkedin": meta.get("linkedin"),
            "linkedin_url": meta.get("linkedin_url"),
            "x": meta.get("x"),
            "x_url": meta.get("x_url"),
            "bluesky": meta.get("bluesky"),
            "bluesky_url": meta.get("bluesky_url"),
            "github": meta.get("github"),
            "github_url": meta.get("github_url"),
            "youtube": meta.get("youtube"),
            "youtube_url": meta.get("youtube_url"),
            "status": meta.get("status"),
            "region": meta.get("region"),
            "cost": meta.get("cost") or meta.get("cost_tier"),
            "typical_location": meta.get("typical_location"),
            "typical_month": meta.get("typical_month"),
            "student_tickets": meta.get("student_tickets"),
            "cfp": meta.get("cfp"),
            "cfp_url": meta.get("cfp_url"),
            "tickets_url": meta.get("tickets_url"),
            "meetup": meta.get("meetup"),
            "meetup_url": meta.get("meetup_url"),
        }
        rows.append(row)
    return rows


def main() -> None:
    catalog = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": "obsidian-markdown",
        "people": collect("person", ROOT / "People"),
        "communities": collect("community", ROOT / "Communities"),
        "events": collect("event", ROOT / "Events"),
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        f"wrote {OUT.relative_to(ROOT)} "
        f"({len(catalog['people'])} people, "
        f"{len(catalog['communities'])} communities, "
        f"{len(catalog['events'])} events)"
    )


if __name__ == "__main__":
    main()
