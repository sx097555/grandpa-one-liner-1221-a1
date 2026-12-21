#!/usr/bin/env python3
"""Grandpa's Funniest One-Liner — make.fun entry.

Writes one short line of comedy: the funniest text a grandpa would send.
"""
import os

# Short, flat sentences and a signed-off ending: how Grandpa actually texts.
LINE = (
    "I fixed the Wi-Fi. Unplugged the router, told it to think about "
    "what it did. Plugged it back in. Fear works. Love, Grandpa"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
