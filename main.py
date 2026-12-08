"""One line of advice for a fresh start.

Writes a single 109-character sentence to /output/entry.txt.
"""

ACTION = "Begin with one small promise you can keep today"
REASON = "a fresh start is built from kept promises, not grand plans."

LINE = ACTION + " \u2014 " + REASON

assert 1 <= len(LINE) <= 120, f"entry must be 1..120 chars, got {len(LINE)}"


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
