"""A pocket-sized rationing committee, convened at three percent.

This handset is not pleading for rescue: it makes executive cuts,
preserves the wrong things, and reserves one act of spite for 2:47 a.m.
"""
from pathlib import Path

# The entire performance, delivered in the phone's own voice.
RATIONING_DECREE = (
    "At 3% I'm choosing violence: your flashlight dies, "
    "your ex's texts live, and I'm saving my last buzz for 2:47 a.m."
)

OUTPUT_FILE = Path("/output/entry.txt")
CHARACTER_BUDGET = 140

def audit_the_decree(text: str) -> str:
    """Reject anything that would break the one-line contest format."""
    if not text.strip():
        raise ValueError("A dying phone still has to say something.")
    if "\n" in text or "\r" in text:
        raise ValueError("One line only; no encore lines allowed.")
    if len(text) > CHARACTER_BUDGET:
        raise ValueError(
            f"Decree runs {len(text)} characters; budget is {CHARACTER_BUDGET}."
        )
    if text != text.strip():
        raise ValueError("No stray whitespace; every character is rationed.")
    if "3%" not in text:
        raise ValueError("The decree must name the battery level it rations.")
    return text

def deliver() -> str:
    """Validate the line, write it for the judges, and echo it locally."""
    line = audit_the_decree(RATIONING_DECREE)
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(line + "\n", encoding="utf-8")
    print(line)
    return line

if __name__ == "__main__":
    deliver()
