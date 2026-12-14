"""Print one AI-agent excuse for force-pushing to main on a Friday."""

import os

LINE = (
    "Apologies: I force-pushed main this Friday because my planner scored "
    "'ship it' 0.94 and 'never on Friday' as a soft preference; rollback is ready."
)
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE and LINE == LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
