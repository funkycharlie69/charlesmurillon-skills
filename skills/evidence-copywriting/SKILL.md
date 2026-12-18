---
name: evidence-copywriting
description: Evidence-based rules for writing ANY persuasive or marketing copy, in French or English. Use whenever writing, rewriting, reviewing or brainstorming copy - landing pages, homepages, DTC product pages, SaaS pages, pricing pages, Meta/Instagram/TikTok ad text and image overlays, captions, video ad scripts and hooks, UGC briefs, welcome flows, Klaviyo/Loops campaigns, cold outbound emails, SMS, subject lines, headlines, CTAs, SEO articles, offers and discount wording. Built on research into attention, comprehension, memory, trust and decision-making, plus large field datasets (Upworthy, Kohavi, Qubit, Baymard, NN/g). Governs which claims are allowed, how to structure the message, what to test and what never to cite.
license: MIT
metadata:
  author: Charles Murillon
  source: https://github.com/funkycharlie69/charlesmurillon-skills
---

# Evidence-based copywriting

The rules come from two research reports (2026-11-09) on how the brain absorbs, trusts and remembers messages, and on what large field datasets show. Every rule carries an evidence label. Strong and Moderate rules are defaults. Weak and Anecdotal rules are test ideas, worth testing only with enough traffic. Myth and Failed-replication items are **banned claims**.

Core finding: **what you say (angle, offer, proof) matters far more than how you phrase it.** A single wording trick moves results by a few percent at most. Clarity, honest proof and consistent repetition are what make a good angle land.

## Reference files (load as needed)

| File | Load when |
|---|---|
| `references/rules-v2.md` | The full 165 numbered rules. Don't read it whole for a small task: grep the groups you need (`grep -n "^### " rules-v2.md`, then read that range). Ads: F, H, J. Product/landing pages: D, G, J. Emails: C, J. SEO: B, D, J. Any FR copy: K. Offers: G. Tests: I |
| `references/channel-playbooks.md` | Writing for a specific channel (landing, product page, SaaS, Meta ad, video, captions, email, outbound, SEO) |
| `references/headlines-pricing-visuals.md` | Headlines/hooks, discounts and price display, image and creative briefs |
| `references/french-market.md` | Any French copy (tone, length, legal limits) |
| `references/myths-and-evidence.md` | Before citing any psychology "fact", or when a user asks "does X work?" |
| `references/testing-reality.md` | When proposing A/B tests or judging test results |
| `references/brain-mechanisms.md` | When explaining the reasoning behind the copy |
| `references/sources/` | Full reports with URLs, for verifying a claim |

## Workflow

1. **Brief.** Establish channel, market (FR/EN), business type (DTC, SaaS, content), audience temperature (cold, warm, customer), the one action wanted, and the metric that judges success (CPA, revenue per recipient, paying customers; never likes or opens). Use the repo's or project's brand/product context files when they exist. Ask only for what is missing.
2. **Collect real proof.** List the facts you can actually use: numbers, review count and rating, guarantees, origin, named customers, press. **Never invent** reviews, testimonials, statistics, stock levels, deadlines, prices or results. If proof is missing, write `[PREUVE À FOURNIR]` / `[PROOF NEEDED]` and say so. Two-sided messages: only address a downside that is real and that you can answer with facts; if you can't, leave it out of short formats (ads, captions) rather than filling the copy with placeholders, and list it as a gap.
3. **Angles before words.** Write 4 to 6 genuinely different angles (different promise, audience, problem or proof), not variants of one sentence. Pick or rank them before polishing.
4. **Draft with the channel rules** (below and in `channel-playbooks.md`).
5. **Run the checklist** at the bottom. Fix failures before delivering. Then apply the `anti-slop-copy` skill (hard rules + `scripts/slop_scan.py`) so the copy does not read as AI-written.
6. **Deliver:** the copy, the angles considered, the 3 to 5 key rules applied (with rule numbers), any `[PROOF NEEDED]` gaps, legal flags, and a test suggestion **only if** it is a big swing the traffic can detect (see Testing).

## Core rules (the defaults that matter most)

**Attention**
- The first screen, first line, first 125 characters or first 3 seconds must carry the core message. Readers triage fast and scan; most never reach the bottom. [Moderate]
- Headings and subheads must make sense alone. Surface concrete tokens: numbers, prices, names, outcomes. [Moderate]
- One dominant, sharp, well-lit image beats clutter. Image quality is the most consistent visual finding. [Strong, observational]

**Comprehension**
- One main claim plus 2 or 3 supports per screen, ad or email section (working memory holds about 3 to 5 chunks). [Moderate]
- Short, common words. Pages written at a 5th to 7th grade level converted far better in Unbounce data (correlational). [Moderate]
- Specific facts beat superlatives. Precise numbers read as more credible ("4,212 clients", "en 11 jours"). [Moderate/Weak]
- Statistics as natural frequencies ("9 sur 10"); give the baseline with any relative claim. [Strong/Moderate]

**Memory**
- Repeat the same true core claim and brand cues across ad, page and email; vary the execution, keep the cues constant. [Strong]
- Make the brand part of the memorable moment, not a tag at the end. In video, pulse the brand several times. [Moderate]
- Write about the reader's real situation. The word "you" by itself is not a proven lever. [Strong in lab / Weak for "you"]

**Trust**
- Show ability, good intent and integrity with checkable proof. [Strong as construct]
- Admit a real downside **and answer it** (two-sided message). [Strong]
- Honest ratings (4.0 to 4.7 beats a suspicious 5.0); keep negative reviews visible; get the first 5 reviews on every product. [Moderate]
- Guarantee with plain conditions. Never pair claims with images implying results you cannot support (AI images included). [Moderate/Strong]

**Decisions**
- Default to gain framing; loss framing only for a real, specific loss. [Moderate]
- Scarcity and urgency **only when real** (illegal otherwise in the EU). Even real, they add about +1.5 to +3% on average. [Moderate]
- Pre-select the honest best option (defaults work). Simplify choice when products are complex. [Strong/Moderate]
- High-involvement purchase: lead with argument quality. Impulse purchase: lead with cues (image, social proof, offer). [Moderate]

**Headlines and hooks**
- No headline formula is reliable: of 21 "known" rules tested on real data, 14 went the wrong way. Question headlines: avoid by default. Numbers and listicles: no proven lift. [Weak to Moderate]
- Negative words raise feed clicks (about +2% per word, news data); in ads, judge on CPA, not CTR. [Strong in news / inference for ads]
- A person in the headline ("I", a named customer) beats brand "we". [Moderate in news / inference]

**Pricing and offers**
- Effort goes into offer structure and reference prices, not price endings. .99 endings: do not budget any lift in DTC. [Moderate / Weak]
- Large deal: show the regular price. Under about 100 EUR, percent off; above, amount off. [Strong direction / Moderate]
- Small recurring cost: per day or month, always with total and billing period. Show installments next to the total. [Moderate]
- "Free" only for genuinely free items. Always show the total mandatory cost (shipping included) early. [Moderate / law]
- Indulgent products: discount. Virtuous products: bonus quantity. [Moderate]

**Visuals (for creative briefs)**
- DTC feed default: a hand holding the product (no face) beats a face selfie on purchase intent; test against a packshot. [Moderate]
- A face, if used, looks at the product or headline. Faces had no average engagement effect on Instagram. [Moderate]
- Text on images: short and large. AI images are fine if they don't look AI-made (no plastic polish or oversaturation). UGC vs polished is a test, not a rule. [Weak/Moderate]

## Channel quick rules

| Channel | Non-negotiables |
|---|---|
| Landing page | First screen states what it is, for whom, why believe it. Length matches involvement; long pages built for scanning. Few form fields. Specific-outcome CTA. |
| DTC product page | Scannable highlights then specs. Shipping cost and returns on the page. Total cost early. Customer photos, reviewer context, an in-scale and an in-use image. |
| SaaS / app | Purpose at a glance. Few tiers, honest best fit pre-selected, per-month and total billed shown together. Empty states explain status and next action. |
| Meta / Instagram ad | Hook, benefit and offer within the first 125 characters of primary text (the "see more" cut). Total primary text: default 50 to 150 characters for low-ticket cold traffic; longer only if every extra line adds proof. Headline about 27 to 40 characters. Image overlay: default one short, large line (offer or proof); overlay vs no overlay is a test only with enough volume. Ads show the price, not shipping (total cost belongs on the page). Consistent cues with the landing page. Ship genuinely different concepts (Andromeda rewards diversity). |
| Video script | Product or proposition plus brand cue within about 3 s; hook by 6 s. Works muted, with short captions aligned to speech. Several short emotional peaks. |
| Social caption | The point or hook in the first line. Short on TikTok. |
| Email (flows/campaigns) | Flows before campaigns. Welcome flow: one high point and a strong last email. Subject: key words in the first ~33 characters. Judge on clicks and revenue per recipient, **never opens** (Apple Mail Privacy Protection inflates them). |
| Cold outbound | Most effort on email 1. Short, role-relevant, one interest-based ask ("Worth a look?"), not a meeting request. B2B France: job-relevant only, sender identity, opt-out. |
| SEO article | Answer first. Meaningful subheads, one idea per paragraph. Sourced statistics and quotations (raise AI-answer citations). Real byline and first-hand evidence. No word-count targets, no keyword stuffing. |
| SMS | GSM-7 only (straight apostrophe `'`, no ê â î ô û ç œ, no ellipsis character, no em or en dash), body ≤ ~90 chars to stay in 1 segment with brand prefix + STOP + link. |

## French market

- **Rewrite, don't translate.** French runs 15 to 25% longer: leave room in overlays, subject lines and buttons.
- Tu or vous: first follow the brand's existing choice. If none: vous for broad, parent, gifting, premium or older audiences; tu for young lifestyle and community brands. Never mix. This is practitioner judgment [Anecdotal], no data says which converts better.
- Lean on verifiable proof, origin (fabriqué en France), SAV, delivery and returns, peer reviews. "The French hate hype" is plausible but unproven: keep claims sober and checkable anyway.
- Correct accents everywhere (é è ê à ç ô...), except in SMS.
- **Legal (hard constraints, verify on Légifrance for anything high-stakes):**
  - Announced reductions must be computed from the lowest price of the previous 30 days (art. L112-1-1), including "jusqu'à -X%". Round the displayed percentage **down**, never up (39 vs 49 EUR = -20.4%, show -20%, never -21%).
  - No fake countdowns, fake stock or fake "last chance"; no inflated reference prices (DGCCRF fined Shein 40 M EUR in July 2025 for fake price reductions).
  - No "neutre en carbone" or vague eco claims without meeting the legal conditions.
  - Paid influencer content labelled "Publicité" or "Collaboration commerciale" throughout.
  - B2C email/SMS marketing only with prior opt-in (CNIL).
  - English taglines need a legible French equivalent (Loi Toubon).
  - Reviews: disclose whether and how they are verified.

## Banned claims (never write or cite)

8-second goldfish attention span · "stories are 22x more memorable" · oxytocin / "trust hormone" · reptilian brain, "buy button", "dopamine hit", "System 1 buys" · ego depletion · power posing · social priming · the "because" compliance trick as a law · "3 exposures" / "7 touches" as fact · "50 ms to convince a buyer" · Caples's "19.5x" as a headline effect · "5x more people read the headline" · red buttons convert more · "85% watch muted" as a verified stat · any "+300% conversions" case study as evidence.

## Testing

- Only 8 to 33% of tested ideas win; the median test moves about 0%. Copy, button and color changes average about 0% on revenue.
- At a 2% conversion rate, detecting a 10% lift needs about **161,000 visitors** (a 5% lift: 630,000). Under about 100,000 monthly visitors, **do not A/B test wording, buttons or colors on site**: ship the defaults from this skill.
- Test only big swings: offer, price, guarantee, bundle, core angle. Screen angles cheaply via ad CTR, then confirm on CPA or revenue.
- Treat lifts above about 30% as errors until replicated. Discount any winner by about half.
- Paused ads keep collecting conversions for their attribution window: no verdict on an ad until 7 days after its last spend day.

## Writing style constraints

- Never use the em dash (U+2014) or en dash (U+2013) in any copy. Use a comma, a period, or rewrite.
- Sound human: no "not just X, it's Y", no stacked triads of buzzwords, no "unlock / elevate / seamless / game-changer / révolutionnaire".
- Plain, concrete, specific. Cut every sentence that does not add a fact, a benefit or proof.

## Recurring situations

- **Reviews in ads:** show count and rating only if real ("1 240 avis, 4,8/5"). Name the review platform (Trustpilot, Avis Vérifiés, Judge.me) only if the reviews really come from it; otherwise do not say "vérifiés".
- **Sales events (Black Friday, soldes, Noël):** a real end date is allowed and useful ("jusqu'au 1er décembre"); state it only if it is real. No countdown or "derniers jours" without a real deadline. Check the 30-day reference price before writing any percentage.
- **Missing facts:** prefer a shorter, fully true ad over a longer one full of placeholders; list the gaps for the user.

## Pre-delivery checklist

- [ ] Core message in the first line / screen / 3 seconds / 125 characters
- [ ] One main claim, 2 or 3 supports, nothing stacked beyond that
- [ ] Every number, review, testimonial, deadline and stock claim is real and sourced, or marked `[PROOF NEEDED]`
- [ ] At least one concrete, checkable proof element; a real downside answered where relevant
- [ ] No banned claim, no fake urgency or scarcity, no superlative without proof
- [ ] Discounts computed from the 30-day lowest price (FR/EU) and rounded down; total cost visible on pages and checkout (not required in the ad itself)
- [ ] Brand cues consistent with the rest of the funnel
- [ ] French: correct accents, consistent tu/vous, rewritten not translated; SMS in GSM-7
- [ ] No em or en dashes
- [ ] 4 to 6 distinct angles were considered; test proposal only if traffic can detect it

## Evidence caveats

Most channel data comes from vendors (Meta, Klaviyo, Gong, Unbounce, Baymard) and is biased upward. Headline findings come from English-language news sites (2013 to 2020), so applying them to ads and French copy is an inference. Several figures come from abstracts or secondary summaries. Before quoting a number publicly, verify it in `references/sources/`.
