# Neptunia Localization Project Context

- Initialized on 2026-12-01 for the original Japanese PS3 release of Chou Jigen Game Neptune, BLJM60247. The tooling uses Python 3 and the standard library.
- The reference workflow is OthinusG/grisaia_zh_localization at `9c9cd3578a62af60b6fdff12f6f138d07d386abc`. This project adopts its glossary, TSV workspace, alignment and review checks, granular checklist and modification index.
- The authoritative extraction is the supplied root-level `all_text.json` (`v3_exact_binary_parser`). Its 13,999 records have unique stable IDs. The versioned TSV stores Chinese by ID and the local merged JSON retains all extraction metadata.
- `excluded_non_display.json` accounts for 1,626 debug or control records. The full 01.02 text-pool snapshot contains 7,106 rows, of which 711 delta rows are already included in the main corpus. The snapshot is a reference for later reinsertion analysis.
- The main corpus contains 1,066 empty or whitespace-only Japanese fields. Leave these unchanged and inspect technical-looking EBOOT entries before translating them. EBOOT labels include both CP932 and UTF-8 source encodings.
- The three supplied extraction dumps are tracked byte-for-byte in the public repository at the owner’s direction. The generated `all_text_cn.json` export is also tracked (unignored on 2026-12-02 at the owner’s direction). Binary reinsertion, game font support and runtime validation are later milestones.
- Completed Milestones 1–4 and M5-01 on 2026-12-02: 12,908 translations merged into `tsv/translations.tsv` (1,066 empty source entries skipped; 25 EBOOT technical/SDK/misaligned/garbled entries retained as-is and documented in `neptunia_modification_index.md`). `all_text_cn.json` generated locally for reinsertion.
