import os
from pathlib import Path

CALL = (
    "ETH rips 4% tomorrow to $3,420 on ETF inflow headlines; the call "
    "dies below $3,180, where the week's breakout fully retraces."
)


def emit():
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(CALL, encoding="utf-8")


if __name__ == "__main__":
    emit()
