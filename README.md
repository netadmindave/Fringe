# Fringe

An ad-free, offline, gamified learning app for Android. Learning content comes from **module files** (plain JSON) that you import. No modules are bundled with the app.

- XP, levels, a daily goal, streaks, badges, and a combo multiplier
- Spaced repetition (boxes 1→6, with intervals of 1/2/4/8/16/32 days) and a global **Review** queue
- Questions answered correctly 3 times in a row (no hint) are marked **known** and skipped from then on; reset per unit or in Settings
- Mastery stars for each unit, and **boss battles** (3 hearts, unlocked once you finish the unit's lessons)
- Separate **Concepts** and **Math** drills, hints, and a worked solution after every answer
- A built-in scientific calculator: EE, √, x², ^, 10ˣ, log, ln, eˣ, sin/cos/tan and their inverses (DEG/RAD), Ans, and physical constants (c, h, ħ, q, mₑ, ε₀, μ₀, k_B, N_A, amu)
- LaTeX rendering (KaTeX, bundled for offline use) and built-in interactive widgets: `comb`, `aom`, `mzi`, `iq`
- Import modules from the file picker, by pasting JSON, or with "Open with Fringe" from a file manager. You can export and restore your progress.

## Modules
`modules/optics-heterodyne-bench.fringe.json` is the optics module for the dn/dT bench. It has 15 units, 25 lessons, and 200 questions. Its source is in `modules/source/`; run `python3 build_module.py` to rebuild it.

`modules/creol-qual-review.fringe.json` is the CREOL qual review module. It has 38 units with 900 multiple-choice concept questions (each with a corrected explanation) and 161 calculation problems that you can solve with the in-app calculator. Its source is in `modules/qual-source/`; run `python3 build_qual.py` to rebuild it.

Three bench-equipment modules: `bench-instruments` (HP 8563E spectrum analyzer and Rigol MHO5104 scope: units, sampling, settings and limits), `bench-comb-laser` (Vescent FFC-100, SLICE-FPGA, SLICE-OPL, HP 8168D) and `bench-components` (polarization paddles, Brimrose and AeroDIODE AOMs, InGaAs detectors). Their source is in `modules/bench-source/`; run `python3 build_bench.py` to rebuild them.

`modules/index-materials.fringe.json` covers refractive index and optical materials for candidacy prep: 16 units from the complex index and Lorentz/Drude models through glass science, dn/dT, index measurement and absolute index/thickness metrology at 1550 nm, plus every index/materials question from the qual module (tagged `qual`). Its source is in `modules/materials-source/`; run `python3 build_materials.py` to rebuild it.

`modules/metrology-errors.fringe.json` covers errors, uncertainty and error budgets (GUM Type A/B, distributions, propagation and correlation, Monte Carlo, expanded uncertainty, budget allocation, Allan deviation, fits, systematics, interferometer error sources, traceability). Source: `modules/metrology-source/`; run `python3 build_metrology.py`.

**Reading & focus (build 20+):** Settings → Reading & focus offers OpenDyslexic, Atkinson Hyperlegible and Lexend fonts (SIL OFL, bundled offline; licenses in `web/fonts/`), text size, line and letter spacing, a Focus mode that shows one lesson section at a time, a Key idea box, and a symbol key built from each module's `glossary`.

**Module-defined simulations (build 19+):** modules can carry their own simulators (`sims` + `[[sim:id]]`), new question types (`multi`, `order`, `match`, numeric templates with fresh numbers each time) and callouts, so most new content needs no app update. Full reference: [`docs/MODULE_FORMAT.md`](docs/MODULE_FORMAT.md). `modules/methods-terms.fringe.json` covers statistics and numerical-methods terminology (descriptive stats, distributions, inference, regression, Bayes, Monte Carlo, interpolation, numerics, signal processing, experiment design, flashcards); source `modules/methods-source/`. Working examples of everything: `modules/sim-gallery.fringe.json` (source `modules/gallery-source/build_gallery.py`).

The module format is documented in the app under Settings → Module format.

## Build
GitHub Actions builds a signed APK on every push to `main`. Each build is published as a release, with the module files attached.

To build locally, run `cd web && npm ci && python3 build.py`, then `gradle assembleRelease`.

Signing uses the `SIGNING_KEYSTORE_B64` and `SIGNING_PASSWORD` repository secrets (key alias `fringe`). The key is never stored in git.
