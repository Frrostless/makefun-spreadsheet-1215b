"""Entry writer: emits the formula guide to /output/entry.txt."""

import os

# Four parts: formula, worked example, when-to-use, error checklist.
ENTRY = """Payroll Totals - 1 paste totals 200 timesheet lines, saves ~1 hour per payday
1) Paste in D2 (Sheets). A=name B=hours that shift, one row per shift:
=LET(n,SORT(UNIQUE(FILTER(A2:A,A2:A<>""))),t,MAP(n,LAMBDA(x,SUMIF(A2:A,x,B2:B))),HSTACK(n,t,MAP(t,LAMBDA(h,MAX(0,h-40))),MAP(t,LAMBDA(h,IF(h>40,"OT","")))))
Spills Name | Total | OT hours | OT flag, A-Z; new rows re-total everyone.
2) Example lines (name: shift hours):
Ana: 9, 9.5, 8, 9, 8.5 | Ben: 8, 8, 8, 8, 8 | Cid: 7.5, 7.5, 8
Out: Ana 44 4 OT | Ben 40 0 | Cid 23 0
Ana: 9+9.5+8+9+8.5=44, so 4 OT. Ben is exactly 40: no flag, test is >40.
3) When to use: payday, roster kept as one row per shift.
4) Error checklist:
- A typo ("Anna") splits one person into two rows; SUMIF ignores case, not spelling.
- Text hours ("8h") are silently skipped; keep B numeric.
- Blank hours count as 0 and hide a missed shift; scan blanks first.
- Change both 40s together for a different OT threshold.
- #REF! = spill blocked; clear right/below D2."""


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
