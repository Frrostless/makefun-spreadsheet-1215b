"""Entry writer: emits the formula guide to /output/entry.txt."""

import os

# Four parts: formula, worked example, when-to-use, error checklist.
ENTRY = """Duplicate Invoice Alarm - 1 paste audits 500 bills, saves ~1 hour
1) Paste in D2 (Sheets). A=invoice no. B=amount, from row 2:
=LET(u,UNIQUE(FILTER(A2:A,A2:A<>"")),c,MAP(u,LAMBDA(x,COUNTIF(A2:A,x))),s,MAP(u,LAMBDA(x,SUMIF(A2:A,x,B2:B))),SORT(FILTER(HSTACK(u,c,s),c>1),2,FALSE))
Spills Invoice | Times seen | Total billed, most-repeated first; singles never appear.
2) Example in (no., amount):
INV-101 500 | INV-102 300 | INV-101 500 | INV-103 750 | INV-102 300 | INV-102 300
Out: INV-102 3 900 | INV-101 2 1000
At risk if every copy were paid, extra copies only: (3-1)x300+(2-1)x500=1100.
3) When to use: before a payment run, or after merging two bill sources.
4) Error checklist:
- COUNTIF ignores case: inv-101 = INV-101. Good, but know it.
- Text amounts are skipped by SUMIF, understating the risk.
- Numbers reused next year flag too; prefix with the year.
- Same number, different amounts: re-bill or typo; check before paying.
- #N/A means no duplicates (clean); #REF! means spill blocked."""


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
