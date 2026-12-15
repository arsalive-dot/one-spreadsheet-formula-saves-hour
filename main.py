import os

ENTRY = """Google Sheets: the unpaid-customer chase list in one paste

Formula (in D2; it spills down itself):
=SORT(UNIQUE(FILTER(A2:A1001,(B2:B1001="Unpaid")*(A2:A1001<>""))))

Example
A Customer | B Status
Maya       | Paid
Leo        | Unpaid
Maya       | Unpaid
Leo        | Unpaid
Ana        | Unpaid
(blank)    | Unpaid
Result D2:D4: Ana / Leo / Maya (one per row, A-Z, duplicates gone)

When to use: weekly on up to 1,000 invoice rows, instead of filtering, copying names to a new tab, deleting duplicates by eye and sorting before chasing payment.

Error checklist
- #N/A: no row says Unpaid, or B has "Unpaid " (trailing space); fix it, or wrap in IFNA( ... ,"None").
- #REF!: something below D2 blocks the spill; clear D3:D1001.
- Missing name: A and B must cover the same rows (both 2:1001); a shorter B silently drops customers.
- Blank result row: the A2:A1001<>"" test was removed; restore it.
- "Leo" and "Leo " count as two names; trim source names first.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.replace(tmp, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
