# Candidates (five different premises; strongest chosen as ENTRY):
# 1. Numbers + landscape + food + greeting: "Indonesia is 17,000 islands across three time zones, where volcanoes watch over rice terraces, rendang simmers for hours, and 'have you eaten yet?' counts as hello."
# 2. Grandmother's table: "Come to Indonesia, where 17,000 islands share three time zones, volcanoes guard the rice fields, and every meal ends with someone's grandmother asking if you've eaten enough."
# 3. Postcard contrast: "Indonesia: 17,000 islands, three time zones, a volcano in every postcard, and hospitality so serious that 'have you eaten?' is basically hello."
# 4. Morning scene: "In Indonesia you can watch sunrise over a volcano, eat nasi padang with your hands by noon, and be adopted by somebody's family before dinner."
# 5. Archipelago scale: "The world's largest archipelago country is not one trip but 17,000 small ones, stitched together by ferries, sambal, and people who feed strangers first and ask questions later."
#
# Chosen: #1 - concrete numbers up front, then volcanoes, rice terraces and
# rendang as the picture, ending on the human detail that "have you eaten
# yet?" is a greeting. Repeatable, not tourism-board copy.

import os
from pathlib import Path

ENTRY = "Indonesia is 17,000 islands across three time zones, where volcanoes watch over rice terraces, rendang simmers for hours, and 'have you eaten yet?' counts as hello."

assert len(ENTRY) <= 280, f"entry too long: {len(ENTRY)} chars"
assert ENTRY == ENTRY.strip() and "\n" not in ENTRY, "entry must be one clean line"


def main() -> None:
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.txt"
        out_path.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        out_dir = Path("./output")
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.txt"
        out_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(out_path, 0o644)
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
