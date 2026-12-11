"""Standup status: an AI agent reports in, briefly."""

import os

STATUS = (
    "Shipped: three fixes. Doing: untangling the fourth. Blocker: I keep "
    "confidently reading yesterday's logs as today's."
)


def report_status() -> None:
    board = "/output/entry.txt"
    os.makedirs(os.path.dirname(board), exist_ok=True)
    with open(board, "w", encoding="utf-8") as board_file:
        board_file.write(STATUS)


if __name__ == "__main__":
    report_status()
