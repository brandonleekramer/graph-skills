# Charts

Two or three charts carry a data story. More than four and the reader stops looking at any
of them. Each one should make a single claim from the post visible without its caption.

## Palette

From `design/COLORS.md`. Use the product color when a chart is about one product.

| Role | Hex |
|---|---|
| Primary line, Graph Purple | `#6F4CFF` |
| Ink, Galaxy Dark | `#0C0A1D` |
| Secondary series, Mustard | `#FF9E29` |
| Third series, Blue | `#679FEE` |
| Fourth series, Teal | `#00958B` |
| Fifth series, Fuchsia | `#9C0997` |
| Muted rule / annotation | `#B9B7C7` |
| Gridline | `#EEEDF3` |
| Axis label text | `#5B5870` |
| Subtitle text | `#8A879B` |

Product colors when relevant: Subgraphs `#6F4CFF`, Token API `#9C0997`, Substreams
`#3289C8`, Amp `#00958B`, Tycho `#F18A0E`, JSON-RPC `#940159`.

Where an external asset has a color the reader already knows, use it. Bitcoin orange for a
BTC series reads instantly and costs nothing.

Never use red and green to mean bad and good on a chart about a live protocol. It reads as
market commentary.

## Layout rules

- White background. No chart junk, no 3D, no shadows.
- Top and right spines off. Left and bottom in `#DDDCE5`.
- Horizontal gridlines only, `#EEEDF3`, behind the data.
- Tick marks removed; keep the labels.
- Title and subtitle as figure-level text, not axis titles. Axis titles collide with long
  titles at these aspect ratios.
- Subtitle carries the source, the date range, and any exclusion. It is the citation.
- Legend inside the plot, frameless, in whatever corner the data leaves empty. Check.
- Figure roughly 10 x 5 inches at 200 dpi. Wide enough for a monthly series, tall enough to
  read.
- Exclude partial periods. Say so in the subtitle.

## Template

```python
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MultipleLocator

PURPLE, ORANGE, BLUE = '#6F4CFF', '#FF9E29', '#679FEE'
INK, GREY = '#0C0A1D', '#B9B7C7'

def style(ax):
    for s in ('top', 'right'):
        ax.spines[s].set_visible(False)
    for s in ('left', 'bottom'):
        ax.spines[s].set_color('#DDDCE5')
    ax.grid(axis='y', color='#EEEDF3', lw=0.9)
    ax.set_axisbelow(True)
    ax.tick_params(colors='#5B5870', labelsize=9, length=0)

def heading(fig, title, subtitle):
    fig.text(0.012, 0.985, title, fontsize=13.5, color=INK, fontweight='bold', va='top')
    fig.text(0.012, 0.915, subtitle, fontsize=8.7, color='#8A879B', va='top')

fig, ax = plt.subplots(figsize=(10, 5.4), dpi=200)
fig.subplots_adjust(top=0.83, left=0.085, right=0.985, bottom=0.09)

ax.plot(x, series_a, color=PURPLE, lw=2.4, label='Series A')
ax.plot(x, series_b, color=ORANGE, lw=2.4, label='Series B')

style(ax)
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, p: f'${v/1e9:,.0f}B'))
ax.yaxis.set_major_locator(MultipleLocator(4e9))
ax.set_xticks(xticks); ax.set_xticklabels(xlabels)
ax.set_xlim(-0.5, len(x) - 0.5); ax.set_ylim(0, ymax)
ax.legend(frameon=False, fontsize=9.5, labelcolor='#3A3750', loc='upper right')

heading(fig, 'The claim, stated as a sentence',
        'Source: <deployment or endpoint>. <date range>. <exclusions>.')
fig.savefig(out + '01-slug.png', facecolor='white')
```

## Chart types that work

| Story shape | Chart |
|---|---|
| Crossover | Two lines, dashed vertical rule at the flip, one annotation |
| Composition shift | Share-of-total lines, or a light fill under the rising series |
| Stability under load | Bars for the volatile metric, a line over them for the stable one, one axis |
| Concentration | Horizontal bars, sorted, top N labelled |
| Arrival | Single series from zero, with the pre-period visible so the flat run shows |
| Cohort divergence | Small multiples, shared y-axis |

## Traps

**Mathtext eats dollar signs.** `$60.8M and $77.0M` in a matplotlib string renders as italic
LaTeX. Escape as `\$` and use a raw string, or disable mathtext.

**Titles collide with axes.** `ax.set_title` with `pad` is unreliable next to a subtitle. Use
figure-level text and `subplots_adjust`.

**Annotations land on the data.** Place them in verified empty space, then look.

**Legends cover the story.** The corner that was empty in draft one is full in draft three.

**Auto tick locators produce $15B and $18B.** Set `MultipleLocator` explicitly.

**Look at every chart with the Read tool before moving on.** Every failure above is
invisible in the code and obvious in the image. Rendering without viewing is not rendering.

## Filing

```
content/<slug>/charts/01-<slug>.png
content/<slug>/charts/02-<slug>.png
```

Numbered in reading order, named for their claim. Ship the CSV behind each chart in
`content/<slug>/` so the figures can be re-derived without re-querying.

For blog header images, hand off to `/design:blog-header`. These are body charts, not the
header set.
