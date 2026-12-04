"""Bitcoin Price Call: One Number, One Case.

Writes one BTC/USD price forecast for 21:00 WIB, 5 December 2026
(251 characters) to entry.txt. Bare stdlib only. Reads
MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR with /input and /output
as fallbacks.
"""

import os

ENTRY = "$52,634 at 21:00 WIB, 5 Dec. BTC flushed -12% on US quantum-encryption warnings to a $50,923 24h low ($2.64B liquidated); panic legs exhaust fast, so a half-retrace toward the $54,345 daily pivot lands at $52,634. A close below $50,923 kills the call."



def main():
    # Input dir is unused by this entry; read it for parity with the harness.
    _input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
