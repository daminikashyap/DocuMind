from pathlib import Path
import pymupdf

manual = pymupdf.open("data_large/postgres.pdf")
toc = manual.get_toc()  # the contents page

wanted = {"Explicit Locking": "locking",
          "Routine Vacuuming": "vacuum",
          "SQL Dump": "backup"}

for i, (level, title, start) in enumerate(toc):
    for heading, name in wanted.items():
        if title.endswith(heading):
            end = next((p for l, t, p in toc[i + 1:] if l <= level), manual.page_count)
            end = min(end, start + 11)  # at most 12 pages
            part = pymupdf.open()
            part.insert_pdf(manual, from_page=start - 1, to_page=end - 1)
            part.save(f"data/postgres_{name}_from_page_{start}.pdf")
            print("Saved", name, "-", part.page_count, "pages")

# keep the manual's copyright notice with the copied pages
for page in list(manual)[:40]:
    if "Permission to use" in page.get_text():
        Path("data/POSTGRES_NOTICE.txt").write_text(page.get_text(), encoding="utf-8")
        print("Saved the notice")
        break