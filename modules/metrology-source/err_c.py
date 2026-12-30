# =====================================================================
U('noise', 'Noise, averaging & Allan deviation', '〽️', "When averaging helps, noise types and their Allan slopes, drift, SNR-limited phase, and detector noise.")
L('noise-1', 'Averaging and its limits', 9, r"""
# 1/√N only for white noise
Averaging $N$ independent samples divides white noise by $\sqrt N$. Real data also contain **flicker (1/f)** noise, **random walk**, and **drift**, which don't average down, or get worse with longer averaging.

## Allan deviation
For a series of averages over time τ, $\sigma_y^2(\tau)=\tfrac12\langle(\bar y_{k+1}-\bar y_k)^2\rangle$: half the mean squared difference of **adjacent** averages. Unlike the standard deviation, it converges for drift-type noise and shows **which noise dominates at each τ** on a log–log plot:

| noise | slope of $\sigma_y(\tau)$ |
|---|---|
| white/flicker phase (PM) | $\tau^{-1}$ |
| white frequency (FM) | $\tau^{-1/2}$ |
| flicker FM | $\tau^{0}$ (floor) |
| random-walk FM | $\tau^{+1/2}$ |
| linear drift | $\tau^{+1}$ |

(The modified Allan deviation separates white from flicker PM.) For a measured **quantity** (your index or phase readings), the same analysis tells you the best averaging time: the bottom of the curve. Averaging longer than that makes things worse.

[[widget:allan]]

## SNR-limited phase
A sinusoid with additive noise, power signal-to-noise ratio SNR in the measurement bandwidth, has phase uncertainty
$$\sigma_\varphi\approx\frac{1}{\sqrt{2\,\text{SNR}}}\ \text{rad}.$$
OPD uncertainty: $\sigma_\varphi\lambda/2\pi$. 60 dB SNR in the detection bandwidth → $7\times10^{-4}$ rad → 0.17 nm at 1550 nm. Narrowing the bandwidth (longer averaging, lock-in) raises SNR.

## Detector noise
- **Shot noise:** $i_n=\sqrt{2qIB}$; shot-noise-limited SNR grows with power.
- **Thermal (Johnson):** $\sqrt{4kTB/R}$.
- **Balanced detection** cancels common-mode laser intensity noise (your cryostat MZI uses this).
- **Lock-in / I/Q demodulation** narrows the bandwidth around a carrier (80 MHz here), escaping 1/f noise at baseband.
""")
NQ('no-1', r"Phase readings have 2 mrad white noise each. Averaging 10,000 independent readings gives what uncertainty, in µrad?", 2e-3/sqrt(1e4)*1e6, 'µrad',
   r"$2\ \text{mrad}/100=20\ \mu$rad, if the noise stays white for that long.", "σ/√N.", tol=0.01, d=1)
NQ('no-2', r"SNR = 60 dB (power) in the detection bandwidth. Phase uncertainty $\sigma_\varphi=1/\sqrt{2\,\text{SNR}}$, in mrad?", 1/sqrt(2*1e6)*1e3, 'mrad',
   r"SNR = $10^6$. $\sigma_\varphi=1/\sqrt{2\times10^6}=7.1\times10^{-4}$ rad = 0.71 mrad.", "Convert dB to a ratio first.", tol=0.01)
NQ('no-3', r"What OPD (nm) does 0.71 mrad of phase correspond to at 1550 nm?", 0.71e-3*1550/(2*pi), 'nm',
   r"$0.71\times10^{-3}\times1550/2\pi=0.175$ nm.", "λφ/2π.", tol=0.01, d=1)
MC('no-4', r"On a log–log Allan plot of your index readings the curve falls as $\tau^{-1/2}$, flattens at 200 s, then rises as $\tau^{+1}$. What should you do?",
   r"Average for about 200 s per point and look for the drift source that dominates longer times",
   r"Average as long as possible, since the long-term rise is just a statistical fluctuation",
   r"Average for 1 s, since the shortest averaging time gives the smallest uncertainty for any type of noise",
   r"Ignore the Allan plot and use the standard deviation of the whole data set instead",
   r"White noise falls as $\tau^{-1/2}$; the minimum near 200 s marks where drift ($\tau^{+1}$) takes over. Use ~200 s blocks; interleave sample in/out faster than the drift; hunt the drift (temperature, laser, mounts).",
   "Find the bottom of the curve.", d=2)
MC('no-5', r"Why is the ordinary standard deviation a poor statistic for data with drift or flicker noise?",
   r"It keeps growing with the record length instead of converging, so it doesn't describe a fixed property",
   r"It underestimates the white noise by a factor of $\sqrt2$ in such data, and that factor can't be corrected afterwards",
   r"It cannot be computed for more than about a thousand data points",
   r"It ignores the mean value, which is the only thing affected by drift",
   r"For non-stationary noise the variance about the overall mean depends on how long you record. The Allan variance uses adjacent differences, which converge for these noise types.",
   "Does it converge?", d=2)
NQ('no-6', r"Shot-noise current for 1 mA of photocurrent in a 1 kHz bandwidth, $\sqrt{2qIB}$, in nA?", sqrt(2*1.602176634e-19*1e-3*1e3)*1e9, 'nA',
   r"$\sqrt{2(1.6\times10^{-19})(10^{-3})(10^3)}=0.57$ nA. SNR (current ratio) = 1 mA/0.57 nA ≈ 1.8×10⁶.", "√(2qIB).", tol=0.01)
MC('no-7', r"Why does demodulating at an 80 MHz heterodyne carrier help compared with measuring a DC interference signal?",
   r"It moves the measurement away from baseband 1/f noise and drifts, into a narrow band around 80 MHz",
   r"It increases the optical power on the detector by a factor proportional to the carrier frequency in MHz",
   r"It removes the need to know the laser frequency, since the carrier sets the wavelength",
   r"It converts phase noise into amplitude noise, which then averages away completely",
   r"Low-frequency technical noise (intensity drift, electronics 1/f, ambient light) sits near DC. A heterodyne carrier plus I/Q demodulation measures phase in a narrow band where noise is white and small; phase is also insensitive to intensity drifts.",
   "Where is technical noise largest?", d=2)
TF('no-8', r"A linear drift appears in the Allan deviation with a slope of $\tau^{+1}$.", True, r"Adjacent averages differ by (drift rate)×τ, so $\sigma_y\propto\tau$.", "Difference of adjacent averages.")
QI('q6115-112', 'q6115-116', 'q6115-119', 'q6115-120', 'n6115-8-5', 'q6211-65', 'q6211-66', 'q6211-67', 'q6211-68', 'n6211-6-2', 'n6211-6-3', 'n6211-6-6', 'q6211-95', 'n6211-7-4', 'q6115-130')

# =====================================================================
U('fit', 'Least-squares fits & their uncertainties', '📉', "Linear regression, parameter uncertainties and covariance, residuals, χ², weighted fits and overfitting.")
L('fit-1', 'Fitting with honest error bars', 8, r"""
# Linear least squares
Fit $y=a+bx$ to $N$ points with equal uncertainty σ:
$$u(b)=\frac{\sigma}{\sqrt{\sum(x_i-\bar x)^2}},\qquad u(a)=\sigma\sqrt{\frac{\sum x_i^2}{N\sum(x_i-\bar x)^2}},\qquad \text{cov}(a,b)=-\frac{\bar x\,\sigma^2}{\sum(x_i-\bar x)^2}.$$
- **Spread your x values**: slope uncertainty shrinks with the spread, not just with N. Put points at the ends of the range.
- Intercept and slope are correlated unless $\bar x=0$; center x (fit $y=a'+b(x-\bar x)$) to decorrelate.
- If σ isn't known, estimate it from the residuals: $s^2=\frac{1}{N-p}\sum r_i^2$ ($p$ = number of parameters).

## Goodness of fit
$$\chi^2=\sum\frac{(y_i-f(x_i))^2}{\sigma_i^2},\qquad \chi^2_\nu=\chi^2/(N-p).$$
- $\chi^2_\nu\approx1$: model and error bars consistent.
- $\gg1$: wrong model or underestimated σ (or outliers). $\ll1$: overestimated σ or overfitting.
- **Look at the residuals.** Structure (curvature, steps, periodicity) means the model is missing physics: e.g. a periodic residual vs frequency = etalon ghost; curvature in $n(T)$ = you need a higher-order term.
- **Weighted fits** use $1/\sigma_i^2$ weights when points have different uncertainties.

## Your fits
- $dn/dT$ is the slope of $n(T)$; a temperature-dependent Sellmeier is a multi-parameter fit; $n_gL$ from echo delays across the comb span is a linear fit vs frequency. Every one of these needs parameter uncertainties **and** covariances.
- More parameters always lower χ², but beyond what the data support they add uncertainty and wiggles (overfitting). Use reduced χ², an F-test, or information criteria (AIC/BIC) to choose the order.
""")
NQ('fi-1', r"You fit $n(T)$ with 5 points at T = 280, 285, 290, 295, 300 K, each with σ = $1\times10^{-6}$. Slope uncertainty $u(b)=\sigma/\sqrt{\sum(T_i-\bar T)^2}$, in units of $10^{-8}$ K⁻¹?", 1e-6/sqrt(250)/1e-8, '×10⁻⁸ K⁻¹',
   r"$\sum(T-\bar T)^2=100+25+0+25+100=250$ K². $u(b)=10^{-6}/15.8=6.3\times10^{-8}$ K⁻¹, about 0.7% of dn/dT = 9×10⁻⁶.", "Sum of squared deviations first.", tol=0.01, d=2)
NQ('fi-2', r"You fit $n(T)$ with a straight line through 5 points at T = 200, 225, 250, 275, 300 K, each with σ = $1\times10^{-6}$. What is the slope uncertainty $u(b)=\sigma/\sqrt{\sum(T_i-\bar T)^2}$, in units of $10^{-8}$ K⁻¹?", 1e-6/sqrt(2*50**2+2*25**2)/1e-8, '×10⁻⁸ K⁻¹',
   r"$\sum=2500+625+0+625+2500=6250$; $u(b)=10^{-6}/79.1=1.26\times10^{-8}$: five times better from the spread alone (but dn/dT isn't constant over 100 K, so you'd fit a curve).", "Same formula.", tol=0.01, d=2)
NQ('fi-3', r"A fit with 3 parameters to 20 points gives $\chi^2=51$. Reduced $\chi^2$?", 51/17, '',
   r"$\chi^2_\nu=51/(20-3)=3.0$: the model or the error bars are wrong. Inspect the residuals.", "Divide by N − p.", tol=0.01, d=1)
MC('fi-4', r"Residuals of your OPD-vs-frequency fit show a clean sinusoid with a period of 10.25 GHz. What is it most likely to be?",
   r"The etalon ghost of the 10 mm sample, whose free spectral range is 10.25 GHz",
   r"White detector noise, which always looks sinusoidal after a linear fit",
   r"A blunder in the laser's frequency readout that repeats with every measurement in the scan",
   r"Thermal drift of the sample, which is periodic in frequency by nature",
   r"$c/(2n_gL)=10.25$ GHz for 10 mm of silica: the internal multiple reflection. Model it (fit amplitude/phase) or average over whole periods.",
   "Compute the sample's FSR.", d=2)
MC('fi-5', r"Why do slope and intercept of a straight-line fit come out correlated, and how do you avoid it?",
   r"Because $\bar x\ne0$; fit against $x-\bar x$ to decorrelate them",
   r"Because the data are noisy; add more points until the correlation disappears",
   r"Because least squares assumes it; switch to a median fit with no correlation",
   r"Because both are measured in the same units; rescale one to remove it",
   r"cov(a,b) ∝ $-\bar x$. Pivoting the line around a point far from x = 0 trades intercept against slope. Centering x makes them independent.",
   "Look at the covariance formula.", d=2)
MC('fi-6', r"Adding a fourth-order term to your $n(T)$ fit lowers χ² slightly. Should you keep it?",
   r"Only if the drop is significant (F-test, AIC/BIC) and the residuals justify it",
   r"Yes, since a lower χ² means a better and more physical model of the data, whatever the number of parameters",
   r"No, because polynomial fits above second order are not allowed in metrology",
   r"Yes, because more parameters always reduce the uncertainty of each parameter",
   r"Every extra parameter lowers χ². Keep it only if the drop exceeds what chance gives; otherwise it adds variance and wiggles (overfitting).",
   "Extra parameters always lower χ².", d=2)
TF('fi-7', r"For a fixed number of points, putting all of them near the two ends of the x range minimizes the slope uncertainty of a straight-line fit.", True,
   r"$u(b)\propto1/\sqrt{\sum(x-\bar x)^2}$, maximized spread at the ends. But you lose the ability to see curvature; keep a few points in the middle as a model check.",
   "Maximize Σ(x − x̄)².")

# =====================================================================
U('syst', 'Hunting systematics & validating results', '🔎', "Reversal, substitution, null tests, changing parameters, independent methods, blind analysis, comparisons and the E_n number.")
L('syst-1', 'Making hidden errors visible', 8, r"""
# Systematics don't announce themselves
You find them by **changing things that shouldn't matter** and **comparing with things you trust**:
- **Reversal:** flip or rotate the sample, swap arms, reverse scan direction, reverse polarization. Real physics is invariant; errors often aren't.
- **Substitution:** replace the sample by a reference of known value in the same position; the difference is less sensitive to apparatus errors.
- **Null measurements:** measure something that should give zero (sample out vs sample out, two identical arms) to expose offsets and cyclic errors.
- **Parameter variation:** change thickness, power, beam position, alignment, temperature ramp rate, averaging time. Plot the result vs each; a trend reveals a dependence.
- **Thickness series:** surface effects don't scale with L; plot OPD vs L.
- **Independent methods:** a different physical principle (prism refractometer vs interferometer) shares few systematics.
- **Blind analysis:** hide the final number (add an unknown offset) until the analysis is frozen, so you can't tune toward the answer you expect.
- **Interlaboratory comparison:** compare with another lab's value of the same artifact.

## Is my result consistent with theirs?
$$E_n=\frac{|x_1-x_2|}{\sqrt{U_1^2+U_2^2}}$$
with expanded ($k=2$) uncertainties. $|E_n|\le1$: consistent. $>1$: discrepant (or a correlated error is missing). Equivalent: $|x_1-x_2|\le2\sqrt{u_1^2+u_2^2}$.

## Outliers
Don't delete points because they're inconvenient. Investigate; use a documented criterion (Grubbs' test) only with a physical reason, and report what was removed.
""")
NQ('sy-1', r"Your value $1.444\,0243$ with $U=0.000\,0020$; literature $1.444\,0270$ with $U=0.000\,0020$ (both $k=2$). What is $E_n$?", abs(1.4440243-1.4440270)/sqrt(2*(2e-6)**2), '',
   r"Difference $2.7\times10^{-6}$; $\sqrt{U_1^2+U_2^2}=2.83\times10^{-6}$. $E_n=0.95$: consistent, just barely.", "|Δ|/√(U₁²+U₂²).", tol=0.01, d=2)
MC('sy-2', r"You measure two samples of 5 mm and 20 mm and find the 5 mm one gives an index $2\times10^{-6}$ higher. What does a thickness dependence suggest?",
   r"A fixed OPD offset from the surfaces or the setup, which matters more for the thin sample",
   r"The glass index depends on thickness, which is a known bulk material property",
   r"Random noise, since thickness can't affect the result of a correct measurement",
   r"A laser frequency error, since the frequency enters the thin sample's result more strongly than the thick one's",
   r"An offset δ in OPD gives $\delta n=\delta/L$: four times larger for 5 mm. Plot OPD vs L: the slope gives $n-1$; the intercept is the offset.",
   "Which errors scale as 1/L?", d=2)
MC('sy-3', r"What is the point of a blind analysis?",
   r"To keep you from consciously or unconsciously tuning cuts and corrections toward an expected value",
   r"To hide the raw data from your committee until the dissertation is approved",
   r"To remove the need for an uncertainty budget by comparing the result against the literature value first",
   r"To let a second person redo the measurement without knowing which sample is which",
   r"Experimenters stop looking for bugs when the answer looks right. Hiding the result until the analysis is frozen removes that bias.",
   "Confirmation bias.")
MC('sy-4', r"Which validation test shares the **fewest** systematic errors with your interferometric index measurement?",
   r"A minimum-deviation prism measurement of a prism cut from the same glass",
   r"Repeating your interferometric measurement on the same sample the next day",
   r"Re-analysing your raw data with a different fitting program",
   r"Measuring the same sample at a slightly different laser frequency",
   r"An independent method based on a different principle (angles, not OPD and length) has different systematics. Repeats and re-analysis only test random and software errors.",
   "Different physics, different errors.", d=2)
MC('sy-5', r"A null test (sample out in both measurements) gives a phase difference of 4 mrad, not zero. What does this tell you?",
   r"There's an apparatus offset or drift you must correct or remove before trusting sample-in data",
   r"Nothing useful, since a null test always shows some random noise",
   r"That the sample is inhomogeneous, which shows up in the phase even when it's out of the beam",
   r"That the laser frequency is wrong by 4 mrad of a fringe",
   r"A null should be zero within noise. A significant value is a systematic (offset, drift, motion of optics when the stage moves). Characterize it versus time and stage position.",
   "What should a null give?", d=1)
TF('sy-6', r"If your result and a literature value differ by more than both stated uncertainties combined, at least one uncertainty is underestimated or the measurands differ.", True,
   r"$E_n>1$ means inconsistency. Either a budget misses something, or you didn't measure the same thing (different grade, thermal history, air vs vacuum, phase vs group).",
   "What does E_n > 1 mean?")

# =====================================================================
U('interf', 'Error sources in interferometric length & phase', '🪞', "Cosine and Abbe errors, dead path, thermal expansion, air index, periodic nonlinearity, beam and diffraction effects, fringe-order errors.")
L('interf-1', 'The usual suspects', 9, r"""
# Geometry
- **Cosine error:** measuring along a direction tilted by θ from the true axis: $\delta L\approx L\theta^2/2$ (always one-sided). Align by back-reflection.
- **Abbe error:** measuring a displacement at an offset $h$ from the line where it happens, with an angular error θ: $\delta\approx h\theta$ (first order!). Keep the measurement axis on the line of interest (Abbe principle).
- **Wedge/parallelism:** a slab with wedge $\epsilon$ gives thickness change $\epsilon\,\Delta x$ as the beam moves by $\Delta x$; beam position between in/out must be reproducible.

## Environment
- **Thermal expansion:** $\delta L=\alpha L\,\delta T$: steel ≈12×10⁻⁶ K⁻¹ (12 nm per 100 mm per 0.01 K), Invar ≈1×10⁻⁶, fused silica 0.55×10⁻⁶, Zerodur/ULE ≈0.
- **Dead path:** unequal arm lengths in air pick up $d\,\delta n_\text{air}$; also convert laser frequency noise into phase noise: $\delta\varphi=2\pi\,\delta\nu\,\Delta\ell/c$.
- **Air index** (Edlén/Ciddor): ~$-0.93\times10^{-6}$/K, $+2.7\times10^{-9}$/Pa. Vacuum removes it.
- **Vibration** and **turbulence**: random phase noise; average or common-path design.

## Optics and detection
- **Periodic (cyclic) nonlinearity:** polarization leakage, frequency mixing in heterodyne systems, and ghost reflections add fields at the same frequency, producing phase errors periodic in the measured phase (first and second harmonic). Amplitude ≈ leakage field ratio (rad).
- **Beam effects:** Gouy phase and wavefront curvature through a slab in a focused beam; beam shear and walk-off; diffraction (a finite beam's effective wavelength is slightly longer than λ).
- **Fringe-order (integer) errors:** a wrong integer is an error of a whole λ in OPD: huge but discrete. Guard with synthetic wavelengths and plausibility checks.
- **Electronics:** I/Q gain/phase imbalance (gives periodic error), ADC quantization, demodulator offsets, timing between channels.

## Frequency
$\delta\text{OPD}/\text{OPD}=\delta\nu/\nu$ for a fixed fringe count. A comb lock makes this negligible.
""")
NQ('if-1', r"Abbe error: the measurement axis is 5 mm away from the sample's displacement axis and the stage pitches by 20 µrad. Error in nm?", 5e-3*20e-6*1e9, 'nm',
   r"$h\theta=5\ \text{mm}\times20\ \mu\text{rad}=100$ nm, first order in θ, unlike the cosine error.", "hθ.", tol=0.01, d=1)
NQ('if-2', r"Cosine error: a 10 mm length measured 1 mrad off axis. Error in nm?", 10e-3*(1e-3)**2/2*1e9, 'nm',
   r"$L\theta^2/2=10\ \text{mm}\times10^{-6}/2=5$ nm, second order and one-sided.", "Lθ²/2.", tol=0.01, d=1)
NQ('if-3', r"A steel spacer of 100 mm warms by 10 mK ($\alpha=12\times10^{-6}$ K⁻¹). Length change, in nm?", 12e-6*0.1*0.01*1e9, 'nm',
   r"$\alpha L\delta T=12\times10^{-6}\times0.1\ \text{m}\times0.01\ \text{K}=12$ nm.", "αLΔT.", tol=0.01, d=1)
NQ('if-4', r"An unequal-path interferometer has $\Delta\ell=0.5$ m path difference. The laser frequency jitters by 1 MHz. Phase noise, in mrad? ($\delta\varphi=2\pi\delta\nu\Delta\ell/c$)", 2*pi*1e6*0.5/299792458*1e3, 'mrad',
   r"$2\pi(10^6)(0.5)/3\times10^8=10.5$ mrad, about 2.6 nm of OPD at 1550 nm. Balance the arms or lock the laser.", "Plug in.", tol=0.01)
NQ('if-5', r"Polarization leakage gives an unwanted field 1% of the main one (amplitude). What peak OPD error (nm) does that cause at 1550 nm?", 0.01*1550/(2*pi), 'nm',
   r"Peak phase error ≈ ε = 10 mrad → $0.01\times1550/2\pi=2.5$ nm peak (1.7 nm rms for an arcsine distribution).", "ε rad → λε/2π.", tol=0.01, d=2)
MC('if-6', r"Why is an Abbe error usually more dangerous than a cosine error of similar angle?",
   r"Abbe error is first order in the angle, cosine error second order",
   r"Abbe error depends on temperature, cosine error doesn't depend on anything",
   r"Abbe error always adds, while cosine error always averages to zero",
   r"Abbe error scales with wavelength, cosine error is wavelength independent",
   r"$h\theta$ vs $L\theta^2/2$: for θ = 10 µrad, h = 10 mm gives 100 nm while L = 10 mm gives 0.5 pm.",
   "Compare powers of θ.")
MC('if-7', r"What is the best defense against a wrong integer fringe order?",
   r"Coarse independent data (synthetic wavelengths, or prior n and L) good to well under half a fringe",
   r"Longer averaging at a single locked frequency, which reduces the integer-order error by √N",
   r"Higher optical power, which makes the fringe count unambiguous",
   r"A higher-resolution ADC, which resolves individual fringes better",
   r"Phase measurements only see the fraction. The integer must come from coarser measurements whose uncertainty is ≪ 0.5 fringe at each stage. A wrong integer is a full-λ error that averaging can't reveal.",
   "Phase sees only the fraction.", d=2)
TF('if-8', r"Measuring in vacuum removes the dead-path error from changes in air index but not the one from laser frequency noise in an unequal-path interferometer.", True,
   r"With no air, $\delta n_\text{air}=0$. But $\delta\varphi=2\pi\delta\nu\Delta\ell/c$ remains for any path difference, in vacuum too.", "Two different dead-path effects.")

# =====================================================================
U('trace', 'Traceability & calibration', '🔗', "SI traceability, calibration chains, frequency and temperature traceability, certificates and decision rules.")
L('trace-1', 'Why anyone should believe your number', 7, r"""
# Metrological traceability
A result is traceable when it's related to an SI reference through a **documented, unbroken chain of calibrations, each contributing to the uncertainty** (VIM 2.41). Not "I used a good instrument".

## Your chains
- **Length via frequency.** The metre is defined through $c$; a length from interferometry is traceable through the optical frequency: comb ← $f_\text{rep}$, $f_\text{ceo}$ ← RF reference ← GPS-disciplined oscillator ← GNSS ← UTC(k) national time scale. A GPSDO reaches ~$10^{-12}$ fractional at a day's averaging, far below anything your index needs. Document the chain (lock status logs, reference specs).
- **Temperature.** ITS-90 via a calibrated sensor (certificate with uncertainty), plus your installation effects (thermal contact, self-heating, gradients). Check points: LN₂ boils at 77.355 K at 101.325 kPa (correct for the actual pressure), water triple point 273.16 K.
- **Length by mechanics.** A micrometer or CMM traceable through gauge blocks; temperature-corrected to 20 °C (the reference temperature for dimensional metrology).

## Calibration in practice
- Calibration establishes the relation between indication and reference **with an uncertainty**; it doesn't make the instrument 'right'.
- **Recalibration interval** and drift between calibrations belong in the budget.
- **Check standards:** a stable sample you measure regularly (control chart) to catch changes in the apparatus.
- **Decision rules** (ISO/IEC 17025): when comparing a result with a spec, account for uncertainty (guard bands).
""")
MC('tr-1', r"What makes a measurement result metrologically traceable?",
   r"A documented, unbroken chain of calibrations to the SI, each with an uncertainty",
   r"The use of the most accurate instrument available, bought new from a well-known and reputable manufacturer",
   r"Agreement of the result with a published literature value within its uncertainty",
   r"Repeating the measurement enough times that the standard deviation is negligible",
   r"VIM definition. Agreement with literature is validation, not traceability; expensive instruments aren't traceable without calibration.",
   "VIM 2.41.", d=1)
MC('tr-2', r"How is your interferometric length traceable to the SI metre?",
   r"Through the optical frequency: comb locked to a GPS-disciplined reference, $c$ fixed",
   r"Through the wavelength printed on the laser's datasheet, which is certified by the manufacturer",
   r"Through the micrometer reading, since only mechanical lengths are traceable",
   r"Through the vacuum level in the cryostat, which sets the speed of light",
   r"$\lambda=c/\nu$ with $c$ exact. The frequency chain (comb → RF → GPSDO → UTC) carries traceability, with documented uncertainty at each link.",
   "λ = c/ν.", d=2)
NQ('tr-3', r"A GPSDO has fractional frequency uncertainty $1\times10^{-11}$ over your averaging time. What index uncertainty does that cause for silica, $(n-1)\delta\nu/\nu$? Give it in units of $10^{-12}$.", 0.444*1e-11/1e-12, '×10⁻¹²',
   r"$0.444\times10^{-11}=4.4\times10^{-12}$: negligible next to $10^{-7}$.", "Multiply.", tol=0.01, d=1)
MC('tr-4', r"Your sensor reads 77.62 K in LN₂ at 101.3 kPa (boiling point 77.355 K). What should you do?",
   r"Treat the 0.27 K offset as a calibration correction with its uncertainty, after checking thermal contact",
   r"Ignore it, since LN₂ boiling points vary too much to be useful as a reference",
   r"Adjust dn/dT by the same percentage so that the index comes out right",
   r"Report the temperature as 77.62 K, since a calibrated sensor is more reliable than a liquid's boiling point",
   r"A fixed point is a check standard. A significant offset needs investigating (immersion, self-heating, wiring) and then a correction with an uncertainty. Remember the boiling point moves with pressure, about 0.09 K per kPa near 1 atm (Clausius–Clapeyron), so record the barometric pressure.",
   "Fixed-point check.", d=2)
TF('tr-5', r"Calibrating an instrument removes its uncertainty.", False,
   r"Calibration tells you the correction and **its** uncertainty, valid at the time of calibration; drift until the next calibration adds more.", "What does a calibration certificate give?")
MC('tr-6', r"What is a check standard used for?",
   r"Measuring the same stable artifact regularly to detect changes or drift in the apparatus",
   r"Replacing the calibration certificate when the instrument's calibration interval has expired",
   r"Defining the SI unit locally so that no external calibration is needed",
   r"Choosing the coverage factor for an expanded uncertainty",
   r"A control chart of a stable artifact (e.g. a reference silica piece) reveals apparatus changes between calibrations and supports the reproducibility claim.",
   "Control charts.")

# =====================================================================
U('oralerr', 'Oral practice: errors & budgets', '🎓', "Committee-style questions about uncertainty in your project.")
OR('oe-1', r"What's the difference between random and systematic error, and how do you find each in your experiment?",
   r"""Random errors vary between repeats and average down (white noise ∝ 1/√N); evaluate from scatter (Type A), check independence with Allan deviation/autocorrelation. Systematic errors repeat identically and don't average down; find them by changing what shouldn't matter (reversal, substitution, null tests, thickness series, alignment and power changes), by independent methods and reference samples. Some systematics can be randomized (scan frequency over an FSR to average ghosts). GUM Type A/B is about evaluation method, not nature.""",
   ['Definitions', 'Averaging behavior', 'Type A from scatter; check independence', 'Find systematics by varying things', 'Independent methods / references', 'Randomize where possible', 'Type A/B ≠ random/systematic'], d=2)
OR('oe-2', r"Your PI wants 10⁻⁷. Using an error budget, argue what's achievable with your current equipment.",
   r"""Write n = 1 + ΔOPD/L. For 10 mm silica, 10⁻⁷ needs ΔOPD to 1 nm and L to 2.3 nm in situ, tilt < 0.8 mrad, temperature to ~10 mK at 300 K, ghosts suppressed or averaged (8 nm peak otherwise), polarization defined (stress birefringence nm/cm), frequency is easy (comb). With one laser and one comb, no in-situ length beyond a micrometer (±1 µm → 4×10⁻⁵), the length term dominates: realistically 10⁻⁵ now; 10⁻⁶ with an in-situ method (platen/step height or echo with measured dispersion); 10⁻⁷ needs nm-level length and careful systematics. Plan: build the budget, measure reproducibility, attack the dominant term, validate with references.""",
   ['Measurement equation and sensitivities', 'Numbers for each requirement', 'Length dominates with micrometer', 'Realistic staged targets', 'What would enable 10⁻⁶ and 10⁻⁷', 'Validate'], d=3)
OR('oe-3', r"How would you determine the best averaging time for your phase measurement?",
   r"""Record a long time series of the quantity (phase or index) under constant conditions; compute the overlapping Allan deviation vs τ; identify regions (τ^−1/2 white, floor flicker, τ^+1/2 random walk, τ^+1 drift); choose τ near the minimum. Make sample-in/out switching faster than the drift's characteristic time (interleave), and use block averages of that length to compute Type A uncertainty with realistic degrees of freedom.""",
   ['Long time series', 'Allan deviation vs τ', 'Identify noise types by slope', 'Pick τ at minimum', 'Interleave faster than drift', 'Block averages for Type A'], d=2)
OR('oe-4', r"A committee member says: 'Your uncertainty is just the standard deviation of your measurements.' Respond.",
   r"""The standard deviation (or SEM) is only the Type A part from the variations I actually sampled. Systematic effects that were constant during the run (length calibration, temperature sensor offset, cyclic errors at fixed phase, tilt, surface layers, fringe-order) don't show in the scatter. They're evaluated as Type B with distributions and combined with the Type A part per GUM. I check completeness by comparing the budget with day-to-day reproducibility and independent references; if reproducibility is worse, something is missing.""",
   ['Scatter = Type A only', 'Constant systematics invisible', 'Type B evaluation', 'Combined per GUM', 'Check with reproducibility and references'], d=2)
