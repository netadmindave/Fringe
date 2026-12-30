begin('metrology-errors', 'Errors, Uncertainty & Error Budgets', '📊', '#2bb8a0', '1.0.3',
      "Measurement error and uncertainty for experimental optics: vocabulary, random vs systematic errors, GUM Type A and B evaluation, "
      "distributions, propagation and correlation, Monte Carlo, combined and expanded uncertainty, building and allocating error budgets, "
      "averaging and Allan deviation, least-squares fits, hunting systematics, interferometer error sources, noise-limited phase, and traceability.")

# =====================================================================
U('voc', 'The vocabulary of measurement', '📖', "Measurand, error vs uncertainty, accuracy, precision, trueness, resolution, repeatability and reproducibility.")
L('voc-1', 'Say exactly what you mean', 7, r"""
# Words that committees listen for
(From the VIM, JCGM 200, and the GUM, JCGM 100.)
- **Measurand:** the quantity you intend to measure, **fully specified**. "The index of fused silica" isn't one; "the absolute phase index of this sample, at 193.414 THz, at 77.0 K, in vacuum, for light polarized along x" is.
- **Error:** measured value minus true value. You never know it exactly (you don't know the true value).
- **Uncertainty:** a parameter (usually a standard deviation) describing the spread of values that could reasonably be attributed to the measurand. You **can** evaluate it. Report uncertainty, not "error".
- **Accuracy:** closeness to the true value (qualitative). **Trueness:** closeness of the **average** to the true value (systematic). **Precision:** closeness of repeated results to each other (random).
- **Repeatability:** precision under the same conditions, short time. **Reproducibility:** precision when conditions change (operator, day, setup, lab).
- **Resolution:** the smallest change an instrument can display or detect. Not the same as accuracy: a 14-bit ADC on a drifting reference is precise and wrong.
- **Bias:** an estimate of the systematic error.
- **Correction:** a value added to compensate a known systematic effect. After correcting, you still carry the **uncertainty of the correction**.
- **Sensitivity coefficient:** $c_i=\partial y/\partial x_i$, how much the result moves per unit change of an input.

## A model first
Every evaluation starts with a **measurement model** $y=f(x_1,\dots,x_N)$ that includes the corrections. For sample in/out: $n=1+\frac{\Delta\text{OPD}}{L}$, and each of ΔOPD and L hides its own model (phase × λ/2π, length from some method, thermal correction to temperature T...).
""")
MC('vo-1', r"A measurement is very repeatable but every result sits $5\times10^{-5}$ above a certified reference value. How do you describe it?",
   r"High precision, poor trueness: a systematic error dominates",
   r"High trueness, poor precision: a random error dominates the result",
   r"High accuracy, because the results agree closely with each other",
   r"Low resolution, because the instrument cannot see changes of $10^{-5}$",
   r"Tight clustering = precision. A consistent offset from the reference = poor trueness (bias). Accuracy needs both.",
   "Spread vs offset.")
MC('vo-2', r"What is the difference between measurement **error** and measurement **uncertainty**?",
   r"Error is the unknowable difference from the true value; uncertainty is the evaluated spread of plausible values",
   r"Error is the random part of a result; uncertainty is the systematic part that remains after averaging all the readings",
   r"Error applies to single readings; uncertainty applies only to averages of many readings",
   r"They are the same quantity expressed in different units, absolute and relative",
   r"The GUM deliberately separates them: you can't know the error (you'd need the true value), but you can evaluate uncertainty from data and knowledge.",
   "Which one can you actually compute?")
MC('vo-3', r"Which is the best-specified measurand?",
   r"Phase index of sample FS-01 at 193.414 THz, 77.0 K, in vacuum, x-polarized",
   r"Refractive index of fused silica, measured very carefully at low temperature",
   r"Index of the sample in the cryostat, as accurately as the equipment allows",
   r"Group and phase index of glass, averaged over all temperatures and wavelengths",
   r"A measurand needs the object, quantity type (phase vs group), frequency, temperature, environment and polarization. Missing conditions are a hidden uncertainty ('definitional uncertainty').",
   "What conditions does n depend on?")
MC('vo-4', r"You apply a correction for the air index to a measurement made in air. What remains in the budget?",
   r"The uncertainty of the correction (from T, P, humidity and the Ciddor formula)",
   r"Nothing, because a correction removes the systematic error completely",
   r"The full size of the air index, $2.7\times10^{-4}$, added as an extra uncertainty term",
   r"Only the random scatter of the air index during the measurement period",
   r"A correction compensates the estimated effect; the uncertainty of the estimate stays. That's why vacuum (no correction needed) is often better than a perfect correction.",
   "Corrections carry uncertainty.")
TF('vo-5', r"Reproducibility is evaluated by repeating the measurement under changed conditions (different day, realignment, different sample mount), so it is usually larger than repeatability.", True,
   r"Changing conditions exposes systematic effects that stay constant within a single run. Reproducibility ≥ repeatability is the normal case; if not, something's wrong.",
   "What changes between the two?")
MC('vo-5b', r"A 24-bit digitizer reads your detector to $10^{-7}$ of full scale. What does that tell you about the accuracy of your phase measurement?",
   r"Only that resolution is fine; accuracy depends on calibration, nonlinearity and every other error source",
   r"That the phase is accurate to $10^{-7}$ of a cycle, since the digitizer's resolution sets the accuracy limit",
   r"That systematic errors are below $10^{-7}$, since they would show up in the last digits",
   r"That averaging is unnecessary, because each sample already has $10^{-7}$ accuracy",
   r"Resolution is the smallest displayable step. Gain errors, offsets, nonlinearity, drift and the rest of the chain decide accuracy.",
   "Resolution vs accuracy.")
NQ('vo-6', r"For $n=1+\Delta\text{OPD}/L$, what is the sensitivity coefficient $\partial n/\partial L$ for $\Delta\text{OPD}=4.44$ mm and $L=10$ mm, in mm⁻¹?", -4.44/10**2, 'mm⁻¹',
   r"$\partial n/\partial L=-\Delta\text{OPD}/L^2=-4.44/100=-0.0444\ \text{mm}^{-1}$, i.e. $-(n-1)/L$.", "Differentiate with respect to L.", tol=0.01)
NQ('vo-7', r"For the model $n=1+\Delta\text{OPD}/L$ with $\Delta\text{OPD}=4.44$ mm and $L=10$ mm, what is the sensitivity coefficient $\partial n/\partial(\Delta\text{OPD})$, in mm⁻¹?", 1/10, 'mm⁻¹',
   r"$1/L=0.1\ \text{mm}^{-1}$: 1 nm of OPD error gives $10^{-7}$ in $n$.", "Differentiate with respect to ΔOPD.", tol=0.001, d=1)

# =====================================================================
U('types', 'Kinds of error: random, systematic, blunders, drift', '🎲', "What each kind does, how each shows up, and how GUM Type A and Type B evaluations differ from 'random' and 'systematic'.")
L('types-1', 'Random, systematic and the GUM types', 7, r"""
# The classic split
- **Random errors** vary unpredictably between repeats: detector noise, laser phase noise, vibration, air turbulence. They **average down** (for uncorrelated noise, as $1/\sqrt N$).
- **Systematic errors** stay the same (or vary predictably) over repeats: wrong calibration, cosine error, unknown offset, refractive index of air, temperature sensor offset, cyclic nonlinearity at a fixed phase. They **do not average down.** You find them by changing something.
- **Drift:** slowly varying offset (temperature, laser frequency, mount creep). Looks random over days, systematic over minutes. Reveal it by time series, Allan deviation, and interleaving (A-B-A-B).
- **Blunders (mistakes):** wrong units, transposed digits, a sample measured upside-down, air wavelength used as vacuum. Not uncertainty; find and fix them.

## The GUM classification is about **how you evaluate**, not the nature of the error
- **Type A:** evaluated statistically from repeated observations (standard deviation of the mean, fit residuals).
- **Type B:** evaluated any other way: calibration certificates, manufacturer specs, physics bounds, previous data, judgment.
A systematic effect can be Type A (if you vary it and measure the scatter) and a random one can be Type B (noise from a datasheet). Both end up as **standard uncertainties** combined the same way.

## Random-looking systematics
Some systematics look random if you only vary one thing: the etalon ghost in your slab gives a phase error $\approx R\sin2\varphi$ that changes with laser frequency. Measure at one frequency: a fixed bias. Scan over a free spectral range: it averages toward zero and shows up as scatter. **Design the experiment to randomize systematics you can't remove**, then they become Type A.
""")
MC('ty-1', r"You average 10,000 phase readings. Which error is **not** reduced at all?",
   r"A 3 nm cosine error from sample tilt",
   r"White detector noise on each phase reading",
   r"Laser phase noise uncorrelated between readings",
   r"Random vibration with a short correlation time",
   r"Averaging reduces uncorrelated random errors as $1/\sqrt N$. A fixed geometric offset (tilt) is identical in every reading.",
   "What's the same in every reading?", d=1)
MC('ty-2', r"Is a GUM 'Type B' uncertainty the same as a systematic error?",
   r"No: Type B means evaluated by non-statistical means, whatever the nature of the effect",
   r"Yes: Type B is the GUM's new name for systematic error, and Type A for random error",
   r"No: Type B is reserved for blunders found after the measurement has been reported",
   r"Yes, except that Type B uncertainties must always use a rectangular distribution",
   r"Type A/B describe the evaluation method. A manufacturer's noise spec (random effect) is Type B; a scatter study of realignment (a systematic effect varied on purpose) is Type A.",
   "Evaluation method vs nature.", d=2)
MC('ty-3', r"Your index result changes by $4\times10^{-6}$ when you rotate the sample 180° about the beam axis. What does that suggest?",
   r"A systematic effect tied to the sample orientation, e.g. wedge, inhomogeneity or birefringence",
   r"Random detector noise, since rotating the sample doesn't change the physics",
   r"A blunder in the unit conversion between the two measurements",
   r"Laser frequency drift between the two measurements, since rotating the sample takes several minutes",
   r"Reversal is a classic systematic hunt: physics that's symmetric should give the same answer; a change reveals an orientation-dependent effect. (Check drift by repeating the first orientation afterwards: A-B-A.)",
   "Reversal tests.", d=2)
MC('ty-4', r"How do you tell slow drift from a constant offset in a series of measurements?",
   r"Interleave A-B-A-B (or repeat A at the end) and look at the time series or Allan deviation",
   r"Take more readings in a row, since drift averages down faster than offsets do",
   r"Compute the standard deviation of all readings, since drift increases it by a known, fixed factor",
   r"Repeat the calibration once, since drift only affects calibration constants",
   r"Drift shows as a trend in time; interleaving cancels linear drift between A and B. An offset stays constant whatever the order.",
   "Time ordering.")
TF('ty-5', r"Using an air wavelength where a vacuum wavelength belongs is an uncertainty contribution of about $2.7\times10^{-4}$.", False,
   r"It's a **blunder**, not an uncertainty: you fix it. Uncertainty describes doubt about a correctly made measurement.", "Mistake or doubt?")
MC('ty-6', r"The etalon ghost in your sample gives a phase error $\approx R\sin2\varphi$. How can you turn this systematic into a random error you can average away?",
   r"Measure at many frequencies spread over one free spectral range of the slab",
   r"Measure many times at the same locked frequency and take the mean",
   r"Raise the laser power so the ghost becomes a smaller fraction of the signal",
   r"Use a longer integration time on the lock-in amplifier at one frequency",
   r"The ghost phase depends on $2\varphi$, i.e. on frequency, with period = FSR. Sampling uniformly over an FSR averages $\sin$ to zero. At one frequency, it's the same every time. Power doesn't change a ratio.",
   "What does the error depend on?", d=2)
QI('q6111-292')

# =====================================================================
U('stats', 'Statistics you need: mean, SEM, t and confidence', '📈', "Sample statistics, standard error of the mean, the t-distribution, degrees of freedom, coverage factors and confidence intervals.")
L('stats-1', 'From readings to a Type A uncertainty', 8, r"""
# The recipe
For $N$ independent readings $q_k$:
$$\bar q=\frac1N\sum q_k,\qquad s=\sqrt{\frac{1}{N-1}\sum(q_k-\bar q)^2},\qquad u(\bar q)=s_{\bar q}=\frac{s}{\sqrt N}.$$
- $s$ describes the scatter of **one** reading; $s/\sqrt N$ (SEM) is the standard uncertainty of the **mean**, with $\nu=N-1$ degrees of freedom.
- The $N-1$ (Bessel) corrects for using $\bar q$ instead of the true mean.
- **Independence matters.** Correlated readings (slow drift, 1/f noise, lock residuals) make $s/\sqrt N$ too optimistic. Check with an autocorrelation or Allan deviation, or average in blocks longer than the correlation time.

[[widget:avgsim]]

## Confidence intervals and coverage
For a normal distribution, $\pm1u$ covers 68%, $\pm2u$ 95.4%, $\pm3u$ 99.7%. With few readings, use Student's $t$:
$$\bar q\pm t_{0.975,\nu}\,\frac{s}{\sqrt N}\quad(95\%).$$
$t_{0.975,\nu}$: 12.71 (ν=1), 4.30 (2), 2.78 (4), 2.26 (9), 2.09 (19), 2.01 (50), 1.96 (∞).

## Uncertainty of the uncertainty
With $N$ readings, $s$ itself is uncertain by about $1/\sqrt{2(N-1)}$ (relative): 10 readings → ±24%, 50 → ±10%. Two significant figures in an uncertainty need many readings.

## Expanded uncertainty
$U=k\,u_c$, with coverage factor $k=2$ for ≈95% when the effective degrees of freedom are large. Always say which $k$.
""")
NQ('st-1', r"Ten readings of an index have $s=3.0\times10^{-6}$. What is the standard uncertainty of their mean, in units of $10^{-6}$?", 3.0/sqrt(10), '×10⁻⁶',
   r"$s/\sqrt N=3.0/3.162=0.95\times10^{-6}$.", "s/√N.", tol=0.01, d=1)
NQ('st-2', r"Ten readings of an index have sample standard deviation $s=3.0\times10^{-6}$. What is the 95% confidence half-width of their mean, using $t_{0.975,9}=2.262$, in units of $10^{-6}$?", 2.262*3.0/sqrt(10), '×10⁻⁶',
   r"$2.262\times0.949=2.15\times10^{-6}$. (With $k=2$ you'd have quoted 1.90, slightly too small for ν = 9.)", "t × SEM.", tol=0.01)
NQ('st-3', r"How many uncorrelated readings do you need to bring a single-reading scatter of $2\times10^{-6}$ down to a mean uncertainty of $1\times10^{-7}$?", (2e-6/1e-7)**2, 'readings',
   r"$N=(s/u)^2=(20)^2=400$, assuming white (uncorrelated) noise.", "Solve s/√N = u.", tol=0.001, d=1)
NQ('st-4', r"Relative uncertainty of a standard deviation estimated from $N=10$ readings, $1/\sqrt{2(N-1)}$, in percent?", 100/sqrt(2*9), '%',
   r"$1/\sqrt{18}=0.236$, so ±24%. An uncertainty from 10 readings deserves one significant figure.", "Plug in N = 10.", tol=0.01, d=1)
MC('st-5', r"Your 1000 phase readings were taken 1 ms apart, but the lock residual has a 50 ms correlation time. Why is $s/\sqrt{1000}$ too optimistic?",
   r"Neighboring readings aren't independent; there are only about 1000/50 = 20 independent samples",
   r"The standard deviation $s$ must be computed with $N-2$ instead of $N-1$ for correlated data",
   r"The readings follow a t-distribution, so the factor should be $1/\sqrt{1000-1}$",
   r"Correlated noise always has a mean of zero, so the uncertainty of the mean is zero",
   r"For correlated data the effective number of independent samples is roughly total time / correlation time. Use block averaging or the Allan deviation at the relevant τ.",
   "How many truly independent readings?", d=2)
MC('st-6', r"An uncertainty budget quotes $U=4\times10^{-7}$. What extra statement makes it usable?",
   r"The coverage factor $k$ (or confidence level) used to expand the standard uncertainty",
   r"The number of digits shown by the instrument that produced each reading",
   r"The color of the error bars that will be used in the plots of the final result",
   r"Whether the measurement was performed in the morning or in the afternoon",
   r"$U=k\,u_c$. Without $k$ the reader can't recover the standard uncertainty or compare results. Standard practice: $k=2$, ≈95%.",
   "U = k·u_c.", d=1)
TF('st-7', r"If you report an index as $1.444024\pm0.000002$ with $k=2$, the standard uncertainty is $1\times10^{-6}$.", True, r"$u_c=U/k=2\times10^{-6}/2=1\times10^{-6}$.", "Divide by k.")
NQ('st-8', r"Five readings: 1.444021, 1.444025, 1.444023, 1.444026, 1.444020. What is the sample standard deviation $s$, in units of $10^{-6}$?", 2.5495, '×10⁻⁶',
   r"Mean 1.444023. Deviations (×10⁻⁶): −2, +2, 0, +3, −3. Sum of squares 26; $s=\sqrt{26/4}=2.55\times10^{-6}$.", "Subtract the mean; use N − 1.", tol=0.01, d=2)

# =====================================================================
U('typeb', 'Type B evaluation: distributions from specs and bounds', '📏', "Rectangular, triangular, U-shaped and normal distributions; resolution and quantization; reading datasheets and certificates.")
L('typeb-1', 'Turning a bound into a standard uncertainty', 8, r"""
# Choose a distribution that matches what you know
| What you know | Distribution | $u$ |
|---|---|---|
| Certificate: $U$ with $k=2$ | normal | $U/2$ |
| Certificate: "95% confidence" interval $\pm a$ | normal | $a/1.96$ |
| Only bounds $\pm a$, anywhere inside equally likely | rectangular | $a/\sqrt3$ |
| Bounds $\pm a$, values near the center more likely | triangular | $a/\sqrt6$ |
| Sinusoidal error of amplitude $a$ at an unknown phase | U-shaped (arcsine) | $a/\sqrt2$ |
| Digital resolution $q$ (rounding) | rectangular, half-width $q/2$ | $q/\sqrt{12}$ |
| Datasheet "typical" value | judgment | often treat as $\approx u$, but say so |

## Examples from your bench
- **Wavemeter spec ±50 MHz** (no confidence stated): rectangular, $u=29$ MHz.
- **Cyclic (periodic) phase error** of amplitude $a$, e.g. the etalon ghost or polarization leakage: at an unknown phase it's arcsine: $u=a/\sqrt2$. For 8 nm amplitude: 5.7 nm.
- **ADC quantization** with step $q$: $q/\sqrt{12}$ (if the signal spans many LSBs).
- **Temperature sensor accuracy "±0.1 K"**: rectangular unless the certificate says otherwise: 0.058 K.
- **Micrometer ±1 µm**: rectangular, 0.58 µm; but check whether that's the spec for the instrument or the whole measurement (contact force, temperature, flatness).

## Datasheets need skepticism
"Accuracy" may mean max error over a temperature range, typical performance, or a 1σ value. Read the definitions; when unsure, pick the more conservative interpretation and record the assumption in the budget.
""")
NQ('tb-1', r"A wavemeter is specified as ±50 MHz accurate with no further information. What standard uncertainty (MHz) do you assign?", 50/sqrt(3), 'MHz',
   r"Rectangular: $50/\sqrt3=28.9$ MHz.", "a/√3.", tol=0.01, d=1)
NQ('tb-2', r"A cyclic phase error has amplitude 8 nm of OPD at an unknown phase. Standard uncertainty (nm)?", 8/sqrt(2), 'nm',
   r"Arcsine (U-shaped): $8/\sqrt2=5.7$ nm. (A sine spends most of its time near its peaks.)", "a/√2.", tol=0.01, d=1)
NQ('tb-3', r"A display resolves 0.01 K. What standard uncertainty (mK) comes from resolution alone?", 10/sqrt(12), 'mK',
   r"$q/\sqrt{12}=10\ \text{mK}/3.464=2.9$ mK.", "q/√12.", tol=0.01, d=1)
NQ('tb-4', r"A calibration certificate gives $U=0.02$ K at $k=2$ for your Pt sensor. Standard uncertainty (K)?", 0.01, 'K',
   r"$U/k=0.01$ K.", "Divide by k.", tol=0.001, d=1)
MC('tb-5', r"Why is the U-shaped (arcsine) distribution right for a sinusoidal cyclic error at an unknown phase?",
   r"A sinusoid spends more time near its extremes than near zero, so values near ±a are most likely",
   r"A sinusoid spends equal time at each value between −a and +a, so every value in that range is equally likely",
   r"A sinusoid is a sum of many small effects, so the central limit theorem makes it normal",
   r"A sinusoid is most likely near zero, because positive and negative halves cancel",
   r"For $a\sin\theta$ with θ uniform, the probability density is $1/(\pi\sqrt{a^2-x^2})$, peaked at ±a; its standard deviation is $a/\sqrt2$.",
   "Where does a sine spend its time?", d=2)
NQ('tb-5b', r"A 14-bit ADC spans ±1 V. What is the quantization standard uncertainty, in µV?", 2/2**14/sqrt(12)*1e6, 'µV',
   r"$q=2\ \text{V}/16384=122\ \mu$V; $u=q/\sqrt{12}=35\ \mu$V.", "q = range / 2ⁿ, then q/√12.", tol=0.01)
MC('tb-6', r"A laser datasheet says 'wavelength accuracy: 0.1 nm (typical)'. How should you treat it in a budget?",
   r"As a judgment-based Type B estimate, stating your assumption about what 'typical' means",
   r"As a guaranteed maximum error, so use 0.1 nm directly as the expanded uncertainty with $k=3$",
   r"As irrelevant, because only Type A uncertainties may appear in a GUM budget",
   r"As the standard uncertainty with infinite degrees of freedom and no assumptions",
   r"'Typical' isn't a bound or a confidence level. Make a reasonable interpretation (e.g. treat as ≈1σ, or as a rectangular half-width), document it, and if it matters, measure it yourself.",
   "Judgment, documented.", d=2)
TF('tb-7', r"For the same half-width $a$, a rectangular distribution gives a larger standard uncertainty than a triangular one.", True,
   r"$a/\sqrt3=0.577a$ vs $a/\sqrt6=0.408a$. Rectangular is the more conservative choice when you know only the bounds.", "Compare √3 and √6.")
