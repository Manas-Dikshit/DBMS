# Progress Log

## Completed
- Flat repository structure at the `DBMS/` root: unit-wise study material, PYQs (2022–2025), practice problems, quick revision, `README.md`, `CONTRIBUTING.md`. The old `DBMS-Complete-Question-Bank/` wrapper folder was removed.
- Unit 1–4: README + Long P1/P2 + Short P1/P2, all written with answers and Mermaid/ASCII diagrams.
- All long answers expanded with extra explanation/reasoning where useful.
- PYQs 2022–2025: Short + Long files populated from the paper text supplied by the user, with original numbering/marks. Items whose original diagram or schedule was not legible are flagged in the files rather than invented.
- Root `README.md` navigation and checklists updated to match the files on disk.
- Temporary helper scripts and empty placeholder folders (`Solutions/`, `diagrams/`) removed; answers and diagrams live inline in the Markdown files.

## Selective question coverage (prompt list)
| Section | Unit 1 | Unit 2 | Unit 3 | Unit 4 |
|---|---|---|---|---|
| Long P1 | 5/5 | 5/5 | 7/7 | 5/5 |
| Long P2 | 5/5 | 5/5 | 5/5 | 5/5 |
| Short P1 | 10/10 | 10/10 | 16/16 | 10/10 |
| Short P2 | 6/6 | 5/5 | 4/4 | 7/7 |

Notes:
- Unit 2 Long P2 originally contained 3 questions while the checklist expected 5. Two standard Unit 2 Priority-2 questions (semi/left-outer join and relational integrity constraints) were added so the file matches the documented count.
- Unit 3 gained two Priority-1 long questions (ISAM/indexing types; B/B+ trees and hashing) and six Priority-1 short questions because indexing is part of Unit 3. The original five-plus-ten questions remain unchanged.

## PYQ coverage
| Year | Short | Long | Notes |
|---|---|---|---|
| 2022 | Done | Done | Q2(b) ER diagram and faint schedule/numeric items need a visual check against the scan |
| 2023 | Done | Done | Q6(b)/Q7(b) numeric and schedule details flagged for verification |
| 2024 | Done | Done | Q6(b) operations faint in the scan; flagged |
| 2025 | Done | Done | Q4(a.3) join expression reconstructed; verify notation if needed |

## Source note
`DBMS PYQs.pdf` in the source folder is scanned with no text layer, so its contents were not auto-extracted. PYQ files were transcribed from the paper text provided by the user. Nothing was invented for unreadable items; those places are marked `[Unclear in original PDF]` or `Refer to original scan`.
