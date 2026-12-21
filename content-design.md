# Slide Content Design

How to design the *content* of a technical talk: what goes on each slide, the
order of the argument, and what makes a slide worth showing. Load this file
when designing slide content, critiquing a deck, rewriting prose, or starting
a new presentation from a blank outline.

The talks this template is for: research talks (conference, seminar, group
meeting, defense), technical talks about a system or method, and hands-on
workshops. It is not written for pitches or sales decks.

See `AGENTS.md` for project orientation and rendering. See `slide-patterns.md`
for markup, CSS classes, and layout palette. This file does not cover visual
implementation.

---

## Core philosophy

A technical talk is an argument with evidence. The slides exist to show the
evidence: the figure, the number, the code, the equation. The speaker supplies
the connecting words.

Every slide should earn its place. If the audience could have inferred a slide
from the ones before and after it, it shouldn't exist.

**What this guide produces:**
- Slide-by-slide content with actual specifics
- One argument that runs through the whole deck
- Honest feedback about where content is thin or padded
- Concrete suggestions for what the user could add to strengthen weak slides

**What this guide avoids:**
- Filler openings ("Computational chemistry has become increasingly important…")
- AI-sounding constructions (see anti-patterns below)
- Padding to hit a slide count
- Slides that describe a topic without making a claim about it
- Decoration: a callout, box, or icon added because the slide looked empty

---

## The content standard

Every slide must meet this bar: **a reader who skims the slide should walk
away knowing something specific.**

A specific thing, with its number, name, or condition. A topic is not enough.

The examples below are illustrative; use the user's own numbers.

Bad slide: "Our workflow scales well on modern HPC systems."
Good slide: "Speedup is 27.8× at 64 cores and flat after that. Memory bandwidth is the limit."

Bad bullet: "Improved accuracy"
Good bullet: "Mean absolute error fell from 4.1 to 1.3 kcal/mol on the 212-complex test set"

Bad title: "Results"
Good title: "The model fails on complexes with coordination number above 8"

If a slide can't be made specific because the user doesn't have the data yet,
flag it explicitly and ask what they know. Don't invent specifics. Don't pad.

**One result per slide.** A slide with two findings gets remembered for
neither. Split it.

**An empty-looking slide is fine.** A sentence title and one figure is a
finished slide. Don't fill the space.

---

## The arc of a technical talk

Most research and technical talks follow the same six steps. Use them as the
default outline and let the section dividers follow them.

1. **Problem.** What is unknown, broken, or too slow, stated concretely enough
   that someone outside the subfield sees why it matters.
2. **Why it is hard.** What the obvious approach gets wrong, or what has
   blocked progress. This is what makes the audience want your approach.
3. **Approach.** What you did, as a mechanism. Give the parts that are new and
   name the parts that are standard without explaining them.
4. **Evidence.** The results, one per slide, strongest first. Say what each was
   measured against.
5. **Limits.** Where it fails, what it was not tested on, what you would not
   trust it for. Specialists look for this slide and trust the talk more when
   it is there.
6. **Next step.** What follows from the result, and where to get the code,
   data, or paper.

Rough weight for a 20-minute talk: one or two slides each for steps 1, 2, 5
and 6, and the rest on approach and evidence, with evidence the larger share.

**For a workshop,** the unit is a loop repeated per topic: the concept in one
or two slides, a worked example the attendees can see run, an exercise they do
themselves, then the common ways it goes wrong. Put setup and login steps
before the first loop and never inside one.

---

## Writing rules

These apply to all slide content.

**Voice:**
- Write the way a sharp person actually talks when they know their material
- Direct subject-verb-object sentences. Cut filler words.
- First person is fine ("we fit", "I measured"). Passive narration ("it was found that…") is not.
- Contractions are fine

**Precision:**
- Give units, and the conditions a number was measured under (system size, basis set, node type, batch size, whatever applies)
- Say what a result is compared against. "30× faster" means nothing without "than 64 CPU cores"
- Name the method, dataset, or software and its version where it affects the result
- Use the field's terms without defining them for a specialist audience. Define them once for a mixed one
- Keep the number of significant figures the measurement supports

**Punctuation:**
- No em dashes as a stylistic device. Use a period or a colon instead.
- Standard punctuation for slide content (periods, commas, colons, semicolons)
- Ellipses only if quoting someone

**Emoji:**
- No emoji in slide content.
- Never use emoji as bullet markers, in titles, or to signal enthusiasm. If the content is good, it doesn't need decoration.

**Structural anti-patterns to avoid:**
- Lists of three for rhythm ("fast, accurate, and scalable": what does this mean?)
- Rhetorical question payoffs ("So what does this mean for you?")
- Fake dramatic fragments ("The result? A 30× speedup.")
- Soft intensifiers ("quite", "really", "very", "fairly", "somewhat")
- Hedging openers ("It's worth noting that…", "It's important to understand…")
- "Not X, it's Y" constructions
- "Seamless", "robust", "leverage", "unlock", "state-of-the-art" without the comparison
- "Game-changer", "revolutionize", "transformative", "cutting-edge", "novel" as a substitute for saying what is new
- Numbered insights ("3 Key Takeaways")

**Bullet rules:**
- Bullets must be substantive. Each bullet should contain a claim or a fact, not a category label.
- If a bullet can't be written without being vague, the underlying content isn't ready. Flag this.
- Parallel structure is fine if it's natural, not forced.
- 3–5 bullets per slide max. If you have more, split the slide or cut.
- If a slide's bullets describe a figure, show the figure and say the bullets aloud.

---

## Workflow

### Step 1: Understand the presentation

Before writing any slide content, ask or extract:

1. **Topic and audience.** What is this about, and who is in the room: specialists in the subfield, researchers from neighbouring fields, or new users?
2. **Goal.** What should the audience know or be able to do afterwards?
3. **Format.** Conference talk, seminar, group meeting, defense, or workshop?
4. **Length.** How many minutes? Plan on about one slide per minute, fewer for dense figures.
5. **What they already have.** Figures, a paper or draft, an outline, or only a topic?

If the user has already provided this context, don't re-ask. Use it.

### Step 2: Build or review the structure

Before writing slide content, get the structure right:

- Map the material onto the six-step arc above. Note which steps have no content yet.
- The opening states the problem within the first two slides. No long "about me" or outline-of-the-outline.
- The main result arrives by the midpoint of the talk, not in the last three minutes.
- The last content slide is the takeaway the audience should repeat to a colleague.

If the user already has a structure, critique it. Flag slides that are
redundant, out of order, or missing. A missing limits slide is worth flagging
every time.

### Step 3: Write slide content

For each slide, produce:

**Slide title.** A full sentence that states the slide's claim.
- Good: "Latency dropped 60% after we removed the ORM"
- Good: "The barrier is 4 kcal/mol lower with the explicit solvent shell"
- Bad: "Performance Improvements", "Results", "Solvent Effects"

**Slide body.** The one thing that backs the title: a figure, a table, a code
block, an equation, or three to five lines of text.

**Layout assignment.** A pattern from the intent table in `AGENTS.md`. Start
from the core patterns: a plain slide, or figure-first when there is a figure.
Use an occasional pattern only when the content has that shape (a comparison,
a sequence of steps, a quote). The same kind of content gets the same pattern
every time; don't change layouts for variety.

**Substance check.** After each slide or section, note honestly whether the content is solid or relying on vague claims.

**What to add.** If a slide is thin, say so directly and list what specific information would make it stronger. Don't pad to compensate. Ask.

### Step 4: Flag and prompt for missing substance

This is the most important step. When content is thin:

- Say it plainly: "This slide makes a claim without evidence. Do you have a number, a figure, or a comparison that backs it up?"
- Suggest what kind of evidence would work: "A before/after timing, an error against a reference method, or one worked example would make this land."
- Never invent the missing content. Never soften the critique.

### Step 5: Deck-level review

Once all slide content exists, do a full pass across the whole deck. This is
separate from the per-slide substance check. Look at the deck as a sequence,
not a collection.

**Argument:** Read only the slide titles, in order. They should read as a short abstract of the talk. Where they don't, a title is a label instead of a claim, or a slide is in the wrong place.

**Flow:** Does each slide follow from the one before it? If you removed a slide, would the audience notice the gap? Flag slides that could be reordered without changing anything.

**Evidence:** Does every claim in a title have its support on that slide? Is each result compared against something? Is the limits step present?

**Transitions:** Flag slide pairs where the jump is abrupt. A transition problem usually means one of three things: a slide is missing in between, the order is wrong, or the title of one of the slides isn't doing its job. Suggest the fix specifically ("add a transition slide" is not useful: say what that slide should say).

**Redundancy:** Flag slides that make the same point twice in different words. Pick the stronger one. Cut the other or merge them.

**Pacing:** For timed talks, flag sections that look too dense for the time allocated. A derivation that needs 8 minutes crammed into a 2-minute slot is a structural problem, not a content problem. Move detail to the Extra Slides section rather than shrinking it.

**Restraint:** Flag slides carrying something that is not evidence: a side callout restating the title, a box around ordinary text, a stat row where one number matters.

Output the deck review as a separate section after the slide content:

```
## Deck Review

**Argument:** [Do the titles read as an abstract? Which ones are labels?]
**Flow:** [What works, what doesn't, specific slide numbers]
**Evidence:** [Unsupported claims, missing comparisons, limits]
**Transitions:** [Specific pairs that are abrupt, suggested fixes]
**Redundancy:** [Any slides making the same point, recommendation]
**Pacing:** [If timing is relevant, any density issues]
**Restraint:** [Slides with decoration to remove]

**Priority fixes:** [Ranked list of the 2-3 changes that would most improve the deck as a whole]
```

If the deck is in good shape, say so. Don't manufacture critique. But if there are real problems, name them clearly with slide numbers and specific suggestions.

### Step 6: Visual QA after rendering

When the deck has been rendered (see `AGENTS.md` for the screenshot command),
review each slide's PNG and check:

- Does all text fit inside the slide without overflow? If not: reduce bullet count, drop font size class one level, or split the slide.
- Is the image/figure/table large enough to read from the back of a room? Axis labels and tick labels count. If not: use figure-first, or regenerate the plot with `assets/deck.mplstyle`.
- Do columns look balanced? A 60/40 with the 60 nearly empty and the 40 overflowing means the split is wrong.
- Does the callout or box fit without clipping?
- Is code readable? Blocks with more than ~12 lines need to be split or font-dropped to `.text-sm`.

**Suggest fixes, don't silently adjust.** If something doesn't fit, tell the user specifically what the problem is and offer options:

- "The plot on slide 8 is too small to read in the 40% column. Options: make it a figure-first slide and say the bullets aloud, or swap the columns to 60/40 in the plot's favour."
- "Slide 12 has 8 bullets and overflows. Suggest: cut to the 4 most important, or split into two slides, the first covering X and the second Y."
- "The three-column layout on slide 6 is cramped. If the content can't be cut, split it into two 50/50 comparison slides."

Never make layout changes silently. Always present the issue and ask the user how they want to handle it.

---

## Slide templates by type

These are patterns for *content*, not visual layout. For visual markup, see `slide-patterns.md`.

### Problem slide
State the problem in concrete terms: what cannot be computed, measured, or done today, and what that costs. Give the scale (how long, how large, how wrong).

### Why-it-is-hard slide
Show the obvious approach failing: the scaling wall, the error that is too large, the step that cannot be automated. One figure or one number.

### Method slide
Lead with the mechanism. What does it do, and what is new about it? A diagram or a short piece of real code beats a list of features. Name the standard parts and move on.

### Result slide
The title is the finding. The body is the figure or table that shows it, with the comparison visible in the same view. One finding per slide. Cite the source in `::: footer` if it is published.

### Limits slide
State where the result does not hold, what was not tested, and what would change the conclusion. Be as specific here as on the result slides.

### Demo or worked-example slide
Show the real command and its real output, or a real screenshot. Trim to the lines that matter, and say what the audience should look at.

### Exercise slide (workshops)
One task, stated as an outcome the attendee can check ("your job shows as RUNNING"). Give the time allowed, and what to do if stuck.

### Closing slide
The takeaways as claims the audience could repeat, then where to find the paper, code, and data. One ask at most.

---

## Charts: pick the form by the data's job

Decide the form before styling. The reader's task picks the chart. For plots,
use `assets/deck.mplstyle` so the figure matches the slides; examples for the
less common forms live in `assets/charts/` (markup and style contract in
`slide-patterns.md`).

| The audience must… | Use | Not |
|---|---|---|
| Read one headline number | `.big-number` (2–4: `.stat-card`) | a chart at all |
| Compare a few magnitudes | horizontal bar | pie, donut |
| Follow change over time or over a parameter | line | bar-per-point for 20 points |
| See how two quantities relate | scatter, with the reference line drawn | two separate bar charts |
| See a share of a whole, flat | stacked bar (≤ 6 segments) | pie with 10 slices |
| See share *and* hierarchy | treemap, sunburst | nested pies |
| Follow quantity through stages | sankey | table of percentages |
| Grasp relative sizes casually | packed bubbles | 3-D anything |
| See a value over a sampled space | voronoi / heatmap | scatter with color rainbow |
| See structure / architecture | mermaid diagram | 40-word prose bullet |
| Look up exact values | table, numeric columns right-aligned | a chart with value labels on every mark |

Rules that survive any chart type: direct labels beat legends; one hue ramp for
magnitude, the validated trio for identity, teal for the one series the slide
is about; gray out everything that is context. Label axes with units. Show
error bars or the spread when the comparison depends on them. Size text so the
tick labels are readable from the back of the room. If the audience needs a
sentence to find the chart's point, annotate that point on the chart.

---

## Anti-patterns reference

| Pattern | Why it's bad | Fix |
|---|---|---|
| "It's important to note…" | Implies the rest isn't important | Just say the thing |
| Label title ("Results", "Methods") | Tells the audience nothing | Write the finding as a sentence |
| Result with no baseline | "30× faster" than what? | Put the comparison on the slide |
| Number with no units or conditions | Can't be checked or reused | Add units, system, and settings |
| Em dash as a stylistic pause | AI tell, reads as performed writing | Use a period or colon |
| Three-word list for rhythm | Sounds like marketing copy | One strong specific beats three vague ones |
| Rhetorical question setup | Lazy structure | State the answer directly |
| "Not X, it's Y" | Overused contrast device | Just say Y |
| Dramatic fragment | "The result?" | Roll it into the preceding sentence |
| Soft intensifier | "quite significant" | "significant" or give the number |
| Category bullet | "Improved performance" | "Wall time: 31 h to 1.1 h" |
| Bullets that describe a figure | The audience reads instead of looking | Show the figure, say the bullets |
| Side callout restating the title | Decoration | Delete it |
| Outline slide repeated between sections | Spends time on structure, not content | Section dividers and the footer already show position |
| Emoji as bullet markers or for enthusiasm | Visual noise | Plain bullets with substantive text |

---

## Output format

When producing slide content, use this format:

```
## Slide N: [Sentence title]

**Layout:** [Name from the intent table in AGENTS.md, e.g. "Figure-first" or "Plain slide"]

[Body content for that layout]

**Substance check:** [Honest, specific assessment]
**Could add:** [What would make it stronger, if anything]
```

Group slides into sections that follow the arc. After all slides, append the `## Deck Review` block from Step 5.

---

## Tone calibration by audience

**Specialists in the subfield (conference session, group meeting):**
- Mechanism and evidence first; skip the motivation they already share
- Use the field's vocabulary without defining it
- Spend the time on what is new and on the limits

**Researchers from neighbouring fields (department seminar, interdisciplinary meeting):**
- Spend more on the problem and why it is hard
- Define each specialist term once, in a phrase
- One slide of technical proof per claim; put the rest in Extra Slides

**New users (workshop, training session):**
- Start from what they will be able to do by the end
- Real commands and real output over description
- One concept per slide, and say what goes wrong most often

---

## Quick-start prompts

If the user is starting from scratch, run through these five questions:

1. What's the one-sentence version of what you want the audience to know by the end?
2. What do they probably believe or assume right now that your result changes?
3. What is the single strongest piece of evidence you have, and what is it compared against?
4. Where does it not work?
5. Which figures already exist?

The answers contain the skeleton of the talk: 1 is the closing slide, 2 is the
problem, 3 is the centre of the evidence section, 4 is the limits slide, and 5
says how many result slides can be written today.
