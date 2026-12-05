---
name: anti-midwit
description: Cuts what a human sees down to the answer they came for, in successive passes. Use when building or reviewing anything a person reads or uses (dashboard, report, landing page, email, tool screen, slide), or when someone says it is too complex, cluttered, hard to read, or asks to simplify.
license: MIT
metadata:
  author: Charles Murillon
  source: https://github.com/funkycharlie69/charlesmurillon-skills
---

# Anti-midwit

A human has two eyes, one mouse and a few seconds, and a memory: what they read once, they keep. A computer can produce far more than that absorbs. Your job is to hand the human the answer, and fold everything else away.

Work like a **sieve**: coarse mesh first, then finer. One mesh per pass, each pass a full new version you look at before the next. Each mesh only works on what the coarser one left, so a pass that tries to do everything does none of it well. You are fast: spend that speed on more passes, not on a bigger first draft.

The tool of every pass is the **removal test**: take an element out. If the page is just as understandable, it was noise: delete it or fold it. If the reader would ask "what is this?", it is a must-have.

## Pass 0: the job

Write three lines, for yourself:

- **Reader**: who comes to this, why, with what they already know. They chose to come: the title tells them they are in the right place.
- **The question**: the one thing they come to decide or learn. Example: "For each product, do I order today, and how much?"
- **The shape of the answer**: one verdict, a ranked list, a comparison of a few options, a change over time, a part of a whole, a sequence of steps, an argument to follow.

Done when the question fits on one line and has a concrete answer. If you cannot write it, ask the user; with no one to ask, infer it. The question steers your work; it stays off the page.

## Every pass

1. Apply only this pass's mesh. Comments that belong to a later mesh wait for it; a misreading on a mesh already passed gets fixed now if the fix is small.
2. Produce the full version (vN) and render it: for a page, screenshot it at 1440 px and at 390 px (a phone); for text, a plain read-through. Then run the **layout check** at 390, 600, 768, 1024, 1280 and 1440 px, with folded parts closed and open. It counts boxes overflowing (`n`), words broken across two lines (`split`) and paragraphs crushed to under 2.5 words per line (`crushed`). Done when it returns `{"page":false,"n":0,"split":0,"crushed":0}` at every width:
   ```js
   (()=>{const over=[...document.querySelectorAll('body *')].filter(e=>e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).overflowX==='visible').length;let split=0,crushed=0;const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let t;while(t=w.nextNode()){const words=[...t.data.matchAll(/\S+/g)];if(!words.length)continue;const tops=new Set();let vis=false;for(const m of words){const r=document.createRange();r.setStart(t,m.index);r.setEnd(t,m.index+m[0].length);const rs=[...r.getClientRects()].filter(x=>x.width>0);if(!rs.length)continue;vis=true;if(rs.length>1&&Math.abs(rs[0].top-rs[rs.length-1].top)>2)split++;rs.forEach(x=>tops.add(Math.round(x.top)))}if(vis&&words.length>=6&&words.length/tops.size<2.5)crushed++}return JSON.stringify({page:document.documentElement.scrollWidth>innerWidth,n:over,split,crushed})})()
   ```
3. **The stranger reads it.** Give the render, the question and one line on who the reader is, nothing else, to a fresh reader: a subagent with no context if you can spawn one, otherwise yourself re-reading top to bottom as the Reader. They list every spot where they hesitate, misread, or ask "what is this?". Fix the ones that belong to this mesh.
4. Log one line: what changed in vN, and why it serves the question.

## The meshes, coarse to fine

1. **Form.** Choose the layout by testing, not by taste. The pull is to reuse the last layout that worked, or the source's: resist it.
   - Write three candidate forms that differ in structure, not three variants of one (for instance: one headline verdict with its proof under it; a list ranked by urgency; two or three options side by side; a single chart whose title is the finding; a memo whose headings state the points; a checklist; a matrix). Each must fit this answer's shape.
   - Build each one rough and fast with the real data (v0a, v0b, v0c), no polish.
   - Give each to its own fresh stranger with the question. Note whether they answered right, and how much they had to read to get there.
   - Keep the form that got the right answer with the least reading. Done when the three candidates, the stranger results and the choice fit in four lines, and v1 is built in the winning form.
2. **Unit.** Decide what one piece is (an item, an option, a finding, a step) and give each piece one idea: a name, its verdict, one sentence, at most one visual. Fold the rest behind a click: charts, tables, method. Delete sections that repeat what the pieces say. Done when every piece carries one idea and nothing on screen says the same thing twice.
3. **Answer.**
   - The answer sits where the eye lands first, in words. A verdict is an action ("Order 1,600 now", "Nothing to order"), not a state ("540 short for customers"): a state is true and still leaves the reader to work out what to do.
   - Actions come from a rule the source or the owner states (an order deadline, a target cost, a minimum spend before judging). When the source holds only states, the verdict names the state in plain words ("above target") and the actions you would suggest go in your report, not on the page. A thin sample (an ad with a few euros spent) gets "too early to judge", never a verdict; when the source colours an item it also tags as too small to judge, "too early" wins on the page and the clash goes to your report.
   - Done when reading only the verdicts answers the question.
4. **Coherence.**
   - One meaning per colour, and traffic-light colours wherever there is a good-to-bad scale: green fine, orange avoidable if acted on in time, red act now or too late. Something bad is red, never grey; grey is only for the neutral (stopped, archived).
   - With no good-to-bad scale (a page to explore, not to decide), a colour marks a category the question names ("London" against "outside London"), nothing else.
   - Figures that are not final yet (sales still being attributed, a week still running) look provisional (dashed outline) and say when they become final. When everything on the page is provisional, say it once at the top instead of marking every figure.
   - Text and visual agree. The sentence says what the visual cannot, the cause first, then the next step, its deadline in bold. It never restates what the visual shows.
   - Delete markers that repeat another (a dot echoing a badge). Alarm colour (red for act now) on a quarter of the pieces or fewer; if the source's verdicts exceed that, keep them and report the threshold as doubtful. A rating scale (strong, partial, none) may colour every piece: there green, orange, red mean good, middling, poor.
   - Done when no colour contradicts its text and no sentence repeats its visual.
5. **Reading.**
   - Every visual reads at first look by the stranger. Encode in the unit of the decision: discrete blocks for discrete periods (one per month, one per week), named inside in the reader's words ("déc.", "this week", never a code like "S2"), the current period first; a continuous axis only where the reader needs positions, every mark on it labelled.
   - Status colours solid and saturated; pale tints read as disabled. A meaning is written once, in a legend placed right above the thing it explains, never repeated in every cell: the reader remembers it.
   - Labels short, clickable things look clickable, sentences about ten words in the reader's words (internal references go to the detail). A piece with nothing unusual has no sentence.
   - A "to confirm" tag only where the doubt could change today's decision, never on a piece with plenty of margin.
   - Done when the stranger reads every visual right without asking.
6. **Order and screen 1.**
   - Top to bottom: a title that names the page, when the data was read and from which sources (a reader acts only on data they trust; if the source gives no date, say so in a few words), then the answer, then the rest by importance.
   - Done when the answer is visible without scrolling and the stranger answers the question correctly from screen 1 alone.
7. **Finish.** Checks a glance misses, each one measured:
   - Text on every colour fill reaches WCAG AA, 4.5:1 (white on orange usually fails: darken it until it passes, still clearly orange).
   - One type family; figures lining and tabular, so a number never reads as a letter.
   - Dates, numbers, units and references never split across lines: no-break spaces ("19&nbsp;janv.", "1&nbsp;600") and no-break hyphens ("PO&#8209;00108").
   - Every button, toggle and row that opens something at least 44 px tall, with a visible keyboard focus. Links inside running text or long lists keep their line height.
   - Nothing pushes the answer down that could sit beside it or fold.
   - Done when every check passes and the layout check is clean at every width.

Then run the removal test and the stranger over the whole page once more. Done when nothing can go and every remark left belongs to the source logic (report it).

## Always

- **Same decisions.** You change how the answer looks, never what it is. A clear page exposes doubtful verdicts in the source logic: list them for the owner in your report, and keep the source's verdicts, thresholds and categories on the page.
- **Responsive at every width, not just two.** No text leaving its box, no sideways scroll, no word broken mid-word, no sentence running one word per line. Between phone and desktop, a multi-column layout stacks before any text column drops under about 30 characters. Measure before choosing breakpoints: the longest label, the widest badge or figure, the legend, and the sentence's minimum (about 220 px); a middle layout is fine while every column keeps its minimum. Reload the page before each width you check. A version that fails the layout check at any width is not a version.
- **Same data, less shown.** Every fact stays reachable; only what is visible by default changes.
- **Report**, in your reply: one line per version (v1, v2…), the answer read off the final page, what was folded, and the doubtful verdicts found.
