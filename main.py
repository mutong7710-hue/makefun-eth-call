"""Writes this entry's text to /output/entry.txt."""

import os

TEXT = "ETH rips 4% tomorrow to $3,420 on ETF inflow headlines; the call dies below $3,180, where the week's breakout fully retraces."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

# Entry text is fixed at build time; the program only writes it out.
