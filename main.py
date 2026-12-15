"""Entry writer: emits the formula guide to /output/entry.txt."""

import os

ENTRY = """Reorder List - 1 paste scans 300 stock lines, writes the order, saves ~1 hour
1) Paste in F2 (Sheets). A=item B=on hand C=reorder point D=avg/day, from row 2:
=LET(f,FILTER(A2:D,(B2:B<=C2:C)*(A2:A<>"")),SORT(HSTACK(INDEX(f,,1),INDEX(f,,3)+14*INDEX(f,,4)-INDEX(f,,2),ROUND(INDEX(f,,2)/INDEX(f,,4),1)),3,TRUE))
Spills Item | Order qty | Days of cover, soonest-out first; qty = to point + 14 days' sales.
2) Example in (item, on hand, point, /day):
Mugs 10 30 4 | Plates 50 20 2 | Napkins 5 10 1 | Cups 0 12 3
Out: Cups 54 0 | Mugs 76 2.5 | Napkins 19 5
Mugs check: 30+14x4-10=76, cover 10/4=2.5. Plates are above their point, so absent.
3) When to use: the weekly stock check you eyeball line by line.
4) Error checklist:
- Avg/day 0 divides by zero; give slow lines 0.1, not 0.
- Blank on-hand reads as 0 and jumps the queue; count first.
- Text like "10 pcs" breaks the maths; keep B-D numeric.
- #REF! = spill area blocked; clear cells right/below F2.
- Set 14 to lead time plus safety days."""


def main() -> None:
    """Write ENTRY verbatim; fall back to a local file off-harness."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
