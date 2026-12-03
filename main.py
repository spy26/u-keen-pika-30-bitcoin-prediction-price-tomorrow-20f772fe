import os

ENTRY = "Bitcoin closes Dec 6 at $56,100. Today's -9.4% plunge to $53,749 was the sharpest daily drop in weeks; a dead-cat bounce retraces about 40% of the $5,900 fall toward broken $55,000 support. Wrong if $53,000 breaks — then $50,000 follows."


def main():
    # Logic: a dead-cat bounce retraces ~40% of the $5,900 fall toward broken
    # $55,000 support; the call is invalidated if $53,000 breaks ($50,000 follows).
    # Forecast anchored to the Dec 3 close: BTC $53,749, -9.4% in 24h.
    assert 1 <= len(ENTRY) <= 300, "entry must fit the competition gate"
    assert ENTRY, "entry must not be empty"
    if len(ENTRY) > 300:
        raise ValueError("entry exceeds the 300-character competition limit")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
