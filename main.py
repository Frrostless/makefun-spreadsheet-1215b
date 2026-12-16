"""Entry writer: emits the formula guide to /output/entry.txt."""

import os

# Four parts: formula, worked example, when-to-use, error checklist.
# Orthogonal revision: bank reconciliation replaces the overdue-invoice chase.
ENTRY = """Bank Lines With No Invoice - 1 paste reconciles 500 bank lines in seconds, saves an hour every month-end
1) Paste in F2 (Sheets). A=bank ref B=bank amount, D=invoice refs, from row 2:
=FILTER(A2:B,(A2:A<>"")*ISNA(MATCH(A2:A,D2:D,0)))
Spills every bank line whose ref matches no invoice: fees, duplicates, mystery payments, in bank order.
2) Example bank: INV-1 800 | FEE 15 | INV-2 450 | INV-9 300 | FEE 15. Invoices D: INV-1, INV-2
Out: FEE 15 | INV-9 300 | FEE 15. Matched lines vanish; 330 of unexplained money needs chasing.
3) When to use: month-end reconciliation instead of ticking 500 lines off by eye.
4) Error checklist:
- Ref 00123 stored as number 123 will not match text "00123"; format both as text.
- Trailing spaces break matches; wrap refs in TRIM when importing.
- Two bank lines can match one invoice; run a duplicate check too.
- #N/A = fully reconciled. #REF! = spill blocked; clear below F2."""

# Harness contract: the judged text lands at /output/entry.txt.
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write ENTRY verbatim; fall back to a local file off-harness."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = OUTPUT_PATH
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
