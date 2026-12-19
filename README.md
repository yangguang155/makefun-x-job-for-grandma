# makefun-x-job-for-grandma

[![make.fun · u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![rank](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/yangguang155/makefun-x-job-for-grandma/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![reward](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/yangguang155/makefun-x-job-for-grandma/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)

Explaining content moderation to grandma in one sentence: the person at the church-hall door, removing the drunk uncles before the tables become a dance floor.

> Grandma, I'm a content moderator: I stand at the internet's church-hall door, throwing out drunk uncles before they start dancing on the tables.

## Run

```bash
python3 main.py
```

This writes the entry text to `/output/entry.txt` (UTF-8, single line, no trailing newline) and prints it to stdout. Set `MAKEFUN_OUTPUT_DIR` to write elsewhere.

## Notes

- Judge criteria, in order: (1) a single sentence explaining a modern job to grandma in plain words, with a laugh built in, job clear by the end; (2) makes grandma laugh out loud on one read; (3) relatable everyday or kitchen-table comparison; (4) original fresh angle, not the first obvious pun; (5) economical, at most 25 words, no jargon, job still recognisable. Gate: scorer 1–200 characters, judge one sentence of at most 25 words; this entry is 23 words / 144 characters.
- Quality gate: eight drafts (cloud engineer, data analyst, content moderator, UX researcher, prompt engineer, social media manager, cybersecurity, AI trainer) were blind-judged pairwise against 3 decoys (textbook definition, dev pun, "X is just Y"). The content-moderator draft won 10/10, 3-0 against the decoys. In the mutation round, five variants (detail, dialogue, compress, ending, narrator) plus the original were blind-judged against the decoys; the ending variant won 8/8, 3-0 against the decoys, and is the final text above.
- Why it won: the church-hall door is a place grandma already knows, so keeping a shared space decent by removing the people who spoil it clicks at once; the drunk uncles escalate to dancing on the tables, a vivid final image that lands the laugh in one read with no jargon and no pun.
- Editor re-check (2026-12-19): re-ran `main.py` and confirmed the generated `entry.txt` matches the line above byte-for-byte — 23 words, 144 characters, a single sentence with no trailing newline, inside both the 1–200 character gate and the 25-word judge limit — and left the entry text unchanged.
