# SnowPro Core Practice Exam

A single-file, offline web app that simulates the Snowflake SnowPro Core (COF-C03) exam.
100 original practice questions, 4 options each, one correct answer. After each answer you see
immediately whether it was correct; wrong answers point to the Snowflake documentation to read.

These are not official exam questions. The score is only a rough guide.

## Open the app

No build step or server needed. Download or clone the repo and open `index.html` in any modern browser.

```
git clone https://github.com/MendivilR/snowpro-core-practice-exam.git
cd snowpro-core-practice-exam
open index.html        # macOS; use xdg-open on Linux or `start` on Windows
```

## Question bank

The questions live in `questions.json` and are also embedded inside `index.html` (the app reads
the embedded copy, so it works from `file://`). `questions.json` is the readable source of truth.

Structure:

- `exam`: exam title
- `domains`: map of domain number to name
- `questions[]`: each has `id`, `domain`, `domainName`, `question`, `correct`, `wrong` (3 distractors),
  `explanation` and `docs` (link to the relevant Snowflake documentation)

| Domain | Name | Questions |
|---|---|---|
| 1 | Snowflake AI Data Cloud Features & Architecture | 31 |
| 2 | Account Management & Data Governance | 20 |
| 3 | Data Loading, Unloading & Connectivity | 18 |
| 4 | Performance Optimization, Querying & Transformation | 21 |
| 5 | Data Collaboration | 10 |

## Editing questions

Edit `questions.json`, then paste the updated JSON over the embedded `DATA` object in `index.html`
so the app stays in sync.
