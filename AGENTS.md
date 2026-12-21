# Quarto Presentation — Agent Instructions

Quarto revealjs presentation template. The talk is `template.qmd` (or the file
it was renamed to); `gallery.qmd` is a reference deck with one example of every
pattern. Rendered output goes to `_output/` (or `docs/` if publishing to GitHub
Pages).

This file is the entry point for any agent (Claude Code, OpenCode, Qwen Code,
Aider, etc.) working in this repo. `CLAUDE.md` is a symlink to this file so
Claude Code reads the same content natively.

---

## Where to look for what

Two reference files sit alongside this one. Load each only when a task
actually needs it — they're long enough that preemptive loading wastes
context on small models.

- **`slide-patterns.md`** — Layout palette, CSS classes, components, brand
  colors. Load when authoring or modifying slide structure
  or visuals.
- **`content-design.md`** — What to actually *write* on slides: narrative
  arc, writing rules, anti-patterns, deck review. Load when designing slide
  content from scratch, critiquing a deck, or rewriting prose.

This file (`AGENTS.md`) stays loaded and covers: project orientation,
rendering, the intent → pattern dispatch table, guardrails, and known gotchas.

---

## Rendering

```bash
# Live preview (opens browser, auto-refreshes on save)
quarto preview presentation.qmd

# One-shot render + PDF
./build.sh                  # auto-detects the talk (skips gallery.qmd)
./build.sh my-talk.qmd      # explicit
./build.sh gallery.qmd      # render the pattern reference

# Screenshots for review (run from project dir)
mkdir -p _screenshots/check
npx decktape reveal --screenshots --screenshots-format png \
  --screenshots-directory /abs/path/_screenshots/check \
  --size 1280x720 "_output/file.html" slides.pdf
# Note: screenshots-directory MUST be absolute; PDF name MUST be relative
```

For batch visual QA without filling the main context with PNGs, delegate to the
**`slide-reviewer`** sub-agent (`.claude/agents/`): it renders, screenshots the
slides you name, reads them, and returns a terse per-slide pass/clip report. It
returns text, not images — so screenshot directly yourself when you or the user
need to actually see a slide.

### Reviewing how slides actually look

The deck is HTML; what the audience sees is the **screen** render, so review there:

- **`quarto preview file.qmd`** in a browser is the source of truth. Press `F` for
  fullscreen (actual presentation size) and arrow through. This is the only view
  that shows screen-only behaviour: code wrapping, the copy button, scrollbars,
  fragments, hover, auto-animate.
- **decktape** screenshots render in *print* context (good for a quick PDF-style
  overview, and what `build.sh` uses for the PDF) but they hide screen-only bugs —
  code that scrolls sideways, the copy button, overlay scrollbars all look fine in
  decktape and broken live. Do not sign off on those from a decktape PNG.
- For a **screen-accurate screenshot of one slide** (e.g. to confirm a fix without
  opening a browser), drive headless Chrome/puppeteer at a 1280×720 viewport and
  navigate by slide id: `file.html#/<slide-id>` (the id is the slugified heading,
  e.g. `#/code-bash`). Querying `el.scrollWidth > el.clientWidth` is the reliable
  way to catch overflow a screenshot can hide.

What to scan for, worst-case slides first (dense tables, 3+ columns, long code,
images + callout):

- **Overflow / clipping** — all content sits within the frame and *above* the brand
  rule; nothing runs off the bottom. reveal won't scroll the slide (global
  `scrollable` is off by design), so overflow clips silently — catch it here.
- **No horizontal scrollbar** on code blocks (you can't use it mid-talk).
- **Readable sizes** — code and body text legible from the back of a room; bump a
  dense slide to `.text-sm` rather than cramming.
- **Consistency and restraint** — the same kind of content uses the same pattern
  throughout, and nothing on a slide is there only for decoration (see the default
  rule under the pattern catalog below).

### Verifying a CSS / visual change actually landed

Two traps when confirming a `custom.scss` edit reached the output:

- **The compiled theme CSS is URL-encoded inside a `<link href="data:text/css,…">`,
  not a plain `<style>` block.** Grepping `_output/*.html` for a selector or rule
  fails — `{` is `%7B`, spaces are `%20`, etc. To search it, decode the data URI
  first, e.g.
  `python3 -c "import re,urllib.parse;h=open('_output/gallery.html').read();css=''.join(urllib.parse.unquote(x) for x in re.findall(r'data:text/css,([^\"]*)',h));print('rule' in css)"`.
  Don't conclude a rule "didn't compile" from a raw grep — that's a false negative,
  not a stale cache.
- **decktape screenshots are a print/export context.** Hover-only affordances and
  overlay scrollbars may not appear in them even when they work live. Confirm those
  in `quarto preview` in a real browser, not from a PNG.

## Environment

Use the conda env matching the project directory name, or the `quarto` env
if present. Quarto must be available on `PATH`.

## Publishing to GitHub Pages (optional)

If the talk should be served from GitHub Pages, two changes:

1. In `_quarto.yml`, set `output-dir: docs` (Pages serves from `/docs` on `main`).
2. In `build.sh`, after `quarto render`, copy the rendered HTML to `index.html`
   so the root URL works:
   ```bash
   cp "${HTML_FILE}" "${OUTPUT_DIR}/index.html"
   ```
3. On GitHub: **Settings → Pages → Source: Deploy from a branch → Branch:
   `main` / `/docs`**.

The rendered HTML is `self-contained: true`, so a plain copy is sufficient —
no asset wrangling needed.

---

## File structure

| File                  | Purpose                                                         |
|-----------------------|-----------------------------------------------------------------|
| `AGENTS.md`           | This file — entry point for agents                              |
| `CLAUDE.md`           | Symlink → `AGENTS.md` (so Claude Code loads it natively)        |
| `slide-patterns.md`   | Layouts, CSS, components, brand colors — loaded when authoring  |
| `content-design.md`   | Writing rules, narrative, deck review — loaded when writing     |
| `template.qmd`        | Starter deck: a 14-slide skeleton of a technical talk. The talk itself |
| `gallery.qmd`         | Reference deck: one example of every pattern, to copy from      |
| `custom.scss`         | All styles — only file to edit for visual changes               |
| `_quarto.yml`         | Quarto config — rarely needs editing                            |
| `build.sh`            | Render HTML + produce PDF in one command (`./build.sh`)         |
| `new-presentation.sh` | Scaffold a new talk (`./new-presentation.sh <dir> "Title"`)     |
| `_extensions/`        | Vendored Quarto extensions (roughnotation, highlightword, chat-bubbles, countdown) — snapshot copies, committed |
| `assets/charts/`      | Example chart SVGs + their generators (`make-examples.mjs`, `make-plot-example.py`) |
| `assets/deck.mplstyle`| Matplotlib style so plots match the slides (type, colours, size) |
| `assets/deck.theme`   | Syntax-highlighting colours (`highlight-style` in `_quarto.yml`) |
| `assets/section-footer.html` | Script that puts the current section title in the footer |
| `assets/fonts/`       | Vendored IBM Plex: woff2 + `fonts.css` for the deck, TTF for matplotlib, small subsets embedded in chart SVGs |

`template.qmd` is the talk: a short skeleton that follows the technical-talk
arc (overview, problem, approach, results with a limits slide, summary,
acknowledgments, appendix) with instructive placeholders. `gallery.qmd` holds
one example of every slide pattern; copy slides from it into the talk, and
render it (`./build.sh gallery.qmd`) to check a `custom.scss` change against
every component. A new pattern gets its example in `gallery.qmd`, not in the
starter.

### Starting a new talk

This repo is a **GitHub template repository**. The primary way to start a talk is:

```bash
gh repo create my-talk \
  --template charliecpeterson/presentation-template \
  --private --clone
cd my-talk
# edit the title/subtitle in template.qmd's YAML header, then write
```

That makes a fresh repo with its own clean history (not the template's), the
remote already set, and every template file — including `.claude/agents/`,
`assets/personal/`, and these docs — copied in. Do NOT `git clone` the template
and repoint the remote: that drags the template's entire commit history into the
talk.

`new-presentation.sh` remains as an offline/local fallback (it also substitutes
the title/subtitle), but it creates the talk as a sibling directory and you must
`git init` and create the remote yourself.

### Extra slides / appendix

The deck ends with an `# Extra Slides` section: a parking lot for slides that
aren't in the main flow but shouldn't be deleted — backup detail, answers to
likely questions, or material the audience can browse/download afterward. When
the user says they have more slides than time, want to "hold," "park," "stash,"
or "keep for later/afterward" a slide, or want to cut something without losing
it — move it into this section rather than deleting it.

Mark every appendix slide (and the section divider) `{visibility="uncounted"}`.
Uncounted slides fully render and ship in the HTML/PDF and stay navigable, but
they don't count toward the main talk's `c/t` slide number. To promote one back
into the talk, move it up into the right section and drop the attribute.

Do NOT use `{visibility="hidden"}` for this — hidden slides are dropped from the
HTML and the PDF entirely, so they don't ship. `uncounted` is the one to use.

---

## Slide-type catalog — intent → pattern

**The default slide is a sentence title and one thing under it:** a figure, a
code block, a table, an equation, or three to five lines of text. Start from the
core patterns. Use an occasional pattern only when the content has that shape
(a comparison, a sequence, a quote), never to make a deck look more varied. The
same kind of content should look the same every time it appears.

Side callouts, boxes, and stat rows are occasional. A slide does not need one.

### Core — a technical talk is built from these

| Goal / User says…                                  | Pattern to use                              |
|----------------------------------------------------|---------------------------------------------|
| "Introduce the talk / agenda"                      | Overview slide                              |
| "Start a new major section"                        | `# Title {background-color="#1C6D72"}`      |
| "Make a point" (the default)                       | Plain slide: sentence title + 3–5 lines     |
| "Show a result / plot / diagram"                   | Figure-first, `## Finding {.figure-first}`  |
| "Show a shell command or code"                     | Code block — language auto-labeled          |
| "Show a command AND its output"                    | Code block + ` ```{.output} ` block         |
| "Show numbers in a table"                          | Markdown table, `---:` on numeric columns   |
| "Chemistry / math: sub/superscript, equations"     | `~x~` `^x^`, `$…$` inline, `$$…$$` display   |
| "One sentence the audience must remember"          | Statement slide, `## Sentence {.statement}` |
| "One headline number"                              | `.big-number`                               |
| "Cite the paper a figure/result came from"         | `::: footer` citation (repeat per section)   |
| "Wrap up / final slide"                            | Summary slide (takeaways + contact)         |
| "Acknowledgments / contributors + funding"         | Acknowledgments slide                       |
| "Add speaker notes / presenter cues"               | `::: {.notes}` div (presenter view only)    |

### Occasional — only when the content has this shape

| Goal / User says…                                  | Pattern to use                              |
|----------------------------------------------------|---------------------------------------------|
| "Show where materials are / links"                 | Resources & Materials slide                 |
| "Main content + a note on the side"                | Two-Column 60/40 with a callout             |
| "Explain a concept with two sides"                 | Two-Column 50/50                            |
| "Compare two options / before vs after"            | Comparison slide (highlight/accent box)     |
| "Compare three options / show a spectrum"          | Three-Column 33/33/33 (`.text-sm`)          |
| "Show several A-vs-B examples on one slide"        | Stacked Comparisons (multiple A/B rows)     |
| "Quick numbered list of steps"                     | `.steps` list                               |
| "Walk through a process with descriptions"         | Step-by-Step prose slide                    |
| "Show a diagram / screenshot with notes"           | Image + Caption (60/40)                     |
| "Walk through a real screenshot of a tool / demo"  | Big Screenshot + Bullets (55/45, `.text-sm`)|
| "Tall portrait screenshot (terminal, chat, mobile)"| Image — constrained for screenshots         |
| "A render, spectrum, or micrograph on black"       | Dark slide, `{background-color="#14181a"}`  |
| "Put an image on the title slide"                  | `title-slide-attributes` in the YAML header |
| "Quote a finding / cite a paper"                   | `.pull-quote` block                         |
| "Walk through code line-by-line on click"          | Code block + `code-line-numbers="1\|3-5\|8"` |
| "Morph code/box/diagram between two slides"        | Two `##` slides, both `{auto-animate=true}`  |
| "Compare code in two languages"                    | Two-column 50/50 with code blocks           |
| "Highlight one word in a code block on click"      | `.highlightword` fragment div               |
| "Long code / transcript / SKILL.md to scroll"      | `.scroll-box` (or `.scroll-box.prose`)      |
| "Display 2–4 key numbers / metrics"                | `.stat-row` + `.stat-card`                  |
| "Feature comparison table"                         | Table + `.pill-yes/partial/no`              |
| "Dense matrix / 20+ row table"                     | `.table-compact` wrapper (inside `.text-xs`)|
| "Highlight a single key result"                    | `.key-finding` box                          |
| "Highlight a takeaway"                             | `.highlight-box`                            |
| "Warn about a gotcha"                              | `.callout-warning` or `.accent-box`         |
| "Cite a source on just this slide"                 | `::: footer` div at bottom of slide         |
| "Reveal bullets one at a time"                     | `. . .` fragments between bullet groups     |
| "Circle / underline / highlight a phrase on click" | `[...]{.rn-fragment}` (rough notation)      |
| "Screenshot with callout labels on it"             | `.annotated-shot` + `.shot-label` chips      |
| "Page through several screenshots in place"        | Screenshot carousel (`.r-stack` + fragments)|
| "Toggle two images/versions in the same spot"      | `.r-stack` + fade fragments (swap in place) |
| "Keep the molecule/system visible across slides"   | `.context-pin` image + auto-animate         |
| "Center / size a screenshot"                       | `.img-frame` (`.short`/`.tall`), `.center-content` |
| "Draw an architecture / pipeline / flow diagram"   | ```` ```{mermaid} ```` block (brand-themed) |
| "Milestones / roadmap / history with dates"        | `.timeline` list                            |
| "Part-to-whole or hierarchy chart (not a pie)"     | treemap/sunburst SVG (`assets/charts/`)     |
| "Show quantity flowing between stages"             | sankey SVG (`assets/charts/`)               |
| "Value over a sampled 2-D space"                   | voronoi SVG (`assets/charts/`)              |
| "Show a chat / AI-assistant conversation"          | `.chat` + `.bubble-left/right` bubbles      |
| "Hands-on exercise / now you try it"               | `.exercise` block (+ countdown timer)       |
| "Give attendees a timed break / task timer"        | `{{< countdown "5:00" >}}` shortcode        |
| "Workshop setup / follow-along / login steps"      | Follow Along slide (steps + QR)             |
| "Scatter logos / place things at exact spots"      | `.absolute` (top/left/right/bottom + width)  |
| "Cat / personal photo on the closing slide"        | `assets/personal/` (see its README)          |

If the user is asking what to *say* (not how to render), load
`content-design.md` instead.

---

## What NOT to change

- `.reveal::before` (left sidebar stripe) — a slim flat teal bar, the deck's one
  signature. Don't widen it, add a gradient, or add other persistent chrome.
- `.reveal::after` (bottom rule) — a neutral hairline. Position
  (`bottom: 52px`) is intentional: the rule sits *above* the footer metadata
  row (Quarto's footer text, per-slide `::: footer` citations, slide number —
  all at ~10–18px from bottom) and acts as the visual divider between them.
  Per-slide `::: footer` citations render below the rule, overriding the
  default footer for that slide. Do not move the rule back over the footer text.
- The flat, rule-based look: no gradients, no
  tinted boxes with a coloured left border, no drop shadows, no decoration on
  slide titles. New components draw structure with `$rule` / `$rule-soft`
  hairlines and type, and keep brand colour for emphasis.
- `center: false` in `_quarto.yml` — every slide title sits at the same height.
  Don't switch global centering back on; the title slide and section dividers
  are centered by Quarto's `center-title-slide` default, and a single slide can
  opt in with `{.center}`.
- The `$brand-*` color variables in `custom.scss`
- The `footer:` value in `_quarto.yml` without asking. It is the fallback text;
  inside a titled section the footer shows that section's title instead
  (`assets/section-footer.html`), and a slide's `::: footer` overrides both.
- `controls: false` in `_quarto.yml` — navigation arrows are disabled intentionally
- Global `scrollable` is intentionally OFF — do not re-add `scrollable: true`. It puts a
  second scrollbar on the *slide* on top of any `.scroll-box`'s inner one (the "two sliders"
  problem). For a slide that genuinely must scroll as a whole, add `{.scrollable}` to that one
  `##` heading. Long code wraps via `code-overflow: wrap`, so it doesn't need slide scroll either.

## Known gotchas — do not reintroduce these bugs

- **Never add `background-image` to `.reveal section.has-dark-background`** — any gradient on section
  break slides creates a visible rectangular artifact in rendered output (root cause: gradient layer
  boundaries interact with the sidebar stripe pseudo-element)
- **`{footer="..."}` on headings does NOT work** — use `::: footer ... :::` div inside the slide body
- **Content before the first heading becomes a blank slide** — anything between the YAML header and
  the first `#`/`##` (even an HTML comment) renders as an empty, counted slide. Put comments under
  the heading. (`{visibility="hidden"}` slides themselves are dropped from HTML and PDF cleanly.)
- **Put `{{< countdown >}}` inside the `.exercise` div** — with `center: false` a slide's `<section>`
  is full height, so a timer placed outside the block with `bottom="0"` lands on the footer rule.
  Inside the div it anchors to the exercise block.
- **Figure-first slides need exactly one image** — the layout relies on Quarto's auto-stretch, which
  only fires for a lone image on the slide. With two images it falls back to a 480px height cap.
- **Math is MathML, not MathJax** — `html-math-method: mathml` makes math render offline (MathJax
  loads from a CDN even with `self-contained: true`, and `self-contained-math` did not change that
  for revealjs on Quarto 1.7). MathJax extensions such as mhchem `\ce{}` are unavailable; a talk
  that needs them sets `html-math-method: mathjax` in its own YAML and needs a network.
- **Mermaid diagrams are cramped in the PDF only** — in decktape's export the node boxes come out
  narrower than their labels, so text overlaps the edges. On screen (including arriving at the
  slide by normal navigation) the same diagram is laid out correctly. If the PDF handout matters
  for a diagram, export it to `assets/*.svg` and reference it with `<img>`.
- **An SVG shown with `<img>` cannot use the deck's web fonts** — its text falls back to a system
  font unless the file carries the font itself. The chart generator embeds a Plex subset; a
  matplotlib figure saved with `assets/deck.mplstyle` stores text as outlines. Hand-made SVGs
  need one or the other.
- **Nested `em` font sizes compound** — only set `font-size` on the outermost wrapper div; inner
  elements should use `font-size: 1em` to inherit without multiplying
- **The code language label uses `pre.bash` not `:has(code.bash)`** — decktape's Chromium doesn't
  support the `:has()` selector; always target the `<pre>` element's class directly
- **Brand bottom rule must sit ABOVE the footer row** — Quarto's default footer text is at
  `bottom: 18px` with a line-height that extends up to ~40px. If `.reveal::after` is positioned
  anywhere between ~10–45px, the rule collides with the footer text's ascenders and appears to
  overlap. Keep the rule at `bottom: 52px` (or higher). Do not "fix" by pushing the footer up
  into the slide content — push the rule up instead.
- **`. . .` fragment marker can render as literal text** — when surrounded by certain block types
  (callouts, highlight-boxes, image divs) without enough whitespace, the `. . .` paragraph renders
  as visible dots instead of acting as a fragment break. Always put blank lines on both sides, and
  if it still renders literally, drop the fragment — the slide usually reads fine without it.
- **Never inline `<svg>` in the `.qmd`** — Quarto runs inline HTML through a parser that lowercases
  case-sensitive SVG attributes (`viewBox`→`viewbox`) and drops camelCase elements (`markerWidth`,
  `feDropShadow`, `stdDeviation`). The coordinate system dies and every `<text>` reflows as plain
  paragraphs. Put the diagram in its own file under `assets/*.svg` and reference it with
  `<img src="assets/foo.svg">`; `self-contained: true` inlines it at render.
- **Tall images overflow without a height constraint** — `<img width="95%">` only constrains
  width, so portrait or tall screenshots blow past the bottom of the slide. Use
  `style="max-width: 100%; max-height: 540px; width: auto; height: auto;"` (or similar) to cap
  both dimensions. See the "Image — constrained for screenshots" pattern in `gallery.qmd`.
- **Dense slides need `.text-sm`** — the base size (no wrapper) is sized for 4–6 bullets. If you
  find yourself adding a 5th or 6th column, a third short paragraph, or a callout *and* a stat-row,
  wrap the slide's content in `.text-sm` (0.85em) before trying to compress content.
  Cheaper than rewording. Don't add `.text-md`: it is a no-op kept for older decks.
- **reveal overrides code `font-size` and `white-space` — and decktape hides it.** reveal ships
  `.reveal pre { font-size: .55em }` and `.reveal pre.sourceCode code { white-space: pre }`, which
  outrank bare `pre`/`code` rules AND Quarto's `code-overflow: wrap`. So a plain `pre { font-size }`
  does nothing, and code never wraps on screen (long lines scroll sideways — a scrollbar you can't
  use mid-talk). Override with `.reveal`-prefixed selectors (`custom.scss` already does). Critically,
  **decktape renders in print context** where code wraps by default and copy buttons behave
  differently, so it will NOT show these screen-only bugs. Verify code blocks in a real screen
  context — `quarto preview`, or headless Chrome/puppeteer at a 1280×720 viewport — not from a
  decktape screenshot.

---

## Common tasks
- **New slide**: "Add a slide about X after slide Y" — pick the matching pattern from the intent
  table above, then load `slide-patterns.md` for the markup detail
- **Rewrite content**: "Rewrite the overview slide to cover A, B, C" — load `content-design.md`
- **Add code example**: "Add a Python example showing X"
- **SCSS changes**: "Add a new utility class for X" — modify `custom.scss` only
- **Restructure**: "Move the resources slide to the end"
- **Render + review**: "Render and show me how slide N looks" — run `./build.sh`, screenshot
  with decktape, read the PNG images
- **Make a figure for a slide**: plot with `assets/deck.mplstyle` (see
  `assets/charts/make-plot-example.py`), save as SVG under `assets/`, show it on a figure-first slide
- **Plan a new talk from scratch**: load `content-design.md` and run the quick-start prompts
