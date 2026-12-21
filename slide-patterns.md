# Slide Patterns Reference

Layout palette, CSS classes, components, and brand colors for the Quarto
presentation template. Load this file when authoring or modifying slide
structure or visuals.

See `AGENTS.md` for project orientation, rendering, and the intent → pattern
dispatch table. See `content-design.md` for what to *write* on slides
(narrative arc, anti-patterns).

This file is the source of truth for slide markup. Keep it in sync with
`gallery.qmd` and `custom.scss` — when a class is added, renamed, or
removed there, update this file in the same commit.

---

## Start here: the default slide

A slide is a sentence title and one thing under it: a figure, a code block, a
table, an equation, or three to five lines of text.

```markdown
## Write the title as the claim, then give the evidence

- State each point as a claim, with its number, name, or example
- Three to five lines. More than that is two slides
```

**Core patterns** carry most of a technical talk: the plain slide above,
figure-first, code + output, a table, an equation, a statement, a big number,
section dividers, and the summary. `gallery.qmd` shows them first, under
"Core Patterns".

**Everything else is occasional.** Columns, callouts, boxes, stat rows,
timelines, and the rest are for content that has that shape: a comparison goes
in a comparison layout, a sequence goes in steps. Don't add a side callout or
a box to fill space, and don't switch layouts to make a deck look varied.

**Consistency rule:** the same kind of content looks the same every time. All
results are figure-first, all commands are code + output, and so on. A run of
six figure-first slides in a results section is correct.

---

## Style & layout rules

### Font sizes — always use CSS classes, never inline styles

| Class      | Size   | When to use                             |
|------------|--------|-----------------------------------------|
| `.text-xs` | 0.75em | Dense tables, fine print, attribution   |
| `.text-sm` | 0.85em | Supporting detail on busy slides        |
| `.text-md` | 1em    | The base size. A no-op, kept so older decks still render |
| `.text-lg` | 1.15em | Slides with less content                |
| `.text-xl` | 1.35em | Emphasis or key statements              |

The base size (26px root) is what a slide gets with **no wrapper**. Only wrap
content to change it: `.text-sm` for a dense slide, `.text-lg` for a sparse one.

**Never** write `{style="font-size: 0.70em"}`. Use `{.text-sm}` instead.

### Columns

Standard two-column pattern:
```
:::: {.columns}
::: {.column width="60%"}
...
:::
::: {.column width="40%"}
...
:::
::::
```

Common splits: 60/40, 50/50, 40/60. Don't use more than 3 columns. The gutter
between columns comes from `custom.scss`; don't add padding by hand.

### Callouts

Use `appearance="simple"` on **all** callouts. Four types:

- `.callout-note` — general info (teal title)
- `.callout-tip` — best practice / shortcut (green title)
- `.callout-warning` — gotcha or prerequisite (accent title and rule)
- `.callout-important` — critical requirement (accent title and rule)

They render as margin notes: a thin rule on the left, a coloured title, plain
text. No box, fill, or icon. Give a callout a title (`### Title` as its first
line) so its type still reads without the icon.

### Highlight boxes

- `.highlight-box` — teal rule above, no fill — key takeaways, column headers
- `.accent-box` — accent rule above, no fill — warnings/caveats (use sparingly)

### Section breaks

Use `# Section Title {background-color="#1C6D72"}` for section dividers. The
title renders left-aligned under a hairline. Sections are not numbered; if a
talk wants numbers, write them in the title.

Inside a section, the footer shows that section's title in place of the
`footer:` text from `_quarto.yml`, so the audience can see where they are in
the talk. Slides outside a titled section (overview, summary) show the
`footer:` text. The script is `assets/section-footer.html`.

`# Overview {visibility="hidden"}` and `# Closing {visibility="hidden"}` ARE used at the top of
the Overview and Closing sections — these are structurally required by revealjs to group `##` slides.
Hidden slides are dropped from the HTML and the PDF entirely. Keep the YAML header
followed directly by a heading: anything between them (even an HTML comment)
renders as a blank slide.

For an appendix/parking-lot of slides kept out of the main flow but still
shippable, use `{visibility="uncounted"}` instead (on both the `#` divider and
each `##` slide). Uncounted slides render, stay navigable, and ship in the PDF —
they just don't count toward the `c/t` slide number. See the `# Extra Slides`
section at the end of `template.qmd` and `gallery.qmd`.

### Code blocks

Always specify the language: ` ```{.python} `, ` ```{.bash} `, ` ```{.r} `

A small lowercase language label (`bash`, `python`, `r`) appears at the top of the block
automatically — no extra markup needed. It comes from the code fence class.

For terminal output (dark background, light text, labeled `output`), use ` ```{.output} `. This
signals "what the user sees in the terminal", not code to type.

Syntax colours are deliberately few: ink for code, gray for comments, teal for keywords, brown for
strings and numbers. They live in `assets/deck.theme` (`highlight-style` in `_quarto.yml`). Don't
swap in a stock highlight theme; they bring six or more colours.

Long lines **wrap** at word boundaries rather than scrolling sideways — no horizontal scrollbar to
fight on a slide (reveal's own `white-space: pre` is overridden in `custom.scss`; `code-overflow: wrap`
alone doesn't win). The copy button is always-on (`code-copy: true`), a small light chip in the
top-right of the label strip — visible on both light code blocks and the dark `.output` block.

**Progressive highlight** — walk a block one region per click instead of splitting it across slides:

````markdown
```{.bash code-line-numbers="1-2|4|6-9"}
...
```
````

`|` separates click steps; `1-2` is a range, `5` a single line, `8,10` a list. The whole block stays
visible while you spotlight one part.

**Auto-animate** — put `{auto-animate=true}` on two consecutive `##` slides and reveal *morphs*
matching elements (code, boxes, images, text) from the first into the second — e.g. a command that
grows line by line, a box that moves/resizes. Keep the two titles identical so only the body animates.
In PDF export the two slides render as separate start/end frames.

### Per-slide footer override

To replace the default footer on a single slide with a citation or URL:

```markdown
## My Slide

Content here.

::: footer
Smith et al. (2024). *A Great Paper*. [doi:10.1234](https://doi.org)
:::
```

Do NOT use `{footer="..."}` as a heading attribute — it doesn't work in Quarto.

For a **research talk**, this is the citation pattern: put the paper a figure or
result came from in `::: footer` and repeat the same citation on every slide of
that section, so the source is always visible where the figure is. It renders
below the brand rule, small, and overrides the default footer (section title or
`footer:` text) for that slide.

### Scientific notation & math

No setup needed. Math is converted to MathML at render time
(`html-math-method: mathml` in `_quarto.yml`), so it renders with no network and
sub/superscript are on by default:

```markdown
Water is H~2~O; the actinyl ion is AnO~2~^2+^.          <!-- ~sub~  ^super^ -->

Inline: the gap is $\Delta G = 8$ kcal/mol.            <!-- $…$ -->
Arrow: An^3+^ + 3 R^-^ $\rightarrow$ AnR~3~.

$$ M_{ij} = \frac{Z_i Z_j}{R_{ij}} \quad (i \neq j) $$  <!-- $$…$$ display -->
```

MathML covers ordinary LaTeX math but not MathJax extensions such as mhchem
(`\ce{...}`), and it is drawn with the viewing machine's math font. A talk that
needs those can set `html-math-method: mathjax` in its own YAML header; MathJax
loads from a CDN, so that talk then needs a network connection in the room.

### Acknowledgments slide

A 60/40 columns slide near the end: collaborators (with affiliations) on the left,
funding/grants on the right, a one-line thanks above. Standard close for a research
talk, before the Questions slide. See the example in `gallery.qmd`.

---

## CSS components

### Pull quote

```markdown
::: {.pull-quote}
"The most important finding in one punchy sentence."

— Author et al. (2024), *Journal Name*
:::
```

Renders as large upright text under a dark rule, with a small gray attribution line.

### Numbered steps

```markdown
::: {.steps}
1. First step — brief description
2. Second step — brief description
3. Third step — brief description
:::
```

Renders as `01 / 02 / 03` teal counters beside each step.

### Timeline

```markdown
::: {.timeline}
- **2019** Cluster commissioned
- **2021** GPU partition added
- **2023** Storage doubled
:::
```

Each bullet becomes a milestone on a horizontal teal line, evenly
spaced in document order. The bold lead renders as the teal label above the
description. 4–6 milestones fit comfortably; more get cramped. For dated
history, roadmaps, or an agenda-with-dates. Undated process → `.steps`;
branching flow → mermaid.

### Mermaid diagrams

````markdown
```{mermaid}
%%| fig-width: 9
flowchart LR
  A[Login node] --> B{Scheduler}
  B --> C[Compute nodes]
```
````

Built into Quarto — no extension. Diagrams pick up brand colors automatically
via the `$mermaid-*` SCSS variables in `custom.scss`. Flowcharts, sequence
diagrams, gantt, `timeline`, `mindmap`, and `sankey-beta` all render. Use for
architecture and pipeline structure; this replaces hand-authoring SVG diagram
files for most cases (the never-inline-`<svg>` gotcha still applies to
hand-written SVG). Size with `%%| fig-width: N`.

### Plots that match the deck (matplotlib)

```python
from matplotlib import font_manager, pyplot as plt

for f in ("Regular", "SemiBold"):
    font_manager.fontManager.addfont(f"assets/fonts/IBMPlexSans-{f}.ttf")
plt.style.use("assets/deck.mplstyle")

fig, ax = plt.subplots()
...
fig.savefig("assets/my-figure.svg")
```

`assets/deck.mplstyle` sets the deck's typeface, colours, hairline grid, and a
figure size that fills a figure-first slide (9.6 × 5.0 in) with text large
enough to read from the back of a room. Text is saved as outlines, so the SVG
looks the same on any machine. A figure that matches the slides is the main
thing that makes a technical deck look made, not assembled.

`assets/charts/make-plot-example.py` is a worked example (it made
`scaling.svg`): one emphasized series, a gray reference line, direct labels
instead of a legend, and the slide's number annotated on the plot. Run it with
`uv run --no-project --with matplotlib python assets/charts/make-plot-example.py`.

The first colour in the cycle is brand teal; use it for the series the slide
is about and gray (`#8a9498`) for context. For figures made elsewhere (VMD,
ORCA plots, a paper's PDF), match what you can: Plex or a plain sans, no
title inside the image, transparent or white background.

### Chart figures (assets/charts/)

```markdown
<img src="assets/charts/treemap.svg" style="max-width: 100%; max-height: 480px;">
```

Five brand-styled example figures for data that outgrows bars and pies, with a
generator script (`assets/charts/make-examples.mjs`) to adapt with real data:

| File          | Form           | The job it does                                  |
|---------------|----------------|--------------------------------------------------|
| `treemap.svg` | treemap        | hierarchical part-to-whole (area = share)        |
| `sunburst.svg`| sunburst       | same job as rings + a headline total in the hole |
| `bubbles.svg` | packed bubbles | magnitude at a glance; engagement over precision |
| `sankey.svg`  | sankey         | flow between stages, one path emphasized         |
| `voronoi.svg` | voronoi        | continuous value over a sampled 2-D space        |

Style contract baked into the generator: categorical trio `#0093A1 #E0A32E
#E35B6A` (validated for colorblind separation on white), sequential = teal ramp,
2px white gaps instead of borders, direct labels over legends, one emphasized
series with the rest recessive. Keep those rules when adapting. Chart-choice
guidance (which form for which data) lives in `content-design.md`.

Each SVG embeds a small subset of IBM Plex Sans (about 20 KB), because an SVG
shown through `<img>` cannot use the page's fonts. The generator reads the
subsets from `assets/fonts/*-subset.woff2`. They cover Latin text and common
symbols; a label with other characters falls back to Helvetica.

### Stat cards

```markdown
::: {.stat-row}
::: {.stat-card}
**80 GB**
VRAM (A100)
:::
::: {.stat-card}
**~10x**
speedup
:::
:::
```

Lays out horizontally, with a hairline between figures. The `**bold**` text becomes the large
teal figure; plain text is the label. For two to four numbers; for one, use `.big-number`.

### Big number

```markdown
## One GPU node replaces a 64-core CPU run

::: {.big-number}
**30×**

faster on one A100 than on 64 CPU cores, at the same accuracy
:::
```

One headline result, very large, with the sentence that gives it meaning. The
`**bold**` first line is the figure; the paragraph after the blank line is the
label. Composable: it can sit in a column beside a figure.

### Statement slide

```markdown
## A job that asks for less *starts sooner* {.statement}

Optional supporting line.
```

The heading itself is the statement, set large and lowered on the slide.
`*Emphasis*` inside it renders teal, not italic. An optional paragraph below is
a gray supporting line. Use for the one sentence a section exists to deliver;
one per section at most.

### Figure-first slide

```markdown
## Scaling stops paying off past 64 cores {.figure-first}

<img src="assets/charts/scaling.svg" alt="…">

Caption or source line.
```

The title states the finding and the figure takes the rest of the slide. Put
exactly one image on the slide: Quarto's auto-stretch then sizes it to the
space the title and caption leave. The paragraph after it is a small gray
caption. Write the title as the sentence the figure proves, not as a label
("Results").

### Dark slide

```markdown
## The f orbital sits on the metal {.figure-first background-color="#14181a"}

<img src="assets/orbital-render.png" alt="…">

Caption or source line.
```

Add `background-color="#14181a"` to any slide for a molecular render, a
spectrum, or a micrograph that reads better on black. Text switches to light
automatically, and the sidebar stripe and bottom rule are hidden. Combine it
with `.figure-first` when the image is the slide. Use it for the image's sake;
a dark slide with only text is a section divider.

### Title slide image

```yaml
title-slide-attributes:
  data-background-image: assets/hero.png
  data-background-size: 36%
  data-background-position: 92% 45%
```

Optional, in the talk's YAML header. Places one image on the right of the
title slide; the title text then keeps to the left 54% so they never overlap.
Use a render or figure from the work itself, not stock art. `template.qmd` has
the block commented out; `gallery.qmd` has it live.

### Status pills (for tables)

```markdown
| Feature | Tool A | Tool B |
|---------|--------|--------|
| GPU support | [Yes]{.pill-yes} | [No]{.pill-no} |
| Partial feature | [Partial]{.pill-partial} | [Yes]{.pill-yes} |
```

Three classes: `.pill-yes` (filled teal dot), `.pill-partial` (half-filled dot), `.pill-no`
(empty gray dot, gray text). Each renders as a dot plus the word, so the state still reads in
grayscale. The class names are kept from the earlier pill design.

### Tables

Tables use journal-style rules: heavy lines top and bottom, one under the header,
light hairlines between rows, no fills. Right-align numeric columns in the
markdown (`---:`); figures are tabular, so digits line up.

### Key finding box

```markdown
::: {.key-finding}
Tool A achieves **~10x** speedup at comparable accuracy.
:::
```

Teal rule above, a small `Key finding` label auto-prepended, the statement in larger text. Bold text renders in teal.

### Scroll box (long code / transcripts)

```markdown
::: {.scroll-box}
` ```python
# a long file the audience can scroll through and copy
... `
:::
```

Caps the block at a fixed height and scrolls inside it, so a full `SKILL.md`,
a long transcript, or a big output block stays on one slide. Variants:
`.scroll-box.tall` (600px), `.short` (340px), `.shorter` (265px). For content
shown as *rendered markdown* (headings, tables) rather than a code fence, use
`.scroll-box.prose` — the box itself scrolls and gets a bordered card.

The box has exactly one scrollbar (vertical, branded teal): code wraps instead
of scrolling sideways, and global slide-scroll is off, so there's no second bar.
Keep a scroll-box slide sparse — title + box, little else — so the box is the
only thing that needs to scroll. If a slide genuinely needs the *whole* slide to
scroll, add `{.scrollable}` to that `##` heading (it's off by default).

### Compact table (dense matrices)

```markdown
::: {.text-xs}
::: {.table-compact}
| App | Feat A | Feat B | ... |
|-----|--------|--------|-----|
...
:::
:::
```

For ~20+ row tables that overflow at normal size. Wrap inside a `.text-xs`
div; `.table-compact` tightens padding and font further.

### Annotated screenshot

```markdown
::: {.annotated-shot}
<img src="assets/screenshot.png" style="max-width:100%; max-height:540px;">
[Step 1: open the panel]{.shot-label style="left:8%; top:18%;"}
[**Result** appears here]{.shot-label style="left:55%; top:70%;"}
:::
```

Positions teal label chips in percent coordinates over an image so they track
it as it scales. Use `**bold**` inside a label for a cyan-highlighted key term.

### Images: .img-frame and .center-content

```markdown
<img src="assets/shot.png" class="img-frame" alt="…">
```

`.img-frame` is the standard screenshot treatment: centered, capped in both
dimensions, rounded corners. Variants: `.short` (280px, shot + bullets),
default (400px), `.tall` (540px, portrait/full-slide). Use it instead of
inline `style="max-width…"` on every image. `.center-content` centers a mixed
block (image + caption) — both were previously re-invented per talk.

### Screenshot carousel (r-stack gallery)

```markdown
::: {.r-stack}
::: {.fragment .fade-out fragment-index=0}
<img src="assets/app1.png" class="img-frame short">
:::
::: {.fragment .fade-in-then-out fragment-index=0}
<img src="assets/app2.png" class="img-frame short">
:::
::: {.fragment .fade-in fragment-index=1}
<img src="assets/app3.png" class="img-frame short">
:::
:::
```

Pages through N screenshots in one frame. Recipe: first image `.fade-out
fragment-index=0`; middle images `.fade-in-then-out` with fragment-index 0, 1,
2, …; last image plain `.fade-in` with the final index (so it stays). PDF
export prints the layers overlapping — keep carousels optional to the point.

### Context pin

```markdown
## Slide A {auto-animate=true}
<img src="assets/molecule.png" class="context-pin" alt="…">
…data…

## Slide B {auto-animate=true}
<img src="assets/molecule.png" class="context-pin" alt="…">
…more data…
```

Pins a small reference image (the molecule, the architecture, the dataset) at
fixed top-right canvas coordinates across consecutive slides while the content
below changes — the audience keeps orientation during a data walkthrough.
Geometry lives in the class (capped 230×200px, `position: fixed` so it anchors
to the canvas and can't drift, even on a `{.center}` slide). `{auto-animate=true}` on the
whole run makes the transition seamless. The pin overlays the content area:
keep pin-slide content in a ~75% column (or short lines) so nothing runs
underneath it.

### Exercise block + countdown (workshops)

```markdown
::: {.exercise}
**Submit your first array job** (~5 min)

1. step…
2. step…

Goal: what done looks like.

{{< countdown "5:00" bottom="0" right="0" >}}
:::
```

`.exercise` is the do-it-now block: green rule and `Exercise` label, bold first line =
title + time estimate, numbered steps, and a "Goal:" line so attendees know
when they're done. The `countdown` shortcode (extension:
`gadenbuie/countdown`, wired via `_extensions/`) drops a click-to-start timer;
brand colors are configured under the `countdown:` key in `_quarto.yml`
(idle teal → running green → warning amber → finished red). Position with
`bottom`/`right`/`top`/`left` attributes. Keep the shortcode **inside** the
`.exercise` div so the timer anchors to the block; outside it, the timer
anchors to the full-height slide and lands on the footer rule.

### Follow-along setup slide

The workshop opener: numbered `.steps` (login, clone, env, check) in the wide
column, QR + URL in the narrow one. The check step should print a single
unambiguous word (`ready`) so attendees self-verify. Regenerate the QR for a
new talk:

```bash
npx qrcode -t svg -d '#1C6D72' -o assets/qr-materials.svg '<materials-url>'
```

### Computed tables — a decision, not a default

The template is display-only: no R/Python execution at render time, so a clone
renders anywhere Quarto runs. Research talks that want live-computed tables
(kable/gt/pandas) can opt in per talk — add `knitr: true` (or a jupyter
kernel) to the talk's YAML and accept that rendering now needs that
environment. Prefer pasting computed results as markdown tables or SVG unless
the numbers genuinely change between renders.

### Swap in place (r-stack)

```markdown
::: {.r-stack}
::: {.fragment .fade-out fragment-index=0}
<img src="assets/before.png">
:::
::: {.fragment .fade-in-then-out fragment-index=0}
<img src="assets/after.png">
:::
:::
```

Stacks its children in the same spot; the fade fragments toggle between them on
click (A fades out as B fades in, same `fragment-index`). Use for before/after,
A-vs-B comparisons, or layering diagram steps. Works with images, cards, or
`.scroll-box` code blocks. All reveal.js built-ins — no custom CSS. For more
than two states, give each a successive `fragment-index` and the matching
`.fade-in-then-out`. Note: fragments inside an r-stack flatten in PDF export
(decktape shows the layers overlapping), so keep the swap optional to the point.

### Animated emphasis (rough notation)

```markdown
- Circle the [one number that matters]{.rn-fragment rn-type=circle rn-color="#E35B6A"}
```

Extension: `roughnotation` (filter, wired in `_quarto.yml`). Wraps a phrase in a
hand-drawn annotation that sweeps over it as a fragment step. `rn-type`:
`highlight` (default, yellow marker), `circle`, `underline`, `box`,
`strike-through`, `bracket`. Set `rn-color` to a brand color for everything
except the default highlight: teal `#1C6D72` or accent `#E35B6A`. Use instead
of bold/emoji when landing one phrase mid-sentence. One or two per slide, max.
PDF caveat: the annotations are drawn by JS on fragment events, which never
fire in print context — the PDF shows the plain unannotated text. Fine for a
handout, but don't hang the slide's meaning on the annotation alone.

### Word highlight in code (highlightword)

```markdown
::: {.fragment .highlightword word="nodes" style="background:#6AD1E366;"}
:::
```

Extension: `highlightword` (revealjs plugin, wired in `_quarto.yml`). An empty
fenced div that, on its fragment step, paints `style` over the first occurrence
of `word` in the slide's first code block. `number=2` targets the second
occurrence, `chunk=2` the second code block. Complements `code-line-numbers`
(whole lines) with token-level emphasis. Caveat: matching is against the
syntax-highlighted HTML, so a `word` that the highlighter splits into multiple
tokens (e.g. `--nodes=4`) silently fails to match — pick a single token and
check the highlight actually fires in preview.

### Chat conversation (chat-bubbles)

```markdown
::: {.chat}
::: {.bubble-right}
Why is my job stuck in the queue?
:::

::: {.fragment .bubble-left}
It's pending on `Resources` — you asked for 4 GPUs on a 2-GPU partition.
:::
:::
```

Extension: `chat-bubbles` (revealjs plugin, wired in `_quarto.yml`). Messages
render as rounded chat bubbles, revealed per click with `.fragment`, and the
conversation auto-scrolls once it outgrows the slide (capped at 520px in
`custom.scss`). `.bubble-right` = self (teal), `.bubble-left` = other (gray);
`.bubble-left-2` (green) and `.bubble-left-3` (accent) for more participants —
colors are rebranded in `custom.scss`, not iMessage defaults. Made for
AI-assistant transcripts; for a long transcript the audience should scroll
themselves, use `.scroll-box.prose` instead. Skip the extension's emoji
`.reaction` feature.

### Speaker notes

```markdown
::: {.notes}
What to say here — not shown on the slide.
:::
```

Visible only in presenter view (press `s` during the talk); hidden on the slide
and in PDF. Use for delivery cues, not content the audience needs to see.

### Free-form placement (.absolute)

```markdown
![](assets/personal/cat-padfoot.jpg){.absolute top=120 right=40 width="300"}
![](logo.png){.absolute bottom=20 left=40 width="200"}
```

Places an element at exact slide coordinates (`top`/`bottom`/`left`/`right` in px,
plus `width`/`height`), independent of the normal flow. Use for a logo/ecosystem
wall (several logos scattered across a slide), overlapping elements, or pinning a
small photo in a corner. reveal.js built-in — no custom CSS. Coordinates are on
the 1280×720 canvas; keep elements clear of the sidebar stripe (left ~45px) and
the bottom rule (below ~52px).

### Reusable personal photos

Cats, hedgehog, and a photo of me live in `assets/personal/` (see its README).
Reference with `<img src="assets/personal/cat-orange.jpg" ...>`. The closing
slide pattern uses one by default — the running joke is a cat on the final slide.

---

## Slide authoring guidelines

- Start from the default slide (title + one thing). See "Start here" at the top
- Keep bullets to 3–5 per slide. A plain full-width list is fine; a longer one is two slides
- Don't add a callout, box, or image to fill space. An emptier slide is the better slide
- **No emoji in slide content.** For status in tables use `.pill-yes/partial/no`; for emphasis use
  rough notation. Emoji only where they're the literal subject matter (e.g. a
  slide about chat reactions).
- Don't wrap content in a size class by default; the base size needs none. Reach for
  `.text-sm` only when a slide is dense
- Slide titles are plain text: no icons, no decoration

---

## Brand colors (do not change these)

| Variable        | Hex       | Use                             |
|-----------------|-----------|---------------------------------|
| `$brand-cyan`   | `#6AD1E3` | Links on dark slides            |
| `$brand-green`  | `#21A364` | Tip callouts, exercise          |
| `$brand-teal`   | `#1C6D72` | Sidebar bar, section BG, h3, emphasis |
| `$brand-dark`   | `#2a2a2a` | Body text, table rules          |
| `$brand-accent` | `#E35B6A` | Warnings only (accent-box)      |
| `$brand-link`   | `#0066cc` | Hyperlinks                      |

Structure (hairlines, callout rules, table row lines) uses the neutral `$rule`
and `$rule-soft` grays, so brand colour stays reserved for emphasis. The deck
has no gradients; the sidebar is a slim flat teal bar. Don't add any.

Type is IBM Plex Sans and IBM Plex Mono, vendored in `assets/fonts/` and loaded
through the `css:` entry in `_quarto.yml`, so a deck looks the same on any machine.
The same directory holds TTF copies for matplotlib and the subsets embedded in
chart SVGs.
