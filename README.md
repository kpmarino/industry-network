# Industry Network

Public markdown vault of **people to follow**, **user groups**, and **cons** in software development and Infosec.

Repo: https://github.com/kpmarino/industry-network

Obsidian is the editor. GitHub is how the notes are shared. Notion is an optional mirror, updated from `sync/catalog.json` (Make, not IFTTT).

This is a learning list of **public professional profiles**. Do not add private emails, phone numbers, or “who to DM” notes.

## Use it locally in Obsidian

The git repo **is** the vault:

```text
~/Projects/Obsidian/industry-network
```

1. Obsidian → **Open folder as vault** → that folder.
2. Start at [00 Home.md](00%20Home.md).
3. Templates are in `Templates/`.

If you already had the vault at `~/Documents/Obsidian/Industry-Network`, that path can be a symlink to this repo so the same notes stay in git.

Edit notes locally, then:

```bash
git add People Communities Events
git commit -m "Add a person or event"
git push
```

GitHub Actions rebuilds `sync/catalog.json` on push to `main`. That file is what Make reads for Notion.

## Share without Obsidian

The files are ordinary markdown.

- Browse them on GitHub
- Zip the folder
- Open notes in any editor

Wikilinks like `[[Julia Evans]]` are clickable in Obsidian. On GitHub, use the folder tree and the index tables.

## Layout

| Path | What it is |
|------|------------|
| [People/](People/) | People indexes + one note per person |
| [Communities/](Communities/) | Groups and meetups; city chapters in `Communities/Local/` |
| [Events/](Events/) | Conferences and cons |
| [Guides/](Guides/) | How to follow people, first meetup, student cons |
| [sync/catalog.json](sync/catalog.json) | Machine-readable feed for Notion |
| [docs/notion-sync.md](docs/notion-sync.md) | Make scenario (Obsidian → GitHub → Notion) |

## Notion sync

**Source of truth:** markdown in this repo (your local Obsidian vault).

**Mirror:** Notion databases, upserted by **Make** from `sync/catalog.json`.

IFTTT cannot map Sync ID or the link fields reliably. Use Make. Setup: [docs/notion-sync.md](docs/notion-sync.md).

## License

[CC BY 4.0](LICENSE). Give credit if you reuse the list.
