# Graph Office Hours deck: design spec

The visual gold standard is `drafts/graph-office-hours/2026-09-08/GOH Sept 8 2026.pptx`.
Every deck this skill produces must look like that file. The generator
(`scripts/build-deck.js`) already encodes this spec; edit content in the config, not the styling.

## Canvas
- 16:9 widescreen, 13.333" × 7.5" (`LAYOUT_WIDE`).
- Background: Galaxy Dark `0C0A1D` on every slide. Panels `1B1733`; darker/alt panels `221C3D`.

## Type
- **Poppins** for everything (titles, body, labels). No other font.
- **Never use italics.** Not for subtitles, notes, or emphasis.
- Sizes: slide title 34pt bold; big closing title 52pt; section headers 17–19pt bold;
  body 13–15pt; captions/footer 9–12pt. Big stat numbers 48–72pt bold.
- Title-case slide titles are fine (they are names, not sentences). Body copy is sentence case.

## Color (design/COLORS.md)
Graph Purple `6F4CFF`, Deep Purple `5D3FE0`, Teal `00958B`, Mint `4BCA81`,
Mustard `FF9E29`, Substreams Blue `3289C8`, Blue `679FEE`, Magenta `9C0997`,
Spacesuit White `F8F6FF`, muted lavender `A79FC9`.
- One dominant color (Graph Purple) with accents; never all colors at equal weight.
- Text is Spacesuit White on dark; secondary text is the muted lavender.
- Status chips use their accent as the outline + label on a `221C3D` pill.

## Motif and layout
- Rounded-rectangle cards (`rectRadius ~0.1`) on the dark ground. No accent stripes,
  no underlines beneath titles, no color bars (those read as AI filler).
- Number dots: small filled circles with a white numeral, used for card and agenda rows.
- Soft, large translucent circles bleed off the corners of the title and closing slides only.
- 0.5"+ margins. Cards spaced by 0.3–0.4". Leave breathing room; do not fill every inch.

## Slide types (map content to these)
| Type | Use for | Key fields |
|---|---|---|
| `title` | Opener + agenda | eyebrow, title, subtitle, ledBy, date, timeLoc, agenda[] |
| `team` | People / hiring | people[{name, role}] |
| `cards` | 3 or 4 parallel points | cards[{heading, body}], chip?, subtitle?, note? |
| `twoCol` | Two-sided topic (now / next) | left/right {heading, bullets[]}, chip? |
| `statCards` | A headline number + explainer cards | leftStats[], rightCards[] |
| `comingUp` | Pipeline with dated items | contextCards[], comingUpRows[{text, chip}], note |
| `closing` | Open floor / thanks | sections[{heading, lines[]}] |

The agenda list on the title slide must match the content slides in order. Agenda dots and
default accents cycle through the palette automatically; only set `color` to override.

## Footer
Every content slide carries a footer: left = `meta.footer` (e.g. "Graph Office Hours · Sept 8, 2026"),
right = the slide number. The title slide has no footer.

## QA before shipping (run from the pptx skill)
1. `validate.py <deck>.pptx` passes.
2. `markitdown <deck>.pptx | grep -nE "—|–"` returns nothing (no em/en dashes).
3. Render to images and eyeball every slide: no text overflow, no overlaps, cards aligned,
   contrast holds. Fonts render as Poppins in the sandbox, so fit is accurate.
