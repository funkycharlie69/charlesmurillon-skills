# Rule set v2 (165 rules, evidence-labelled)

> Extracted from the research reports (2026-11-09). Full sources with URLs: references/sources/.

Rules for an LLM copywriter. Each rule carries one evidence label (Strong, Moderate, Weak, Anecdotal, Failed replication, Myth); a slash separates labels that apply to different contexts. Strong and Moderate rules are defaults. Weak and Anecdotal rules are low-priority tests, run only with enough traffic (see I). Myth and Failed-replication items are banned claims. "(v1: n)" gives the earlier rule number; "(new)" marks additions; "(inference)" marks a transfer to an untested context.

### A. Attention

1. Assume fast triage and frequent switching; the first screen, line or second carries the core message. [Moderate] (v1: 1)
2. Never cite the 8-second goldfish attention span. [Myth] (v1: 2)
3. Keep the visual frame simple and familiar; avoid clutter, but organized richness is fine. [Moderate] (v1: 3, revised)
4. Never claim "50 ms to convince a buyer"; the evidence covers visual appeal only. [Moderate] (v1: 4)
5. Put the most important message above the fold or in the first two screens. [Moderate] (v1: 5)
6. Write headings that work alone. [Moderate] (v1: 6)
7. Surface concrete tokens: numbers, prices, names, outcomes. [Moderate] (v1: 7)
8. Keep key web copy out of banner-like boxes and text-in-image zones. [Moderate] (v1: 8)
9. Use abrupt change to grab attention; avoid continuous decorative animation. [Moderate] (v1: 10)

### B. Comprehension

10. One main claim plus two or three supports per screen, ad or email section. [Moderate] (v1: 11)
11. Group lists longer than four into labeled chunks. [Moderate] (v1: 12)
12. Avoid four or more stacked persuasive claims. [Weak] (v1: 13)
13. Use common, short words. [Moderate] (v1: 14)
14. Prefer objective, specific statements over promotional language. [Weak] (v1: 15)
15. Use readability scores only to compare drafts. [Moderate] (v1: 16)
16. Never use hard-to-read styling to make readers "think harder". [Failed replication] (v1: 17)
17. Define jargon for cold audiences; keep precise terms for experts. [Weak] (v1: 18)
18. Express statistics as natural frequencies ("9 out of 10"). [Strong] (v1: 19)
19. State the baseline with any relative improvement. [Moderate] (v1: 20)
20. Prefer precise numbers for credibility with non-expert audiences. [Moderate] (v1: 21)
21. Prefer specific facts over superlatives and generalities. [Weak] (v1: 22, merged with Hopkins)
22. In video, cut irrelevant "seductive details". [Moderate] (v1: 23)

### C. Memory

23. Repeat the same true core claim and brand cues across ad, page and email. [Strong] (v1: 24)
24. Space exposures over time. [Strong] (v1: 25)
25. Vary executions, hold brand cues constant (inverted U). [Strong] (v1: 26)
26. Make the brand part of the memorable moment, not a tag at the end. [Moderate] (v1: 27)
27. Write about the reader's own situation; do not rely on the word "you" itself. [Strong in lab / Weak for "you"] (v1: 28, revised)
28. Invite generation: quizzes, calculators, "which one are you". [Strong in lab / Weak as applied] (v1: 29)
29. Use realistic, character-driven stories; never cite "22x more memorable". [Strong / Myth] (v1: 30)
30. Design one clear high point and a strong final touch in any sequence. [Strong] (v1: 31)
31. Build distinctive assets that are unique; test them unprompted. [Moderate] (v1: 32)
32. Link the brand to specific buying situations. [Moderate] (v1: 33)
33. Never treat "3 exposures" or "7 touches" as fact. [Anecdotal] (v1: 34)

### D. Trust

34. Show ability, benevolence and integrity. [Strong as construct] (v1: 35)
35. Avoid tactics readers recognize as manipulative. [Strong as framework] (v1: 36)
36. Never cite oxytocin or "trust hormones". [Failed replication] (v1: 37)
37. Admit a real downside and answer it. [Strong] (v1: 38)
38. Keep ratings honest; 4.0 to 4.7 beats a suspicious 5.0. [Moderate] (v1: 39)
39. Get the first five reviews on every product. [Moderate] (v1: 40)
40. Keep negative reviews visible and respond. [Moderate] (v1: 41)
41. Badge verified purchases only when accurate. [Weak] (v1: 42)
42. Expect social-proof elements to add low single digits (about +2% RPV on average). [Moderate] (v1: 43, upgraded)
43. Offer a guarantee with plain conditions; monitor returns. [Moderate] (v1: 44)
44. Never place images implying unsupported results beside claims, including AI images. [Strong] (v1: 45, extended)
45. Avoid vague clickbait; negativity and curiosity may lift clicks but can cost credibility with information-seeking readers; judge on CPA. [Strong for clicks in news / Weak to Moderate for trust cost] (v1: 46, revised)
46. Use real bylines, sources and first-hand evidence on content; pair AI disclosure with sources and human editors. [Strong as policy / Moderate] (v1: 47)

### E. Emotion and decisions

47. Default to gain framing; use loss framing for a real, specific loss. [Moderate] (v1: 48)
48. Do not build low-ticket copy on loss aversion. [Weak] (v1: 49)
49. High involvement: lead with argument quality; impulse: lead with cues. [Moderate] (v1: 50)
50. Never claim System 1 "buys", a reptilian brain, a buy button or a dopamine hit. [Myth] (v1: 51)
51. Pre-select the honest best option (defaults). [Strong] (v1: 53)
52. Use scarcity and urgency only when real; expect +1.5 to +3% RPV on average. [Moderate; legally required in the EU] (v1: 55, upgraded)
53. Simplify choice sets when products are complex or preferences uncertain. [Moderate] (v1: 56)
54. Never cite ego depletion, power posing, social priming or "because" compliance. [Failed replication] (v1: 58)

### F. Headlines and hooks (new group)

55. Write 4 to 6 genuinely different angles (promise, audience, proof, problem) before polishing wording; the angle drives the spread. [Moderate] (new; v1: 75 principle)
56. Expect any single wording feature to move clicks by a few percent at most. [Strong in news headlines] (new)
57. Do not trust headline "rules"; literature predictions went the wrong way about as often as the right way. [Moderate] (new)
58. Negative words raise feed clicks (about +2% per word); in ads, test them against CPA, not CTR. [Strong in news / inference for ads] (new)
59. Do not stack positive emotion words or superlatives to raise clicks. [Moderate] (new)
60. Avoid question headlines by default. [Weak, leaning against] (v1: 52, split)
61. Curiosity by forward reference ("this", "here") is a test candidate; tie it to a specific, relevant payoff. [Weak] (v1: 52, split)
62. Put a person in the headline ("I", a named customer) rather than brand "we"; "you" is not a proven lever. [Moderate in news / inference for ads] (new)
63. Do not assume numerals, listicle formats or a fixed length raise clicks. [Weak] (new)
64. Discount any headline winner by about half and re-run before scaling; identical variants flip winners 26 to 44% of the time. [Moderate] (new)
65. Never cite "19.5x" as a headline effect; it was one anecdote about appeal. [Anecdotal] (new)
66. Never cite "five times as many read the headline" or "headlines multiply returns 5 to 10x" as data. [Anecdotal] (new)
67. Use self-interest > news > curiosity and Schwartz awareness levels as planning heuristics only. [Weak / Anecdotal] (new)
68. Test recipient-name subject lines on clicks and revenue; do not assume +20%. [Moderate, disputed replication] (new)
69. Assume none of the headline findings has been measured in French; transfer only the structural lessons. [inference] (new)

### G. Pricing and offers (new group)

70. Spend pricing effort on offer structure and reference prices, not on endings. [Moderate] (new)
71. Show the regular (reference) price for large deals; skip strike-throughs on small ones. [Strong direction] (new)
72. Start with percent off below about 100 EUR/USD and amount off above; test if traffic allows. [Moderate, one paper; inference for EUR] (new)
73. Do not budget lift from .99 or left-digit endings in DTC. [Strong in grocery / Failed replication in lab / Weak for DTC] (v1: 54, downgraded)
74. Precise prices read as smaller than round ones; consider them for value positioning. [Moderate] (new)
75. Do not rely on "round for emotional, precise for rational" pricing. [Weak, contested] (new)
76. Treat decoy tiers as a test, only with large traffic. [Weak, contested] (v1: 57)
77. Reframe small recurring costs per day or month, always with total and billing period; not for large expenses. [Moderate] (new)
78. Where installments exist, show the per-installment amount next to the total. [Moderate to Strong, US] (new)
79. Model margin before launching a free-shipping threshold; it lifts sales but can lose money. [Moderate to Strong] (new)
80. Show shipping and fees separately only if they look reasonable; always show the total mandatory cost. [Moderate / law] (new; v1: 66 extended)
81. Use discounts for indulgent products and bonus quantity for virtuous ones. [Moderate] (new)
82. Use "free" for genuinely free items; a zero price draws disproportionate choice. [Moderate, lab] (new)
83. Expect price and promotion changes to show the largest test effects; copy tweaks around them near zero. [Moderate] (new)

### H. Visuals (new group)

84. Use one dominant, sharp, well-lit picture; quality is the most consistent visual finding. [Strong, observational] (new)
85. Never use raw screenshots as the hero image on social. [Moderate] (new)
86. Avoid cluttered, dense layouts; organized richness is fine. [Strong for print / inference for feeds] (new)
87. Place the brand clearly but not necessarily large; it passes attention on. [Strong for print] (new)
88. Keep image text short and large; treat Meta's "under 20%" as a heuristic. [Weak] (v1: 74, revised)
89. If a face is used, have it look at the product or headline; do not assume a face raises clicks on Instagram or thumbnails. [Moderate / Strong for no Instagram effect] (v1: 9, revised)
90. Default DTC feed images to the hand-holding-the-product framing; test against packshots. [Moderate; not tested on paid conversion] (new)
91. Judge visuals on clicks and conversions, never likes. [Moderate] (new)
92. On product pages, add at least one in-scale and one in-use image to the clean product shot. [Moderate] (new; v1: 67 extended)
93. Test orienting tool-like products toward the right hand. [Weak] (new)
94. Choose color for brand personality and CTA contrast; never cite button-color lifts. [Moderate / Anecdotal] (new)
95. Aim for an authentic composition at good technical quality; UGC vs polished is a test, not a rule. [Anecdotal for UGC / Strong against low quality] (new)
96. Use AI images freely but avoid the "AI look" (over-saturated color, plastic polish); prefer natural color and larger real-looking faces. [Moderate, working paper] (new)
97. Expect an attitude penalty when AI use is disclosed; comply with platform labels regardless. [Weak] (new)
98. Treat "captions get read more than body copy" as a test candidate. [Weak] (new)

### I. Testing and evidence discipline (new group)

99. Assume 8 to 33% of ideas win; on optimized funnels 8 to 15%. [Strong] (new)
100. Expect field lifts far smaller than lab and case-study figures; the median test moves about 0%. [Strong] (v1: 59, upgraded)
101. Treat reported lifts above about 30% as errors until replicated. [Strong] (new)
102. Calculate the sample size before any test; at 2% conversion a 10% lift needs about 161,000 visitors. [Strong] (new)
103. Under about 100,000 monthly visitors, do not A/B test wording, buttons or color on site; ship defaults. [Strong math / inference for policy] (new)
104. Test only big swings on site: offer, price, guarantee, bundle, core angle. [Moderate / inference] (new)
105. Screen angles where impressions are cheap (ad CTR), then confirm on CPA or revenue. [inference] (new)
106. Fix the sample in advance, run full weeks, and never stop at first significance. [Strong] (new)
107. Treat an underpowered "winner" as a hypothesis, not a finding. [Strong] (new)
108. Re-run or hold out before scaling a winner; summed wins overstate impact. [Moderate] (new)
109. Judge on cost per customer and revenue, never on replies, opens, clicks or likes alone. [Strong as method] (new; Hopkins)
110. File case studies without sample size, variant count, duration, replication and revenue metric as anecdotal. [inference from Strong mechanisms] (new)

### J. Channel rules

**Landing pages and websites**
111. State what it is, who it is for and why to believe it in the first screen. [Moderate] (v1: 60)
112. Match length to involvement; structure long pages for scanning. [Moderate; long vs short tests mixed] (v1: 61)
113. Minimize form fields. [Weak] (v1: 62)
114. Default to a specific-outcome CTA; test first-person wording only with enough traffic. [Anecdotal] (v1: 63, revised)

**DTC product pages**
115. Lead with scannable highlights, then specs. [Moderate] (v1: 64)
116. Show shipping cost and return terms on the product page. [Moderate] (v1: 65)
117. Show total cost early. [Moderate] (v1: 66)
118. Include customer photos, reviewer context and in-scale images. [Moderate] (v1: 67, extended)

**SaaS and apps**
119. Communicate purpose at a glance. [Moderate] (v1: 68)
120. Judge trial vs freemium on paying customers per visitor. [Moderate] (v1: 69)
121. Write empty states that explain status and the next action. [Moderate] (v1: 70)
122. Default to few tiers with the honest best fit pre-selected; test badges and tier counts only with large traffic. [Anecdotal / Strong for defaults] (v1: 71, revised)
123. Show per-month and total billed amounts together. [inference from rule 77] (new)

**Meta and Instagram image ads**
124. Put hook, benefit and offer in the first 125 characters. [Weak] (v1: 72)
125. Keep headlines near 27 to 40 characters. [Moderate] (v1: 73)
126. Run genuinely different concepts, not cosmetic variants. [Moderate to Strong] (v1: 75, upgraded)
127. Keep brand cues consistent with the landing page. [Moderate] (v1: 76)
128. Judge creatives on CPA or ROAS over a mature attribution window, not CTR. [Moderate] (new)

**Video ad scripts**
129. Product or proposition plus brand cue within about 3 seconds; hook by 6. [Moderate] (v1: 77)
130. Pulse the brand rather than one big central logo. [Moderate] (v1: 78)
131. Make every video work muted; short captions aligned with speech. [Moderate] (v1: 79)
132. Use several short emotional peaks. [Moderate] (v1: 80)
133. Treat a face in the first frame as a test; only gaze direction is supported. [Weak] (new)

**Social captions**
134. Hook or point in the first line. [Moderate] (v1: 81)
135. Default short on TikTok; test length on Instagram if volume allows. [Moderate / Weak] (v1: 82)

**Welcome and campaign emails**
136. Never judge on opens; use clicks, conversions and revenue per recipient. [Strong] (v1: 83)
137. Build automated flows before campaigns. [Moderate] (v1: 84)
138. Give the welcome flow one high point and a strong last email. [Strong as principle] (v1: 85)
139. Front-load subject lines into about 33 characters. [Weak] (v1: 86)
140. Plain text vs designed: pick a default and test only if list size can power it. [Weak] (v1: 87, revised)

**Cold outbound email**
141. Invest most effort in the first email. [Moderate] (v1: 88)
142. Short, role-relevant, one ask. [Weak] (v1: 89)
143. Default to an interest-based CTA at the cold stage. [Moderate] (v1: 90)
144. Keep complaints under 0.3% (target 0.1%) with SPF, DKIM, DMARC, one-click unsubscribe. [Moderate] (v1: 91)

**SEO articles**
145. Answer first; meaningful subheads; one idea per paragraph. [Moderate] (v1: 92)
146. Add sourced statistics and quotations; never keyword-stuff. [Moderate] (v1: 93)
147. Ignore word-count targets. [Strong as policy] (v1: 94)
148. Use real bylines and first-hand evidence. [Strong as policy] (v1: 95)
149. Do not apply feed-headline findings to SEO titles; search intent differs. [inference] (new)

### K. French market rules

150. Rewrite rather than translate; allow 25 to 30% length headroom. [Moderate] (v1: 96)
151. Choose tu or vous by sector and keep it consistent. [Anecdotal] (v1: 97)
152. Lean on verifiable proof, origin, guarantees and peer reviews. [Weak] (v1: 98)
153. Compute every displayed reduction from the lowest price of the previous 30 days, weekends included; successive reductions keep the first reference. [Strong as law; verify on Légifrance] (v1: 99, upgraded)
154. Apply the 30-day rule to "up to X%" and to both percent and amount framing. [inference] (new)
155. Expect smaller displayed discounts on recently cheaper products; never inflate the reference. [Strong as law] (new)
156. Show total mandatory cost, shipping included, before the final step; no drip pricing. [Moderate as law; DFA status unverified] (new)
157. Check French consumer-credit advertising rules before showing installment offers. [unverified] (new)
158. Use countdowns and stock counts only when real. [Moderate] (v1: 100)
159. Never write "neutre en carbone" or vague eco claims without meeting legal conditions. [Moderate; verify] (v1: 101)
160. Label paid influencer content "Publicité" or "Collaboration commerciale" for its full duration. [Moderate; verify] (v1: 102)
161. Send B2C marketing email or SMS only with prior opt-in. [Strong] (v1: 103)
162. B2B cold email only when job-relevant, with sender identity and opt-out. [Strong] (v1: 104)
163. Give any English tagline a legible French equivalent. [Moderate; verify] (v1: 105)
164. Disclose whether and how reviews are verified and moderated. [Moderate; verify] (v1: 106)
165. Use correct French accents everywhere except SMS (GSM-7 only). [Strong for encoding] (v1: 107)

### Changelog, version 1 to version 2

| Change | Rules (v2 numbers) | Detail |
|---|---|---|
| **Added: headlines group** | 55 to 59, 62 to 69 | Upworthy, Chartbeat, Blendle, Sahni; classic multipliers flagged as anecdotal |
| **Added: pricing group** | 70 to 72, 74, 75, 77 to 83 | Reference prices, rule of 100, precision, per-day, BNPL, free shipping, partitioned, bonus vs discount, zero price |
| **Added: visuals group** | 84 to 87, 90 to 98 | Quality, complexity, brand placement, hand-held product, likes vs outcomes, in-scale images, color, UGC, AI images |
| **Added: testing group** | 99, 101 to 110 | Base rates, Twyman's law, sample size, no peeking, small-store policy |
| **Added: channel and French** | 123, 128, 133, 149, 154 to 157 | Billing display, CPA judging, first-frame faces, SEO titles, 30-day scope, total cost, credit-ad check |
| **Downgraded** | 73 (v1: 54) | Left-digit endings: Weak for DTC after the preregistered null |
| **Upgraded** | 42 (v1: 43), 52 (v1: 55), 100 (v1: 59), 126 (v1: 75), 153 (v1: 99) | Field data on social proof, scarcity, effect sizes, divergent concepts; 30-day rule confirmed |
| **Revised or nuanced** | 3, 27, 44, 45, 60, 61, 88, 89, 114, 118, 122, 140 | Complexity split; "you" not a lever; clickbait trust cost conditional; question headlines; overlay text; faces; test-only-with-traffic wording |
| **Moved** | v1 9 to 89; v1 52 to 60 and 61; v1 54 to 73; v1 57 to 76; v1 59 to 100; v1 74 to 88 | Regrouped into the new headline, pricing, visuals and testing groups |
| **Merged** | 21 (v1: 22 plus Hopkins specificity) | Concrete detail and specific-over-superlative combined |
| **Removed** | None | Every v1 rule survives in some form; the "test X" rules (v1 63, 71, 74, 87) now carry a traffic condition |
