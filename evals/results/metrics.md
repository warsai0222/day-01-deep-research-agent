# Day 1 metrics

Generated 2026-12-16 20:59. Agent code: commit 28ad13b. One run per question per agent.

## All 15 questions

| Metric | Baseline | Ours |
|---|---|---|
| Citation coverage (factual sentences with a citation) | 0% (0/303) | 77% (356/465) |
| Citation markers with no source behind them | 0 of 0 | 0 of 623 |
| Listed URLs that match no retrieved page | 0 | 0 |
| Listed URLs cut short from a retrieved one | 2 | 0 |
| Supported-citation rate (every cited factual sentence) | n/a | 79% (281/356) |
| Sources in the report, median (range) | 5 (4 to 5) | 10 (7 to 20) |
| Words, median (range) | 527 (425 to 603) | 905 (731 to 1028) |
| Seconds per report, median (range) | 11.3 (8.4 to 15.3) | 35.4 (26.8 to 180.4) |
| Model cost per report, mean | $0.0012 | $0.0414 |
| Model cost, all runs | $0.018 | $0.620 |
| Web searches per report, mean (not priced) | 1.0 | 6.1 |

## 11 questions never used while developing

| Metric | Baseline | Ours |
|---|---|---|
| Citation coverage (factual sentences with a citation) | 0% (0/209) | 75% (259/347) |
| Citation markers with no source behind them | 0 of 0 | 0 of 455 |
| Listed URLs that match no retrieved page | 0 | 0 |
| Listed URLs cut short from a retrieved one | 2 | 0 |
| Supported-citation rate (every cited factual sentence) | n/a | 78% (202/259) |
| Sources in the report, median (range) | 5 (4 to 5) | 10 (8 to 20) |
| Words, median (range) | 527 (425 to 603) | 905 (731 to 1028) |
| Seconds per report, median (range) | 11.2 (8.8 to 12.7) | 37.8 (28.9 to 49.7) |
| Model cost per report, mean | $0.0012 | $0.0420 |
| Model cost, all runs | $0.013 | $0.462 |
| Web searches per report, mean (not priced) | 1.0 | 6.0 |

## Our agent's own checks

- Passed verification: 8/15
- Runs that needed a sentence repair: 13
- Runs trimmed for length: 0
- Runs with an extra research round: 4
- Reports over the 1,000-word limit (repair can add words after the length check): 2
- Support rate the agent measured on its first drafts (5 sentences each): 68% (51/75)

## Quality and time (need a person)

- Blind rating: pending
- Time to brief: agent 0.6 min (measured median) vs 30 min by hand. The 30 minutes is the author's assumption, not a measurement.

## How to read these

- The baseline writes no inline citations, so its coverage reflects its format. It has no markers to break and no cited sentences to judge.
- Sentences are labelled factual or not by the same Haiku model for both agents. That labeller is not calibrated against hand labels.
- The support judge is that model too. It agreed with 20 hand labels on 19. It also runs inside the agent, so it is not an independent check of our agent's claims.
- A supported sentence matches its snippet. That does not make the source correct.
- Cost is model tokens only. Search credits and the scoring calls ($0.064) are not included.
- Reports without a sources heading: 0.
