# Neptunia Localization Project Guidelines

Read README.md, MEMORY.md and neptunia_localization_project_plan.md before working. This project targets the original Japanese PS3 release (BLJM60247), including the extracted 01.01 and 01.02 changes and DLC labels.

## Translation and review

- Translate from Japanese into natural Simplified Chinese. Read the surrounding scene and confirm the speaker, relationships, intent, negation, agency and register before polishing a line.
- Distinguish the four goddesses, their transformed personas and the supporting cast through consistent character voices. Preserve timing, teasing, parody, game-industry references and deliberate shifts of tone. Record supported name and term decisions in `analysis/neptunia_glossary.json`; keep uncertain readings marked for review.
- Keep menus, battle prompts and equipment descriptions concise and consistent. Check numbers, effects, targets and conditions against the source. Mark uncertain visibility or binary behavior for review.
- Manually review machine-translation artifacts, omissions, hallucinations, false friends and unintended Japanese residue. Use the scanner to prioritize review.
- Add translated records to the versioned TSV and edit only their Chinese fields. Use stable IDs, preserve source order, and retain control tokens, placeholders, literal escaped newlines, actual line breaks and any established speaker or segmentation markers. Preserve original metadata and offsets in exports.
- Keep the supplied source dumps byte-for-byte intact. Store generated full-corpus exports locally. Keep TSV files under `tsv/` and scratch work under `tmp/`.

## Delivery

- Work from the project plan. Keep each translation task at 1,000 source records or fewer and keep individual scenes together where possible.
- Run `python3 scripts/verify_alignment.py` and `python3 scripts/scan_issues.py`, then review the task in source context. Document deliberate source retention by stable ID in the modification index.
- After a task passes review, check it off and update the modification index in the same commit as the TSV changes. Push each completed task to `main` when the requested work authorizes publishing. Stop at the requested milestone boundary.
- Record lasting decisions in MEMORY.md. Use Python's standard library for repository tooling.
