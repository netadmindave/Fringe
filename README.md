# Fringe

An ad-free, offline, gamified learning app for Android. Learning content comes from **module files** (plain JSON) that you import. No modules are bundled with the app.

- XP, levels, a daily goal, streaks, badges, and a combo multiplier
- Spaced repetition (boxes 1→6, with intervals of 1/2/4/8/16/32 days) and a global **Review** queue
- Mastery stars for each unit, and **boss battles** (3 hearts, unlocked once you finish the unit's lessons)
- **Committee mode**: timed oral-exam questions with model answers, key-point checklists, likely follow-ups, and self-grading
- LaTeX rendering (KaTeX, bundled for offline use) and built-in interactive widgets: `comb`, `aom`, `mzi`, `iq`
- Import modules from the file picker, by pasting JSON, or with "Open with Fringe" from a file manager. You can export and restore your progress.

## Modules
`modules/optics-heterodyne-bench.fringe.json` is the optics module for the dn/dT bench. It has 15 units, 25 lessons, and 200 questions. Its source is in `modules/source/`; run `python3 build_module.py` to rebuild it.

The module format is documented in the app under Settings → Module format.

## Build
GitHub Actions builds a signed APK on every push to `main`. Each build is published as a release, with the module files attached.

To build locally, run `cd web && npm ci && python3 build.py`, then `gradle assembleRelease`.

Signing uses the `SIGNING_KEYSTORE_B64` and `SIGNING_PASSWORD` repository secrets (key alias `fringe`). The key is never stored in git.
