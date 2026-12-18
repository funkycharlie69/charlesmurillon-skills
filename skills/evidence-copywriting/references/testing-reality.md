# Testing reality for a small store

> Extracted from the research reports (2026-11-09). Full sources with URLs: references/sources/.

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

