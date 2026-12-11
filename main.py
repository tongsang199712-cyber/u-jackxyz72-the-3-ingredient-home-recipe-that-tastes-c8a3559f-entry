"""The 3-Ingredient Home Recipe That Tastes Expensive: one line, at most 160 characters.

Drafting notes: three cheap ingredients only, so the trick carries the
dish — brown butter and crisped sage do the expensive work, lemon at
the end keeps it bright instead of heavy.
"""

import os

LINE = 'Crisp gnocchi in brown butter with sage and a squeeze of lemon: boil, sear undisturbed till golden, butter foams nutty, sage crackles, lemon wakes it up.'


def write_entry() -> None:
    assert 1 <= len(LINE) <= 160, "the line must fit the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    write_entry()
    print(LINE)
