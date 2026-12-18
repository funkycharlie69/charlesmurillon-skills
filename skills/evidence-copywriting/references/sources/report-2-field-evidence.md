# Field data shrinks copywriting's famous multipliers

Real-world evidence confirms the earlier report's core advice (clarity, proof, honest offers, repetition) and cuts most of copywriting's famous numbers down to size. In the largest randomized headline datasets (Upworthy: 32,487 tests and about 538 million impressions; Chartbeat: 140,918 converged tests), no single wording rule moves click-through by more than a few percent, a model reading the headline text picks the winner only about 54 to 57% of the time, and identical headlines rerun as separate tests change winner 26 to 44% of the time. What separates winners from losers is the **angle**, not the word choices. Across mature experimentation programs only **8 to 33% of ideas improve their target metric**. In 6,700 retail and travel experiments, copy, button and color changes averaged about **0% effect on revenue per visitor**, while scarcity, social proof and urgency averaged **+1.5 to +2.9%**. The classic direct-response multipliers (Caples's "19.5x", Hopkins's "5 to 10x", Ogilvy's "five times as many read the headline") are author-reported anecdotes with no published data, and the 19.5x figure was about an advertising **appeal**, not a headline. On pricing, reference prices and offer structure have meta-analytic support, while left-digit (.99) endings failed a preregistered replication and should no longer be treated as a strong lever for DTC. On visuals, image quality and an uncluttered layout are the most consistent findings. Faces, UGC and AI imagery depend on platform and execution. The practical upshot for a small DTC store is blunt: detecting a 10% lift at a 2% conversion rate takes about **161,000 visitors**, so micro-copy A/B tests are statistically out of reach. Ship evidence-based defaults and spend testing budget on large swings: offer, price, guarantee, angle.

> **Scope and evidence labels.** This report extends *Brain science of persuasive copywriting* (`report-1-brain-science.md` in this folder), whose mechanism sections (attention, comprehension, memory, trust, emotion) are not repeated here. It covers five new areas: large headline tests, experimentation effect sizes, the evidence behind classic direct-response rules, price and discount presentation, and the visual side of ads. It uses the same six labels: **[Strong]** (meta-analysis, large randomized or preregistered data, primary legal text), **[Moderate]** (consistent but limited, lab-only, or large observational data), **[Weak]** (single study, secondary reporting, small samples), **[Anecdotal]** (assertion or case study with no traceable data), **[Failed replication]**, **[Myth]**. Statements marked **(inference)** transfer a finding to a context where it was not measured, for example from Upworthy news headlines to Meta ads or to French copy. No source in these notes measured French-language headlines, ads, prices or images.
>
> **Thin spots.** One researcher ran out of web searches partway through. As a result, the modern-evidence half of the direct-response section is thin: no academic re-analysis of mail-order archives, no modern experiment on specificity, no long-copy meta-analysis, and no primary Ogilvy or Schwab text was retrieved. The same limit cut the experimentation section's vendor win-rate reports (Optimizely, VWO) and its novelty-effect sources. Several pricing and visual papers were read only as abstracts or press summaries, and the notes flag these.

## Headline tests show the angle matters and word rules barely do

The Upworthy Research Archive is the largest public set of randomized headline tests. It holds **32,487 experiments, 150,817 headline/image/excerpt "packages" and 538,272,878 impressions**, run between January 2013 and April 2015 at a single clickbait-era publisher, with an average click rate of about 1.5% ([Matias et al. 2021, Scientific Data](https://pmc.ncbi.nlm.nih.gov/articles/PMC8329003)). Its internal validity is strong because arms were randomized and the samples are huge. Its external validity is weak to moderate: one publisher, one era of Facebook virality, no control arm, editors chose when to stop, and there are no sales or downstream metrics. Its value is that later papers used its exploratory/confirmatory split to **preregister** their hypotheses, which almost never happens in copywriting research.

Three preregistered or registered-report analyses agree on the shape of the answer. Robertson et al. (Nature Human Behaviour 2023, 12,448 tests, 205 million impressions) found that each extra **negative word raised click-through by about 2.3%** relative to the average-length headline, and each positive word lowered it by about 1% ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10202797/)) [Strong for direction within Upworthy; small size]. The discrete emotions surprised the authors: sadness helped, joy and fear hurt, anger did nothing, and moralized language hurt. Gligoric et al. (PLOS ONE 2023, 24,333 confirmatory pairs) could predict the winning headline of a pair only **54.42% of the time** against a 50% coin flip, never above 60% even for pairs with large gaps ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10038272/)) [Strong]. In their confirmatory tests, negative emotion words, longer headlines, indefinite articles, first-person singular ("I") and third-person pronouns ("he", "she", "they") helped, first-person plural ("we") hurt, and second-person "**you**" did not pass the preregistered threshold (p = 0.044 at alpha 0.01). Readability made no difference. Banerjee and Urminsky (Marketing Science 2025) concluded that "prior research and industry advice do not reliably predict the direction" of textual effects ([IDEAS/RePEc](https://ideas.repec.org/a/inm/ormksc/v44y2025i3p566-592.html)) [Strong as a published conclusion]. The 2021 working paper, flagged by its authors as preliminary, shows how badly folk rules fared: of 21 constructs with a clear literature prediction, **7 went the predicted way and 14 the opposite way**. Question marks and "information-seeking" cues underperformed, while forward-reference language ("this", unresolved pronouns) helped ([SSRN working paper](https://home.uchicago.edu/ourminsky/Banerjee_Urminsky_Headlines.pdf)) [Weak for the specific numbers].

Two other large datasets agree. Chartbeat's 140,918 converged tests across 293 news domains show a **median winner lift of 23%** over the test average. Every individual stylistic feature correlated with lift at under 0.06 ("this" 0.052, "here" 0.045, negative sentiment 0.028), and in repeated tests of identical variants the winner **changed 26 to 43.6% of the time** ([Hagar, Diakopoulos and DeWilde 2021](https://par.nsf.gov/servlets/purl/10301845)) [Strong for news-site headlines]. In the Dutch newsletter Blendle, questions performed worse and models built from headline features did not beat the baseline ([Kuiken et al. 2017](https://pure.uva.nl/ws/files/20924776/Effective_Headlines_of_Newspaper_Articles_in_a_Digital_Environment.pdf)) [Moderate to Weak; observational rewrites]. The researcher's own calculation on the Upworthy confirmatory file shows the same spread. The best arm beat the test average by a median of 27%, but a pure-noise simulation of the same tests produced a median of 15%, so **roughly half of the apparent winner lift is selection noise** from picking the maximum of about 4.7 noisy arms (own calculation in the notes, normal approximation) [Moderate].

| Headline feature | Field result | Label | What it means for copy |
|---|---|---|---|
| Negative words | About +2.3% CTR per word (Upworthy); negative did better in Chartbeat | **Strong** within news headlines | Click lever, not a conversion lever; test against CPA (inference) |
| Positive emotion words | About -1% per word; joy hurt | **Strong** direction, small | Do not stack superlatives to "excite" |
| Question headlines | Hurt in Blendle; interrogative cues hurt in Banerjee preprint; no dataset shows a boost | **Weak**, leaning against | Avoid by default |
| "You" (second person) | Not significant at preregistered threshold | **Weak** | "You" is not a magic word |
| "I", "he/she", a named person | Positive and robust in Gligoric | **Moderate** (Upworthy) | Put a person in the headline (inference for ads) |
| "We" | Negative | **Moderate** (Upworthy) | Brand-centric "we" headlines lose |
| Numbers / listicle digits | Not significant in Blendle | **Weak** | No support for "numbers always win" |
| Length | Longer won on Upworthy; shorter words won on Blendle | **Weak** (conflicting) | No length rule |
| Forward reference ("this", "here") | Small positive in Chartbeat and Banerjee | **Weak** to **Moderate** | Test candidate, not a default |
| Readability score | No effect (Gligoric) | **Moderate** | Plain language still matters for comprehension, not CTR |

Email subject lines have one randomized field result. Adding the recipient's name raised opens from 9.05% to 10.80% (about +20%) and sales leads by about 31%, and it cut unsubscribes by 17%, across field experiments at three firms ([Sahni, Wheeler and Chintagunta 2018, Marketing Science](https://econpapers.repec.org/RePEc:inm:ormksc:v:37:y:2018:i:2:p:236-258)) [Moderate]. A later study reportedly found no effect on opens or clicks ([Defau and Zauner 2023, Marketing Letters](https://ideas.repec.org/a/kap/mktlet/v34y2023i4d10.1007_s11002-023-09701-7.html)) [Weak; seen only as a summary], and the 2018 opens predate Apple Mail Privacy Protection. Treat name personalization as a test, judged on clicks and revenue per recipient.

Do clicks cost trust? The evidence is thin. Small online experiments find clickbait lowers perceived credibility, mainly for lesser-known publishers ([Missouri thesis](https://mospace.umsystem.edu/xmlui/handle/10355/56080)) [Weak to Moderate]. A preprint covering more than 150,000 headline tests on 398 platforms reports **no average negativity effect but strong heterogeneity**: readers seeking credible information penalize negativity as manipulative, while readers seeking entertainment reward it ([Sciety listing](https://sciety.org/articles/activity/10.31219/osf.io/fxp7g_v1)) [Weak; preprint, read at summary level]. No study in these notes measured purchases or return visits after a negative or curiosity headline. **(Inference)** A paid ad is closer to the credibility-seeking reader than to the Upworthy browser, because the click leads to a buying decision. So negativity and curiosity are click levers to test against cost per acquisition, not defaults. Upworthy's style also wore off: later headlines drew fewer clicks ([PsyPost](https://www.psypost.org/a-particular-type-of-language-boosts-online-news-consumption-study-suggests/)) [Anecdotal to Weak].

**What transfers (inference).** The structural lessons are the ones that transfer to ads, emails, landing pages and French copy: write several genuinely different angles, expect any one wording feature to be worth a few percent at most, and re-verify winners before scaling. The stylistic lessons (negativity, pronouns, length) were measured on English news-feed clicks from 2013 to 2020 and remain hypotheses everywhere else. SEO titles answer search intent and landing headlines drive conversion, not feed clicks, so neither is covered by this evidence.

## Real experiments win 10 to 33% of the time and lift single digits

The most useful calibration for a copywriter is the base rate. Kohavi, Deng and Vermeer compiled success rates from the largest experimentation programs: **Microsoft 33%, Bing 15%, Booking.com, Google Ads and Netflix 10%, Airbnb search 8%** of ideas improved the metric they targeted ([KDD 2022, "A/B Testing Intuition Busters"](https://airbnb.tech/wp-content/uploads/sites/19/2025/10/ABTestingIntuitionBusters.pdf)) [Strong as a compilation; Moderate per company]. Independent datasets land in the same range. In 1,001 tests run on Analytics-Toolkit, 33.5% were significant winners. The **median lift across all tests was 0.08%** (mean 2.08%), and the median among significant winners was 7.5% ([Georgiev 2022](https://blog.analytics-toolkit.com/2022/what-can-be-learned-from-1001-a-b-tests/)) [Moderate; self-selected users of one tool]. Berman et al. estimated that about **75% of tested effects in 2,101 Optimizely experiments were truly null** ([SSRN 3204791](https://papers.ssrn.com/abstract=3204791)) [Strong for that dataset].

Effect sizes by treatment type matter most for copy decisions. Qubit's meta-analysis of about 6,700 retail and travel experiments reported average effects on revenue per visitor of **scarcity +2.9%, social proof +2.3%, urgency +1.5%**, abandonment recovery +1.1%, recommendations +0.4%, and **color 0.0%, buttons -0.2%, calls to action -0.3%**. Ninety percent of experiments moved revenue by less than 1.2% either way ([Convert.com summary of Browne and Jones 2017](https://www.convert.com/blog/a-b-testing/what-is-meta-analysis-in-ab-testing/)) [Moderate; secondary quote of a vendor study, averages that include bad executions]. These are averages, and the distribution has fat tails: in Bing data, a few outlier ideas produced a large share of total gains ([Azevedo et al. 2020, JPE](https://ideas.repec.org/a/ucp/jpolec/doi10.1086-710607.html)) [Strong]. The famous outlier is Bing's longer ad title, a 12% revenue increase worth over USD 100 million a year. It sat in a backlog for six months and triggered a "too good to be true" alert before it was replicated ([KDnuggets on Kohavi, Tang and Xu](https://www.kdnuggets.com/2020/04/trustworthy-online-controlled-experiments-book.html)) [Moderate]. That was a search-ad layout change at enormous scale, not evidence that any headline is worth +12%.

```mermaid
flowchart LR
    A["100 ideas tested"] --> B["67 to 92 do nothing<br/>or hurt"]
    A --> C["8 to 33 improve<br/>the target metric"]
    C --> D["Typical winner:<br/>about +7.5% observed"]
    D --> E["True effect smaller:<br/>winner's curse, peeking"]
    A --> F["Rare fat-tail outlier<br/>(Bing ad title +12%)"]
```

Published lifts are inflated by predictable mechanisms. With a 10% success rate, 80% power and p < 0.05, **22% of "significant" wins are false**. At 20% power the share rises to **52.9%**, so more than half of the declared winners are noise ([Kohavi, Deng and Vermeer](https://airbnb.tech/wp-content/uploads/sites/19/2025/10/ABTestingIntuitionBusters.pdf)) [Strong; Bayes arithmetic]. In the Optimizely data, about **73% of experimenters stopped a test just when it reached 90% confidence**, which raised the false discovery rate from 33% to 40% ([Berman et al.](https://papers.ssrn.com/abstract=3204791)) [Strong; the 73% figure comes from the December 2018 version, and other versions are quoted at 57%]. Peeking five times turns a nominal p of 0.025 into an actual p of about 0.08 ([Georgiev on GoodUI](https://blog.analytics-toolkit.com/?p=937)) [Moderate]. A community replication of four popular design patterns (rounded buttons, page speed, coupon field, sticky CTA), run with a median 2.4 million users per experiment, found effects "substantially smaller than previously claimed". Only 2 of 8 tests were significant in the expected direction, and one was significant the opposite way ([Vermeer et al. 2026](https://www.lukasvermeer.nl/publications/paper/2026/09/02/trustworthy-ab-patterns-and-the-winners-curse.html)) [Moderate to Strong]. Kohavi's group states that across tens of thousands of tests they "have never seen any change that improves conversions anywhere near" +300%, and invokes Twyman's law: any figure that looks interesting is usually wrong [Strong as expert testimony].

| Reported lift on a copy or design change | How to read it | Label |
|---|---|---|
| Under about 5% | Plausible; still needs a powered test | **Moderate** |
| 10 to 20% | Needs strong evidence and a replication | **Moderate** |
| Above about 30% | Almost always measurement error, peeking or an underpowered test | **Strong** (Twyman's law, Kohavi) |
| "Most of our tests win" | Selection of winners or no false-positive control | **Strong** (base rates) |

**(Inference)** A case study missing a pre-planned sample size, the number of variants, at least one full week of runtime, a replication or holdout, and a revenue metric should be filed as [Anecdotal], regardless of who publishes it.

## The direct-response classics measured a process, not the multipliers

The classics deserve credit for inventing the method. Hopkins (1923) and Caples described keyed coupons and split-run tests that counted replies per advertisement ([Caples, Tested Advertising Methods, 5th ed.](https://archive.org/details/tested-advertising-methods); [Hopkins, Scientific Advertising](https://www.peakperformancetechnology.com/Scientific%20Advertising%201.PDF)). This is the direct ancestor of A/B testing [Strong as a method]. Hopkins also made a point many modern teams still miss: replies are not the final metric, and "our final conclusions are always based on cost per customer or cost per dollar sale". Caples added that the coupon must get equal prominence in every variant, and that free-gift headlines pull worthless inquiries.

The famous numbers are another matter. Caples's **19.5x** passage reads: "one used the right appeal and the other used the wrong appeal", for two ads in the same space and publication. It is one anecdote with no product, date or counts, and it is about the **appeal** (what you promise), not the headline wording ([Caples Ch. 1](https://archive.org/details/tested-advertising-methods)) [Anecdotal; misquoted as a headline statistic]. Read correctly, it agrees with the modern data: the choice of angle can matter a lot, while wording tweaks matter little. Hopkins's claims that headline changes "multiply returns from five to ten times" and that he held "keyed returns of nearly 2,000 headlines" come with no data reproduced [Anecdotal]. Caples's ranking of self-interest over news over curiosity came from analyzing **ten selected successful ads**, with no base rate of failures using the same types [Weak]. His warning that "for every curiosity headline that succeeds... a dozen will fail" is unquantified, though it points the same way as the modern question-headline nulls [Anecdotal].

Ogilvy's "five times as many people read the headline as read the body copy" circulates without a book, page or study behind it ([Swipe File](https://swipefile.com/five-times-as-many-people-read-the-headlines-david-ogilvy)) [Anecdotal; unsourced]. His captions claim is quoted in Caples with no data [Weak]. Starch recognition scores, the classic readership source, are systematically biased because people infer that they must have seen an ad from its layout and brand familiarity ([Aribarg, Pieters and Wedel 2010, JMR](https://research.tilburguniversity.edu/en/publications/raising-the-bar-bias-adjustment-of-recognition-tests-in-advertisi/)) [Moderate]. The objective replacement is eye tracking. In 1,363 print ads and more than 3,600 consumers, the picture captured attention regardless of its size, text captured attention in proportion to its area, and the brand element was best at passing attention on to the rest of the ad ([Pieters and Wedel 2004, via U-Michigan](https://news.umich.edu/?p=5311)) [Strong for print]. Fixations on pictures and brand, not on text, predicted accurate brand memory ([Wedel and Pieters 2000](https://econpapers.repec.org/RePEc:inm:ormksc:v:19:y:2000:i:4:p:297-312)) [Moderate to Strong for print]. No empirical test of Schwartz's five awareness levels was found ([Shortform summary](https://www.shortform.com/blog/customer-awareness/)) [Anecdotal as a framework]. Schwab's "100 tested headlines" could not be accessed [unverified].

Modern checks on classic rules are sparse because of the search limit. Long versus short copy goes both ways. A 4,000-word page with four videos nearly doubled waitlist sign-ups over a 1,500-word page (about 3,300 visitors per arm) ([Data36](https://data36.com/?p=4556)) [Weak; single site, whole page changed]. A trimmed homepage gave +13% sign-ups in a vendor case with no counts ([VWO case listing](https://www.casestudies.com/company/vwo/case-study/markitekt-and-designboost-tested-home-page-length-to-increase-ctr)) [Anecdotal]. Nielsen's finding that "objective" language beat promotional language on usability (+27%) cuts against the classic hard-sell instinct, though it measured usability, not sales ([NN/g](https://www.nngroup.com/articles/how-users-read-on-the-web/)) [Weak to Moderate]. Hopkins's case for specific facts over generalities ("Say that it gives 3 1/3 times the light") is reasoning, not a test. It is consistent with the earlier report's findings on precise numbers and competence, but no direct modern experiment was retrieved [Weak].

| Classic claim | Source | Label | Keep or drop |
|---|---|---|---|
| Keyed-response / split testing | Hopkins, Caples | **Strong** (method) | Keep: it is A/B testing |
| Judge on cost per customer, not replies | Hopkins | **Strong** (method logic) | Keep: judge on CPA and revenue, not CTR |
| One ad sold 19.5x another | Caples | **Anecdotal**; appeal, not headline | Drop as a headline stat; keep "angle choice matters" |
| Headline changes multiply returns 5 to 10x | Hopkins | **Anecdotal** | Drop |
| Self-interest > news > curiosity | Caples (n = 10 winners) | **Weak** | Heuristic only |
| Five times more read headlines than body | Ogilvy | **Anecdotal** | Drop the number; scanning research supports the direction |
| Captions read more than body copy | Ogilvy via Caples | **Weak** | Test candidate |
| Specific beats general | Hopkins | **Weak** (asserted) | Keep as default, backed by the precision literature |
| Long copy sells more | Caples, Ogilvy | **Weak**, mixed | Length follows involvement |
| Awareness levels | Schwartz | **Anecdotal** | Planning heuristic only |

## Reference prices and offer structure beat price endings

Price presentation splits into two tiers of evidence. The well-supported tier concerns **reference prices and discount framing**. A meta-analysis of 20 articles found that the size of a deal in percentage terms affects perceived savings more than the amount, and that showing the regular price raises perceived value for large plausible deals (and even implausible ones) but **not for small plausible deals** ([Krishna et al. 2002, J. Retailing](https://business.columbia.edu/faculty/research/meta-analysis-impact-price-presentation-perceived-savings)) [Strong for direction; effect sizes not retrieved]. An integrative review found comparison prices raise internal reference prices and lower search intent, with "strong potential for deception" ([Compeau and Grewal 1998](https://acnpsearch.tweb-dev.unibo.it/singlejournalindex/46833005)) [Strong for direction]. The "rule of 100" (percent off below 100, amount off above) has one supporting paper. Three experiments found amount-off framing won above USD 100, while the reverse below 100 was directional but **not significant** ([González et al. 2016, JBR](https://econpapers.repec.org/RePEc:eee:jbrese:v:69:y:2016:i:3:p:1022-1027)) [Moderate; no replication found].

Offer structure has field-grade but conditional evidence. Free shipping, including above an order threshold, generated extra sales in an online retailer's experiments, but the lost shipping revenue and non-responding segments **could make it unprofitable** ([Lewis, Singh and Fay 2006, Marketing Science](https://econpapers.repec.org/RePEc:inm:ormksc:v:25:y:2006:i:1:p:51-64)) [Moderate to Strong; one retailer]. Partitioned pricing helps only when surcharges look reasonable, and the effect reverses when they do not ([Burman and Biswas 2007](https://scholarlycommons.pacific.edu/esob-facarticles/141)) [Moderate]. Consumers chose discounts for indulgent foods (69.6% versus 47.9% with a bonus quantity) and bonus packs for virtuous ones ([Mishra and Mishra 2011, via Business Wire](https://businesswire.com/news/home/20110207005749/en/New-Study-Finds-Price-Discounts-Allow-Consumers-to-Overcome-Guilt-of-Unhealthy-Food-Purchases)) [Moderate; single paper]. A zero price draws disproportionate choice ([Shampanier, Mazar and Ariely 2007](https://econpapers.repec.org/RePEc:inm:ormksc:v:26:y:2007:i:6:p:742-757)) [Moderate; lab, replication status unknown]. Two 2025 papers on buy-now-pay-later found that showing the per-installment amount lowers perceived expensiveness and raises spend, with customer-level retail data plus preregistered experiments ([Maesen and Ang 2025, J. Marketing](https://eprints.whiterose.ac.uk/id/eprint/216782/); [Ashby et al. 2025, J. Retailing](https://econpapers.repec.org/RePEc:eee:jouret:v:101:y:2025:i:1:p:103-119)) [Moderate to Strong; US market]. "Pennies a day" reframing raises evaluations of small recurring costs, and the effect **reverses for large expenses** ([Gourville 1998, JCR](https://econpapers.repec.org/RePEc:oup:jconrs:v:24:y:1998:i:4:p:395-408); [Marketing Letters 2003](https://link.springer.com/article/10.1023/A:1025467002310)) [Moderate; lab]. The Qubit data show the same ranking on the test side: in the Miller and Hosanagar dataset, price promotions had among the largest effects ([Convert.com](https://www.convert.com/blog/a-b-testing/what-is-meta-analysis-in-ab-testing/)) [Weak; secondhand].

The weak tier is **price endings and cosmetic formats**. A preregistered online experiment (N = 266, 4,788 decisions) found purchase rates of 47.1% for just-below prices, 45.9% for rounded prices and 45.3% for the control, with neither difference significant ([PLoS ONE 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9387778/)) [Failed replication of lab left-digit and fluency effects]. Two limits apply: it was a token task on MTurk, and it had 80% power only for differences of about 5 points, so smaller effects could exist. It does **not** overturn the US grocery scanner evidence cited in the earlier report, where left-digit bias is visible in real demand ([Strulov-Shlain 2023, REStud](https://www.restud.com/more-than-a-pennys-worth-left-digit-bias-and-firm-pricing/)) [Strong in grocery]. What it removes is the warrant to assume a meaningful DTC effect. Precise prices are judged smaller than round ones of similar size and are associated with higher sale prices in housing data ([Thomas, Simon and Kadiyali 2010](https://econpapers.repec.org/RePEc:inm:ormksc:v:29:y:2010:i:1:p:175-190)) [Moderate]. The "round for feelings, precise for reasoning" finding ([Wadhwa and Zhang 2015, via ScienceDaily](https://sciencedaily.com/releases/2015/01/150122084344.htm)) is now contested by the 2022 null [Weak]. Decoy effects are disputed: one camp calls their conditions too restrictive to matter in practice, the other calls them context-dependent but real ([Huber, Payne and Puto 2014](https://people.duke.edu/~jch8/bio/Papers/HuberPaynePutoJMR%202014.pdf)) [Weak; contested].

| Tactic | Best evidence | Label | Default for copy |
|---|---|---|---|
| Show regular price for a large deal | Krishna meta-analysis; Compeau and Grewal | **Strong** (direction) | Yes, from the 30-day low in the EU |
| Strike-through on a small deal | Krishna: no gain | **Strong** (direction) | Skip; it adds legal exposure without value |
| Percent below about 100, amount above | González 2016 | **Moderate** (one paper) | Starting default, inference for EUR |
| Free-shipping threshold | Lewis et al. field data | **Moderate** to **Strong** | Model margin before launching |
| Partitioned price / shipping shown separately | Burman and Biswas | **Moderate** | Only if fees look reasonable; show total |
| Discount vs bonus quantity | Mishra and Mishra | **Moderate** | Discount for indulgence, bonus for virtue |
| Installment amount next to total | Maesen and Ang; Ashby et al. | **Moderate** to **Strong** (US) | Yes, check credit-ad rules |
| Per-day reframing | Gourville | **Moderate** (lab) | Small recurring costs only, show total |
| .99 / left-digit endings | Grocery field data vs 2022 preregistered null | **Strong** (grocery) / **Failed replication** (lab) / **Weak** (DTC) | Do not budget lift |
| Decoy tier | Contested literature | **Weak** | Test only with big traffic |

French and EU law binds harder than psychology here. Article L112-1-1 of the Code de la consommation, in force since 28 May 2022, makes the reference price for any announced reduction **the lowest price charged in the previous 30 days**, with weekends included. Successive reductions keep the reference from before the first one ([De Gaulle Fleurance](https://www.degaullefleurance.com/en/reforme-du-prix-de-reference/); [KPMG avocats](https://kpmg.com/av/fr/avocats/eclairages/2022/09/conformite-des-operations-promotionnelles.html)) [Strong as law, via secondary sources; confirm on Légifrance]. The DGCCRF found a **25% anomaly rate** among about 800 traders checked during the winter 2023 sales ([DGCCRF](https://www.economie.gouv.fr/dgccrf/soldes-la-dgccrf-mobilisee-pour-proteger-les-consommateurs-0)) [Strong]. Sources disagree on penalties. The new law-firm source gives up to 1 year and EUR 300,000 for individuals and EUR 1.5 million for companies, rising to 10% of turnover or 50% of advertising costs, while the earlier report's secondary source gave 2 years. Verify on Légifrance. **(Inference)** Neither percent nor amount framing relaxes the 30-day rule, and "up to X%" claims still count as reduction announcements for each product concerned. The meta-analytic finding that reference prices work best for large deals collides with the 30-day rule for products that were recently cheaper, so expect smaller displayed discounts in France. Drip pricing with mandatory fees is reportedly already impermissible under EU law, and the Digital Fairness Act's status is unverified ([Osborne Clarke](https://www.osborneclarke.com/insights/digital-fairness-act-unpacked-unfair-pricing-practices)) [Weak on status].

## Image quality and clarity hold up; faces, UGC and AI depend on context

The most consistent visual finding is **quality**. Li and Xie analyzed large Twitter and Instagram datasets (JMR 2020). Adding a picture raised retweets by about 119 to 213% on Twitter. Image quality (clear subject, composition, lighting, resolution) raised engagement on both platforms, and **screenshots performed worst** ([author summary, Baylor](https://kellercenter.hankamer.baylor.edu/news/story/2021/using-images-increase-social-media-engagement)) [Strong for engagement; observational]. Professional photos raised Airbnb demand by about 8% versus host photos ([Zhang et al. 2022, Management Science, via CMU Tepper](https://www.cmu.edu/tepper/faculty-and-research/research/videos/image-value-sharing-economy-param-vir-singh.html)) [Strong design, effect size secondhand]. On layout, Pieters, Wedel and Batra split visual complexity in two. **Feature complexity** (clutter, density) hurt attention to the brand and attitude to the ad. **Design complexity** (richer, organized layouts) helped attention and comprehension ([J. Marketing 2010](https://repository.tilburguniversity.edu/items/3fddf97a-469e-4d38-9c26-8dbd00c750b2)) [Strong for print; transfer to feeds is inference].

Faces are context-dependent. In Li and Xie, faces raised engagement by 38 to 291% on Twitter but had **no effect on Instagram** [Strong observational]. Product-directed gaze reliably pulls attention to the product and the rest of the ad in lab eye-tracking work ([Frontiers 2017](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2017.00881/full)) [Moderate], so the earlier report's gaze rule stands, while "add a face for more clicks" does not. For video thumbnails, the largest public analysis (300,000+ videos, outlier score rather than CTR, method undisclosed) found faces and no faces performing about the same overall ([Search Engine Journal on 1of10](https://www.searchenginejournal.com/do-faces-help-youtube-thumbnails-heres-what-the-data-says/563944/)) [Weak]. Popular "faces get 38% higher CTR" claims trace to unverified blogs [Anecdotal]. In more than 250,000 brand-image posts, **brand selfies** (a hand holding the product, no face) drew fewer likes than consumer selfies but more purchase-intent comments and higher display-ad click-through ([Hartmann et al. 2021, JMR](https://business.columbia.edu/research-brief/brand-selfies-marketing)) [Moderate to Strong; intent inferred from comments]. That paper also shows **likes are a poor proxy** for brand outcomes.

For product pages, 42% of Baymard test users tried to gauge size from images, cut-out-only images left most of them unsure, and 28% of benchmarked sites had no in-scale image ([Baymard image categories](https://baymard.com/research-articles/ux-product-image-categories)) [Moderate; qualitative usability]. Products oriented toward the viewer's dominant hand raised imagined use and purchase intent in four lab studies, but only for positive products and tool-like items, and one replication was partial ([Elder and Krishna 2012](https://scholarsarchive.byu.edu/facpub/8438)) [Weak to Moderate]. No controlled test compared lifestyle with white-background hero images on conversion [gap]. Meta no longer enforces the 20% text rule but still says low-text images perform better, without published data ([Adzooma](https://adzooma.com/blog/facebook-advertising-removes-20-text-rule-on-images)) [Weak]. In print, text attention scales with text area [Strong for print]. Color research supports color as a **brand-personality signal** ([Labrecque and Milne 2012](https://link.springer.com/content/pdf/10.1007/s11747-010-0245-y.pdf)) [Moderate for perception], and Qubit's color tests averaged 0.0% on revenue. Red-beats-green button lifts are anecdotes ([MeasuringU](https://measuringu.com/von-restorff/)) [Anecdotal].

No peer-reviewed or large controlled study of **UGC versus polished** ads was found. Vendor cases claim 13.9% lower CPC or 21% better CTR for UGC-style ads, without sample sizes or clean splits ([Flowbox](https://getflowbox.com/case-study/meller-brand-instagram-ads/)) [Anecdotal]. One blog says polished creative sometimes converts better for high-trust products [Anecdotal]. The academic evidence supports **authentic composition** (first-person, real setting, hand-held product) delivered at **good technical quality**; it does not support low quality as such. On **AI-generated images**, the largest field evidence is a working paper covering 16 billion impressions from more than 7,000 advertisers. AI ads matched human-made ads on average CTR (p = 0.42). AI ads not perceived as AI had the highest raw CTR (0.79%), and those that looked AI-made had a lower one (0.62%). Vivid, saturated color signaled "AI", while larger faces and higher aesthetics signaled "human" ([Exner, Hartmann, Netzer and Zhang 2025](https://www.columbia.edu/~on2110/Papers/AI_in_disguise.pdf)) [Moderate; not peer-reviewed, model-free means not causal]. Small lab studies find that **disclosure** lowers ad attitudes, with mixed effects on purchase intent ([SAGE 2024, N = 161](https://journals.sagepub.com/doi/10.1177/27523543241292096)) [Weak]. AI imagery is a production-cost lever, and the measurable risk is the "AI look", not AI as such.

| Context | Best-supported moves | Label |
|---|---|---|
| Meta/Instagram image ad | One dominant, sharp picture; short large text; no clutter; hand-held product framing worth testing; no face assumption | **Strong** (quality, clutter), **Moderate** (rest) |
| Video first frame / thumbnail | Gaze toward product or headline if a face is used; everything else is a test | **Weak** |
| DTC product page | Clean product shot plus in-scale and in-use images; customer photos | **Moderate** |
| SaaS page and social | Avoid raw screenshots as the hero visual on social; no SaaS image data | **Weak** |
| AI-generated creative | Avoid over-saturation and plastic polish; quality-control each image | **Moderate** (working paper) |

## Testing reality for a small DTC store

The sample-size math is the most decision-relevant finding in this report. The standard two-proportion calculation (80% power, alpha 0.05 two-sided, 50/50 split) was recomputed for this report; it matches Kohavi's rule-of-16 formula ([KDD 2022](https://airbnb.tech/wp-content/uploads/sites/19/2025/10/ABTestingIntuitionBusters.pdf)) and the notes' figures [Strong; standard statistics]. The months columns assume all of the store's monthly visitors reach the tested page.

| Baseline conversion | Relative lift to detect | Visitors per variant | Total visitors | Months at 10k/mo | Months at 30k/mo | Months at 100k/mo |
|---|---|---|---|---|---|---|
| 2% | 5% (2.0% to 2.1%) | 315,206 | 630,412 | 63 | 21 | 6.3 |
| 2% | 10% | 80,682 | 161,364 | 16 | 5.4 | 1.6 |
| 2% | 20% | 21,109 | 42,218 | 4.2 | 1.4 | 0.4 |
| 2% | 30% | 9,798 | 19,596 | 2.0 | 0.7 | 0.2 |
| 2% | 50% | 3,826 | 7,652 | 0.8 | 0.3 | 0.1 |
| 1% | 10% | 163,095 | 326,190 | 33 | 11 | 3.3 |
| 1% | 20% | 42,693 | 85,386 | 8.5 | 2.8 | 0.9 |
| 3% | 10% | 53,211 | 106,422 | 11 | 3.5 | 1.1 |
| 3% | 30% | 6,455 | 12,910 | 1.3 | 0.4 | 0.1 |

Compare this with what copy changes actually do. If 90% of experiments move revenue by under 1.2% (Qubit), detecting a 1.2% lift at a 2% conversion rate needs about **5.4 million visitors per variant**. A store with 20,000 visitors a month needs about 8 months to power a 10% test and 2.6 years for a 5% test. (The notes estimated 4 and 15 months; those figures counted visitors per variant, not in total.) Kohavi's guidance matches this: useful testing starts at tens of thousands of users and only for large effects, and more extensive testing becomes feasible around 200,000 users ([Lenny's Podcast transcript](https://rosetta.to/u/lennyspodcast/the-ultimate-guide-to-a-b-testing-ronny-kohavi-airbnb-microsoft-amazon)) [Moderate]. Underpowered tests are worse than no test. At 20% power and a 10% prior, most "winners" are false, and when power drops below 10% a significant result has close to a coin-flip chance of having the wrong sign [Strong]. Revenue per visitor is noisier than conversion rate, so revenue tests need even more traffic.

```mermaid
flowchart TD
    A["Idea"] --> B{"Plausible effect of 30%+?<br/>offer, price, guarantee,<br/>bundle, core angle"}
    B -- "No: headline wording, button,<br/>color, CTA text" --> C["Do not A/B test on site.<br/>Ship the evidence-based default<br/>from the rule set"]
    B -- "Yes" --> D{"Required sample reachable<br/>in 2 to 6 full weeks?"}
    D -- "No" --> E["Test the angle upstream where n is large:<br/>ad CTR first, then confirm on CPA"]
    D -- "Yes" --> F["Fix n in advance, run full weeks,<br/>no peeking, judge on revenue"]
    F --> G{"Significant?"}
    G -- "Yes" --> H["Discount the lift, re-run<br/>or keep a holdout before scaling"]
    G -- "No" --> I["Log as null, keep default"]
```

What to test instead (inference built on the cited evidence). **First, test big swings.** Offer, price, guarantee, free-shipping threshold, bundle and core positioning angle are where both Qubit-type data and the classics (Caples's appeal anecdote) locate large effects, and only effects of 30% or more are detectable within a month at 10,000 to 20,000 visitors. **Second, use ad platforms as the angle lab.** Ad impressions are plentiful: at a 1% CTR, detecting a 20% CTR difference needs about 85,000 impressions in total, roughly EUR 850 at a hypothetical EUR 10 CPM. CTR is only a screening metric, though. Upworthy's negativity effect and Hartmann's likes-versus-intent gap both show that click winners and buying winners can diverge, so confirm on cost per acquisition with a split-test tool rather than by comparing ads that Meta's delivery optimized unevenly (inference; Meta's delivery behavior was not researched in these notes). Judge paused ads only after their attribution window has closed. **Third, borrow priors** from the large-scale literature instead of testing micro-copy: the rule set below is that prior. **Fourth, apply the headline lesson.** When you do test, make variants genuinely different, run 4 to 6 angles, and expect about half of the winner's observed lift to vanish on a rerun. **Fifth, use email cautiously as a testing ground.** A 30,000-subscriber list at a 2% click rate needs about five sends to power a 10% click-rate test, and clicks do not equal revenue. Email test sample sizes were not researched in the notes beyond this arithmetic.

## What this changes in the earlier report

The earlier report's rule numbers refer to its appendix (rules 1 to 107). "Upgraded" means the evidence label rises or the rule gains field support. "Downgraded" means the label falls. "Nuanced" means the rule is narrowed or conditioned. "Contradicted" means part of the rule should be reversed.

| v1 rule | Earlier claim and label | Change | New position | Why |
|---|---|---|---|---|
| 54, plus "What holds up" table and DTC section | Test left-digit price endings [Strong in grocery, Weak for DTC]; the summary table listed left-digit as **Strong** | **Downgraded** | Strong in grocery field data; Failed replication in a preregistered lab test; Weak for DTC. Do not budget lift. | PLoS ONE 2022 null (N = 266, 80% power for about 5 points). This does not erase the grocery scanner evidence, so "contradicted" overstates it. |
| 59 | Expect field lifts 5 to 10x smaller than lab [Strong] | **Upgraded** with field data | Base rate 8 to 33% wins; median lift across all tests about 0%; copy and buttons about 0% RPV | Kohavi, Georgiev, Berman, Qubit |
| 63, 71, 74, 87 | "Test first-person CTAs", "treat tiers and badges as tests", "test overlay vs none", "test plain text vs designed per account" | **Nuanced** (contradicted for small stores) | Ship a default; test only with traffic for the required sample, otherwise the result is noise | Sample-size table: micro-copy effects of 1 to 5% need 600k+ visitors; underpowered "wins" are often false |
| 75 | Test genuinely different concepts, not cosmetic variants [Moderate / Anecdotal] | **Upgraded** | [Moderate to Strong] for the principle | Upworthy and Chartbeat: wording features explain little; divergent variants produce the spread |
| 52 | Use curiosity by withholding a specific detail; avoid question headlines by default [Weak] | **Nuanced** | Question headlines: Weak, leaning against (three datasets, none positive). Forward reference ("this", "here"): Weak to Moderate test candidate | Kuiken, Banerjee preprint, Chartbeat |
| 28 | Self-referential copy, "you" [Strong in lab, Weak as applied] | **Nuanced** | Self-reference to the reader's situation stays; the word "you" is not a lever (n.s. in Gligoric); "I" or a named third person did better | Gligoric 2023 |
| 46 | Never use clickbait vagueness; it raises perceived manipulation and lowers sharing [Moderate] | **Nuanced** | Negativity and curiosity do raise feed clicks [Strong within Upworthy]; the trust cost is Weak to Moderate and depends on reader goal; judge on CPA, not CTR | Robertson 2023; Banerjee and Urminsky preprint |
| 48 | Default to gain framing [Moderate] | **Nuanced** | Stands for persuasion; separately, negative words raise clicks in news feeds. Do not conflate click negativity with loss framing | Robertson 2023 |
| 55 | Use scarcity only when real [Moderate] | **Upgraded** in field support | Scarcity +2.9%, social proof +2.3%, urgency +1.5% average RPV across experiments: real but small | Qubit via Convert.com |
| 43 | Social-norm claims give small lifts [Moderate] | **Confirmed** | Social proof treatments averaged +2.3% RPV | Qubit |
| 57 | Treat decoy pricing as a test [Weak] | **Nuanced** | Weak, contested; only testable with large traffic | Frederick vs Huber debate |
| 3 | Keep the visual frame simple and familiar [Moderate] | **Nuanced** | Avoid clutter (feature complexity); organized richness (design complexity) helps | Pieters, Wedel and Batra 2010 |
| 9 | Use a face looking at the product or headline [Moderate] | **Nuanced** | Gaze rule stands; faces show no average engagement effect on Instagram or in thumbnails | Li and Xie 2020; 1of10 data |
| 74 | One short overlay line; test overlay vs none [Moderate] | **Nuanced** | Text attention scales with area; "under 20%" is Meta's unproven heuristic [Weak]; keep text short and large | Pieters and Wedel 2004; Meta guidance |
| 61 | Match length to involvement [Moderate] | **Confirmed** | Modern long/short tests point both ways [Weak] | Data36, VWO |
| 66, 65 | Show total cost early [Moderate] | **Upgraded** | Plus: free-shipping thresholds lift sales but can lose money; partitioned prices need reasonable fees | Lewis et al. 2006; Burman and Biswas 2007 |
| 67 | Customer photos and reviewer context [Moderate] | **Upgraded** | Add in-scale and in-use images; 42% of users judge size from images | Baymard |
| 21, 22 | Precise numbers, concrete detail [Moderate / Weak] | **Confirmed** | Hopkins's specificity rule adds no data; precise prices are judged smaller [Moderate] | Thomas et al. 2010 |
| 86 | Front-load subject lines into about 33 characters [Weak] | **Extended** | Name personalization: +20% opens and +31% leads in one randomized study, with a reported null replication; test on clicks | Sahni 2018; Defau and Zauner 2023 |
| 99 | Compute reductions from the 30-day low [Moderate to Strong] | **Upgraded** | Strong as law (new sources agree); penalty amounts conflict between sources; verify | Law-firm and DGCCRF sources |
| "What holds up" table: Schwartz, PAS, AIDA [Anecdotal] | No controlled tests | **Confirmed** | Still no empirical test of awareness levels found | Direct-response notes |
| Earlier body text: Kuiken questions [Weak to Moderate] | | **Confirmed** | Two further datasets agree | Banerjee, Chartbeat |
| 45 | Photos raise perceived truth without evidence [Strong] | **Unchanged** | Still applies to AI images that imply results | Newman et al. (earlier report) |

Nothing in the earlier report is contradicted at the mechanism level. The changes concentrate in three places. Price endings drop from a lever to a test. Test-everything advice becomes test-only-what-your-traffic-can-detect. Headline and visual folk rules (questions, "you", faces, red buttons, UGC) move from "test candidates" to "low-prior test candidates or banned claims".

## Where the evidence remains thin

Every headline result is English news-feed click data from 2013 to 2020. Nothing was measured on Meta ads, landing-page conversion, SEO titles or French copy, and the only email evidence is one randomized study with a disputed replication. Experimentation base rates come from very large programs (Bing, Booking, Airbnb) and self-selected tool users, and no source evaluates testing strategy for small stores, so the "test instead" advice is synthesis. Qubit's revenue figures rest on a secondary quote because the original PDF was not retrieved. The direct-response modern-evidence half is the thinnest part of the report: the search budget ran out before modern specificity experiments, academic re-analyses of mail-order archives or long-copy meta-analyses could be located, and the Ogilvy and Schwab texts were inaccessible. Pricing effect sizes for Krishna, González and Compeau and Grewal were not retrieved, and EU BNPL credit-ad rules, "gratuit" claim rules and the Digital Fairness Act's November 2026 status were not checked. Visual evidence is mostly print eye tracking and organic social engagement. No peer-reviewed test of UGC versus polished ads, lifestyle versus white-background heroes, or face versus no face in Meta or video thumbnails was found, and the AI-image field study is an unreviewed working paper.

## Conclusion

The field evidence moves copywriting from a craft of rules to a craft of **angles under uncertainty**. The large datasets agree that what you say (the appeal, the offer, the proof) varies far more than how you phrase it, and that phrasing rules are individually worth a few percent and often point the wrong way. That actually rehabilitates Caples's real insight, that appeal choice can change results by an order of magnitude, while retiring his and Hopkins's multipliers as evidence. It also explains why the earlier report's mechanism-level advice holds up: clarity, honest proof and repetition are not wording tricks, they are what keeps the angle from being lost.

The second shift is economic. For a store with tens of thousands of monthly visitors, an A/B test of micro-copy spends traffic to buy a false positive about as often as a true one. The rational strategy is to treat the evidence base as the prior and ship its defaults. Spend testing traffic only on changes big enough to see (offers, prices, guarantees, angles), screen angles cheaply where impressions are abundant, and confirm on money, never on clicks or likes.

## Appendix: Condensed rule set, version 2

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
