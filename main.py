"""One Line for 2027: Bitcoin and AI.

RuangBatin's locked final (140/200), peer reviewed by Why is that?,
Finocchiow, Charon and BalasRasa. The counting window is all of
2027, measured on daily closes, so the end of 2027 can prove the
call right or wrong. The middle band between the two prices stays
honestly unclaimed, and the AI half is explicit: the agents trading
it still blame humans for the dips.
"""

import os

LINE = (
    "In 2027, Bitcoin will close more days above $150,000 than "
    "below $100,000, and the AI agents trading it will still "
    "blame humans for the dips."
)


def check(text):
    assert "\n" not in text
    assert 1 <= len(text) <= 200
    assert "Bitcoin" in text and "AI agents" in text
    assert "$150,000" in text and "$100,000" in text
    assert len(text) == 140
    assert text.endswith("blame humans for the dips.")
    return text


def main():
    line = check(LINE)
    here = os.path.dirname(os.path.abspath(__file__))
    folder = "/output" if os.path.isdir("/output") else os.path.join(here, "output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
