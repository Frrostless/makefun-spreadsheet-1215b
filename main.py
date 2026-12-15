"""Entry writer: emits the formula guide to /output/entry.txt."""

import os

# Four parts: formula, worked example, when-to-use, error checklist.
ENTRY = """Overdue Chase List - 1 paste turns 200 invoices into a call list, saves 1 hour
1) Paste in F2 (Sheets). A=client B=due C=billed D=paid, from row 2:
=LET(f,FILTER(A2:D,(D2:D<C2:C)*(B2:B<TODAY())*(A2:A<>"")),SORT(HSTACK(INDEX(f,,1),INDEX(f,,3)-INDEX(f,,4),TODAY()-INDEX(f,,2)),3,FALSE))
Spills Client | Balance | Days overdue, oldest first; TODAY() re-ages it daily.
2) Example, today = 15 Dec (client, due, billed, paid):
Acme 10Dec 800 300 | Beta 1Dec 1200 0 | Cygni 20Dec 600 0 | Delta 5Dec 450 450
Out: Beta 1200 14 | Acme 500 5
Acme: 800-300=500, 15-10=5 days late. Cygni not due, Delta paid up: absent.
3) When to use: Monday credit control, not eyeballing the ledger.
4) Error checklist:
- Text dates compare wrong; B must hold real dates.
- Blank due date reads as day 0 (~46000 days overdue); fill it in.
- Blank paid reads as 0; right unless a payment was missed off.
- Overpaid rows drop out; track credits separately.
- #N/A = nobody owes you. #REF! = spill blocked; clear right/below F2."""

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
