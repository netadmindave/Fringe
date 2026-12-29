# =====================================================================
U('sig', 'Signal-processing terms', '📡', "Sampling, Nyquist, aliasing, DFT/FFT, bins, leakage, windows, zero padding, PSD, Welch, ENBW, convolution, correlation, filters, Hilbert transform, lock-in.")
SIM('mt-leak', title='Spectral leakage and windows',
    params=[dict(id='fb', label='Tone frequency (bins)', min=50, max=52, value=50.5, step=0.05), dict(id='win', label='Window', type='select', options=[['Hann', 0], ['Rectangular', 1], ['Flat-top', 2]], value=1)],
    plots=[dict(type='fft', signal='sin(2*pi*fb*t) + 1e-4*sin(2*pi*80*t)', fs=1024, N=1024, window='win', fmax=128, label='spectrum')],
    note='A tone exactly on a bin (50.0) shows no leakage with any window. Between bins (50.5) the rectangular window smears energy across the spectrum and hides the weak −80 dB tone at 80; Hann reveals it; flat-top reads the amplitude correctly but is broad.')
L('sig-1', 'The words around spectra', 9, r"""
# Sampling
- **Sample rate** $f_s$; **Nyquist frequency** $f_s/2$. Content above it **aliases** to $|f-kf_s|$. Anti-alias filter before sampling.
- **Record length** $T=N/f_s$ sets **frequency resolution** ≈ $1/T$; **bin spacing** $\Delta f=f_s/N$.
- **Zero padding** gives finer bin spacing (interpolated spectrum), not better resolution.
- **Quantization** (ADC bits): noise $q/\sqrt{12}$; ideal SNR ≈ $6.02n+1.76$ dB for a full-scale sine.

# DFT/FFT
- The **DFT** assumes the record repeats periodically; the **FFT** is a fast algorithm for it ($N\log N$).
- **Leakage**: a tone between bins spreads into others (the record's ends don't join smoothly).
- **Windows** taper the ends: Hann (good general use), Blackman–Harris (low sidelobes), flat-top (accurate amplitude), rectangular (best resolution, worst leakage). Each window has an **equivalent noise bandwidth (ENBW)** (Hann: 1.5 bins) and a **coherent gain** to correct for.

[[sim:mt-leak]]

# Spectra
- **Amplitude/power spectrum** (for tones) vs **power spectral density (PSD)** in units²/Hz (for noise). Convert noise by dividing power per bin by ENBW·Δf.
- **Welch's method**: average PSDs of overlapping windowed segments to reduce variance (trading resolution).
- Phase noise $\mathcal L(f)$ (dBc/Hz), $S_\varphi(f)$ (rad²/Hz), $S_\nu(f)$ (Hz²/Hz): related by $S_\nu=f^2S_\varphi$, $\mathcal L\approx S_\varphi/2$.
- **Parseval**: total power equals the integral of the PSD; integrate the PSD to get RMS noise in a band.

# Operations
- **Convolution** ↔ multiplication in frequency: filtering, instrument response, broadening.
- **Cross-correlation**: time delay between signals; **autocorrelation** ↔ PSD (Wiener–Khinchin).
- **FIR** (finite impulse response, linear phase possible) vs **IIR** (recursive, efficient, nonlinear phase) filters; **zero-phase** filtering by forward-backward application.
- **Hilbert transform** → analytic signal → instantaneous amplitude and phase (your phase pipeline).
- **Lock-in / I/Q demodulation**: multiply by reference cos and sin, low-pass, get amplitude and phase in a narrow bandwidth.
- **Decimation** = low-pass + downsample.
""")
NT('sg-1', r"A record of {{N|5}} samples at {{fs|4}} MS/s. What is the FFT bin spacing, in kHz?", {'N': {'choices': [1024, 4096, 16384, 65536]}, 'fs': {'choices': [10, 50, 125, 250]}}, 'fs*1e6/N/1e3', 'kHz',
   r"$\Delta f=f_s/N={{fs|4}}\times10^6/{{N|5}}={{answer|4}}$ kHz.", "fs/N.", tol=0.005)
NQ('sg-2', r"Ideal SNR of a 14-bit ADC for a full-scale sine, $6.02n+1.76$ dB?", 6.02*14+1.76, 'dB', r"$6.02\times14+1.76=86.0$ dB.", "Plug in n = 14.", tol=0.002, d=1)
NQ('sg-3', r"A 120 MHz tone is sampled at 125 MS/s. At what frequency (MHz) does it appear?", 5.0, 'MHz', r"$|120-125|=5$ MHz.", "|f − k fs|.", tol=0.001, d=1)
MC('sg-4', r"Why does a Hann window reveal a weak tone near a strong one when a rectangular window hides it?",
   r"Its sidelobes fall off much faster, so the strong tone's leakage doesn't swamp nearby bins",
   r"It increases the record length, which improves the frequency resolution directly",
   r"It amplifies weak tones and attenuates strong ones by an amount set by the window shape and record length",
   r"It removes the DC component, which is what hides weak tones in practice",
   r"Rectangular sidelobes decay as 1/f (−13 dB first); Hann's decay as 1/f³ (−31 dB first). The cost is a wider main lobe (ENBW 1.5 bins).", "Sidelobes.", d=2)
MU('sg-5', r"Which are true about zero padding? Select all.", ['It makes the bin spacing finer', 'It interpolates the spectrum between original bins', 'It improves the ability to separate two close tones', 'It costs no extra measurement time'], [0, 1, 3],
   r"Zero padding interpolates; resolving close tones needs a longer real record ($1/T$).")
MAT('sg-6', r"Match the term to its meaning.", [['Nyquist frequency', 'Half the sample rate'], ['ENBW', 'Noise bandwidth of a window or filter'], ['PSD', 'Noise power per unit bandwidth'], ['Leakage', 'Energy spread into other bins']],
    r"Nyquist = fs/2; ENBW sets how much noise a bin collects; PSD in units²/Hz; leakage from non-periodic records.")
NQ('sg-7', r"A noise PSD is flat at $4\times10^{-12}$ V²/Hz. What RMS voltage (µV) does a 1 MHz bandwidth contain?", sqrt(4e-12*1e6)*1e6, 'µV',
   r"$\sqrt{4\times10^{-12}\times10^6}=2\times10^{-3}$ V = 2000 µV.", "√(PSD × B).", tol=0.005, d=2)
TF('sg-8', r"Convolution in time corresponds to multiplication in frequency.", True, r"Convolution theorem; it's why filters are designed in frequency and applied as convolutions (or multiplications of FFTs).", "Fourier pair.")

# =====================================================================
U('doe', 'Experiment design & data practice', '🧪', "Controls, randomization, blocking, replication, factorial designs, confounding, blinding, sample size, reproducibility, significant figures and plotting.")
L('doe-1', 'Designing measurements that answer the question', 9, r"""
# Design vocabulary
- **Control**: a condition where the effect should be absent (sample out, reference sample, null measurement).
- **Replication**: independent repeats (realign, remount, new day), not just repeated readings.
- **Randomization**: random run order so drifts and unknown factors don't line up with what you vary.
- **Blocking**: group runs by a nuisance factor (day, cooldown) and compare within blocks.
- **Interleaving**: A-B-A-B (sample in/out) cancels linear drift.
- **Confounding**: two factors changed together can't be separated (temperature ramp and time since alignment).
- **Factorial design**: vary several factors together in a planned grid ($2^k$ runs for k two-level factors); reveals **interactions** that one-factor-at-a-time (OFAT) misses, with fewer runs per effect.
- **Response surface** methods for optimizing settings.
- **Blinding / blind analysis**; **pre-registration** of the analysis plan.
- **Sample size / power analysis**: decide N from the effect you need to detect.

# Data practice
- Keep **raw data** immutable; process with scripts, never by hand-editing.
- Record **metadata**: date, setup, settings, temperatures, laser lock state, software version, who/what changed.
- **Version control** code (git) and tag the version used for each result.
- **Units** in every column name; SI; vacuum vs air wavelength stated.
- **Significant figures**: uncertainty to 1–2 digits; value to match.
- **Plots**: label axes with units, say what error bars mean, show residuals, choose log scales for quantities spanning decades, avoid hiding data with smoothing.
- **Reproducibility**: someone (including future you) can regenerate every figure from raw data and code.
""")
MC('do-1', r"You measure the index at 300, 250, 200, 150 and 77 K in that order over one long cooldown, while the laser drifts slowly. What's the design flaw?",
   r"Temperature is confounded with time, so drift can masquerade as temperature dependence",
   r"Five temperatures are too few to measure any temperature dependence at all",
   r"Cooling is always worse than warming in cryostats, so the order should simply be reversed to start at 77 K",
   r"Measuring at 77 K is pointless since no material changes below 150 K",
   r"Monotonic order lines temperature up with time. Interleave in/out at each point, repeat on warming, randomize or block where possible, and log the drift.", "What else changes along with T?", d=2)
MC('do-2', r"Why can a factorial design beat one-factor-at-a-time (OFAT) experiments?",
   r"It estimates interactions between factors and uses every run for every main effect",
   r"It needs only one run per factor regardless of the number of levels, so it is always cheaper in total",
   r"It removes the need for replication and randomization entirely",
   r"It guarantees the optimum setting is one of the tested combinations",
   r"In a $2^k$ design each run contributes to every effect estimate, and interactions (e.g., alignment × temperature) become visible. OFAT can't see them.", "Interactions.", d=2)
MU('do-3', r"Which belong in the metadata of every index measurement run? Select all.", ['Sample ID and orientation', 'Laser frequency and lock status', 'Sample and environment temperatures', 'Software and analysis code version', 'Your mood that day'], [0, 1, 2, 3],
   r"Everything needed to reproduce or diagnose the result: sample, optical frequency, temperatures, settings, code version.")
ORD('do-4', r"Order a sensible workflow for a new measurement campaign.", ['Define the measurand and target uncertainty', 'Build the uncertainty budget and design the runs', 'Run pilots and check against a known reference', 'Collect data with randomization and logged metadata', 'Analyze with version-controlled code and report with uncertainties'],
    r"Plan → budget/design → validate → collect → analyze/report.")
MC('do-5', r"What's the difference between replication and repetition?",
   r"Replication repeats the whole procedure independently (realign, remount); repetition re-reads under identical setup",
   r"Replication means making backup copies of the data files; repetition means remeasuring the same sample later",
   r"They're the same thing; both reduce systematic errors by averaging",
   r"Repetition is done by another lab, while replication is done in your own lab",
   r"Repetition captures short-term noise (repeatability). Replication exposes setup-dependent systematics (reproducibility).", "What changes between attempts?", d=1)
TF('do-6', r"Hand-editing values in a raw data file to remove 'bad' points is acceptable if you write a note about it.", False,
   r"Raw data stay immutable. Exclusions belong in documented, version-controlled analysis code so they can be reviewed and reversed.", "Raw vs processed.")
MAT('do-7', r"Match the design tool to the problem it solves.", [['Randomization', 'Unknown drifts aligning with the factor'], ['Blocking', 'Known nuisance factor like cooldown or day'], ['Interleaving A-B-A-B', 'Linear drift between conditions'], ['Blind analysis', 'Tuning toward the expected answer']],
    r"Each tool targets a specific way an experiment can mislead you.")

# =====================================================================
U('cards', 'Terminology flashcards', '🗂️', "Quick definitions to drill: flip, then grade yourself.")
C = [
 ('Accuracy vs precision', 'Accuracy: closeness to the true value. Precision: closeness of repeated results to each other. Trueness: closeness of the mean to the true value.'),
 ('Standard deviation (sample)', '$s=\\sqrt{\\frac{1}{N-1}\\sum(x_i-\\bar x)^2}$: spread of individual values. N−1 because the mean was estimated from the data.'),
 ('Standard error of the mean', '$s/\\sqrt N$: uncertainty of the mean of N independent values.'),
 ('Variance', 'The square of the standard deviation; variances of independent quantities add.'),
 ('Degrees of freedom', 'Number of independent pieces of information left after estimating parameters: N − p.'),
 ('Covariance', 'Average product of deviations of two variables; positive if they rise together. Correlation = covariance/(s_x s_y).'),
 ('Confidence interval', 'An interval from a procedure that captures the true value in the stated fraction of repeated experiments.'),
 ('Credible interval', 'Bayesian: interval containing the parameter with the stated posterior probability.'),
 ('p-value', 'Probability, assuming the null hypothesis, of a result at least as extreme as observed.'),
 ('Statistical power', 'Probability that a test detects a real effect of a given size (1 − β).'),
 ('Type I / Type II error', 'Type I: false positive (rejecting a true null). Type II: false negative (missing a real effect).'),
 ('Central limit theorem', 'Means/sums of many independent finite-variance variables tend to a normal distribution.'),
 ('Monte Carlo method', 'Using random sampling to compute quantities (integrals, uncertainty distributions); error ∝ 1/√N.'),
 ('Bootstrap', 'Resampling the data with replacement to estimate the uncertainty of any statistic.'),
 ('Maximum likelihood', 'Choosing parameters that make the observed data most probable; equals least squares for Gaussian errors.'),
 ('χ² and reduced χ²', 'Weighted sum of squared residuals; χ²/(N − p) ≈ 1 when model and uncertainties are consistent.'),
 ('Residual', 'Data minus model value at each point. Look for structure.'),
 ('Overfitting', 'Using more parameters than the data support: fits noise, poor prediction, inflated uncertainty.'),
 ('Interpolation vs extrapolation', 'Estimating inside the data range vs outside it (far riskier).'),
 ("Runge's phenomenon", 'Oscillation of high-degree polynomial interpolants near the ends with equally spaced nodes.'),
 ('Cubic spline', 'Piecewise cubic interpolant with continuous first and second derivatives.'),
 ('Machine epsilon', 'Relative spacing of floating-point numbers: ≈2.2×10⁻¹⁶ for double precision.'),
 ('Catastrophic cancellation', 'Loss of significant digits when subtracting nearly equal numbers.'),
 ('Condition number', 'How much a problem amplifies relative input errors into output errors.'),
 ('Stiff ODE', 'A system with widely different time scales; explicit solvers need tiny steps; use implicit methods.'),
 ('Nyquist frequency', 'Half the sampling rate; higher frequencies alias.'),
 ('Spectral leakage', 'Spreading of a tone into neighboring FFT bins when the record isn\'t an integer number of periods.'),
 ('ENBW', 'Equivalent noise bandwidth of a filter/window: the width of a rectangle passing the same noise power.'),
 ('Allan deviation', 'Stability statistic from differences of adjacent averages; reveals noise types vs averaging time.'),
 ('Randomization (experiments)', 'Random run order so unknown drifts and factors don\'t bias comparisons.'),
 ('Robust statistic', 'Estimate insensitive to outliers (median, MAD, trimmed mean).'),
 ('Heteroscedasticity', 'Uncertainty that varies across the data; requires weighted fits.'),
]
for i, (f, b) in enumerate(C): CARD(f'cd-{i+1}', f'**{f}**', b)

# =====================================================================
U('oralm', 'Oral practice: methods', '🎓', "Explain methods out loud, as a committee would ask.")
OR('om-1', r"Explain Monte Carlo uncertainty propagation and when you'd use it instead of the GUM linear method.",
   r"""Model y = f(x). Assign each input a probability distribution (normal from certificates, rectangular from bounds, arcsine for cyclic errors), including correlations. Draw many (10⁵–10⁶) input sets with a good PRNG (record the seed), compute y for each, and summarize: mean, SD, shortest 95% coverage interval. Repeat to check convergence (standard error ∝ 1/√N). Use it when the model is nonlinear over the input range (tilt cosine error), when an input distribution dominates and is non-normal (arcsine ghost), or when the output distribution is asymmetric; it also validates the linear method.""",
   ['Model and input distributions', 'Correlations', 'Sample many times, record seed', 'Summarize output distribution', 'Check convergence', 'When: nonlinear, non-normal dominant, asymmetric'], d=2)
OR('om-2', r"What is the difference between standard deviation, standard error, and a confidence interval? When would you show each as error bars?",
   r"""SD: spread of individual measurements (data variability). SEM = SD/√N: uncertainty of the mean. CI: interval from a procedure with stated coverage, e.g. mean ± t·SEM (95%). Show SD to describe variability of the population/readings; SEM or CI to compare means or show how well a value is known. Always state which, and N. For a final reported value use the combined standard uncertainty (with Type B terms), or an expanded uncertainty with its k.""",
   ['SD definition', 'SEM definition and √N', 'CI and coverage', 'When to use each', 'Always label bars', 'Combined/expanded for final results'], d=2)
OR('om-3', r"How would you interpolate a temperature-dependent index measured at 10 temperatures to arbitrary temperatures, and what would you watch out for?",
   r"""Prefer a physically motivated smooth fit (low-order polynomial in T or a temperature-dependent Sellmeier, chosen by residuals, reduced χ² and AIC/BIC) over exact interpolation, since data have noise. If interpolating, use a cubic spline or PCHIP, not a high-degree polynomial (Runge). Propagate uncertainty via the fit covariance. Don't extrapolate beyond 77–300 K without physics. Check residuals for structure, and validate by leaving points out (cross-validation/jackknife).""",
   ['Fit vs interpolate', 'Model choice by residuals and AIC/BIC', 'Spline/PCHIP, avoid Runge', 'Uncertainty from covariance', 'No extrapolation', 'Cross-validation'], d=2)
OR('om-4', r"Explain how you'd get a phase-noise spectrum from your digitized beat note, naming the methods and pitfalls.",
   r"""Digitize with enough sample rate (Nyquist, anti-alias filter); extract phase via Hilbert transform (analytic signal) or I/Q demodulation, unwrap, remove the nominal carrier slope. Compute the PSD with Welch's method (segments, Hann window, overlap), scale by ENBW and sample rate to rad²/Hz; convert to ℒ(f) ≈ S_φ/2 in dBc/Hz, or S_ν = f²S_φ. Check: Parseval (integrated PSD = variance), the ADC noise floor, aliasing, leakage, window correction, and a known test signal. Integrate S_φ over a band for RMS phase; compute Allan deviation for long-term behavior.""",
   ['Sampling and anti-aliasing', 'Hilbert or I/Q phase, unwrap', 'Welch PSD with window and ENBW', 'Units: S_φ, ℒ, S_ν', 'Checks: Parseval, floor, test tone', 'Integrated phase and Allan deviation'], d=3)
