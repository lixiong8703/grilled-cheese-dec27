import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from line import LINE


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    assert "\t" not in LINE and "  " not in LINE
    assert "\r" not in LINE
    for token in ("thick sourdough",
                  "40g Gruyere",
                  "5g finely grated parmesan",
                  "frico crust crackles"):
        assert token in LINE, token
    assert LINE[0].isupper() and LINE.endswith(".") and LINE.count(".") == 1
    # Entry-specific structure: both cheeses, timed cook, ordered steps.
    assert len(LINE) == 188 and len(LINE.split()) == 33
    assert LINE.count(",") == 4 and "40g grated cheddar" in LINE
    assert LINE.startswith("Mayo thick sourdough")
    assert LINE.endswith("rest 1min.") and "low 4min a side" in LINE
    assert LINE.index("40g grated cheddar") < LINE.index("40g Gruyere")
    assert LINE.index("frico crust crackles") < LINE.index("rest 1min")
    assert LINE.count("+") == 1 and sum(ch.isdigit() for ch in LINE) == 7
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
