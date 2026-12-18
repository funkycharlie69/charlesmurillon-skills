# English tells: full tables

Contents: 1. Lexical | 2. Newer-model habits | 3. Structural | 4. Tone and content | 5. Format | 6. Channel notes | 7. Before/after | 8. Confidence

Evidence labels: DATA (measured study), VENDOR (company with a stake), CATALOG (Wikipedia "Signs of AI writing" editors), OPINION (practitioner consensus). Word lists decay as models are retrained; patterns last longer than words.

## 1. Lexical

| Tell | Example | Fix |
|---|---|---|
| GPT-4-era words (DATA: "tapestry" ~150x human rate in PNAS 2025 corpora; Kobak 2025 on PubMed) | delve, tapestry, testament, intricate, pivotal, crucial, vibrant, meticulous, underscore, showcase, foster, landscape, realm | Use the plain word or the fact |
| Significance inflation (CATALOG) | "stands as a testament to", "plays a pivotal role", "game-changer" | The number or result that proves it |
| Copula avoidance (CATALOG) | "serves as", "boasts", "features" | "is", "has" |
| Journey/landscape metaphors | "navigate the ever-evolving landscape", "unlock your potential", "elevate your brand" | Name the concrete task: "cut invoice time from 3 hours to 20 minutes" |
| Adjective stacks | "seamless, robust, cutting-edge platform" | Delete; say what it does |
| Connective filler | "Moreover", "Furthermore", "Additionally" as sentence openers | "And", "but", or nothing |
| Vague attribution (CATALOG) | "Experts say", "Industry reports show" | Name source and year |
| Superficial participle tails (CATALOG + DATA: participial clauses 2 to 5x human rate) | "...highlighting the importance of X, ensuring a seamless experience" | Cut, or make a sentence with a fact |
| Nominalizations (DATA: 1.5 to 2x) | "implementation of optimization strategies" | Verbs: "we set up the tests" |

## 2. Newer-model habits (2025-2026)

| Tell | Example | Note |
|---|---|---|
| Mild intensifiers | quietly, genuinely, deeply, fundamentally, remarkably, arguably, incredibly | VENDOR (Graphite 2026): "is genuinely" 1,021 times in Claude Opus 5 articles vs 4 human. Delete; if the sentence dies it had no content |
| Corrective contrast | "rather than merely", "is not simply", "less like X and more like Y", "should be treated as X rather than Y" | VENDOR + CATALOG: 100x to 500x human rate in some models |
| "matters" signposting | "Here's why that matters:", "matters because" | VENDOR: 132x human rate in Claude Opus 5. Put the consequence in the sentence |
| Setup lines | "Here's the part I can't get over.", "Here's the thing:", "Here's the kicker" | OPINION. Announces instead of showing |
| Kicker / aphorism endings | "Be that person.", "They're waiting on you to say what." | OPINION. Repeated across outputs, this is a recognizable model habit. End on a fact |
| Em dash | Two dashes framing an aside | Was heavy in older ChatGPT; newest models mostly dropped it. Still banned here, but its absence proves nothing |

## 3. Structural

| Tell | Example | Fix |
|---|---|---|
| Negative parallelism (CATALOG) | "This isn't just a mattress. It's a lifestyle." | Say Y. Keep contrast only for a real objection |
| Staccato triad | "No fluff. No gimmicks. Just results." | One concrete sentence: "Setup takes 20 minutes, no developer needed" |
| Rule of three (CATALOG) | "Fast, reliable, and scalable." | Only the claims that are true; real counts |
| Reveal question | "The result? 31% more repeat orders." | "Repeat orders rose 31% in Q2." |
| Rhetorical question opener | "Tired of slow reporting?" | Lead with the claim or a specific scenario |
| Throat-clearing | "Let's dive in", "Imagine a world where..." | Start with the reader's real situation |
| Colon headline template | "Email Marketing: A Complete Guide to Success" | Headline with the actual claim |
| Bold-label bullets | "**Efficiency:** saves time" x5 | Drop labels unless scanning needs them; vary length |
| Symmetrical paragraphs | claim, elaboration, mini-summary, repeat | Vary length; cut summary lines |
| Uniform sentence length | most sentences 15 to 22 words | Mix fragments and long sentences deliberately |
| Hedging | "can help", "may potentially", "it's important to note" | State what is true; hedge once, only real uncertainty |
| Summary conclusion | "In conclusion...", "Ultimately..." | End on the last useful point or a next step |
| Generic CTA | "Learn more", "Unlock your potential today", "Ready to transform...?" | "Book a 15-minute audit", "Start the 14-day trial" |

## 4. Tone and content

| Tell | Example | Fix |
|---|---|---|
| No specifics (the main tell) | "Our solution helps businesses grow." | One number, one name or place, one date per claim |
| False enthusiasm | "We're thrilled to announce an exciting new..." | Report the news plainly |
| Sycophantic opener | "Great question!", "Congratulations on taking the first step" | Delete |
| Broetry / faux vulnerability | "I was broke.\n\nI was failing.\n\nThen I learned one thing." | Real checkable detail, in paragraphs |
| Fake anecdote or review | "Last week a client told me..." with no client; AI-written customer quotes | Real cases or none. US FTC 16 CFR 465 bans AI-generated fake reviews/testimonials (in force 21 Oct 2024) |
| Faux precision | "Increase conversions by up to 300%" | Sourced number with baseline, period, sample |
| Moral at the end | "The lesson? Consistency wins." | Cut, or a specific action |
| Universal reader | "Whether you're a startup or an enterprise..." | Write to one segment |
| Cold-email templates | "I hope this email finds you well", "I came across your profile and was impressed" | First sentence: one checkable fact about the recipient and why today |

## 5. Format

| Tell | Strength |
|---|---|
| Markdown leakage, "Here is a draft:", chatbot sign-off | Near certain |
| Emoji bullets (🚀 💡 ✅) | Strong on LinkedIn; fine if brand style |
| One sentence per line (broetry layout) | Medium on LinkedIn |
| Hashtag stacks (8+) | Weak alone; keep 0 to 3 specific |
| Title Case headlines | Weak; house style often |
| Same subject-line shape across emails ("Unlock X: Your Guide to Y") | Medium across a series |

## 6. Channel notes

- **LinkedIn**: the platform demotes repetitive/generic content and lets users flag AI posts (LinkedIn says flagged AI spam loses about 40% visibility). Vendor data (Magic Post, 2026) shows "Here's how..." and "It's not X, it's Y" posts losing about 9% visibility. Write prose paragraphs with one real story.
- **Email/SMS**: subject line and first line carry the specifics (date, count, price, deadline).
- **SEO**: Google's scaled content abuse policy targets pages made mainly to rank with little value, AI or not. Each page needs original value: data, experience, opinion.
- **Emotional copy** (brand story, founder letter) takes the biggest penalty when readers suspect AI (Kirk and Givi 2025). Spend the most editing effort there.

## 7. Before/after

- Before: "Unlock the power of seamless workflows. Our cutting-edge platform empowers teams to elevate productivity and navigate the ever-evolving landscape of modern work."
  After: "Stop re-entering orders into three systems. Orders from Shopify land in your warehouse tool in under a minute. Setup takes one afternoon."
- Before: "In today's fast-paced world, finding the perfect gift isn't just a chore, it's an art. Let's dive into our curated collection!"
  After: "Mother's Day is 9 days out. These 6 gifts ship in time to arrive by Saturday, and every one is under $60."
- Before: "Elevate your skincare routine with our transformative, science-backed serum. Radiant, healthy, glowing skin awaits!"
  After: "10% niacinamide, 1% zinc, nothing else. Use it at night under moisturizer. 4,200 reviews, 4.6 average."
- Before: "Take your business to the next level today!" After: "See your free 3-page audit"

(Numbers in examples are placeholders; use real ones.)

## 8. Confidence (how much one hit means)

| Signal | Means AI? | Humans do it too? |
|---|---|---|
| Chat leakage, markdown, "Here is a draft" | Very high | Very low |
| Cluster of GPT-4-era words | High | Low-medium |
| Participle tails + nominalizations in volume | High | Medium (academic, legal) |
| Repeated negative parallelism / corrective contrast | Medium-high | Medium |
| Setup line + kicker ending in the same piece | Medium | Medium (columnists) |
| Rule of three, rhetorical questions | Medium | High |
| No specifics, generic CTA | Medium | High (lazy human copy is slop too) |
| Em dash, Title Case, single "delve" | Low | High |

Detectors are not a verdict: modern commercial ones are accurate on long text but degrade under 50 words (most ad copy), and older ones flagged 61% of non-native English essays as AI.
