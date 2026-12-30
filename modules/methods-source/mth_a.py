begin('methods-terms', 'Methods & Terminology: Statistics and Numerics', '🧭', '#e0a72b', '1.0.2',
      "The vocabulary and methods of data analysis: descriptive statistics, distributions, inference and hypothesis tests, correlation and regression, "
      "Bayesian ideas, Monte Carlo and resampling, interpolation and smoothing, numerical methods, signal-processing terms, experiment design and good data practice. "
      "Uses build-19 simulators and question types.")
MOD['minApp'] = 19
MOD['requires'] = ['sims-v1', 'sim-line', 'sim-hist', 'sim-param', 'sim-fft', 'q-multi', 'q-order', 'q-match', 'q-numeric-template', 'md-callouts']

# =====================================================================
U('desc', 'Describing data', '📋', "Mean, median, mode, variance, standard deviation (N vs N−1), SEM, percentiles, IQR, skewness, kurtosis, robust statistics and outliers.")
L('desc-1', 'Center, spread and shape', 8, r"""
# Center
- **Mean** $\bar x=\frac1N\sum x_i$: efficient for symmetric, well-behaved data; dragged by outliers.
- **Median**: the middle value; **robust** (half the data can be wild before it moves much).
- **Mode**: most frequent value (or peak of a histogram).
- **Weighted mean** $\bar x_w=\sum w_ix_i/\sum w_i$ with $w_i=1/\sigma_i^2$ for measurements of unequal quality; its uncertainty is $1/\sqrt{\sum w_i}$.

# Spread
- **Variance** and **standard deviation (SD)**:
$$\sigma=\sqrt{\tfrac1N\sum(x_i-\mu)^2}\ \ (\text{population}),\qquad s=\sqrt{\tfrac{1}{N-1}\sum(x_i-\bar x)^2}\ \ (\text{sample}).$$
Use $N-1$ (Bessel's correction) when the mean is estimated from the same data: one degree of freedom is used up.
- **Standard error of the mean (SEM)** $s/\sqrt N$: how well you know the **mean**, not how spread the data are.
- **Range**, **interquartile range (IQR)** = Q3 − Q1, **percentiles**.
- **Median absolute deviation (MAD)**: median of $|x_i-\text{median}|$; for normal data $\sigma\approx1.4826\,\text{MAD}$. Robust spread.
- **Relative SD / coefficient of variation**: $s/\bar x$.
- **RMS**: $\sqrt{\langle x^2\rangle}$. For zero-mean noise RMS = SD; with an offset, $\text{RMS}^2=\text{SD}^2+\text{mean}^2$.

# Shape
- **Skewness**: asymmetry (long right tail → positive).
- **Kurtosis**: tail weight; normal = 3 (excess kurtosis 0). Heavy tails mean more outliers than a Gaussian predicts.

:::warn Error bars
Always say what an error bar is: ±1 SD (spread of data), ±1 SEM (uncertainty of a mean), or a 95% CI. They differ by factors of $\sqrt N$ and ~2.
:::

# Outliers
Investigate before removing; use a stated criterion (Grubbs, Chauvenet, or a robust method) and report removals. Robust statistics (median, MAD, trimmed mean) reduce sensitivity without deleting data.
""")
NQ('ds-1', r"Data: 2, 4, 4, 5, 7, 8. What is the sample standard deviation $s$?", sqrt(24/5), '',
   r"Mean 5. Deviations −3, −1, −1, 0, 2, 3; squares sum 24. $s=\sqrt{24/5}=2.19$. (Population σ would be $\sqrt{24/6}=2.00$.)", "Use N − 1.", tol=0.02, d=1)
MC('ds-2', r"Which statistic is least affected by a single wild outlier?",
   r"The median", r"The arithmetic mean", r"The sample standard deviation", r"The root-mean-square value",
   r"The median depends only on rank order; one extreme value barely moves it. Mean, SD and RMS all use the values directly.", "Rank-based.", d=1)
NT('ds-3', r"A set of {{N|3}} readings has $s={{s|3}}$ µrad. What is the standard error of the mean, in µrad?", {'N': [4, 400, 1], 's': {'min': 0.5, 'max': 50, 'sig': 2}}, 's/sqrt(N)', 'µrad',
   r"$\text{SEM}=s/\sqrt N={{s|3}}/\sqrt{ {{N|3}} }={{answer|3}}$ µrad.", "s/√N.")
MC('ds-4', r"A plot shows 100 readings' mean with error bars of ±1 SEM. A reader thinks they show the spread of individual readings. How far off is that reading of the plot?",
   r"The individual spread is 10 times larger than the bars", r"The individual spread is 10 times smaller than the bars",
   r"The individual spread is about 2 times larger than the bars", r"The bars show the spread exactly, since SEM and SD coincide",
   r"SD = SEM·√N = 10·SEM for N = 100. This is why every figure must say what the bars mean.", "SEM = SD/√N.", d=2)
NQ('ds-5', r"Noise readings have SD = 3 mV and a DC offset of 4 mV. What is their RMS value, in mV?", 5.0, 'mV',
   r"$\text{RMS}=\sqrt{\text{SD}^2+\text{mean}^2}=\sqrt{9+16}=5$ mV.", "RMS² = SD² + mean².", tol=0.001, d=1)
NQ('ds-6', r"For normally distributed data with MAD = 2.0, what SD does the robust estimate $1.4826\,\text{MAD}$ give?", 1.4826*2, '',
   r"$1.4826\times2.0=2.97$.", "Multiply.", tol=0.005, d=1)
NQ('ds-7', r"Two measurements: $1.4440240\pm0.0000010$ and $1.4440270\pm0.0000020$ (standard uncertainties). Inverse-variance weighted mean? (Give it to 7 decimals.)",
   (1.4440240/1e-12+1.4440270/4e-12)/(1/1e-12+1/4e-12), '',
   r"Weights 1 and 1/4 (relative): $\bar x=(1.4440240\cdot1+1.4440270\cdot0.25)/1.25=1.4440246$. Its uncertainty is $1/\sqrt{1/1^2+1/2^2}\times10^{-6}=0.89\times10^{-6}$.",
   "w = 1/σ².", tol=1e-7, d=3)
MAT('ds-8', r"Match each term to its meaning.", [['Skewness', 'Asymmetry of the distribution'], ['Kurtosis', 'Weight of the tails'], ['IQR', 'Spread of the middle 50%'], ['Mode', 'Most frequent value']],
    r"Skewness: asymmetry. Kurtosis: tail weight (normal = 3). IQR: Q3 − Q1. Mode: the peak.")
MU('ds-9', r"Which are **robust** statistics (resistant to outliers)? Select all.", ['Median', 'Median absolute deviation (MAD)', 'Arithmetic mean', 'Sample standard deviation', 'Interquartile range'], [0, 1, 4],
   r"Median, MAD and IQR depend on ranks/quantiles. Mean and SD use every value directly, so one outlier can dominate them.")
TF('ds-10', r"Dividing by $N-1$ instead of $N$ matters most for small samples.", True, r"For N = 5 the factor $\sqrt{N/(N-1)}$ is 1.12; for N = 1000 it's 1.0005.", "Compare N/(N−1) for small and large N.")

# =====================================================================
U('dist', 'Probability distributions', '🔔', "Normal, uniform, binomial, Poisson, exponential, Cauchy/Lorentzian, χ², Student t; pdf vs cdf; the central limit theorem.")
SIM('mt-dist', title='Distribution explorer',
    params=[dict(id='d', label='Distribution', type='select', options=[['Normal', 0], ['Uniform', 1], ['Exponential', 2], ['Lorentzian (Cauchy)', 3], ['Poisson', 4]], value=0),
            dict(id='mu', label='Center / mean (λ for Poisson)', min=0, max=10, value=5, step=0.1), dict(id='s', label='Width (σ, half-width, scale)', min=0.2, max=4, value=1, step=0.05)],
    plots=[dict(type='line', x=dict(var='x', min=-2, max=15, n=700, label='x'), y=dict(min=0, label='probability density'),
                series=[dict(y='d==0 ? gauss(x,mu,s) : d==1 ? (abs(x-mu)<=s ? 0.5/s : 0) : d==2 ? (x>=mu-s ? exp(-(x-(mu-s))/s)/s : 0) : d==3 ? 1/(pi*s*(1+((x-mu)/s)^2)) : (x>=0 ? mu^round(x)*exp(-mu)/fact(round(x)) : 0)', label='pdf'),
                        dict(y='d==3 ? gauss(x,mu,s) : -1', label='normal (same width) for comparison', color='#6f7bb0', dash=[4, 4])],
                markers=[dict(x='mu', label='center')])],
    note='The Lorentzian (Cauchy) has such heavy tails that its mean and variance are **undefined**: averaging Cauchy samples doesn\'t converge. Laser line shapes and resonances are Lorentzian; noise usually isn\'t.')
SIM('mt-clt', title='Central limit theorem: the mean of n samples', resample=True,
    params=[dict(id='d', label='Parent distribution', type='select', options=[['Uniform', 0], ['Exponential (skewed)', 1], ['Arcsine (sinusoid at random phase)', 2]], value=1),
            dict(id='n', label='Samples averaged, n', min=1, max=50, value=1, step=1)],
    plots=[dict(type='hist', expr='sum(k,1,n, d==0 ? rand() : d==1 ? -ln(rand()+1e-12) : sin(2*pi*rand()))/n', N=8000, bins=60)],
    readouts=[dict(label='SD of the mean', expr='mc_sd', sig=3), dict(label='Parent SD/√n', expr='(d==0 ? 1/sqrt(12) : d==1 ? 1 : 1/sqrt(2))/sqrt(n)', sig=3)],
    note='However odd the parent distribution (if its variance is finite), the mean of n samples tends to a normal distribution with SD = σ/√n.')
L('dist-1', 'The shapes you meet', 9, r"""
# Continuous and discrete
A **pdf** $p(x)$ gives probability per unit $x$; the **cdf** $F(x)=P(X\le x)$ runs from 0 to 1. Discrete distributions have a **pmf**.

| Distribution | Where it appears | Mean, variance |
|---|---|---|
| **Normal** $N(\mu,\sigma^2)$ | sums of many small effects, white noise | $\mu$, $\sigma^2$ |
| **Uniform** on $[a,b]$ | rounding, quantization, bounds only | $(a+b)/2$, $(b-a)^2/12$ |
| **Binomial** $(n,p)$ | k successes in n trials | $np$, $np(1-p)$ |
| **Poisson** $(\lambda)$ | counts: photons, events | $\lambda$, $\lambda$ (shot noise!) |
| **Exponential** | waiting times, lifetimes | $1/\lambda$, $1/\lambda^2$ |
| **Lorentzian (Cauchy)** | resonance and laser line shapes | undefined (heavy tails) |
| **Log-normal** | products of positive factors | |
| **χ²** with ν dof | sums of squared standard normals; fit quality | $\nu$, $2\nu$ |
| **Student t** | mean with estimated σ, small samples | heavier tails than normal |
| **Arcsine (U-shaped)** | a sinusoid sampled at random phase (cyclic errors) | 0, $a^2/2$ |

Normal coverage: ±1σ 68.3%, ±2σ 95.4%, ±3σ 99.73%, ±1.96σ 95%. FWHM = $2\sqrt{2\ln2}\,\sigma=2.355\sigma$.

[[sim:mt-dist]]

## Central limit theorem (CLT)
The sum or mean of many independent variables with finite variance tends to a normal distribution. That's why Gaussian noise models usually work, and why a single dominant non-Gaussian term (a big cyclic error) breaks them.

[[sim:mt-clt]]

## Law of large numbers
The sample mean converges to the true mean as N grows (if the mean exists; not for Cauchy).
""")
NQ('di-1', r"A Gaussian has σ = 0.85 MHz. What is its FWHM, in MHz?", 2.3548*0.85, 'MHz', r"$2\sqrt{2\ln2}\,\sigma=2.355\times0.85=2.00$ MHz.", "FWHM = 2.355σ.", tol=0.005, d=1)
NT('di-2', r"A photodetector counts an average of {{lam|3}} photons per gate (Poisson). What is the shot-noise SNR (mean/SD)?", {'lam': {'min': 10, 'max': 1e6, 'log': True, 'sig': 2}}, 'sqrt(lam)', '',
   r"Poisson: variance = mean, so SD = $\sqrt\lambda$ and SNR = $\lambda/\sqrt\lambda=\sqrt\lambda={{answer|3}}$.", "Variance = mean for Poisson.")
NQ('di-3', r"Variance of a uniform distribution of full width 1 LSB, i.e. its SD in LSB?", 1/sqrt(12), 'LSB', r"$\sigma=w/\sqrt{12}=0.289$ LSB.", "w/√12.", tol=0.005, d=1)
MC('di-4', r"Why does averaging many samples from a Lorentzian (Cauchy) distribution fail to converge?",
   r"Its tails are so heavy that the mean and variance are undefined", r"Its samples are always correlated, so they never average out",
   r"Its variance is finite but its median is undefined, so the mean drifts", r"Its pdf is discrete, so the average can only take integer values",
   r"The Cauchy pdf falls only as $1/x^2$, so $\int x\,p(x)\,dx$ diverges. The mean of N Cauchy samples is itself Cauchy with the same width: no improvement with N. Use the median.", "∫x p(x) dx.", d=3)
NQ('di-5', r"What fraction (percent) of a normal distribution lies within ±2σ?", 100*erf(2/sqrt(2)), '%', r"$\text{erf}(2/\sqrt2)=0.9545$: 95.4%.", "erf(k/√2).", tol=0.001, d=1)
MAT('di-6', r"Match each situation to its distribution.", [['Photon counts per time bin', 'Poisson'], ['ADC rounding error', 'Uniform'], ['Laser line shape (homogeneous)', 'Lorentzian'], ['Sum of many small independent errors', 'Normal']],
    r"Counts → Poisson; quantization → uniform; homogeneous broadening → Lorentzian; CLT → normal.")
MC('di-7', r"Why is Student's t used instead of the normal distribution for a confidence interval from 5 readings?",
   r"The SD is estimated from the same few readings, adding uncertainty and fattening the tails",
   r"With 5 readings the data can't be normal, so a different shape is required by definition",
   r"The t-distribution is narrower, which rewards careful work with smaller intervals",
   r"The normal distribution only applies when the true mean is exactly zero",
   r"Replacing σ by the sample $s$ makes $(\bar x-\mu)/(s/\sqrt N)$ follow t with N−1 dof: heavier tails, larger multipliers (2.78 for ν = 4 vs 1.96).", "σ known vs estimated.", d=2)
TF('di-8', r"A sinusoidal error at random phase has more probability near its extremes than near zero.", True, r"That's the arcsine (U-shaped) distribution, SD = $a/\sqrt2$.", "Where does a sine spend its time?")

# =====================================================================
U('infer', 'Inference: confidence intervals & hypothesis tests', '⚖️', "Confidence intervals, null and alternative hypotheses, p-values, significance, Type I/II errors, power, effect size, t and χ² tests, multiple comparisons.")
SIM('mt-power', title='Hypothesis test: significance and power',
    params=[dict(id='dd', label='True effect size d (in σ)', min=0, max=2, value=0.5, step=0.05), dict(id='n', label='Sample size n', min=2, max=200, value=20, step=1),
            dict(id='z', label='Critical z (1.645 → α = 5% one-sided)', min=1, max=3.5, value=1.645, step=0.005)],
    vars={'shift': 'dd*sqrt(n)'},
    plots=[dict(type='line', x=dict(var='x', min=-4, max=10, n=600, label='test statistic z'), y=dict(min=0, label='density'),
                series=[dict(y='gauss(x,0,1)', label='if H₀ is true'), dict(y='gauss(x,shift,1)', label='if the effect is real')], markers=[dict(x='z', label='reject H₀ →', color='#ff5c7a')])],
    readouts=[dict(label='α (false-positive rate)', expr='0.5*erfc(z/sqrt(2))', sig=3), dict(label='Power (1 − β)', expr='0.5*erfc((z-shift)/sqrt(2))', sig=3)],
    note='Power grows with effect size and with $\\sqrt n$. With low power, a "significant" result is more likely to be a fluke or an exaggeration.')
L('infer-1', 'Testing ideas against data', 9, r"""
# Confidence interval (CI)
A 95% CI is produced by a procedure that captures the true value in 95% of repeated experiments. It is **not** "95% probability the true value is in this particular interval" (that's a Bayesian credible interval).

# Hypothesis testing vocabulary
- **Null hypothesis H₀**: no effect / no difference (e.g., index unchanged after thermal cycling).
- **Alternative H₁**: there is an effect.
- **Test statistic**: e.g. $t=(\bar x-\mu_0)/(s/\sqrt N)$; $\chi^2$; $F$.
- **p-value**: probability, **if H₀ were true**, of a statistic at least as extreme as observed. Not the probability that H₀ is true.
- **Significance level α** (often 0.05): reject H₀ if p < α.
- **Type I error** (false positive): rejecting a true H₀; rate α.
- **Type II error** (false negative): missing a real effect; rate β. **Power** = 1 − β.
- **Effect size**: how big the effect is (e.g., Cohen's d = difference/SD). Significance ≠ importance: with huge N a trivial effect is "significant".
- **One- vs two-sided** tests.

[[sim:mt-power]]

# Common tests
- **t-test** (one-sample, two-sample, paired): compare means.
- **χ² goodness of fit**: data vs model with known uncertainties ($\chi^2_\nu\approx1$).
- **F-test**: compare variances or nested models.
- **Kolmogorov–Smirnov**: compare distributions.
- **Non-parametric** (Wilcoxon, Mann–Whitney): ranks, robust to non-normal data.

# Pitfalls
- **Multiple comparisons**: test 20 things at α = 0.05 and you expect one false positive. Correct (Bonferroni: α/m) or pre-register.
- **p-hacking / garden of forking paths**: trying analyses until p < 0.05.
- Absence of evidence ≠ evidence of absence: a non-significant result with low power says little.
""")
NT('in-1', r"A one-sample t statistic: $\bar x-\mu_0={{dx|3}}\times10^{-6}$, $s={{s|3}}\times10^{-6}$, $N={{N|2}}$. Compute $t=(\bar x-\mu_0)/(s/\sqrt N)$.",
   {'dx': {'min': 0.5, 'max': 5, 'sig': 2}, 's': {'min': 1, 'max': 8, 'sig': 2}, 'N': [4, 40, 1]}, 'dx/(s/sqrt(N))', '',
   r"$t={{dx|3}}/({{s|3}}/\sqrt{ {{N|2}} })={{answer|3}}$ with ν = N − 1 degrees of freedom.", "Divide by the SEM.")
MC('in-2', r"You get p = 0.03 for 'index changed after thermal cycling'. Which statement is correct?",
   r"If there were no change, a difference this large or larger would appear about 3% of the time",
   r"There is a 3% probability that the index really did not change after cycling",
   r"There is a 97% probability that the index really changed by the measured amount after thermal cycling",
   r"The measured change is 3% of the index, which is large enough to matter",
   r"A p-value is computed assuming H₀; it is not the probability of H₀ or H₁, and says nothing about how big or important the change is.", "p is computed assuming H₀.", d=2)
NQ('in-3', r"You test 20 independent hypotheses, all actually null, at α = 0.05. What is the probability (%) of at least one false positive?", 100*(1-0.95**20), '%',
   r"$1-0.95^{20}=0.64$: 64%. Bonferroni would use α = 0.05/20 = 0.0025 per test.", "1 − (1 − α)^m.", tol=0.005, d=2)
MAT('in-4', r"Match each term to its definition.", [['Type I error', 'Rejecting a true null hypothesis'], ['Type II error', 'Failing to detect a real effect'], ['Power', 'Probability of detecting a real effect'], ['α', 'Chosen false-positive rate']],
    r"Type I = false positive (rate α); Type II = false negative (rate β); power = 1 − β.")
MC('in-5', r"With 10⁶ readings you find a statistically significant index change of $2\times10^{-9}$. What's the right takeaway?",
   r"It's real but probably irrelevant for your $10^{-6}$ goal: significance is not importance",
   r"It must be important, since anything that's statistically significant also matters scientifically",
   r"It must be a mistake, since effects below $10^{-6}$ can never be significant",
   r"It proves the null hypothesis false for every possible sample and temperature",
   r"Huge N makes tiny effects significant. Judge the effect size against what matters (your uncertainty budget), and check systematics: at that level a systematic is more likely than a real change.", "Effect size vs significance.", d=2)
MU('in-6', r"Which practices inflate the false-positive rate? Select all.", ['Testing many analysis variants and reporting the best p', 'Stopping data collection as soon as p < 0.05', 'Pre-registering the analysis plan', 'Applying a Bonferroni correction for many tests', 'Removing outliers only when they spoil significance'], [0, 1, 4],
   r"Forking paths, optional stopping and selective outlier removal all bias toward 'significant'. Pre-registration and multiple-comparison corrections protect against it.")
TF('in-7', r"A 95% confidence interval means there's a 95% probability that the true value lies in the interval you just computed.", False,
   r"Frequentist CI: 95% of intervals from repeated experiments would contain the true value. For a probability statement about this interval, you need a Bayesian credible interval (with a prior).", "Procedure vs this interval.")
NQ('in-8', r"Power for a one-sided z test: effect $d=0.5\sigma$, $n=20$, critical $z=1.645$. Power $=\Phi(d\sqrt n-z)$. In percent?", 100*0.5*(1+erf((0.5*sqrt(20)-1.645)/sqrt(2))), '%',
   r"$d\sqrt n=2.236$; $2.236-1.645=0.591$; $\Phi(0.591)=0.72$: 72% power.", "Φ(x) = ½[1 + erf(x/√2)].", tol=0.01, d=3)

# =====================================================================
U('corr', 'Correlation, regression & likelihood', '📈', "Covariance, Pearson r, R², causation, residuals, leverage, weighted and errors-in-variables fits, maximum likelihood, χ² and nonlinear least squares.")
SIM('mt-corr', title='Correlation: what r looks like', resample=True,
    params=[dict(id='rho', label='True correlation ρ', min=-1, max=1, value=0.6, step=0.01)],
    vars={'u': 'randn()', 'v': 'randn()'},
    plots=[dict(type='param', s=dict(min=0, max=1, n=150), series=[dict(x='u', y='rho*u + sqrt(1-rho^2)*v', points=True, label='')], equal=True, x=dict(min=-3.5, max=3.5, label='x'), y=dict(min=-3.5, max=3.5, label='y'))],
    readouts=[dict(label='R² = ρ²', expr='rho^2', sig=3)],
    note='R² = {{rho^2|2}}: the fraction of the variance of y "explained" by a linear relation with x. A strong correlation is not evidence of causation (temperature may drive both your index and your laser frequency).')
L('corr-1', 'Relationships between variables', 9, r"""
# Covariance and correlation
$$\text{cov}(x,y)=\frac{1}{N-1}\sum(x_i-\bar x)(y_i-\bar y),\qquad r=\frac{\text{cov}(x,y)}{s_xs_y}\in[-1,1].$$
- **Pearson r** measures **linear** association; a perfect parabola can have r = 0. **Spearman ρ** uses ranks (monotonic relations).
- **R²** (coefficient of determination) = fraction of variance explained by the model; for simple linear regression $R^2=r^2$. A high R² doesn't mean the model is right: look at residuals.
- **Correlation ≠ causation**: confounders (lab temperature), reverse causation, coincidence.
- **Anscombe's quartet**: four data sets with identical means, variances, r and fit line, but completely different shapes. **Plot your data.**

[[sim:mt-corr]]

# Regression vocabulary
- **Residual**: data − model. Plot vs x, vs time, vs anything that might matter.
- **Leverage**: points far out in x have outsized influence on the fit.
- **Heteroscedasticity**: uncertainty that changes across the data → use **weighted least squares**.
- **Errors in x** too: ordinary least squares is biased; use **orthogonal distance regression (ODR)**, Deming regression or York's method.
- **Nonlinear least squares** (Levenberg–Marquardt): iterative; needs starting guesses; can find local minima; returns a covariance matrix of parameters.

# Likelihood
- **Likelihood** $\mathcal L(\theta)=p(\text{data}\mid\theta)$, viewed as a function of the parameters.
- **Maximum likelihood estimation (MLE)**: choose θ maximizing $\mathcal L$. For Gaussian errors, MLE = least squares (minimize $\chi^2$). For Poisson counts, use Poisson likelihood, not least squares, at low counts.
- Curvature of $-\ln\mathcal L$ at the minimum gives parameter uncertainties (Fisher information); $\Delta\chi^2=1$ marks a 1σ interval for one parameter.
""")
NQ('co-1', r"cov(x, y) = 1.2, $s_x=2.0$, $s_y=1.0$. Pearson r?", 0.6, '', r"$r=1.2/(2.0\times1.0)=0.60$; $R^2=0.36$.", "cov/(s_x s_y).", tol=0.001, d=1)
MC('co-2', r"Data follow $y=x^2$ exactly for x from −1 to 1. What is Pearson's r?",
   r"About 0, because the relation is not linear and the two halves cancel", r"Exactly 1, because y is a perfect function of x",
   r"Exactly −1, because y decreases for negative x", r"About 0.5, because half of the data points rise while the other half of them fall",
   r"r measures linear association. A symmetric parabola has zero linear trend. Always plot the data (Anscombe).", "Linear association only.", d=2)
MC('co-3', r"You fit index vs temperature where the temperature readings also have significant uncertainty. What's the issue with ordinary least squares?",
   r"OLS assumes x is exact; errors in x bias the slope toward zero (attenuation), so use ODR or York regression",
   r"OLS cannot fit straight lines when both variables are measured in physical units, so rescale both to dimensionless form",
   r"OLS doubles the slope when x has errors, so divide the fitted slope by two",
   r"Nothing: OLS automatically accounts for uncertainty in both variables",
   r"Noise in x smears the points horizontally and flattens the fitted slope (regression dilution). Errors-in-variables methods weight both directions.", "Which variable does OLS assume is exact?", d=3)
MC('co-4', r"For independent Gaussian measurement errors, maximizing the likelihood is equivalent to…",
   r"minimizing χ², the weighted sum of squared residuals", r"maximizing the correlation coefficient between data and model",
   r"minimizing the sum of absolute residuals, which is robust to outliers", r"choosing the model with the most free parameters available",
   r"$\ln\mathcal L=-\tfrac12\sum(r_i/\sigma_i)^2+\text{const}$, so maximizing $\mathcal L$ minimizes χ². Absolute residuals correspond to Laplace errors.", "Write ln L for Gaussians.", d=2)
MU('co-5', r"A fit has R² = 0.995. Which could still be true? Select all.", ['The model is the wrong functional form', 'The residuals show clear systematic structure', 'A single high-leverage point drives the fit', 'The uncertainties are badly misestimated'], [0, 1, 2, 3],
   r"R² only measures variance explained. All four problems can coexist with high R²; check residuals, leverage and χ²_ν.")
TF('co-6', r"For a single fitted parameter with Gaussian errors, the 1σ interval is where χ² rises by 1 above its minimum.", True, r"$\Delta\chi^2=1$ ↔ 68.3% for one parameter (Δχ² = 2.30 for a joint 2-parameter region).", "Δχ² rule.")
MAT('co-7', r"Match the method to the problem.", [['Weighted least squares', 'Uncertainties vary from point to point'], ['Orthogonal distance regression', 'Both x and y have errors'], ['Poisson likelihood', 'Low photon counts'], ['Levenberg–Marquardt', 'Model nonlinear in its parameters']],
    r"WLS: heteroscedastic errors. ODR: errors in x and y. Poisson likelihood: counts. LM: iterative nonlinear least squares.")
