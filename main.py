"""Entry writer: emits the formula guide to /output/entry.txt."""

import os

ENTRY = """Email Harvester - 200 messy notes to a clean list in 1 paste, saves ~1 hour
1) Paste in B2 (Google Sheets), notes in A2:A:
=LET(e,ARRAYFORMULA(LOWER(IFERROR(REGEXEXTRACT(A2:A,"[\\w.+-]+@[\\w-]+\\.[\\w.]+"),""))),SORT(UNIQUE(FILTER(e,e<>""))))
First email per note, lowercased, blanks/dupes dropped, sorted A-Z; new notes join by themselves.
2) Example, A2:A6 in, B2:B3 out:
A: "Call Ana@Example.com" | "no email, call office" | "backup: ana@example.COM" | "Send to bob+news@shop.co.uk!" | (blank)
B: ana@example.com / bob+news@shop.co.uk
No-address and blank rows vanish; rows 1 and 3 differ only by case, so they collapse to one.
3) When to use: before a mail-merge or CRM cleanup where addresses hide in free-text notes.
4) Error checklist:
- #REF! = something sits below B2; clear the spill area.
- Only the first address per note is taken; split two-address notes.
- A sentence-end dot can sneak in ("a@b.com."); spot-check the tail.
- Apostrophes (o'brien@x.com) get cut short; fix those by hand."""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
