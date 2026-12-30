# Focus-friendly rewrites of the methods lessons.
BODY('desc-1', r"""
# Where is the middle?
- **Mean** $\bar x=\frac1N\sum x_i$: the average. Great for well-behaved data; pulled by outliers. ($x_i$ = value $i$, $N$ = number of values.)
- **Median:** the middle value when sorted. **Robust**: one wild value barely moves it.
- **Mode:** the most common value (the peak of a histogram).
- **Weighted mean** for measurements of different quality:
$$\bar x_w=\frac{\sum w_ix_i}{\sum w_i},\qquad w_i=\frac{1}{\sigma_i^2}$$
  $\sigma_i$ = uncertainty of value $i$. The result's uncertainty is $1/\sqrt{\sum w_i}$.

# How spread out?
**Standard deviation (SD):**
$$s=\sqrt{\frac{1}{N-1}\sum_i(x_i-\bar x)^2}$$
- Use $N-1$ when the mean came from the same data (one piece of information is used up). With the true mean known, use $N$.

**Standard error of the mean (SEM):** $s/\sqrt N$. How well you know the **mean**, not how spread the data are.

**Other spread measures:**
- **Range:** largest minus smallest.
- **Interquartile range (IQR):** the spread of the middle 50%.
- **Median absolute deviation (MAD):** median of $|x_i-\text{median}|$. Robust. For normal data, $\text{SD}\approx1.4826\times\text{MAD}$.
- **RMS:** $\sqrt{\text{mean of }x^2}$. With an offset: $\text{RMS}^2=\text{SD}^2+\text{mean}^2$.

# Shape
- **Skewness:** lopsidedness (a long right tail is positive).
- **Kurtosis:** how heavy the tails are. Normal = 3. Heavy tails mean more outliers than a bell curve predicts.

:::warn Label your error bars
±1 SD (spread of data), ±1 SEM (how well the mean is known), or a 95% confidence interval. They differ by factors of $\sqrt N$ and about 2.
:::

# Outliers
- Investigate before removing anything.
- Use a stated rule (Grubbs, Chauvenet) or robust statistics (median, MAD) instead of deleting.
- Report what you removed.
""")

BODY('dist-1', r"""
# Density and cumulative
- **pdf** $p(x)$ = probability density: probability per unit of $x$.
- **cdf** $F(x)$ = probability of getting a value ≤ $x$. Runs from 0 to 1.
- Counting variables (0, 1, 2, …) have a **pmf** (probability for each value).

# The shapes you'll meet
$\mu$ = mean, $\sigma$ = standard deviation.

| Distribution | Where it shows up | Mean, variance |
|---|---|---|
| Normal (bell curve) | sums of many small effects, white noise | $\mu$, $\sigma^2$ |
| Uniform on $[a,b]$ | rounding, ADC steps, "only bounds known" | $(a+b)/2$, $(b-a)^2/12$ |
| Binomial ($n$ trials, probability $p$) | successes out of $n$ tries | $np$, $np(1-p)$ |
| Poisson (mean $\lambda$) | counts: photons, events | $\lambda$, $\lambda$ (shot noise) |
| Exponential | waiting times, lifetimes | $1/\lambda$, $1/\lambda^2$ |
| Lorentzian (Cauchy) | resonance and laser line shapes | **undefined** (heavy tails) |
| χ² with ν degrees of freedom | sums of squared normals; fit quality | $\nu$, $2\nu$ |
| Student t | mean with an estimated SD, few samples | like normal, heavier tails |
| Arcsine (U-shaped) | a sine wave sampled at random phase | 0, $a^2/2$ ($a$ = amplitude) |

**Normal coverage:** ±1σ 68.3%, ±2σ 95.4%, ±3σ 99.73%; 95% needs ±1.96σ.
**Width:** full width at half maximum = $2.355\sigma$.

[[sim:mt-dist]]

# Central limit theorem
Add up (or average) many independent random values with finite variance, and the result becomes **normal**, whatever their own shape.
- That's why Gaussian noise models usually work.
- One big non-Gaussian term (a large cyclic error) breaks it.

[[sim:mt-clt]]

# Law of large numbers
The sample mean approaches the true mean as $N$ grows, as long as the mean exists. It doesn't for the Lorentzian: averaging Lorentzian samples never settles down.
""")

BODY('infer-1', r"""
# Confidence intervals
A **95% confidence interval** comes from a procedure that captures the true value in 95% of repeated experiments.

It does **not** mean "95% chance the true value is in this interval". That's a Bayesian credible interval.

# Testing an idea: the vocabulary
- **Null hypothesis H₀:** nothing is going on (e.g., the index didn't change after thermal cycling).
- **Alternative H₁:** there is an effect.
- **Test statistic:** a number computed from the data, e.g. $t=(\bar x-\mu_0)/(s/\sqrt N)$, with $\bar x$ = sample mean, $\mu_0$ = value under H₀, $s$ = SD, $N$ = sample size.
- **p-value:** if H₀ were true, the probability of a result at least this extreme. **Not** the probability that H₀ is true.
- **Significance level α** (often 0.05): reject H₀ if $p<\alpha$.
- **Type I error:** a false positive (rejecting a true H₀). Rate = α.
- **Type II error:** a false negative (missing a real effect). Rate = β.
- **Power** = $1-\beta$: the chance of detecting a real effect.
- **Effect size** $d$: how big the effect is, in units of the SD.

[[sim:mt-power]]

# Common tests
- **t-test:** compare means (one sample, two samples, or paired).
- **χ² goodness of fit:** data vs model with known uncertainties.
- **F-test:** compare variances, or a simpler vs a bigger model.
- **Kolmogorov–Smirnov:** compare whole distributions.
- **Rank tests** (Wilcoxon, Mann–Whitney): work without assuming a normal distribution.

# Traps
- **Many tests:** test 20 things at α = 0.05 and expect one false positive. Correct for it (Bonferroni: use α/20) or plan your tests in advance.
- **p-hacking:** trying analyses until p < 0.05.
- **Significant isn't important:** with huge $N$, tiny effects become "significant". Compare the effect size with what matters.
- **Low power:** a non-significant result says little; a significant one is more likely a fluke or an exaggeration.
""")

BODY('corr-1', r"""
# Do two things move together?
**Covariance:**
$$\text{cov}(x,y)=\frac{1}{N-1}\sum_i(x_i-\bar x)(y_i-\bar y)$$
**Pearson correlation:**
$$r=\frac{\text{cov}(x,y)}{s_x\,s_y}\quad(\text{from }-1\text{ to }+1)$$
- $\bar x$, $\bar y$ = means; $s_x$, $s_y$ = standard deviations.

What it means:
- $r$ measures **straight-line** association only. A perfect U-shape can give $r=0$.
- **Spearman's ρ** uses ranks: catches any steady rise or fall.
- **R²** = fraction of the variation in $y$ explained by the model. For a straight-line fit, $R^2=r^2$.

[[sim:mt-corr]]

:::warn Correlation isn't causation
Lab temperature can drive both your index reading and your laser frequency. They'll correlate without one causing the other.
:::

**Anscombe's quartet:** four data sets with identical means, SDs, $r$ and fit line, but completely different shapes. Always plot the data.

# Fitting vocabulary
- **Residual:** data minus model. Plot it against everything.
- **Leverage:** points far out in x pull the fit hard.
- **Heteroscedasticity:** uncertainty that changes across the data → use a **weighted** fit.
- **Errors in x too:** ordinary least squares flattens the slope. Use **orthogonal distance regression (ODR)**, Deming or York regression.
- **Nonlinear least squares** (Levenberg–Marquardt): iterative, needs starting guesses, can get stuck in local minima.

# Likelihood
- **Likelihood** $\mathcal L(\theta)$ = probability of your data, viewed as a function of the parameters $\theta$.
- **Maximum likelihood:** choose the $\theta$ that makes the data most probable.
- For Gaussian errors this is exactly **least squares** (minimizing χ²). For low photon counts, use the Poisson likelihood instead.
- For one parameter, the 1σ interval is where χ² rises by 1 above its minimum.
""")

BODY('bayes-1', r"""
# Updating what you know
**Bayes' theorem:**
$$p(\theta\mid D)=\frac{p(D\mid\theta)\,p(\theta)}{p(D)}$$
Read it as: **posterior ∝ likelihood × prior.**
- $\theta$ = the parameter (e.g., the index); $D$ = your data.
- **Prior** $p(\theta)$: what you knew before (e.g., literature index ± 2×10⁻⁵).
- **Likelihood** $p(D\mid\theta)$: how probable your data are for each value of $\theta$.
- **Posterior** $p(\theta\mid D)$: what you know after the data.
- $p(D)$: a normalizing number.

# Useful facts
- With a Gaussian prior and Gaussian data, the posterior is the **inverse-variance weighted mean** of the two. Strong data swamp a weak prior.
- **Credible interval:** the range holding the parameter with a stated probability (given your model and prior).

# The base-rate trap
A 99%-accurate test for something rare (1 in 1000) still gives **mostly false alarms**, because there are so many more healthy cases than real ones. Always multiply by the prior.

# MCMC
**Markov chain Monte Carlo** (e.g. Metropolis–Hastings, emcee) draws samples from a posterior you can't calculate directly. Histograms of the samples give each parameter's distribution and how parameters are correlated.

# Bayesian vs frequentist
- **Frequentist:** parameters are fixed; data are random. Tools: confidence intervals, p-values.
- **Bayesian:** parameters are uncertain; condition on the data. Tools: posteriors, credible intervals.
- With lots of data and a weak prior, they give nearly the same numbers.
- The GUM's Type B evaluations (assigning a distribution from knowledge) are Bayesian in spirit.
""")

BODY('mc-1', r"""
# Random numbers as a calculator
**Monte Carlo** methods use random samples to compute things that aren't random:
- **Integrals:** average the function at random points. Error falls as $1/\sqrt N$ ($N$ = number of samples) **in any number of dimensions**, while grids get hopeless in high dimensions.
- **Uncertainty propagation** (GUM Supplement 1): draw every input from its distribution, compute the result each time, look at the spread.
- **Simulations:** photon paths, noise, detector response.

[[sim:mt-pi]]

# Random-number generators
- A **PRNG** (pseudo-random number generator: Mersenne Twister, PCG, xorshift) is a formula that only looks random.
- Set the **seed** to make a run repeatable. Record it.
- Converting uniform numbers to other shapes: inverse-cdf (exponential: $-\ln u$, with $u$ uniform between 0 and 1), Box–Muller (normal), rejection sampling.

# Smarter sampling
- **Stratified / Latin hypercube:** spread samples evenly over each input's range. Fewer samples for the same accuracy.
- **Importance sampling:** sample more where the integrand matters, then reweight. Essential for rare events.
- **Quasi-Monte Carlo** (Sobol, Halton sequences): evenly spread points, error closer to $1/N$.

# Resampling your own data
- **Bootstrap:** draw $N$ points from your $N$ data **with replacement**, many times. Recompute the statistic each time. Its spread is the uncertainty. Works for medians, fit parameters, anything.
- **Jackknife:** leave one point out at a time.
- **Permutation test:** shuffle labels (before/after) to see what differences chance alone produces.
- **Block bootstrap:** for time series, resample blocks longer than the correlation time.
""")

BODY('interp-1', r"""
# Interpolation vs smoothing
- **Interpolation** passes exactly **through** every data point.
- **Smoothing** reduces noise and does **not** pass through every point.

# Interpolation methods
- **Nearest neighbor:** steps.
- **Linear:** straight lines between points. Error about $h^2|f''|/8$, where $h$ = point spacing and $f''$ = the function's curvature (second derivative). Halve the spacing, quarter the error.
- **Polynomial** through $N+1$ points: exact at the points, but with many evenly spaced points it swings wildly near the ends (**Runge's phenomenon**). Points bunched at the ends (Chebyshev nodes) fix it.
- **Cubic spline:** separate cubics joined smoothly (matching slope and curvature). The default choice.
- **Shape-preserving (PCHIP, Akima):** no overshoot between points. Use for data that must stay between limits or always rise (transmission, calibration curves).
- **Sinc (band-limited):** exact for properly sampled signals. Zero-padding an FFT does this.

[[sim:mt-runge]]

[[sim:mt-linint]]

# Extrapolation
Going beyond the data trusts the model completely.
- Polynomials and splines extrapolate badly.
- Physics-based models (a Sellmeier with real resonances) do better, but still state the valid range.

# Smoothing methods
- **Moving average:** simple; broadens peaks.
- **Savitzky–Golay:** fits a small polynomial in a sliding window; keeps peak heights and widths better. Can also give derivatives.
- **LOWESS/LOESS:** locally weighted fits; robust versions resist outliers.
- **Kernel smoothing**, smoothing splines.

:::warn Smoothed points aren't independent
Neighbors now share information. Don't fit them as if they were independent.
:::

# Changing the sample rate
- **Decimation** (fewer samples): low-pass filter first, or you'll alias.
- **Upsampling** by interpolation adds no new information.
""")

BODY('numer-1', r"""
# Floating point
- Double precision holds about **16 significant digits**. **Machine epsilon** $\varepsilon\approx2.2\times10^{-16}$ is the relative spacing between numbers near 1.
- **Round-off** builds up. Adding numbers of very different size loses the small ones (use pairwise or Kahan summation).
- **Catastrophic cancellation:** subtracting nearly equal numbers loses digits. Compute differences directly (e.g. work with $n-1$), use `log1p` and `expm1`.

:::warn
Single precision (about 7 digits) is **not enough** for $10^{-7}$ index work.
:::

# Derivatives
- **Forward difference:** error $\propto h$ ($h$ = step size). **Central difference:** error $\propto h^2$.
- Smaller isn't always better: noise grows as $\varepsilon/h$. There's a best step.
- Derivatives **amplify noise**. Smooth or fit first.

[[sim:mt-deriv]]

# Integrals
- **Trapezoid:** error $\propto h^2$. **Simpson:** error $\propto h^4$.
- **Gaussian quadrature:** exact for polynomials up to degree $2n-1$ with $n$ points.
- Adaptive methods put more points where the function changes fast.

[[sim:mt-quad]]

# Finding roots and minima
- **Bisection:** always works; gains one binary digit per step.
- **Newton's method:** digits double each step near the root, but needs a derivative and a good start; can diverge.
- **Secant / Brent:** robust compromises.
- **Optimization:** gradient descent (simple, slow), quasi-Newton (BFGS), **Levenberg–Marquardt** for least squares, Nelder–Mead (no derivatives). Problems with many valleys have **local minima**: try several starting points.

# ODE solvers
- **Euler:** first order; unstable for stiff problems.
- **RK4:** fourth order. **RK45:** adapts its step.
- **Stiff** systems (very different time scales, like laser rate equations) need implicit solvers.

# Conditioning
- **Condition number:** how much a problem magnifies input errors.
- Fitting nearly redundant parameters (like $n$ and $L$ together) is **ill-conditioned**: huge, correlated uncertainties.
- Solve least squares with **QR or SVD**, not $(A^TA)^{-1}$ ($A$ = design matrix), which squares the condition number.
""")

BODY('sig-1', r"""
# Sampling
- **Sample rate** $f_s$. **Nyquist frequency** = $f_s/2$.
- Anything above Nyquist **aliases** to $|f-kf_s|$ ($f$ = true frequency, $k$ = whole number). Filter before sampling.
- **Record length** $T=N/f_s$ ($N$ = number of samples) sets the frequency resolution, about $1/T$.
- **Bin spacing** of the FFT: $\Delta f=f_s/N$.
- **Zero padding** makes bins finer (interpolates) but doesn't improve resolution.
- **ADC bits** $n$: ideal SNR for a full-scale sine ≈ $6.02n+1.76$ dB; step noise = step/$\sqrt{12}$.

# The FFT
- The **DFT** treats your record as if it repeats forever. The **FFT** is a fast way to compute it.
- **Leakage:** a tone between bins smears into its neighbors, because the record's ends don't match up.
- **Windows** taper the ends:
  - Hann: good general choice.
  - Blackman–Harris: very low leakage.
  - Flat-top: accurate amplitudes.
  - Rectangular: sharpest peaks, worst leakage.
- Each window has an **equivalent noise bandwidth (ENBW)** (Hann: 1.5 bins) and a gain to correct for.

[[sim:mt-leak]]

# Spectra and units
- For **tones**: amplitude or power spectrum.
- For **noise**: **power spectral density (PSD)**, in units²/Hz. Divide power per bin by (ENBW × bin width).
- **Welch's method:** average the spectra of overlapping windowed segments to reduce scatter (costs resolution).
- **Phase noise units:** $S_\varphi(f)$ in rad²/Hz; $\mathcal L(f)\approx S_\varphi/2$ in dBc/Hz; frequency noise $S_\nu=f^2S_\varphi$ in Hz²/Hz. ($f$ = offset frequency.)
- **Parseval:** total power = area under the PSD. Integrate the PSD over a band for the RMS noise.

# Operations
- **Convolution** in time = multiplication in frequency (filters, instrument response).
- **Cross-correlation** finds time delays; the **autocorrelation** is the Fourier partner of the PSD.
- **FIR** filters (can have linear phase) vs **IIR** filters (efficient, nonlinear phase). Run a filter forward then backward for zero phase shift.
- **Hilbert transform** → analytic signal → instantaneous amplitude and phase (your phase pipeline).
- **Lock-in / I/Q:** multiply by cos and sin of a reference, low-pass, get amplitude and phase.
""")

BODY('doe-1', r"""
# Design words
- **Control:** a condition where the effect should be absent (sample out, reference sample, null measurement).
- **Replication:** repeat the **whole** procedure (realign, remount, new day), not just more readings.
- **Randomization:** random run order, so drifts and unknown factors can't line up with what you vary.
- **Blocking:** group runs by a nuisance factor (day, cooldown) and compare within each group.
- **Interleaving:** A–B–A–B (sample in/out) cancels linear drift.
- **Confounding:** two things changed together can't be separated (temperature ramp and time since alignment).
- **Factorial design:** vary several factors together on a planned grid ($2^k$ runs for $k$ factors at two levels). Reveals **interactions** that changing one factor at a time misses.
- **Blinding / blind analysis**, and **pre-registering** your analysis plan.
- **Sample size / power analysis:** choose $N$ from the smallest effect you need to detect.

:::tip Example from your project
Measuring at 300, 250, 200, 150, 77 K in that order on one cooldown ties temperature to time, so drift looks like temperature dependence. Interleave sample in/out at each point and repeat on warming.
:::

# Data habits
- Keep **raw data** untouched. Process with scripts, never by hand-editing.
- Record **metadata:** date, setup, settings, temperatures, laser lock state, software version, what changed.
- Use **version control** (git) and tag the code version behind each result.
- Put **units** in every column name. Say whether a wavelength is vacuum or air.
- **Significant figures:** uncertainty to 1–2 digits; value to match.
- **Plots:** label axes with units, say what error bars mean, show residuals, use log scales for things spanning decades, don't hide data with heavy smoothing.
- **Reproducibility:** anyone (including future you) can regenerate every figure from raw data and code.
""")
