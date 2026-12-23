---
name: design-channel-logo
description: Make a round Graph x partner channel logo (purple gradient circle, The Graph logomark on the left, the partner's mark in white on the right) for a shared Telegram, Discord or Slack channel. Use for "/design-channel-logo", "make a channel logo for X", "channel icon with PancakeSwap", or a request to swap the partner in the Graph x Mayan icon.
---

# /design-channel-logo

Make the round co-branded icon used for shared partner channels. Every icon has the same
layout, so only the partner's mark changes:

- **Canvas:** 640x640, black background, a circle (r 314) filled with a purple-to-navy diagonal gradient and a 6px lighter rim
- **Left slot:** The Graph logomark in white, fixed size and position
- **Right slot:** the partner mark in white, centred at (462, 326), about 168px on its longest side

`assets/template-reference.jpg` is the original Graph x Mayan icon that the layout matches.
`scripts/make_channel_logo.py` draws everything, so never redraw the circle or the Graph mark by hand.

Output goes to `design/channel-logos/` in the graph-gtm-kit repo, as three files per partner:
`graph-<partner>.svg`, `graph-<partner>.png` (640px) and `graph-<partner>@2x.png` (1280px).
Keep any downloaded source files in `design/channel-logos/_src/`.

## Steps

1. **Get the partner list:** One icon per partner. Use a short lowercase slug for each (`pancakeswap`, `upbit`, `lbank`).
2. **Check for existing icons:** Look in `design/channel-logos/` first. If one exists, ask before you replace it.
3. **Find the mark:** Use the partner's symbol, not its full wordmark. A wide wordmark becomes too small in the round slot. Look in this order:
   - **web3icons pack:** `design/web3icons/packages/core/src/svgs/{exchanges,networks,tokens,wallets}/mono/<name>.svg`. The `mono` folder has white marks that are ready to use. Search with `find design/web3icons -iname "*<name>*"`.
   - **Repo logos:** `drafts/comarketing/<partner>/` and `design/comarketing/`.
   - **The partner's own site:** Use the Firecrawl `branding` / `extract` capability on their homepage to get the logo and favicon URLs, then download the files with `curl`. Take the SVG logo if the site has one. If the SVG is a wordmark, pull out the symbol's `<path>` into its own small SVG with a tight `viewBox`. The LBank "B" was made this way from the LBANK wordmark. Use only files from the partner's own site or your repo, not third-party logo sites.
4. **Run the script:**
   ```bash
   python3 skills/plugins/design/skills/design-channel-logo/scripts/make_channel_logo.py \
     --name <partner> --mark <path/to/mark.svg|png> --out design/channel-logos
   ```
   - **`--size N`:** Changes the mark's longest side (default 168). Match the visual weight of the Graph mark: a solid disc or square looks heavier, so use about 160. A thin or open shape can go to about 180.
   - **`--knockout-dark`:** For a raster app icon where a dark glyph sits on a coloured tile. It makes the dark parts transparent so the tile turns white and the glyph becomes a cutout.
   - **`--keep-color`:** Keeps the partner's colours. Use it only when asked: the house style is all white.
   - **Requirements:** `rsvg-convert` (librsvg) and Pillow. If `rsvg-convert` is missing, install it (`brew install librsvg` or `apt-get install librsvg2-bin`), or run the script in a shell that has it.
5. **Check the result:** Open the PNG and look at it next to `assets/template-reference.jpg`. Check that the mark is crisp and centred, that it looks about as heavy as the Graph mark, and that cutouts (eyes, letters) show through. If the mark is a solid white blob, the source had white details on a coloured shape: use a mono variant, or try `--knockout-dark` on a PNG.
6. **Deliver:** Send the PNGs so the user can see them, and give the folder path.

## Notes

- A raster source smaller than about 200px looks soft. Prefer an SVG mark.
- The script finds the mark's visible edges on its own, so padding inside the source file does not matter.
- Do not add a wordmark, text or a second colour to the icon. The layout is two white marks on the gradient circle.
