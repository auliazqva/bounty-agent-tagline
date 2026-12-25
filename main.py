"""One-line pitch for the bounty-winning agent.

Workshop notes (scored against the judge brief: on-pitch, wit,
instant clarity, economy, memorability):

Draft 1: the sleep angle. Clear and repeatable, but "while you
sleep" is a stock slogan and the line never says where the
bounties live, so it could pitch any automation tool.

Draft 2: "bounty hunter" is the twist the brief asks for — it
reframes the agent as a tracker, not a tool — and make.fun is
named, so the pitch cannot be mistaken. Weak spot: "meet" is
filler and "never sleeps" still leans on draft 1.

Final: "with a compiler" swaps the stock sleep claim for the
agent's actual weapon, and "until they surrender" lands the win
as the punchline instead of stating it flatly. One pass still
gives the whole pitch — agent, make.fun, prizes, code — and the
hunter/compiler pairing is the part a reader repeats.
"""

import os

LINE = (
    "A bounty hunter with a compiler: my agent tracks make.fun "
    "prizes and ships code until they surrender."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"char count {len(LINE)} outside gate"
    assert LINE.strip(), "line must not be blank"

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{LINE} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
