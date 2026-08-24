---
type: meta
tags:
  - meta
---

# Tags and properties

Use these consistently so search, graph, and [Obsidian Bases](https://help.obsidian.md/bases) stay useful. Core notes still work if you never install extra plugins.

## Tags

| Tag | Use on |
|-----|--------|
| `#person` | People notes |
| `#community` | User groups, meetup series, local chapters |
| `#event` | Conferences, cons, event series |
| `#software-dev` | Software development |
| `#infosec` | Infosec |
| `#junior-friendly` | Especially useful for students and juniors |
| `#local` | City or regional chapter |
| `#moc` | Index / map-of-content notes |
| `#guide` | How-to notes in `Guides/` |

## Shared properties

| Property | Values |
|----------|--------|
| `type` | `person`, `community`, `event`, `moc`, `guide`, `meta` |
| `industry` | `software-development`, `infosec`, `both` |
| `junior_friendly` | `true` / `false` |
| `why` | Short reason to follow or attend |
| `website` | Official site |

## Person properties

`status`: `to-follow`, `following`, `met`

Link fields come in pairs when a platform uses handles: `linkedin` + `linkedin_url`, `x` + `x_url`, `bluesky` + `bluesky_url`, `github` + `github_url`, plus `youtube` / `mastodon` / `twitch` / `sessionize`.

Leave a property empty rather than deleting it. The body table should keep every platform row even when blank.

`sync_id` for Notion is derived from the file path (for example `people/jake-williams`). You do not need to add it to the note.

## Community properties

`region` (for example `global`, `Baltimore, MD`, `New York, NY`), `cost` (`free` / `paid` / `mixed`).

## Event properties

`typical_location`, `typical_month`, `cost_tier` (`free` / `low` / `high`), `student_tickets`, `cfp`.
