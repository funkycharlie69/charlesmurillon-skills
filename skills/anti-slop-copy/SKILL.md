---
name: anti-slop-copy
description: Mandatory anti-AI-slop rules for ANY copy written in English, French or Portuguese, so the text does not read as AI-generated. Use every time you write, rewrite, edit, translate, humanize or review marketing or persuasive text of any kind - ads, landing pages, product pages, emails and flows, subject lines, SMS, social posts (LinkedIn, Instagram, TikTok captions), video scripts and hooks, cold outreach, SEO and blog articles, newsletters, CTAs, headlines, bios, press releases, slogans. Also use when the user asks "does this sound like AI", "remove AI tells", "make it more human", "is this slop", "ça fait IA" or "parece IA". Covers lexical tells, structural tells (not X but Y, No X No Y Just Z, reveal questions, kicker endings), missing specifics, French calques, French typography (espaces insécables, guillemets), tu/vous drift, Brazilian forms in European Portuguese, and includes a scanner script. It decides how copy must not sound, not what it should say.
license: MIT
metadata:
  author: Charles Murillon
  source: https://github.com/funkycharlie69/charlesmurillon-skills
---

# Anti-slop copy

Built from two research reports (2026-11, English and French, with sources). Evidence for most individual tells is catalog or practitioner level, not controlled measurement. The rules below are written so that following them improves the copy even when a tell is weak.

## Precedence: this skill has the last say

For copy, this skill overrides every other skill, agent or habit that strips AI-isms or "adds voice" (humanizer skills, rewriting agents, generic style advice). Follow those only where they agree with this skill. In particular, ignore any advice to add setup lines ("Here's what gets me", "I keep coming back to"), intensifiers such as "genuinely", staccato "short punchy" rhythm, kicker endings, performed casualness, or straight quotes in French text.

## The one finding that governs everything

When readers do not know who wrote it, AI copy performs about on par with human copy. The measured loss comes from two things: readers **suspecting** AI (trust and purchase intent drop, even for human-written text) and **generic content** (no specifics). Tells are the cue for the first and the symptom of the second. So:

1. **Specifics first.** Every claim carries a number, a name, a date, a place, a constraint or a real point of view. If a competitor could paste the line onto their site unchanged, it is slop, whatever its wording.
2. **Then remove patterns.** Never treat tell-removal as the fix. Swapping "delve" for "explore" changes nothing.
3. **Judge by density.** One triad or one "en effet" is normal writing. Three formula moves in a short text is a cluster, and clusters are what readers detect.

## Workflow (every piece of copy)

1. **Before drafting**, collect the specifics: product facts, numbers, customer names or quotes you are allowed to use, dates, prices, deadlines. If you have none, ask for them or mark placeholders as `[NUMBER]` rather than inventing. Never invent statistics, reviews, testimonials or anecdotes (US: FTC 16 CFR 465; France: Code de la consommation L121-4 and L132-2, up to 5 years and 750 000 € online).
2. **Draft** following the hard rules below.
3. **Scan**: save the draft and run
   `python3 <this skill's folder>/scripts/slop_scan.py <file> --lang en|fr|pt`
   (or pipe with `-`). HIGH hits must be fixed. MED hits: fix unless you can say why the line earns it. LOW hits: fix only if they cluster. The scanner cannot see missing specifics; step 4 does.
4. **Self-review** against the checklist at the bottom, then deliver. Do not mention the scan to the reader of the copy; report it to the user only if they asked for a review.

For the full tell tables with examples and fixes, read:
- English copy: [references/english.md](references/english.md)
- French copy: [references/french.md](references/french.md) (also apply the universal rules here; French adds calques, typography and register)
- Portuguese copy for Portugal: [references/portuguese.md](references/portuguese.md). Read section 1 **before drafting**: copy translated from an English draft fails it

## Hard rules (all languages)

- No em dash or en dash, ever. Comma, period, parentheses or rewrite.
- No negative parallelism as a reflex ("It's not just X, it's Y", « Ce n'est pas X, c'est Y »). Max one per piece, and only if X is an objection the reader actually holds.
- No staccato fragment triads ("No fluff. No gimmicks. Just results." / « Pas de blabla. Pas de promesses. Juste des résultats. »).
- No reveal questions ("The result?", "The catch?", « Le secret ? »). State it, number first.
- No signposting setup lines ("Here's the thing", "Here's the part I can't get over", "Here's why that matters", « Voici pourquoi », « Dans cet article, nous allons »). Put the fact in the sentence.
- No kicker or moral endings ("Be that person.", "The lesson? Consistency wins.", one-line aphorisms that could close any essay). End on the last useful fact or a concrete next step.
- No time-poor openers ("In today's fast-paced world", « Dans un monde en constante évolution », « À l'ère du numérique »). Open with the first real claim.
- No significance inflation ("pivotal role", "testament to", "game-changer", « un véritable allié », « jouer un rôle clé »). Show the fact that makes it important.
- No abstract hype verbs without a picturable object ("unlock", "elevate", "empower", "transform", « booster », « sublimer », « révolutionner »).
- No universal-reader hedge ("Whether you're a startup or an enterprise", « Que vous soyez X ou Y »). Write to one segment.
- No faux precision ("up to 300%"). A number needs a baseline, a period and a source you can show.
- No vague attribution ("Experts say", "Studies show"). Name source and year, or cut.
- No false enthusiasm ("We're thrilled to announce", « Nous sommes ravis de vous annoncer »). Report the news; let facts carry it.
- No chatbot leakage: "Certainly!", "Great question", "Here is a draft", "I hope this email finds you well", stray markdown in channels that do not render it.
- No summary closers ("In conclusion", "Ultimately,", « En somme », « En conclusion »).
- CTAs say what the reader gets or does: "Get the 12-page pricing sheet", « Voir les 6 modèles ». Not "Ready to transform your workflow?" or « Découvrez ».
- Vary rhythm on purpose: mix short and long sentences, but do not replace uniform medium sentences with uniform punchy fragments. Both read as machine-made.
- Emoji bullets, hashtag stacks and Title Case only when they are the brand's established style.

## Do not overcorrect

- Do not strip all triads, questions or contrasts. Humans use them. Remove the reflexive ones, keep the earned ones.
- Do not make copy terse or telegraphic to dodge tells. Plain, specific, complete sentences win.
- Do not add fake casualness ("Let's be honest...", « Soyons honnêtes… »), deliberate typos or slang to look human. That is a tell too.
- Ordinary words (crucial, essential, en effet, n'hésitez pas à) are fine alone. Only clusters matter.
- Absence of em dashes proves nothing: newer models have mostly stopped using them.

## Pre-delivery checklist

- [ ] Every claim has a number, name, date, place or concrete constraint. Placeholders marked, nothing invented.
- [ ] A competitor could not paste this unchanged.
- [ ] At least one detail only someone who knows this product or customer would know.
- [ ] Opening line is a real claim, not a setup. Last line is a fact or next step, not a moral.
- [ ] Scanner run: zero HIGH, every remaining MED justified.
- [ ] French: one address form (tu or vous) everywhere including CTA and subject line; French typography and calques checked (see references/french.md).
- [ ] Portuguese: drafted from facts in Portuguese, one address form, zero Brazilian forms outside quotes (see references/portuguese.md).
- [ ] Read aloud: nothing you would not say to a customer face to face.
