# Contributing

This repo is an Obsidian vault. Add notes as markdown files with YAML frontmatter so GitHub, Obsidian, and the Notion catalog stay in sync.

## Add a person, community, or event

1. Copy `Templates/Person.md`, `Templates/Community.md`, or `Templates/Event.md`.
2. Name the file after the person or org (`People/Ada Lovelace.md`).
3. Fill **Profiles and links**. Leave a row blank if you do not have a public URL. Do not delete the row.
4. Add a row to the matching index (`People/Software Development.md`, `People/Infosec.md`, `Communities/Communities.md`, or `Events/Events.md`).
5. City chapters go in `Communities/Local/` and should wikilink their parent (for example `[[BSides]]`).

Only public professional URLs. No private email, Discord, or Signal.

## After you edit

```bash
python3 scripts/build_catalog.py
git add -A
git commit -m "Add Ada Lovelace"
git push
```

`sync/catalog.json` is what Make uses to upsert Notion. GitHub Actions rebuilds it on push to `main`.
