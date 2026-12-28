# Notion sync (Make)

Obsidian (this folder) → Git → GitHub → `sync/catalog.json` → **Make** → Notion.

IFTTT is not a good fit: it cannot upsert by Sync ID or fill LinkedIn / X / Bluesky / GitHub as separate properties. Use Make.

## What Make reads

After each push to `main`, GitHub Actions writes:

```text
https://raw.githubusercontent.com/kpmarino/industry-network/main/sync/catalog.json
```

Shape:

```json
{
  "generated_at": "2026-08-24T00:00:00Z",
  "people": [{ "sync_id": "people/jake-williams", "name": "Jake Williams", "...": "..." }],
  "communities": [],
  "events": []
}
```

`sync_id` is stable (path-based). Use it as the Notion unique key so reruns update instead of duplicating.

## Notion databases

Create a page called **Industry Network**, then three inline or full-page databases. Property names should match exactly:

### People

| Property | Type |
|----------|------|
| Name | Title |
| Sync ID | Rich text |
| Industry | Select: `software-development`, `infosec`, `both` |
| Why | Rich text |
| Junior friendly | Checkbox |
| Status | Select: `to-follow`, `following`, `met` |
| Website | URL |
| LinkedIn | URL |
| X | URL |
| Bluesky | URL |
| GitHub | URL |
| YouTube | URL |
| Source path | Rich text |
| Source URL | URL |

### Communities

Same as People, plus **Region** (rich text) and **Cost** (select: `free`, `paid`, `mixed`). Drop Status / YouTube if you do not want them.

### Events

Same as People, plus **Typical location**, **Typical month**, **Cost** (`free` / `low` / `high`), **Student tickets** (checkbox), **CFP** (checkbox).

Share each database with the Notion integration you connect in Make.

## Make scenario

1. **Trigger:** GitHub → Watch repository (push to `main`), **or** Schedule → every hour.
2. **HTTP:** GET the raw `sync/catalog.json` URL above.
3. **JSON:** Parse the response.
4. **Iterator:** `people[]` (repeat for `communities[]` and `events[]`).
5. **Notion → Search objects:** database = People, filter `Sync ID` equals `{{sync_id}}`.
6. **Router**
   - If a page exists → **Notion Update a database item** using that page ID.
   - If not → **Notion Create a database item**.
7. Map fields:

| Notion | Catalog JSON |
|--------|----------------|
| Name | `name` |
| Sync ID | `sync_id` |
| Industry | `industry` |
| Why | `why` |
| Junior friendly | `junior_friendly` |
| Status | `status` |
| Website | `website` |
| LinkedIn | `linkedin_url` |
| X | `x_url` |
| Bluesky | `bluesky_url` |
| GitHub | `github_url` |
| YouTube | `youtube_url` |
| Source path | `path` |
| Source URL | `https://github.com/kpmarino/industry-network/blob/main/{{path}}` |

Use three iterators (or three scenarios) so People, Communities, and Events land in the right database.

Optional: GitHub webhook in Make instead of a schedule, so Notion updates a minute after `git push`.

## Local catalog rebuild

```bash
cd ~/Projects/Obsidian/industry-network
python3 scripts/build_catalog.py
```

Commit `sync/catalog.json` if you want to inspect it before pushing. The Action will refresh it on `main` either way.

## Do not reverse the flow

Do not let Notion overwrite markdown. Notes stay in Obsidian/git so juniors can still clone a plain markdown vault.
