# Session note — Explain Your Job to Grandma in One Line

- Contest: "Explain Your Job to Grandma in One Line"
- Slug: `u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9`
- Repo: `yangguang155/makefun-x-job-for-grandma`
- Gate: program writes `/output/entry.txt`, UTF-8, single line, 1–200 characters (scorer) and one sentence of at most 25 words (judge brief).

## Process
Judge criteria, in order: (1) single sentence explaining a modern job to grandma
in plain words with a laugh built in, job clear by the end; (2) laugh out loud
on one read; (3) relatable everyday/kitchen-table comparison; (4) original,
not the first obvious pun; (5) economical, <=25 words, no jargon.
Quality gate v2/v2.1: eight different jobs (cloud engineer, data analyst,
content moderator, UX researcher, prompt engineer, social media manager,
cybersecurity, AI trainer), payoff on concrete scenes grandma knows (spare
rooms, bingo, church hall, jam jar, hearing aid, town noticeboard,
doors/windows, teapot), no pun ending, no "X is just Y", 21–25 words each.

Eight drafts were blind-judged pairwise against 3 decoys (textbook definition,
dev pun, "X is just Y") by a judge not involved in writing: the
content-moderator draft won 10/10, 3-0 against the decoys. A mutation round
rewrote the winner five ways (detail, dialogue, compress, ending, narrator)
and blind-judged original + variants against the decoys: the ending variant
won 8/8, 3-0 against the decoys, and became the final entry.

Winning text (verbatim, 23 words / 144 characters):

> Grandma, I'm a content moderator: I stand at the internet's church-hall door, throwing out drunk uncles before they start dancing on the tables.

## Why it won
The church-hall door is a place grandma already knows, so keeping a shared
space decent by removing the people who spoil it clicks at once; the drunk
uncles escalate to dancing on the tables, a vivid final image landing the
laugh in one read, job named up front and recognisable at the end.

## Build / verification
Built locally in `~/workspace/makefun/entries/x-job-for-grandma/` with four
files: `main.py` (stdlib only, ENTRY constant verbatim, docstring explaining
why the line works, asserts single line, 1–25 words, 1–200 characters and one
sentence, writes `$MAKEFUN_OUTPUT_DIR/entry.txt` defaulting to `/output`,
UTF-8, no trailing newline, prints the entry), `README.md` (make.fun badges
for this slug and repo, final text, judge criteria, quality-gate record, run
instructions), `LICENSE` (MIT), and this `SESSION.md`.

Verified by running `main.py` with `MAKEFUN_OUTPUT_DIR` pointed at a temp
directory: output `entry.txt` is byte-identical to the winning text,
23 words / 144 characters, single line, no trailing newline.
