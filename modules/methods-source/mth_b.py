# =====================================================================
U('bayes', 'Bayesian thinking', '🎯', "Bayes' theorem, prior, likelihood, posterior, credible intervals, base rates, MCMC, and how it differs from frequentist inference.")
L('bayes-1', 'Updating beliefs with data', 7, r"""
# Bayes' theorem
$$p(\theta\mid D)=\frac{p(D\mid\theta)\,p(\theta)}{p(D)}\qquad\text{posterior}\propto\text{likelihood}\times\text{prior}.$$
- **Prior** $p(\theta)$: what you knew before (e.g., literature index ± 2×10⁻⁵).
- **Likelihood** $p(D\mid\theta)$: how probable your data are for each θ.
- **Posterior**: updated knowledge. **Credible interval**: the interval containing the parameter with stated probability (given model and prior).
- For Gaussian prior and likelihood, the posterior is the **inverse-variance weighted mean** of prior and measurement. A strong measurement swamps a weak prior.
- **Base-rate fallacy**: ignoring the prior. A test that's 99% accurate for a rare condition (1 in 1000) still gives mostly false positives.
- **MCMC** (Markov chain Monte Carlo, e.g. Metropolis–Hastings, emcee): draws samples from a posterior you can't integrate analytically; histograms of the samples give parameter distributions and correlations.
- **Frequentist vs Bayesian**: frequentists treat parameters as fixed and data as random (CIs, p-values); Bayesians treat parameters as uncertain and condition on the data (posteriors). With lots of data and weak priors they agree numerically.
- The GUM's Type B evaluations (assigning a distribution from knowledge) are Bayesian in spirit; GUM Supplement 1 (Monte Carlo) propagates those distributions.
""")
NT('ba-1', r"A detector flags a fault with 99% sensitivity and a {{fp|2}}% false-positive rate. Faults occur in {{prev|2}}% of runs. If it flags a run, what is the probability (%) of a real fault?",
   {'fp': {'choices': [1, 2, 5]}, 'prev': {'choices': [0.1, 0.5, 1, 2]}}, '100*0.99*prev/(0.99*prev + fp*(100-prev)/100)', '%',
   r"Bayes: $P=\frac{0.99\cdot{{prev|2}}\%}{0.99\cdot{{prev|2}}\%+{{fp|2}}\%\cdot(1-{{prev|2}}\%)}={{answer|3}}\%$. Rare events make most alarms false.", "P(fault|flag) = P(flag|fault)P(fault)/P(flag).", tol=0.01)
NQ('ba-2', r"Prior: $n=1.444030\pm0.000020$. Measurement: $1.444024\pm0.000005$ (both 1σ, Gaussian). Posterior mean (7 decimals)?",
   (1.444030/20**2+1.444024/5**2)/(1/20**2+1/5**2), '',
   r"Weights $1/20^2$ and $1/5^2$ (in ppm²): 0.0025 and 0.04. Mean = (1.444030·0.0025 + 1.444024·0.04)/0.0425 = 1.4440244. Posterior σ = $1/\sqrt{0.0425}=4.85$ ppm.", "Inverse-variance weighting.", tol=1e-7, d=3)
MC('ba-3', r"What does an MCMC sampler produce?",
   r"Samples drawn from the posterior distribution, whose histograms give parameter estimates and correlations",
   r"A single best-fit value with no uncertainty, found much faster than an ordinary least-squares fit would be",
   r"Random data sets that replace the need for real measurements",
   r"A proof that the model is correct, with probability one",
   r"MCMC builds a Markov chain whose equilibrium distribution is the posterior. After burn-in, the samples represent it: means, intervals, corner plots of correlations.", "What distribution do the samples follow?", d=2)
MAT('ba-4', r"Match each Bayesian term.", [['Prior', 'Knowledge before the data'], ['Likelihood', 'Probability of the data given parameters'], ['Posterior', 'Knowledge after the data'], ['Credible interval', 'Range holding the parameter with stated probability']],
    r"Posterior ∝ likelihood × prior; credible intervals are probability statements about the parameter.")
TF('ba-5', r"With abundant data and a broad prior, Bayesian and frequentist estimates are usually numerically very close.", True, r"The likelihood dominates the posterior, which then peaks at the maximum-likelihood value with nearly the same width.", "What dominates the posterior?")

# =====================================================================
U('mc', 'Monte Carlo, random numbers & resampling', '🎲', "Monte Carlo integration and propagation, 1/√N convergence, PRNGs and seeds, importance and Latin-hypercube sampling, bootstrap, jackknife, permutation tests.")
SIM('mt-pi', title='Monte Carlo estimate of π', resample=True,
    params=[dict(id='M', label='Darts per estimate', min=10, max=2000, value=100, log=True)],
    plots=[dict(type='hist', expr='4*sum(k,1,round(M),(rand()^2+rand()^2<1))/round(M)', N=3000, bins=50, x=dict(min=2.4, max=3.9, label='estimate of π'))],
    readouts=[dict(label='Spread of estimates', expr='mc_sd', sig=3), dict(label='Theory √(π(4−π)/M)', expr='sqrt(pi*(4-pi)/round(M))', sig=3)],
    note='Each estimate throws M random points in a unit square and counts those inside the quarter circle. The spread shrinks as $1/\\sqrt M$: 100× more darts for one more digit.')
L('mc-1', 'Random sampling as a calculator', 9, r"""
# Monte Carlo
Use random samples to compute something deterministic:
- **Integration**: $\int f\,dx\approx V\langle f\rangle$ over random points; error $\propto\sigma_f/\sqrt N$ **in any dimension** (grid methods get worse with dimension).
- **Uncertainty propagation** (GUM Supplement 1): sample every input from its distribution, compute the output each time, read the output distribution. Handles nonlinearity, non-Gaussian inputs and correlations.
- **Simulation** of processes (photon transport, noise, detector response).

[[sim:mt-pi]]

# Random numbers
- **PRNG** (pseudo-random number generator): deterministic algorithm (Mersenne Twister, PCG, xorshift) that looks random; set a **seed** to make runs reproducible.
- Quality matters: correlations or short periods bias results. Don't roll your own for serious work.
- Turning uniform numbers into other distributions: inverse-cdf (exponential: $-\ln u$), Box–Muller (normal), rejection sampling.

# Smarter sampling
- **Stratified / Latin hypercube sampling**: cover the input space evenly, fewer samples for the same accuracy.
- **Importance sampling**: sample more where the integrand matters, then reweight. Essential for rare events.
- **Quasi-Monte Carlo** (Sobol, Halton sequences): low-discrepancy points, error closer to $1/N$.

# Resampling (data-driven uncertainty)
- **Bootstrap**: resample your N data points **with replacement** many times; recompute the statistic each time; its spread estimates the standard error. Works for medians, fit parameters, anything.
- **Jackknife**: leave one point out at a time; similar purpose, deterministic.
- **Permutation test**: shuffle labels (e.g., before/after) to build the null distribution of a difference.
- **Block bootstrap** for correlated (time-series) data: resample blocks longer than the correlation time.
""")
NT('mc-1q', r"A Monte Carlo estimate has standard error {{e1|2}}% with {{N1|3}} samples. How many samples give {{e2|2}}%?",
   {'e1': {'choices': [1, 2, 4]}, 'N1': {'choices': [1000, 5000, 10000]}, 'e2': {'choices': [0.1, 0.25, 0.5]}}, 'N1*(e1/e2)^2', 'samples',
   r"Error ∝ $1/\sqrt N$, so $N_2=N_1(e_1/e_2)^2={{answer|4}}$.", "Square the ratio.", tol=0.001)
MC('mc-2', r"Why is Monte Carlo integration preferred over a grid for a 10-dimensional integral?",
   r"Its error falls as $1/\sqrt N$ regardless of dimension, while grid points grow as $n^{10}$",
   r"It gives the exact answer for any finite number of samples in 10 dimensions, unlike a grid of the same size",
   r"Grid methods cannot be used at all for more than three dimensions",
   r"Random points always converge faster than $1/N^2$ in high dimensions",
   r"A grid with 10 points per axis needs 10¹⁰ evaluations in 10-D. MC error depends on the variance of f and N, not on dimension.", "Curse of dimensionality.", d=2)
MC('mc-3', r"You bootstrap the median of 25 readings. What exactly do you do?",
   r"Draw 25 values with replacement from your data many times, compute each median, and take the SD of those medians",
   r"Draw 24 values without replacement 25 times, compute each mean, and average the results to get the median's uncertainty",
   r"Add Gaussian noise of the measured SD to each value and recompute the median once",
   r"Sort the readings and report the middle five values as the uncertainty interval",
   r"Resampling with replacement mimics drawing new data sets from the empirical distribution; the spread of the recomputed statistic estimates its standard error. (Leaving one out is the jackknife.)", "With replacement, same size.", d=2)
MU('mc-4', r"Which make a stochastic simulation reproducible? Select all.", ['Fixing and recording the random seed', 'Recording the software and library versions', 'Using the current clock time as the seed each run', 'Saving the input parameters with the results'], [0, 1, 3],
   r"Seed + versions + inputs reproduce a PRNG run exactly. A clock seed changes every run.")
NQ('mc-5', r"Monte Carlo π with M = 400 darts: theoretical SD of the estimate $\sqrt{\pi(4-\pi)/M}$?", sqrt(pi*(4-pi)/400), '', r"$\sqrt{2.697/400}=0.082$.", "Plug in M.", tol=0.01, d=2)
MAT('mc-6', r"Match the method to its idea.", [['Bootstrap', 'Resample the data with replacement'], ['Jackknife', 'Leave one point out at a time'], ['Importance sampling', 'Sample more where it matters, then reweight'], ['Latin hypercube', 'Stratify every input dimension evenly']],
    r"Bootstrap/jackknife estimate uncertainty from data; importance and Latin-hypercube sampling make Monte Carlo more efficient.")
TF('mc-7', r"For time-series data with strong autocorrelation, an ordinary bootstrap underestimates the uncertainty.", True, r"It treats correlated points as independent. Use a block bootstrap with blocks longer than the correlation time.", "Independence assumption.")
ORD('mc-8', r"Order the steps of a Monte Carlo uncertainty evaluation (GUM-S1).", ['Write the measurement model', 'Assign a distribution to each input', 'Draw many sets of inputs and compute the output each time', 'Summarize the output distribution: mean, SD, coverage interval', 'Check convergence by repeating with more samples'],
    r"Model → input distributions → propagate samples → summarize → check convergence.")

# =====================================================================
U('interp', 'Interpolation, extrapolation & smoothing', '〰️', "Linear, polynomial and spline interpolation, Runge's phenomenon, Chebyshev nodes, monotone interpolants, extrapolation risks, moving average, Savitzky–Golay, LOWESS.")
SIM('mt-runge', title="Runge's phenomenon: polynomial interpolation of 1/(1+25x²)",
    params=[dict(id='N', label='Polynomial degree N (N+1 nodes)', min=2, max=20, value=10, step=1), dict(id='ch', label='Nodes', type='select', options=[['Equally spaced', 0], ['Chebyshev', 1]], value=0)],
    vars={},
    plots=[dict(type='line', x=dict(var='x', min=-1, max=1, n=500, label='x'), y=dict(min=-1, max=2, label='y'),
                series=[dict(y='1/(1+25*x^2)', label='true function', color='#6f7bb0'),
                        dict(y='sum(j,0,N, (1/(1+25*(ch ? cos((2*j+1)*pi/(2*N+2)) : -1+2*j/N)^2)) * prod(m,0,N, m==j ? 1 : (x-(ch ? cos((2*m+1)*pi/(2*N+2)) : -1+2*m/N))/((ch ? cos((2*j+1)*pi/(2*N+2)) : -1+2*j/N)-(ch ? cos((2*m+1)*pi/(2*N+2)) : -1+2*m/N))))', label='interpolating polynomial')])],
    note='With equally spaced nodes, raising the degree makes the edges oscillate wildly. Chebyshev nodes (clustered at the ends) fix it. In practice use splines.')
SIM('mt-linint', title='Linear interpolation error vs sample spacing',
    params=[dict(id='N', label='Samples per period', min=3, max=40, value=6, step=1)],
    plots=[dict(type='line', x=dict(var='x', min=0, max=1, n=600, label='x (periods)'), y=dict(min=-1.2, max=1.2),
                series=[dict(y='sin(2*pi*x)', label='signal', color='#6f7bb0'),
                        dict(y='sin(2*pi*floor(x*N)/N) + (sin(2*pi*(floor(x*N)+1)/N)-sin(2*pi*floor(x*N)/N))*(x*N-floor(x*N))', label='linear interpolation')])],
    readouts=[dict(label='Max error ≈ (2π/N)²/8', expr='(2*pi/N)^2/8', sig=3)],
    note='Linear interpolation error scales as $h^2 f\'\'/8$: halve the spacing, quarter the error.')
L('interp-1', 'Filling gaps honestly', 8, r"""
# Interpolation passes **through** the data; smoothing doesn't
- **Nearest neighbor**: steps. **Linear**: error ≈ $h^2|f''|/8$ (h = spacing).
- **Polynomial** (Lagrange/Newton) through N+1 points: exact at nodes, but high degree with equally spaced nodes oscillates (**Runge's phenomenon**). Chebyshev nodes help.
- **Cubic spline**: piecewise cubics with continuous first and second derivatives; the default workhorse. End conditions: natural (zero curvature), clamped (given slope), not-a-knot.
- **Monotone interpolants** (PCHIP, Akima): no overshoot between points; use for data that must stay monotone or positive (calibration curves).
- **Band-limited (sinc) interpolation**: exact for properly sampled signals (Nyquist); zero padding an FFT does this.

[[sim:mt-runge]]

[[sim:mt-linint]]

# Extrapolation
Going beyond the data range relies entirely on the model being right there. Polynomials and splines extrapolate badly. Physical models (e.g. a Sellmeier fit with poles at real resonances) extrapolate better than arbitrary polynomials, but still state the range of validity.

# Smoothing (noise reduction, not exact fit)
- **Moving average** (boxcar): simple low-pass; broadens features; length sets the cutoff.
- **Savitzky–Golay**: local polynomial fit in a sliding window; preserves peak heights and widths better than a moving average; can return derivatives.
- **LOWESS/LOESS**: locally weighted regression; robust versions resist outliers.
- **Kernel smoothing** (Gaussian kernel), splines with a smoothing parameter.
- Smoothing introduces correlation between neighboring points: don't then treat them as independent in a fit.

# Resampling a signal
**Decimation** must be preceded by low-pass (anti-alias) filtering. **Upsampling** by interpolation adds no information.
""")
MC('ip-1', r"You interpolate a smooth calibration curve with a single 15th-degree polynomial through 16 equally spaced points. What's the main risk?",
   r"Large oscillations between points near the ends (Runge's phenomenon)",
   r"The curve misses the data points, since high degrees can't pass through them",
   r"The polynomial becomes linear, losing the curvature of the data",
   r"The computation is too slow to evaluate on a modern computer",
   r"A high-degree polynomial through equally spaced nodes swings wildly near the ends. Use a cubic spline (or PCHIP for monotone data) or Chebyshev nodes.", "Runge.", d=1)
NT('ip-2', r"Linear interpolation of a smooth function with $|f''|_\text{max}={{f2|3}}$ (units/mm²) at spacing $h={{h|3}}$ mm. Max error $h^2|f''|/8$?",
   {'f2': {'min': 0.01, 'max': 5, 'sig': 2}, 'h': {'min': 0.1, 'max': 5, 'sig': 2}}, 'h^2*f2/8', 'units', r"$({{h|3}})^2\times{{f2|3}}/8={{answer|3}}$.", "h²|f''|/8.", tol=0.01)
MC('ip-3', r"Why use PCHIP instead of a cubic spline for a measured transmission-vs-wavelength curve that must stay between 0 and 1?",
   r"PCHIP preserves monotonicity and doesn't overshoot between points, so it can't leave the 0–1 range locally",
   r"PCHIP has continuous second derivatives, unlike a cubic spline, so it's smoother everywhere",
   r"PCHIP extrapolates exactly beyond the measured range, unlike splines",
   r"PCHIP is a smoothing method, so it removes noise from the measured data",
   r"Cubic splines can overshoot near steep changes (e.g., values > 1). PCHIP limits slopes to avoid new extrema. (It's only C¹, not C².)", "Overshoot.", d=2)
MC('ip-4', r"What does a Savitzky–Golay filter do better than a moving average of the same length?",
   r"Preserves peak heights and widths, because it fits a local polynomial instead of a flat average",
   r"Removes all of the noise without distorting the signal at all, whatever window length you choose",
   r"Interpolates exactly through every data point while still smoothing",
   r"Increases the sampling rate, adding information between samples",
   r"A boxcar flattens and broadens peaks. A local quadratic/quartic fit follows curvature, so features keep their shape for the same noise reduction.", "Local polynomial fit.", d=2)
MU('ip-5', r"Which statements about extrapolation are true? Select all.", ['Splines and polynomials usually extrapolate poorly', 'A physics-based model extrapolates better than an arbitrary polynomial', 'Extrapolation uncertainty is the same as inside the data range', 'You should state the range over which a fit is valid'], [0, 1, 3],
   r"Outside the data, only the model constrains the result; uncertainty grows quickly. State validity ranges.")
TF('ip-6', r"Zero padding a time series before an FFT adds frequency resolution.", False, r"It interpolates the spectrum (finer bin spacing) but resolution is set by the record length $1/T$.", "Spacing vs resolution.")
MAT('ip-7', r"Match the method to its property.", [['Cubic spline', 'Continuous second derivative'], ['PCHIP', 'No overshoot (monotone)'], ['Nearest neighbor', 'Piecewise constant'], ['Savitzky–Golay', 'Smoothing by local polynomial fits']],
    r"Spline: C²; PCHIP: shape-preserving C¹; nearest: steps; S–G: smoothing, not interpolation.")

# =====================================================================
U('numer', 'Numerical methods & floating point', '🧮', "Floating point and round-off, cancellation, numerical derivatives and integrals, root finding, ODE solvers, optimization, conditioning.")
SIM('mt-deriv', title='Numerical derivative: the step-size trade-off',
    params=[dict(id='nz', label='Noise / precision of f (relative)', min=1e-16, max=1e-4, value=1e-12, log=True), dict(id='f3', label='|f‴| scale', min=0.01, max=100, value=1, log=True)],
    plots=[dict(type='line', x=dict(var='h', min=1e-9, max=1, log=True, label='step h'), y=dict(log=True, min=1e-10, max=10, label='error'), height=280,
                series=[dict(y='h^2*f3/6', label='truncation h²f‴/6', color='#6f7bb0', dash=[4, 4]), dict(y='nz/h', label='noise ε/h', color='#a07cff', dash=[4, 4]), dict(y='h^2*f3/6 + nz/h', label='total')],
                markers=[dict(x='(3*nz/f3)^(1/3)', label='best h')])],
    readouts=[dict(label='Best step', expr='(3*nz/f3)^(1/3)', sig=2), dict(label='Best error', expr='((3*nz/f3)^(2/3))*f3/6 + nz/(3*nz/f3)^(1/3)', sig=2)],
    note='Central differences: truncation error falls as $h^2$, noise error grows as $\\varepsilon/h$. Smaller is not always better, and noisy data make derivatives much worse.')
SIM('mt-quad', title='Integration error vs number of panels (integral of sin x from 0 to π, exact value 2)',
    plots=[dict(type='line', x=dict(var='N', min=2, max=1000, log=True, n=200, label='panels N'), y=dict(log=True, min=1e-12, max=1, label='|error|'), height=300,
                series=[dict(y='abs(pi/round(N)*sum(k,1,round(N)-1,sin(k*pi/round(N))) - 2)+1e-16', label='trapezoid (∝ N⁻²)'),
                        dict(y='abs(pi/(3*2*round(N/2))*(4*sum(k,1,round(N/2),sin((2*k-1)*pi/(2*round(N/2)))) + 2*sum(k,1,round(N/2)-1,sin(2*k*pi/(2*round(N/2))))) - 2)+1e-16', label="Simpson (∝ N⁻⁴)")])],
    note='On a log–log plot the slope is the order of the method. Simpson hits the floating-point floor (~10⁻¹⁵) with a few hundred panels.')
L('numer-1', 'Computing without fooling yourself', 10, r"""
# Floating point
- IEEE double: ~16 significant digits; **machine epsilon** $\varepsilon\approx2.2\times10^{-16}$ (relative spacing near 1).
- **Round-off** accumulates; summing many numbers of different size loses small ones (use pairwise or Kahan summation).
- **Catastrophic cancellation**: subtracting nearly equal numbers loses digits. $n=1.444024$ stored with 7 digits minus 1.444020 leaves 1 significant digit. Reformulate (e.g., compute $n-1$ or differences directly; use $\log1p$, $\text{expm1}$).
- Single precision (~7 digits) is **not enough** for $10^{-7}$ index work.

# Derivatives and integrals
- **Finite differences**: forward $O(h)$, central $O(h^2)$. Optimal step balances truncation against noise; derivatives **amplify noise**. Smooth or fit first.
- **Quadrature**: trapezoid $O(h^2)$, Simpson $O(h^4)$, Gaussian quadrature (exact for polynomials of degree 2n−1), adaptive methods.

[[sim:mt-deriv]]

[[sim:mt-quad]]

# Roots and optimization
- **Bisection**: guaranteed, linear convergence (one bit per step). **Newton**: quadratic convergence (digits double) near the root, but needs a derivative and a good start; can diverge. **Secant/Brent**: robust compromises.
- **Optimization**: gradient descent (slow, simple), Newton/quasi-Newton (BFGS), **Levenberg–Marquardt** for least squares, Nelder–Mead (no derivatives). Non-convex problems have **local minima**: try several starts.

# ODEs
Euler (first order, unstable for stiff problems), **RK4** (fourth order), adaptive step (RK45). **Stiff** systems (very different time scales, e.g. laser rate equations, thermal + fast electronics) need implicit solvers.

# Conditioning and stability
- **Condition number**: how much input errors are amplified by the problem itself. Ill-conditioned least squares (nearly collinear parameters, e.g. n and L fitted together) give huge parameter uncertainties and correlations.
- Solve least squares with **QR or SVD**, not the normal equations $(A^TA)^{-1}$, which square the condition number.
- A **stable algorithm** doesn't amplify errors beyond the problem's conditioning.
""")
NQ('nu-1', r"Machine epsilon for IEEE double precision is about $2.2\times10^{-16}$. Roughly how many significant decimal digits is that?", -log10(2.2e-16), 'digits',
   r"$-\log_{10}(2.2\times10^{-16})\approx15.7$: about 15–16 digits.", "−log10 ε.", tol=0.02, d=1)
MC('nu-2', r"You store indices as 32-bit floats (≈7 digits) and subtract two values near 1.444 that differ by $3\times10^{-6}$. What happens?",
   r"Most significant digits cancel, leaving about one meaningful digit in the difference",
   r"The difference is exact because subtraction never loses precision",
   r"The result overflows, since 32-bit floats can't hold small differences",
   r"The difference gains extra digits, since small numbers are stored with more relative precision",
   r"7 digits of 1.444xxx resolve ~10⁻⁶; a difference of 3×10⁻⁶ keeps only one digit. Use doubles and compute differences directly where possible.", "Catastrophic cancellation.", d=2)
NQ('nu-3', r"Central-difference derivative: truncation $h^2|f'''|/6$ with $|f'''|=1$, noise $\varepsilon/h$ with $\varepsilon=10^{-12}$. Optimal $h=(3\varepsilon/|f'''|)^{1/3}$?", (3e-12)**(1/3), '',
   r"$(3\times10^{-12})^{1/3}=1.44\times10^{-4}$.", "Cube root.", tol=0.01, d=2)
NQ('nu-4', r"Bisection halves the bracket each step. How many steps shrink a bracket of 1 to below $10^{-6}$?", 20.0, 'steps',
   r"$2^{-n}<10^{-6}$ → $n>19.9$, so 20 steps.", "log2(10⁶).", tol=0.001, d=1)
MC('nu-5', r"Why solve a least-squares problem with QR or SVD rather than inverting $A^TA$?",
   r"Forming $A^TA$ squares the condition number, losing digits in ill-conditioned fits",
   r"QR and SVD give a different, more physical best-fit answer than the normal equations",
   r"Inverting matrices is impossible for more than three fit parameters",
   r"QR and SVD don't require the data to have uncertainties assigned",
   r"Mathematically same answer, numerically not: κ(AᵀA) = κ(A)². SVD also reveals near-degenerate parameter combinations (tiny singular values).", "Condition number.", d=3)
ORD('nu-6', r"Order these methods by convergence rate near a simple root (slowest first).", ['Bisection (linear, one bit per step)', 'Secant method (order ≈ 1.618)', "Newton's method (quadratic)"],
    r"Bisection < secant (golden-ratio order) < Newton (quadratic). Robustness runs the other way.")
MU('nu-7', r"Which situations call for care with an explicit ODE solver like Euler or RK4? Select all.", ['Stiff systems with very different time scales', 'Step sizes larger than the fastest time constant', 'Laser rate equations with photon lifetime ≪ carrier lifetime', 'Smooth problems with a single slow time scale'], [0, 1, 2],
   r"Stiffness forces tiny steps for stability in explicit methods; use implicit solvers. A single slow scale is easy.")
MAT('nu-8', r"Match the method to its error order.", [['Forward difference', 'O(h)'], ['Central difference', 'O(h²)'], ['Trapezoid rule', 'O(h²)'], ['Simpson rule', 'O(h⁴)']],
    r"Forward O(h); central O(h²); trapezoid O(h²); Simpson O(h⁴).")
TF('nu-9', r"Fitting n and L simultaneously from data that mainly constrain their product gives an ill-conditioned problem with strongly correlated parameters.", True,
   r"The data constrain (n−1)L tightly but not the split; the fit matrix is nearly singular, uncertainties blow up and the parameters are anti-correlated.", "What do the data constrain?")
