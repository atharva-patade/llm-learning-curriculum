# Design Philosophy — LLM Notes

A publication, not a study tool. The site should read like a well-set essay magazine: quiet, typographic, and confident enough to get out of the reader's way.

## References studied
- **Works in Progress** — light paper background, serif headlines, date/author lines, hairline rules, no cards.
- **Every / Stripe Blog** — clear hierarchy, generous whitespace, a single featured piece.
- **Ghost "Source" theme** — clean editorial list, thumbnail-free text-first index.
- **Craig Mod / Robin Rendle** — personal, text-led homepages with minimal chrome.
- **Practical Typography (Butterick)** — 15–25px body on the web, 120–145% line spacing, 45–90 characters per line, professional fonts, almost no bold/italic.

## Principles

1. **Paper, not panels.** Warm off-white background (`#fbfaf7`), near-black ink (`#1d1d1f`), hairline rules (`#e6e1d7`). No dark mode by default, no gradients, no glass, no glowing accents, no rounded cards, no emoji, no pills, no badges.
2. **One typeface family for reading, one for structure.** *Newsreader* (serif) for headlines and body copy; *Inter* (grotesque) only for eyebrows, dates, navigation, and metadata. Nothing else.
3. **Measure is sacred.** Body copy sits in a 65–68 character column (~660px), 19–20px, 1.68 line-height. Headlines may be wider than body but never the full viewport.
4. **Hierarchy through scale and space, not color.** Eyebrows are 11px uppercase, letter-spaced, oxblood (`#8b2f1f`). Titles are large serif. Meta is small and muted. Links are the same accent, underlined on hover only.
5. **Text first.** The index is a list of titles, hooks, and dates separated by hairlines — not a grid of cards. No thumbnails, no cover images, no decorative illustration.
6. **Editorial details that signal care.** A double rule under the masthead, a drop cap on the first paragraph, a pull-quote takeaway set between rules, "Filed under" as plain text, previous/next essay links at the foot.
7. **Motion is almost absent.** No hover lifts, no scroll reveals, no animated gradients. Links change underline; that is enough.
8. **Accessible by default.** Semantic HTML, sufficient contrast, visible focus states, reduced-motion friendly, responsive down to 360px.

## Palette
| Token | Value | Use |
|---|---|---|
| `--paper` | `#fbfaf7` | Page background |
| `--ink` | `#1d1d1f` | Headings and body |
| `--ink-soft` | `#4b4b52` | Standfirsts, hooks |
| `--muted` | `#7d7a74` | Dates, metadata |
| `--rule` | `#e6e1d7` | Hairlines |
| `--accent` | `#8b2f1f` | Eyebrows, links, marks |

## Type scale
| Role | Font | Size / line-height | Weight |
|---|---|---|---|
| Masthead wordmark | Newsreader | 26px / 1.1 | 600 |
| Essay title (page) | Newsreader | clamp(34px, 5vw, 46px) / 1.12 | 600 |
| Featured title | Newsreader | clamp(28px, 4vw, 36px) / 1.18 | 600 |
| Index title | Newsreader | 21px / 1.3 | 500 |
| Standfirst | Newsreader italic | 20px / 1.5 | 400 |
| Body | Newsreader | 19.5px / 1.68 | 400 |
| Eyebrow / meta | Inter | 11–12px, tracking .08–.12em | 500 |
| Takeaway | Newsreader italic | 19px / 1.55 | 400 |

## Page anatomy
- **Masthead** — wordmark, one-line tagline, three text links; double rule below.
- **Home** — one featured essay, then a dated index grouped under a topic filter; footer colophon.
- **Essay** — eyebrow (topic · date · read time), title, standfirst, byline, hairline, drop-capped body, italic takeaway, "Reference" line, "Filed under" topics, prev/next.
- **Topics** — each topic as a small heading followed by its dated essays.
- **About** — who writes this and why.

## Figures & math
- **Original diagrams, credited.** Figures are hand-drawn SVGs in the site's own style (ink lines, oxblood accents, Inter labels). Each caption carries an italic credit: *"Original diagram, adapted from …"* — inspiration is acknowledged once, in small type, not in the prose.
- **Figures sit in the reading column**, framed by hairlines rather than cards, with a caption and a credit line.
- **Math is typeset, not coerced.** Inline `$...$` and display `$$...$$` LaTeX render with KaTeX; display equations sit between hairlines so they read like a journal page.
- **No one else's prose.** Prose references ideas, not people; names appear only in the reference line and figure credits.

## What we deliberately removed
Progress bars, checkboxes, notes panels, card grids, emoji headers, dark glass UI, track chips, "modules/lessons" language, and link lists. The site is a reading experience.
