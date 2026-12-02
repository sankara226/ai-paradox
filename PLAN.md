# Plan

## Thesis

People use and promote AI, then judge AI-made work more harshly. Two reactions stack on top of each other:

1. **Trigger**: the label "made by AI" lowers value on its own, even when the content is identical.
2. **Fatigue**: people are tired of real low-effort AI content ("slop").

They meet in a third effect: people try to spot AI, mostly fail, and accuse or praise the wrong things. The rule people actually follow: *AI is fine when it's mine, when it's hidden, and when it's good.*

## Essay outline and where each result goes

| Section | Argument | Own survey evidence | Outside sources |
|---|---|---|---|
| 1. The scene | One "AI" reply flips the reaction | | |
| 2. Everybody uses it | Massive use, majority worry | A1 use frequency, A3 excited vs worried (chart 1) | Pew 2025 |
| 3. The trigger | Label alone lowers ratings | Block B: quality, effort and share by label (chart 2) | Raj, Berg & Seamans; Schilke & Reimann; Kruger 2004 |
| 4. The fatigue | Slop is real and people are tired | A5 tired of AI content | Merriam-Webster 2025 |
| 5. The collision | People can't tell, so they guess wrong | Block C accuracy vs confidence (chart 3), A8 suspected someone | Pew: 53% not confident |
| 6. Mine vs theirs | Double standard | A6 vs A7 self/other gap (chart 4) | |
| 7. Brands | Pressure to hide AI | | Schilke & Reimann investors -18% |
| 8. Where it goes | Human-made premium, invisible AI, effort over tool | | |
| Method | How the survey works, limits | n, split by language, dates | |
| Note | How the essay was made | | |

## Survey design

- Blocks A (attitudes), B (labeled ratings), C (spot the AI), D (profile). About 5 minutes.
- Block B: each respondent sees the same 4 pieces. Each piece gets a random label, "made by a person" or "made with AI", balanced at 2 and 2. Only the label changes, so any rating gap comes from the label.
- Debrief at the end tells people the labels were random.
- French link for distribution, French/English switch on the repo link. One dataset with a `lang` column.

## Pipeline

```
docs/index.html (GitHub Pages) -> Google Apps Script -> Google Sheet (public CSV, anonymous)
GitHub Action daily: analysis/analysis.py -> figures/*.png, data/results.json, README numbers, paper/ai-paradox.pdf
```

## Honesty rules

- No survey number appears before real data exists. Below n = 30 the README shows "collecting data".
- If results go against the thesis, the essay says so.
- Numbers update automatically, interpretation is rewritten by hand.
