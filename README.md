# Charles Murillon's AI skills

Skills I use every day with AI agents.

## anti-midwit

AI builds dashboards, reports and pages fast, so it puts EVERYTHING in them. A human has 2 eyes, a mouse and a few seconds. This skill cuts the page down to the answer the reader came for.

How it works:

1. It writes down who reads the page and the one question they need answered.
2. It builds 3 rough layouts and keeps the one a stranger reads fastest.
3. It runs 6 more passes (unit, answer, coherence, reading, order, finish), each one checked by a fresh AI agent with zero context that has to find the answer.
4. It deletes anything that can go without losing the answer, and checks the layout on phone, tablet and desktop.

It changes how the answer looks, never the answer itself. When the source data looks wrong, it tells you instead of fixing it quietly.

## anti-slop-copy

Rules that stop copy written by an AI from reading like it. Covers English, French and European Portuguese, for ads, landing pages, emails, SMS, social posts and scripts.

How it works:

1. It collects the facts first (numbers, names, dates, prices). Readers drop AI copy when it is generic, so a line a competitor could paste unchanged gets rewritten.
2. It drafts under hard rules: no em dashes, no "It's not X, it's Y", no "No fluff. Just results.", no "The result?" reveals, no moral at the end.
3. It runs `scripts/slop_scan.py` on the draft. HIGH hits get fixed, MED hits get fixed or justified.
4. It checks the result against a short list. French gets typography (non-breaking spaces, « guillemets ») and tu/vous checks. Portuguese gets a pass for Brazilian forms.

The scanner also runs on its own:

```
python3 skills/anti-slop-copy/scripts/slop_scan.py draft.txt --lang en|fr|pt
```

## evidence-copywriting

Rules for persuasive copy (ads, landing and product pages, emails, cold outbound, SEO, SMS), each tagged with how strong the evidence behind it is. They come from two research reports, included in `references/sources/` with their links: one on how people notice, understand, remember and trust a message, one on field data from Upworthy, Kohavi, Qubit, Baymard and NN/g.

What it changes in practice:

1. Angle, offer and proof come before wording. The agent writes 4 to 6 different angles before polishing one.
2. Nothing gets invented. Missing reviews, numbers or deadlines are marked `[PROOF NEEDED]`.
3. Popular claims that failed replication are banned: the 8-second attention span, the "buy button" in the brain, red buttons convert more.
4. No A/B test on wording under about 100,000 monthly visitors. At a 2% conversion rate, seeing a 10% lift takes about 161,000 visitors.
5. French copy gets its legal checks: discounts computed from the lowest price of the last 30 days, no fake countdowns.

Use it with anti-slop-copy: this skill decides what to say, anti-slop-copy decides how it must not sound.

## Install

Claude Code:

```
/plugin marketplace add funkycharlie69/charlesmurillon-skills
/plugin install charlesmurillon-skills@charlesmurillon-skills
```

The skills then show up as `charlesmurillon-skills:anti-midwit`, `charlesmurillon-skills:anti-slop-copy` and `charlesmurillon-skills:evidence-copywriting`. Each triggers on its own when your agent does that kind of work, or call it by name.

Any other agent that reads `SKILL.md` files: copy a folder from `skills/` into that agent's skills folder.

## License

MIT, see [LICENSE](LICENSE). Made by Charles Murillon.
