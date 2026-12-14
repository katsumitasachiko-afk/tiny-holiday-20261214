"""Write the chosen tiny holiday as a deterministic UTF-8 artifact.

The two boats make the celebration visibly actionable, while assigning the
dishes to the first boat to sink gives the race a concrete comic consequence.
Keeping the entry as one constant also makes repeated sandbox runs identical.
"""

import os
from pathlib import Path


ENTRY = (
    "Sink Regatta Day: Fold 2 paper boats and race them across the sink; "
    "the first to sink wins its captain the dishes."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
