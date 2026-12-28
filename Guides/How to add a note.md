---
type: guide
tags:
  - guide
---

# How to add a note

Keep new notes on the same template as the rest of the vault so indexes and search stay usable.

## Person

1. Create a note in `People/` named like the person (`Ada Lovelace.md`).
2. Insert [[Templates/Person]].
3. Fill `industry`, `focus`, `why`, and `junior_friendly`.
4. Fill **Profiles and links**. Put the handle *and* the full URL. Leave the row blank if you cannot find a public profile — do not delete the row.
5. Add GitHub, YouTube, Mastodon, Twitch, or Sessionize the same way when they exist.
6. Wikilink related [[communities]] and [[events]].
7. Add a row to [[People/Software Development]] or [[People/Infosec]] (Name, why, LinkedIn, X, Bluesky, GitHub).

## Community (including local chapters)

1. Global orgs go in `Communities/` (for example [[OWASP]], [[BSides]]).
2. City chapters go in `Communities/Local/` (for example `Communities/Local/BSides Charm.md`).
3. Insert [[Templates/Community]].
4. Fill website, LinkedIn, X, Bluesky, Meetup, and GitHub. Keep empty rows.
5. Wikilink the parent (`[[BSides]]`) and add the local note to [[Communities/Communities]].
6. If the local group is also an annual con, add it to [[Events/Events]] too.

Same pattern for OWASP chapters, DEF CON Groups, Google Developer Groups, and Python user groups.

## Event

1. Create a note in `Events/`.
2. Insert [[Templates/Event]].
3. Fill location, month, cost, student tickets, and CFP.
4. Fill website, socials, CFP, and tickets URLs. Keep empty rows.
5. Add a row to [[Events/Events]].

## Link rules

- Official public URLs only.
- No private emails, Discord IDs, or “DM me” lists.
- Prefer `[[wikilinks]]` between notes plus a normal markdown URL in the table so the file still works outside Obsidian.

## Git and Notion

After adding notes, commit and push from `~/Projects/Obsidian/industry-network`. GitHub Actions rebuilds `sync/catalog.json` for Make → Notion. Local rebuild:

```bash
python3 scripts/build_catalog.py
```

Details: [docs/notion-sync.md](../docs/notion-sync.md).
