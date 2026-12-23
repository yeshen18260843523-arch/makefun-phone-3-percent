"""Last words from a handset clinging to its final percent.

Battery telemetry drives the joke: the phone knows exactly how
little charge remains and is already planning its exit.
"""

import os

REMAINING_PERCENT = 3
CHARACTER_BUDGET = 140


class DyingPhone:
    """A phone composing its farewell text at three percent."""

    def __init__(self, percent: int) -> None:
        self.percent = percent

    def final_message(self) -> str:
        return (
            f"I'm at {self.percent}%, so if you need anything, text "
            "fast — I'm about to fake my own death and blame the charger."
        )


def save(message: str) -> None:
    if len(message) > CHARACTER_BUDGET:
        raise ValueError("farewell exceeds the character budget")
    if message.count("\n") or message != message.strip():
        raise ValueError("farewell must be a single clean line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(message + "\n")
    print(message)


if __name__ == "__main__":
    save(DyingPhone(REMAINING_PERCENT).final_message())
