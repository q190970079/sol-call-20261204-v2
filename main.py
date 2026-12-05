"""SOL Tomorrow: The Sharpest Call Wins — make.fun entry (v2).

Writes one SOL/USD forecast for 14:00 UTC on 5 December 2026 to
/output/entry.txt. Overnight SOL flushed to $52.00 and broke the
$60 year floor; with forced selling spent and thin Saturday
books, price pins at the midpoint of that new range.
"""

from pathlib import Path

TEXT = (
    "$56.00 at 14:00 UTC on 5 Dec 2026 — (52.00+60.00)/2, "
    "midpoint of the liquidation flush low and the broken $60 "
    "year floor, now overhead; spot $57.59 after the flush cut "
    "open interest by a fifth, forced selling spent and thin "
    "Saturday books pin SOL mid-range. Under $52.00, the slide "
    "reopens."
)


def main() -> None:
    # Gate self-check: UTF-8 text of 1-300 characters, not only
    # whitespace, one line, exactly two sentences, target time
    # named, exact midpoint arithmetic, driver and invalidation
    # present, and the call inside the flush range it anchors on.
    assert 1 <= len(TEXT) <= 300
    assert TEXT.strip() and "\n" not in TEXT and "\r" not in TEXT
    assert TEXT.count(". ") == 1 and TEXT.endswith(".")
    assert "14:00 UTC on 5 Dec 2026" in TEXT
    assert (5200 + 6000) // 2 == 5600 and "$56.00" in TEXT
    assert "(52.00+60.00)/2" in TEXT
    assert "open interest by a fifth" in TEXT
    assert "Under $52.00, the slide reopens." in TEXT
    assert 5200 < 5600 < 5759 < 6000
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
