# Focus-friendly rewrites of the metrology lessons (every symbol defined, short sections).
BODY('voc-1', r"""
# Words committees listen for
These come from the two international guides: the **VIM** (vocabulary of metrology) and the **GUM** (Guide to the expression of Uncertainty in Measurement).

# Measurand
The exact quantity you intend to measure, with every condition stated.
- Too vague: "the index of fused silica."
- Good: "the absolute phase index of sample FS-01 at 193.414 THz, at 77.0 K, in vacuum, for x-polarized light."

Missing conditions are a hidden source of uncertainty.

# Error vs uncertainty
- **Error** = your result minus the true value. You can never know it exactly, because you don't know the true value.
- **Uncertainty** = how spread out the plausible values are, usually given as a standard deviation. You **can** evaluate it.

Report uncertainty, not "error".

# Accuracy, trueness, precision
- **Accuracy:** how close a result is to the true value (a general word).
- **Trueness:** how close the **average** of many results is to the true value. Hurt by systematic errors.
- **Precision:** how close repeated results are to **each other**. Hurt by random errors.

# Repeatability vs reproducibility
- **Repeatability:** same setup, same day, short time.
- **Reproducibility:** conditions changed (realigned, remounted, another day, another lab). Usually larger, because it exposes hidden systematic effects.

# More terms
- **Resolution:** the smallest change an instrument can show. A 24-bit digitizer has fine resolution but can still be inaccurate.
- **Bias:** an estimate of the systematic error.
- **Correction:** a value you add to remove a known effect. The correction's own uncertainty stays in your budget.
- **Sensitivity coefficient** $c_i$: how much the result moves per unit change of input $i$.

# Start with a model
Write the result as a function of its inputs, including corrections:
$$y=f(x_1,\dots,x_N)$$
- $y$ = result; $x_1\dots x_N$ = inputs; $f$ = the formula.

For sample in/out: $n=1+\Delta\text{OPD}/L$ ($n$ = index, $\Delta\text{OPD}$ = optical path change, $L$ = thickness). Each input has its own model behind it.
""")

BODY('types-1', r"""
# Random errors
They change unpredictably from one reading to the next: detector noise, laser phase noise, vibration, air turbulence.
- They **average down**. For independent readings, by $1/\sqrt N$ ($N$ = number of readings).

# Systematic errors
They stay the same (or change predictably) between readings: a wrong calibration, a tilted sample (cosine error), air index, a temperature-sensor offset, a cyclic error at a fixed phase.
- They **don't average down**.
- You find them by **changing something** and seeing if the result moves.

# Drift
A slowly changing offset (temperature, laser frequency, mount creep).
- Looks systematic over minutes and random over days.
- Find it with time series, the Allan deviation, and interleaving: A–B–A–B.

# Blunders
Mistakes: wrong units, swapped digits, air wavelength used as vacuum wavelength. They're not uncertainty. Find them and fix them.

# GUM Type A and Type B
These describe **how you evaluated** an uncertainty, not what kind of error it is.
- **Type A:** from statistics of repeated readings (standard deviation, fit residuals).
- **Type B:** from anything else: calibration certificates, datasheets, physics, judgment.

A systematic effect can be Type A (if you vary it on purpose and measure the scatter). A random one can be Type B (noise level from a datasheet). Both are combined the same way.

# Turning a systematic into a random error
Some systematic errors depend on something you can vary.

:::tip Example: your etalon ghost
The ghost reflection in your slab adds a phase error of about $R\sin2\varphi$ ($R$ = face reflectance, $\varphi$ = phase), which changes with laser frequency.
- At one frequency: a fixed bias.
- Scanning over a full free spectral range: it averages toward zero and shows up as scatter.

Design the experiment so errors you can't remove become random, then average them.
:::
""")

BODY('stats-1', r"""
# From readings to an uncertainty
Take $N$ independent readings $q_1,\dots,q_N$.

**Mean:**
$$\bar q=\frac1N\sum_k q_k$$

**Sample standard deviation** (spread of single readings):
$$s=\sqrt{\frac{1}{N-1}\sum_k(q_k-\bar q)^2}$$

**Standard uncertainty of the mean:**
$$u(\bar q)=\frac{s}{\sqrt N}$$

- $\bar q$ = mean; $s$ = standard deviation; $N-1$ = degrees of freedom.
- Why $N-1$? The mean was estimated from the same data, which uses up one piece of information.

:::warn Independence matters
If readings are correlated (slow drift, lock residuals), $s/\sqrt N$ is too optimistic. Average in blocks longer than the correlation time, or use the Allan deviation.
:::

[[widget:avgsim]]

# Confidence intervals
For a normal (bell-curve) distribution:
- $\pm1u$ covers 68%; $\pm2u$ covers 95.4%; $\pm3u$ covers 99.7%.

With few readings, use **Student's t** instead of 2:
$$\bar q\pm t_{0.975,\nu}\,\frac{s}{\sqrt N}\qquad(95\%)$$
$t_{0.975,\nu}$ for $\nu$ degrees of freedom: 12.71 (ν=1), 4.30 (2), 2.78 (4), 2.26 (9), 2.09 (19), 2.01 (50), 1.96 (very many).

# How sure is the uncertainty?
With $N$ readings, $s$ itself is uncertain by about $1/\sqrt{2(N-1)}$:
- 10 readings → ±24%. 50 readings → ±10%.
- So quote an uncertainty from 10 readings to one significant figure.

# Expanded uncertainty
$$U=k\,u_c$$
- $u_c$ = combined standard uncertainty; $k$ = coverage factor (2 gives about 95%).
- Always say which $k$ you used.
""")

BODY('typeb-1', r"""
# Turning a bound into a standard uncertainty
Often you only know something like "within ±0.1 K". Pick a distribution that matches what you know, then divide by the right number.

$a$ = half-width of the range of possible values.

| What you know | Distribution | Standard uncertainty $u$ |
|---|---|---|
| Certificate: $U$ with $k=2$ | normal | $U/2$ |
| Certificate: 95% interval $\pm a$ | normal | $a/1.96$ |
| Only bounds $\pm a$, anywhere inside equally likely | rectangular | $a/\sqrt3$ |
| Bounds $\pm a$, middle more likely | triangular | $a/\sqrt6$ |
| A sine wave of amplitude $a$ at unknown phase | U-shaped (arcsine) | $a/\sqrt2$ |
| Display or ADC step $q$ (rounding) | rectangular | $q/\sqrt{12}$ |
| Datasheet "typical" value | judgment | state your assumption |

# Examples from your bench
- **Wavemeter spec ±50 MHz**, nothing else stated: rectangular, $u=50/\sqrt3=29$ MHz.
- **Cyclic phase error** of amplitude 8 nm (etalon ghost, polarization leakage): a sine at unknown phase → $u=8/\sqrt2=5.7$ nm.
- **ADC step** $q$: $q/\sqrt{12}$, if the signal spans many steps.
- **Temperature sensor "±0.1 K"**: rectangular unless the certificate says otherwise → 0.058 K.
- **Micrometer ±1 µm**: rectangular → 0.58 µm. But ask whether that covers the whole measurement (contact force, temperature, flatness).

:::warn Read datasheets skeptically
"Accuracy" can mean the worst case over a temperature range, a typical value, or one standard deviation. When unsure, take the more conservative reading and write down your assumption.
:::
""")

BODY('prop-1', r"""
# The basic rule
For a result $y=f(x_1,\dots,x_N)$ with input uncertainties $u(x_i)$:
$$u_c^2(y)=\sum_i c_i^2\,u^2(x_i)\;+\;2\sum_{i<j}c_ic_j\,u(x_i)\,u(x_j)\,r(x_i,x_j)$$
- $u_c$ = combined standard uncertainty of $y$.
- $c_i=\partial f/\partial x_i$ = **sensitivity coefficient** of input $i$.
- $r(x_i,x_j)$ = **correlation coefficient** between two inputs, from −1 to +1.

# Three cases
- **Uncorrelated** ($r=0$): add the contributions $c_iu(x_i)$ **in quadrature** (square, sum, square root).
- **Fully correlated** ($r=+1$): contributions **add directly**.
- **Anti-correlated** ($r=-1$): they **subtract**. That's how a differential design cancels errors.

# Shortcuts
- **Sum or difference** $y=x_1\pm x_2$: $u_y^2=u_1^2+u_2^2$.
- **Product, quotient, power** $y=C\,x_1^a\,x_2^b$:
$$\left(\frac{u_y}{y}\right)^2=\left(a\frac{u_1}{x_1}\right)^2+\left(b\frac{u_2}{x_2}\right)^2$$
  Relative uncertainties add in quadrature, each multiplied by its exponent.
- **Logarithm** $y=\ln x$: $u_y=u_x/x$.

# Correlation is more common than you think
- Two results using the **same** calibration (same thermometer, same laser frequency) are correlated.
- $n$ and $L$ fitted from the same data are usually **anti**-correlated: a longer $L$ forces a smaller $n-1$. Report their covariance.
- Sample in vs out with the same laser cancels the shared parts. That's by design.

# When the simple rule fails: Monte Carlo
Use Monte Carlo (GUM Supplement 1) when:
- the formula is strongly curved over the uncertainty range, or
- one input dominates and isn't bell-shaped (a big cyclic error), or
- the result's distribution is lopsided.

How: draw $10^5$–$10^6$ random values for each input, compute $y$ each time, and read the spread of the results.

:::tip Example: tilt
Optical path through a tilted slab grows as $\theta^2$ ($\theta$ = tilt angle). At $\theta=0$ the slope is zero, so the simple rule gives **zero** uncertainty. Wrong: tilt always adds a positive bias. Use the second-order term or Monte Carlo.
:::
""")

BODY('comb-1', r"""
# From budget to a reported number
1. **Model:** $y=f(x_i)$, including corrections.
2. **Inputs:** estimate each $x_i$, its standard uncertainty $u(x_i)$ (Type A or B), and its degrees of freedom $\nu_i$.
3. **Sensitivities:** $c_i=\partial f/\partial x_i$; contributions $u_i(y)=|c_i|\,u(x_i)$.
4. **Combine** (including correlations) to get $u_c$.
5. **Effective degrees of freedom** (Welch–Satterthwaite):
$$\nu_\text{eff}=\frac{u_c^4}{\sum_i u_i(y)^4/\nu_i}$$
   Type B terms usually get $\nu_i=\infty$ (they drop out of the sum).
6. **Expand:** $U=k\,u_c$, with $k$ from Student's t at $\nu_\text{eff}$ (often about 2).
7. **Report.**

# Writing the result
- Round the uncertainty to **one or two significant figures**.
- Round the value to the **same decimal place**.
- Short form: $n=1.444\,024\,3(12)$ means $u_c=1.2\times10^{-6}$ in the last digits.
- Long form: $n=1.444\,024\,3\pm0.000\,002\,4$ ($k=2$, about 95%).
- State the conditions (frequency, temperature, vacuum, polarization) and give the budget.

# Budget table columns
Source · Type (A/B) · distribution · estimate · $u(x_i)$ · $c_i$ · $u_i(y)$ · $\nu_i$ · notes.

:::tip
Sort by contribution. The top two or three rows usually set the answer.
:::
""")

BODY('budget-1', r"""
# Bottom-up: what will my uncertainty be?
List **every** effect. Brainstorm by category: source, beam path, sample, detection, environment, analysis, definition. Then:
1. Write the measurement equation and every correction.
2. Find the sensitivity of the result to each input (a derivative, or perturb a simulation).
3. Size each input's uncertainty and say where the number came from.
4. Sort by contribution.

:::tip Why the biggest term matters most
Contributions add in quadrature. A term 30% the size of the largest adds only about 4% to the total. Fix the biggest one first.
:::

# Top-down: what must each part achieve?
Start from your target, e.g. $u_c(n)=1\times10^{-7}$, and **share it out**.
- With $N$ similar terms, each can be about $\text{target}/\sqrt N$.
- Give hard-to-improve items a bigger share; tighten the cheap ones.
- The shares become specs: thickness to 2 nm, optical path to 1 nm, temperature to 10 mK, tilt below 0.8 mrad.

[[widget:nbudget]]

# Worst case vs root-sum-square
- **Root-sum-square (RSS):** independent effects rarely all peak together. The standard for uncertainty.
- **Worst case:** add the limits directly. Used for guarantees and tolerances, or when effects are correlated. Always bigger than RSS.

# Budgets drive design
- If **length** dominates, every nanometer of length capability beats any phase improvement.
- If **temperature** dominates, a thicker sample doesn't help: $(dn/dT)\,\delta T$ doesn't depend on thickness.
- Optical path and length terms shrink as $1/L$ ($L$ = thickness). Tilt and temperature terms don't. Inhomogeneity and gradients get worse in bigger samples.

# Keep it honest
Update the budget when the setup changes. If day-to-day scatter is bigger than predicted, something is missing.
""")

BODY('noise-1', r"""
# Averaging only helps white noise
Averaging $N$ independent samples divides **white** noise (noise that's the same at all frequencies) by $\sqrt N$.

Real data also have:
- **Flicker (1/f) noise:** doesn't average down; sets a floor.
- **Random walk:** gets worse with longer averaging.
- **Drift:** gets worse with longer averaging.

# The Allan deviation
Average your data in blocks of length $\tau$ (the averaging time). Then compare **neighboring** blocks:
$$\sigma_y^2(\tau)=\tfrac12\left\langle(\bar y_{k+1}-\bar y_k)^2\right\rangle$$
- $\bar y_k$ = average of block $k$; $\langle\,\rangle$ = average over all neighboring pairs.
- $\sigma_y(\tau)$ = Allan deviation at averaging time $\tau$.

On a log–log plot, the slope tells you which noise dominates:

| Noise type | Slope of $\sigma_y(\tau)$ |
|---|---|
| white or flicker phase | $\tau^{-1}$ |
| white frequency | $\tau^{-1/2}$ |
| flicker frequency | flat |
| random walk | $\tau^{+1/2}$ |
| linear drift | $\tau^{+1}$ |

**The bottom of the curve is your best averaging time.** Averaging longer makes things worse.

[[widget:allan]]

# Signal-to-noise limits phase
A sine wave with added noise has phase uncertainty
$$\sigma_\varphi\approx\frac{1}{\sqrt{2\,\text{SNR}}}\ \text{radians}$$
- SNR = signal power ÷ noise power in your measurement bandwidth.
- Convert to optical path: $\sigma_\varphi\lambda/2\pi$ ($\lambda$ = wavelength).
- Example: 60 dB SNR → 0.7 mrad → 0.17 nm at 1550 nm.
- Narrowing the bandwidth (longer averaging, lock-in) raises the SNR.

# Detector noise
- **Shot noise:** $i_n=\sqrt{2qIB}$ ($q$ = electron charge, $I$ = photocurrent, $B$ = bandwidth). Grows with light, but slower than the signal.
- **Thermal (Johnson) noise:** $\sqrt{4kTB/R}$ ($k$ = Boltzmann constant, $T$ = temperature, $R$ = resistance).
- **Balanced detection** cancels laser intensity noise (your cryostat interferometer uses it).
- **Heterodyne + I/Q demodulation** measures phase at 80 MHz, far from low-frequency noise.
""")

BODY('fit-1', r"""
# Fitting a straight line
Fit $y=a+bx$ to $N$ points, each with uncertainty $\sigma$:
$$u(b)=\frac{\sigma}{\sqrt{\sum(x_i-\bar x)^2}}$$
- $a$ = intercept; $b$ = slope; $x_i$ = x value of point $i$; $\bar x$ = average x.
- $u(b)$ = slope uncertainty.

:::tip Spread your x values
The slope uncertainty shrinks with how **spread out** the x values are, not just with how many points you have. Put points at both ends of the range, plus a few in the middle to check for curvature.
:::

**Slope and intercept are correlated** unless $\bar x=0$. Fit against $x-\bar x$ to make them independent.

If you don't know $\sigma$, estimate it from the residuals: $s^2=\frac{1}{N-p}\sum r_i^2$ ($r_i$ = residual of point $i$, $p$ = number of fitted parameters).

# Is the fit any good?
$$\chi^2=\sum_i\frac{(y_i-f(x_i))^2}{\sigma_i^2},\qquad \chi^2_\nu=\frac{\chi^2}{N-p}$$
- $y_i$ = data; $f(x_i)$ = model; $\sigma_i$ = uncertainty of point $i$.
- $\chi^2_\nu$ = **reduced chi-squared**.

How to read it:
- About 1: model and error bars are consistent.
- Much bigger than 1: wrong model, underestimated errors, or outliers.
- Much smaller than 1: overestimated errors, or too many parameters.

# Look at the residuals
Patterns mean missing physics:
- **Periodic** residuals vs frequency → an etalon ghost.
- **Curved** residuals in $n(T)$ → you need a higher-order term.

Use **weighted fits** ($1/\sigma_i^2$ weights) when points have different uncertainties.

# Don't overfit
Every extra parameter lowers $\chi^2$, even if it's fitting noise. Keep it only if the improvement is real: check $\chi^2_\nu$, an F-test, or AIC/BIC.

# In your project
dn/dT is the slope of $n(T)$; a temperature-dependent Sellmeier is a many-parameter fit; echo delays vs frequency give $n_gL$. Each needs parameter uncertainties **and** their correlations.
""")

BODY('syst-1', r"""
# Hidden errors don't announce themselves
Find them by **changing things that shouldn't matter** and **comparing with things you trust**.

# Tricks that expose systematic errors
- **Reversal:** flip or rotate the sample, swap arms, reverse the scan, change polarization. Real physics doesn't change; many errors do.
- **Substitution:** put a reference sample of known index in the same spot. The difference cancels apparatus errors.
- **Null measurement:** measure something that should be zero (sample out vs sample out).
- **Vary parameters:** thickness, power, beam position, alignment, temperature ramp rate, averaging time. A trend reveals a dependence.
- **Thickness series:** surface effects don't grow with thickness, so plot optical path vs $L$.
- **Independent method:** a prism refractometer shares few errors with an interferometer.
- **Blind analysis:** hide the final number (add a secret offset) until the analysis is frozen, so you can't nudge it toward what you expect.
- **Interlab comparison:** compare with another lab measuring the same piece.

# Do two results agree?
$$E_n=\frac{|x_1-x_2|}{\sqrt{U_1^2+U_2^2}}$$
- $x_1$, $x_2$ = the two results; $U_1$, $U_2$ = their expanded ($k=2$) uncertainties.
- $|E_n|\le1$: they agree. Above 1: they disagree, or a shared error is missing.

# Outliers
- Don't delete points because they're inconvenient.
- Investigate. Use a stated rule (like Grubbs' test) only with a physical reason, and report what you removed.
""")

BODY('interf-1', r"""
# Geometry errors
- **Cosine error:** measuring at an angle $\theta$ to the true direction: $\delta L\approx L\theta^2/2$. Always makes the reading too long. Align by back-reflection.
- **Abbe error:** measuring a motion at an offset $h$ from where it happens, with an angular error $\theta$: $\delta\approx h\theta$. This is **first order** in angle, so much worse. Keep the measurement line on the line of motion.
- **Wedge:** if the sample is slightly wedged, its thickness changes as the beam moves. The beam must hit the same spot every time.

($L$ = length, $h$ = offset, $\theta$ = small angle.)

# Environment errors
- **Thermal expansion:** $\delta L=\alpha L\,\delta T$ ($\alpha$ = expansion coefficient, $\delta T$ = temperature change). Steel: 12×10⁻⁶ K⁻¹, so 12 nm per 100 mm per 0.01 K. Invar about 1×10⁻⁶; fused silica 0.55×10⁻⁶.
- **Dead path:** if the arms differ in length by $\Delta\ell$, laser frequency jitter $\delta\nu$ becomes phase noise:
$$\delta\varphi=\frac{2\pi\,\delta\nu\,\Delta\ell}{c}$$
  In air, changes in the air's index add more.
- **Air index:** about −0.93×10⁻⁶ per K, +2.7×10⁻⁹ per Pa. Vacuum removes it.
- **Vibration and turbulence:** random phase noise.

# Optics and detection errors
- **Cyclic (periodic) errors:** a stray field (polarization leakage, a ghost reflection) adds to the main one. The phase error repeats with the measured phase. Size: about $\epsilon$ radians, where $\epsilon$ = stray field ÷ main field.
- **Beam effects:** the Gouy phase of a focused beam, beam walk, and diffraction.
- **Fringe-order errors:** a wrong whole number of fringes is a full-wavelength error. Guard against it with synthetic wavelengths and sanity checks.
- **Electronics:** I/Q gain and phase imbalance (also a cyclic error), ADC steps, offsets, timing between channels.

# Frequency
For a fixed fringe count, the fractional path error equals the fractional frequency error: $\delta\text{OPD}/\text{OPD}=\delta\nu/\nu$. With the comb lock, negligible.
""")

BODY('trace-1', r"""
# Why should anyone believe your number?
A result is **traceable** when it links to an SI unit through a documented, unbroken chain of calibrations, each with a stated uncertainty. "I used a good instrument" isn't traceability.

# Your length chain
The meter is defined through the speed of light $c$, so length comes from frequency ($\lambda=c/\nu$):
- comb ← $f_\text{rep}$ and $f_\text{ceo}$ (repetition rate and offset frequency)
- ← RF reference ← GPS-disciplined oscillator ← GPS satellites ← national time scale.

A GPS-disciplined oscillator reaches about $10^{-12}$ (fractional) over a day, far beyond what your index needs. Keep the lock logs and reference specs as documentation.

# Your temperature chain
- The ITS-90 temperature scale, through a calibrated sensor with a certificate.
- Plus your setup's own effects: thermal contact, self-heating, gradients.
- Check points:
  - Liquid nitrogen boils at 77.355 K at 101.325 kPa. It shifts about 0.09 K per kPa, so record the barometric pressure.
  - Water's triple point is 273.16 K.

# Your mechanical length chain
Micrometers and coordinate-measuring machines trace through gauge blocks, corrected to 20 °C (the reference temperature for length).

# Calibration in practice
- A calibration gives the relation between reading and reference, **with its uncertainty**. It doesn't make the instrument "right".
- Drift between calibrations belongs in the budget.
- **Check standard:** a stable sample you measure regularly and plot over time (a control chart). It catches changes in your apparatus.
- **Decision rules:** when comparing with a spec, include the uncertainty (guard bands).
""")
