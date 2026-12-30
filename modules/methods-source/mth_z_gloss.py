# Symbol glossary and key ideas for Methods & Terminology.
GLOSS({
 r'x': r'a measured value or random variable', r'x_i': r'value number i in a data set', r'\bar x': r'sample mean', r'\bar x_w': r'weighted mean', r'w_i': r'weight of value i, usually $1/\sigma_i^2$',
 r'N': r'number of values (sample size)', r'n': r'sample size, number of trials, or harmonics (from context)', r's': r'sample standard deviation', r's_x': r'standard deviation of x', r's_y': r'standard deviation of y',
 r'\sigma': r'standard deviation (population or true value)', r'\sigma_i': r'uncertainty of value i', r'\sigma_f': r'standard deviation of the integrand f', r'\mu': r'mean (expected value) of a distribution', r'\mu_0': r'value of the mean under the null hypothesis',
 r'y': r'dependent variable', r'y_i': r'y value of point i', r'r': r'Pearson correlation coefficient (−1 to +1)', r'R^2': r'coefficient of determination: fraction of variance explained by the model',
 r'p': r'probability; also the number of fitted parameters (from context)', r't': r'Student t statistic (or time)', r'\nu': r'degrees of freedom', r'\chi^2': r'chi-squared: sum of squared, uncertainty-weighted residuals',
 r'\lambda': r'Poisson mean (expected count)', r'q': r'quantization step', r'u': r'uniform random number between 0 and 1',
 r'\theta': r'model parameter(s)', r'\mathcal L': r'likelihood: probability of the data as a function of the parameters', r'D': r'the data',
 r'p(\theta\mid D)': r'posterior: probability of the parameters given the data', r'p(D\mid\theta)': r'likelihood of the data given the parameters', r'p(\theta)': r'prior: what you knew before the data',
 r'h': r'step size (spacing between samples or grid points)', r'f': r'a function, or frequency (from context)', r"f''": r'second derivative of f', r"f'''": r'third derivative of f',
 r'\varepsilon': r'machine epsilon or relative precision of the values (≈2.2×10⁻¹⁶ for doubles)', r'O': r'"of order": how the error scales with step size',
 r'f_s': r'sample rate', r'T': r'record length in seconds', r'\Delta f': r'FFT bin spacing, $f_s/N$', r'S_\varphi': r'phase-noise spectral density (rad²/Hz)', r'S_\nu': r'frequency-noise spectral density (Hz²/Hz)',
 r'\varphi': r'phase (radians)', r'A': r'design matrix of a linear least-squares problem', r'V': r'volume of the integration region',
 r'F(x)': r'cumulative distribution function: probability that X ≤ x', r'p(x)': r'probability density function', r'X': r'a random variable', r'k': r'an integer index or count',
 r'a': r'lower bound of an interval', r'b': r'upper bound of an interval', r'P': r'probability', r'S': r'signal', r'i': r'index of a data point',
})
SYMS('dist-1', [[r'n', r'number of trials (binomial)'], [r'p', r'probability of success in one trial (binomial)'], [r'\lambda', r'Poisson mean, or rate of an exponential']])
SYMS('infer-1', [[r'\alpha', r'significance level: the false-positive rate you accept'], [r'\beta', r'false-negative rate; power is 1 − β'], [r'd', r'effect size in units of the standard deviation']])
SYMS('sig-1', [[r'n', r'number of ADC bits'], [r'N', r'number of samples in the record']])
KEY('desc-1', "Mean and SD describe well-behaved data; median and MAD resist outliers. SD is the spread of readings, SEM = SD/√N is the uncertainty of their mean. Always say which your error bars show.")
KEY('dist-1', "Know the common shapes: normal (sums of small effects), Poisson (counts), uniform (rounding), Lorentzian (line shapes, no defined variance). The central limit theorem makes averages normal.")
KEY('infer-1', "A p-value is how surprising the data would be if nothing were going on, not the chance that nothing is going on. Significance isn't importance; low power and many tests create false findings.")
KEY('corr-1', "Correlation measures linear association, not causation. A high R² doesn't prove the model right: plot the data and the residuals. Least squares = maximum likelihood for Gaussian errors.")
KEY('bayes-1', "Posterior ∝ likelihood × prior: start from what you knew and update with data. With lots of data, the data dominate and Bayesian and classical answers agree.")
KEY('mc-1', "Monte Carlo uses random samples to compute things; its error falls as 1/√N in any dimension. The bootstrap resamples your own data to estimate uncertainty.")
KEY('interp-1', "Interpolation passes through the data; smoothing doesn't. Use splines, not high-degree polynomials (Runge). Extrapolation trusts the model completely.")
KEY('numer-1', "Doubles hold about 16 digits; subtracting close numbers loses them. Smaller steps aren't always better for derivatives. Know each method's error order and when a problem is ill-conditioned.")
KEY('sig-1', "Sample faster than twice the highest frequency, record longer for finer resolution, window to tame leakage, and use PSD units (per Hz) for noise.")
KEY('doe-1', "Design runs so drifts and nuisance factors can't masquerade as your effect: controls, randomization, blocking, interleaving, replication. Keep raw data untouched and record everything.")
SYMS('dist-1', [[r'F', r'cumulative distribution function: chance of a value ≤ x'], [r'n', r'number of trials (binomial)'], [r'p', r'probability of success in one trial (binomial)'], [r'\lambda', r'Poisson mean, or rate of an exponential']])
SYMS('desc-1', [[r'\bar x_w', r'weighted mean'], [r'x_w', r'weighted mean'], [r'w_i', r'weight of value i, equal to 1/σᵢ²']])
SYMS('corr-1', [[r'R', r'R² is the fraction of variation explained by the model'], [r'L', r'likelihood: probability of the data as a function of the parameters'], [r'\mathcal L', r'likelihood: probability of the data as a function of the parameters']])
SYMS('numer-1', [[r'A', r'design matrix of a least-squares problem'], [r'L', r'length or size scale']])
SYMS('sig-1', [[r'L', r'single-sideband phase noise, in dBc/Hz'], [r'\mathcal L', r'single-sideband phase noise, in dBc/Hz'], [r'n', r'number of ADC bits'], [r'N', r'number of samples in the record']])
