"""Write one funny, realistic 2030 prediction to /output/entry.txt.

The line escalates through three things Grandma Rosa's hearing aids
will plausibly do by 2030, then lands on the one thing no upgrade
will fix: selective hearing about the dishes.
"""

from pathlib import Path

LINE = (
    "By 2030, Grandma Rosa's hearing aids will translate 40 languages, "
    "read texts aloud and find her keys; she'll still pretend not to "
    "hear 'wash the dishes.'"
)


def main() -> None:
    # Gate guard: the scorer accepts 1-160 characters of UTF-8 text.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    assert "\n" not in LINE, "prediction must stay on one line"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
