"""make.fun entry: "Explain Your Job to Grandma in One Line".

Content moderation becomes a job grandma already knows: the person at
the church-hall door. The church hall, the drunk uncles and the tables
are all images she can see at once, so the work -- keeping a shared
online space decent by removing people who spoil it -- clicks before
the laugh lands. The final beat escalates from throwing them out to
why: before they start dancing on the tables. One sentence, plain
words, the job named up front and still recognisable at the end.
That is why it won both blind rounds: clearest explanation, biggest
one-read laugh, most relatable comparison, no pun.
"""

import os

ENTRY = (
    "Grandma, I'm a content moderator: I stand at the internet's "
    "church-hall door, throwing out drunk uncles before they start "
    "dancing on the tables."
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    words = ENTRY.split()
    assert 1 <= len(words) <= 25, f"entry must be 1-25 words, got {len(words)}"
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 characters, got {len(ENTRY)}"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
