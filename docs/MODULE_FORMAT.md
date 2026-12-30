# Fringe module format (app build 19+)

A module is one JSON file. Everything a module needs (lessons, questions, figures, diagrams and **simulations**) lives in that file, so new topics need no app update. Re-importing a module with the same `id` replaces it and keeps progress (progress is keyed by `moduleId/questionId`, so keep question ids stable).

## Top level

| Field | Required | Meaning |
|---|---|---|
| `format` | yes | `"fringe-module"` |
| `formatVersion` | no | `1` |
| `id`, `title` | yes | unique id, display name |
| `description`, `icon`, `color`, `author`, `moduleVersion` | no | metadata |
| `minApp` | no | lowest app **feature level** the module needs (shown in Settings; 19 = sims and new question types, 20 = glossary/key ideas). Warns on import |
| `requires` | no | capability strings (see below); missing ones are listed on import |
| `units[]` | yes | `{id, title, icon, summary, lessons[], questions[]}` |
| `images` | no | `{id: "data:image/png;base64,..."}`, used as `![caption](img:id)` |
| `diagrams` | no | `{id: {title, svg, w, h, boxes:[{x,y,w,h,label}]}}` |
| `sims` | no | `{id: simSpec}`, embedded with `[[sim:id]]` |
| `glossary` | no | `{latex: meaning}`: the app shows a "What the symbols mean" key for every symbol found in a lesson or question (build 20+) |

Lessons: `{id, title, minutes, body}` plus optional `key` (one- or two-sentence "Key idea" shown first) and `symbols` (`[[latex, meaning], ...]`, overrides the glossary for that lesson when a symbol means something else there).

Unknown question types are skipped (with a warning) rather than failing the import, so a module can use features from a newer app build and still load on an older one.

## Authoring rules
- **Every question must stand alone.** Questions are shuffled, mixed across units and reviewed one at a time weeks later, so never write "same model", "the previous result", "for that prism", "those readings" or similar. Restate every value, formula and condition the question needs. The module builders run a lint (`common.LINT`) that rejects such phrasing.
- **Define every symbol.** Put each symbol in the module `glossary` (or the lesson's `symbols` when its meaning differs there), and define it in words the first time it appears in a lesson. The builders run `common.SYMCHECK`, which lists symbols without a definition.
- **Write for focus.** Start each lesson with a `key` idea; keep paragraphs short; use bullets and `:::tip` boxes; break lessons with `#` headings (Focus mode shows one heading section at a time).
- Avoid answer-length giveaways in `mcq`: the correct choice should often not be the longest; avoid absolute words ("always", "never") as tells.
- Numeric answers state units and a tolerance; give the worked solution with the numbers substituted.

## Markdown (lessons, prompts, solutions, hints, choices)

- Headings `#`–`###`, lists, numbered lists, tables, `>` quotes, `**bold**`, `*italic*`, `` `code` ``.
- Math: `$...$` inline, `$$...$$` display (KaTeX).
- Callouts: a block starting `:::note Title`, `:::tip`, `:::warn`, `:::danger` and ending with a line `:::`.
- Collapsible: `:::details Title` … `:::`.
- Figures `![caption](img:ID)`, diagrams `[[diagram:ID]]`.
- Built-in widgets `[[widget:NAME]]` (optionally `[[widget:NAME key=value ...]]`).
- Module sims `[[sim:ID]]`, optionally overriding parameter start values: `[[sim:ID L=13 R=0.04]]`.
- Tokens inside backticks are shown literally.

## Question types

All: `id`, `type`, `prompt`; optional `difficulty` (1–3), `kind` (`concept`/`math`), `hint`, `solution`, `tags[]`.

| type | fields | grading |
|---|---|---|
| `mcq` | `choices[]`, `answer` (index), `noShuffle` | right/wrong |
| `tf` | `answer` (bool) | right/wrong |
| `numeric` | `answer`, `unit`, `tol` (relative, default 0.02) or `atol` | within tolerance |
| `numeric` (template) | `vars`, optional `let`, `expr`, `unit`, `tol` | new numbers every time |
| `multi` | `choices[]`, `answers[]` (indices; may be empty) | all right = 2, one mistake (≥4 choices) = 1 |
| `order` | `items[]` in the correct order, optional `orderHint` | exact = 2, one swap = 1 |
| `match` | `pairs: [[left, right], ...]` | all = 2, ≥ half = 1 |
| `card` | `answer` (Markdown), `fix` | self-graded |
| `diagram` | `diagram` (id), `ask` (box index) | pick hidden label |
| `oral` | `model`, `keypoints[]`, `followups[]`, `problem` (bool) | self-graded, oral drill |

### Numeric templates
```json
{"id":"q1","type":"numeric","kind":"math",
 "vars":{"L":[5,25,0.5], "A":{"min":2,"max":12,"step":0.01}, "f":{"min":1e3,"max":1e6,"log":true,"sig":2}, "mat":{"choices":[1.444,1.501]}},
 "let":{"fsr":"c/(2*1.4626*L*1e-3)"},
 "prompt":"L = {{L|3}} mm, ΔOPD = {{A|4}} mm. n = ?", "expr":"1 + A/L", "tol":1e-5,
 "solution":"n = {{answer|7}}. [[sim:gal-etalon L={{L|3}}]]"}
```
`[min, max, step]` or `{min, max, step | log | sig}` or `{choices: [...]}` or an expression string of earlier vars. `{{expr|sig}}` interpolates into prompt, hint and solution (scientific notation is typeset as LaTeX; inside `$…$` it is inserted without extra `$`). `answer` is available in the solution.

## Expression language (sims, templates)

Numbers (`1.5e-3`), names, `+ - * / % ^` (`**` also), unary `-`, comparisons `< <= > >= == !=`, `&& || !`, `cond ? a : b`, `if(c,a,b)`, `sum(k, from, to, expr)`, `prod(k, from, to, expr)`.

**Constants:** `pi π e c h hbar ħ kB qe eps0 mu0 NA me mp Rgas sigmaSB g0 inf`.

**Functions:** `sin cos tan asin acos atan atan2 sinh cosh tanh asinh acosh atanh exp ln log log10 log2 sqrt cbrt abs sign floor ceil round(x,d) trunc min max pow hypot mod clamp lerp rad deg wrap sinc step rect tri sq saw gauss(x,mu,s) gpk(x,x0,fwhm) lpk(x,x0,fwhm) erf erfc besselj(n,x) fact choose db dbv undb dbm2w w2dbm rss mean sum2`, optics helpers `etalonT(R,phi) fresnelRs(n1,n2,deg) fresnelRp(n1,n2,deg) sellmeier(l,B1,C1,B2,C2,B3,C3) planck(lambda_m,T) gbw(z,w0,lam,n) gbR(z,w0,lam,n) gouy(z,w0,lam,n) zr(w0,lam,n)`, random `rand() randu(a,b) randn(mu,s) randarc(a) randtri(a)`.

## Sim spec

```json
"sims": { "my-sim": {
  "title": "…", "seed": 1, "resample": true,
  "params": [ {"id":"L","label":"Thickness (mm)","min":1,"max":30,"value":10,"step":0.5,"unit":"mm"},
              {"id":"f","label":"Frequency","min":1,"max":1e6,"log":true,"sig":3},
              {"id":"pol","label":"Polarization","type":"select","options":[["s",0],["p",1]],"value":0},
              {"id":"on","label":"Show noise","type":"toggle","value":1} ],
  "vars": {"fsr":"c/(2*1.46*L*1e-3)"},
  "animate": {"min":0,"max":10,"speed":1,"loop":true},
  "plots": [ … ],
  "readouts": [ {"label":"FSR","expr":"fsr/1e9","unit":"GHz","sig":4} ],
  "note": "Markdown with {{expr|sig}} interpolation"
}}
```
`vars` are evaluated in order (they can use params, the plot variable and `t`). With `animate`, a Play button advances `t`.

### Plot types (`plots[]`)
Common: `type`, `title`, `height`, `x:{var,min,max,n,log,label}`, `y:{min,max,log,label}`, `legend`, `markers:[{x,label,color}]`, `hlines:[{y,label}]`, `points:[{x,y,label}]`. `min`/`max` may be expressions.

| type | extra fields | for |
|---|---|---|
| `line` (default) | `series:[{y,label,color,dash,width}]`, `data:[{x:[],y:[],label}]` | any y(x), measured data overlay |
| `param` | `s:{var,min,max,n}`, `series:[{x,y}]`, `equal` | ellipses, Lissajous, phasors, orbits |
| `map` | `x`, `y` (`var` names), `z`, `n`, `zmin`, `zmax`, `cmap` (`viridis`/`gray`/`phase`) | fringes, beam profiles, diffraction |
| `bars` | `items:[{label,value,color}]`, `total` (`rss`/`sum`), `refs:[{value,label}]`, `log` | error budgets, comparisons |
| `ode` | `t:{var,min,max,n}`, `state:{y:init}`, `deriv:{y:expr}`, `substeps`, `series` | loops, rate equations, thermal, circuits |
| `fft` | `signal` (expr of `t`), `fs`, `N`, `window` (`hann`/`rect`/`flattop` or an expression 0/1/2), `fmax`, `db`, `show:"time"` | sampling, aliasing, beat notes, spectra |
| `hist` | `expr` (with random functions), `N`, `bins` | Monte Carlo uncertainty (exposes `mc_mean`, `mc_sd`) |
| `stack` | `incident:{n,k}`, `substrate:{n,k}`, `layers:[{n,k,d}` or `{repeat,group:[…]}]`, `angle`, `pol` (expr or `"avg"`), `show:["R","T"]`, `x` (wavelength, same unit as `d`) | coatings, etalons, Bragg mirrors |
| `rays` | `object:{z,h}`, `elements:[{type:"lens"/"aperture"/"screen",z,f,h,label}]`, `rays`, `spread`, `zmax` | paraxial layouts (exposes `zImage`, `mag`, `efl`, `A B C D`) |

## Capabilities (`requires`)
`glossary lesson-key lesson-symbols sims-v1 sim-line sim-param sim-map sim-bars sim-ode sim-fft sim-hist sim-stack sim-rays sim-animate md-callouts md-details widget-opts q-multi q-order q-match q-numeric-template q-diagram diagrams images` and `widget-NAME` for built-ins: `comb aom mzi iq db alias rbw servo poincare lorentz nbudget avgsim allan`.

## Built-in widgets
`comb` (comb + CW beat), `aom`, `mzi`, `iq` (I/Q imbalance), `db`, `alias`, `rbw`, `servo` (PLL bumps), `poincare` (paddles), `lorentz` (oscillator n, κ), `nbudget` (index error budget), `avgsim` (bias vs averaging), `allan`.

See `modules/sim-gallery.fringe.json` (source in `modules/gallery-source/`) for a working example of every sim and question type.
