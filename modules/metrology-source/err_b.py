# =====================================================================
U('prop', 'Propagation of uncertainty & correlation', '🔀', "Sensitivity coefficients, relative uncertainties for products and powers, correlated inputs, nonlinear models and Monte Carlo.")
L('prop-1', 'The law of propagation', 9, r"""
# First-order propagation (GUM eq. 10 and 13)
For $y=f(x_1,\dots,x_N)$ with standard uncertainties $u(x_i)$:
$$u_c^2(y)=\sum_i c_i^2u^2(x_i)+2\sum_{i<j}c_ic_j\,u(x_i)u(x_j)\,r(x_i,x_j),\qquad c_i=\frac{\partial f}{\partial x_i}.$$
- Uncorrelated inputs: **root-sum-square** of the contributions $c_iu(x_i)$.
- Fully correlated ($r=+1$): contributions **add linearly**. Anti-correlated ($r=-1$): they subtract; that's how a differential or common-path design cancels errors.

## Shortcuts
- Sum/difference $y=x_1\pm x_2$: $u^2=u_1^2+u_2^2$ (uncorrelated).
- Product/quotient/power $y=Cx_1^ax_2^b$: $\left(\frac{u_y}{y}\right)^2=\left(a\frac{u_1}{x_1}\right)^2+\left(b\frac{u_2}{x_2}\right)^2$.
- Exponentials/logs: $y=\ln x$ → $u_y=u_x/x$.

## Correlation shows up more than you think
- Two quantities computed from the **same** calibration (same wavelength, same thermometer) are correlated.
- n and L fitted from the same data are usually **anti**-correlated (a longer L forces a smaller n−1). Report the covariance if someone will combine them.
- Measuring a **difference** with a common reference (sample in vs out with the same laser, same arm) cancels the correlated parts: a design choice, not luck.

## When first order fails: Monte Carlo (GUM Supplement 1, JCGM 101)
If the model is strongly nonlinear over the uncertainty range, or an input distribution is very non-normal (e.g. arcsine cyclic error dominates), or the output is asymmetric: draw $10^5$–$10^6$ samples of each input from its distribution, compute $y$ for each, and read the mean, standard deviation and a 95% coverage interval from the result. It also checks your linear propagation.

## Example: cosine error is second order
$\Delta\text{OPD}$ through a tilted slab grows as $\theta^2$. With $\theta=0\pm1$ mrad, first-order propagation gives $\partial/\partial\theta=0$ at $\theta=0$, so **zero** uncertainty. Wrong: the effect is a one-sided bias of mean $\propto u_\theta^2$. Use the second-order term or Monte Carlo.
""")
NQ('pr-1', r"$n=1+A/L$ with $A=4.44024$ mm ($u_A=1$ nm) and $L=10.00000$ mm ($u_L=3$ nm), uncorrelated. Combined standard uncertainty of $n$, in units of $10^{-7}$?",
   sqrt((1e-6/10)**2+(4.44024/100*3e-6)**2)/1e-7, '×10⁻⁷',
   r"$c_A=1/L=0.1$/mm → $0.1\times10^{-6}=1.0\times10^{-7}$. $c_L=-A/L^2=-0.0444$/mm → $0.0444\times3\times10^{-6}=1.33\times10^{-7}$. RSS: $1.67\times10^{-7}$.",
   "Two contributions, then RSS. Keep mm.", tol=0.01, d=2)
NQ('pr-2', r"Optical path $nL$ with $n=1.444$ ($u_n=1\times10^{-6}$) and $L=10$ mm ($u_L/L=2\times10^{-7}$). Relative uncertainty of $nL$, in units of $10^{-7}$?", sqrt((1e-6/1.444)**2+(2e-7)**2)/1e-7, '×10⁻⁷',
   r"Relative: $u_n/n=6.93\times10^{-7}$, $u_L/L=2\times10^{-7}$. RSS: $7.2\times10^{-7}$.", "Product rule with relative uncertainties.", tol=0.01)
NQ('pr-3', r"Two contributions of $3\times10^{-7}$ and $4\times10^{-7}$ are **fully correlated** ($r=+1$, same sign). Combined, in units of $10^{-7}$?", 7.0, '×10⁻⁷',
   r"Fully correlated contributions add linearly: 7. (Uncorrelated would give 5.)", "r = +1 → linear sum.", tol=0.001, d=1)
NQ('pr-4', r"Two uncertainty contributions of $3\times10^{-7}$ and $4\times10^{-7}$ are uncorrelated. What is their combined standard uncertainty, in units of $10^{-7}$?", 5.0, '×10⁻⁷', r"$\sqrt{9+16}=5$.", "RSS.", tol=0.001, d=1)
NQ('pr-5', r"An area is computed from a measured radius: $A=\pi r^2$. If $u_r/r=0.1\%$, what is $u_A/A$ in percent?", 0.2, '%',
   r"Power rule: $u_A/A=2\,u_r/r=0.2\%$.", "Exponent times relative uncertainty.", tol=0.001, d=1)
MC('pr-6', r"Why does linear propagation give zero uncertainty for a cosine (tilt) error when the nominal tilt is zero?",
   r"The first derivative of $1-\cos\theta$ is zero at $\theta=0$, so only the second-order term contributes",
   r"Tilt errors are always fully correlated with the length error, so they cancel exactly",
   r"Cosine errors are random, and random errors propagate with a sensitivity factor of zero at the origin",
   r"The GUM forbids including geometric errors in a propagation of uncertainty",
   r"$c=\partial f/\partial\theta=\sin\theta\to0$. The real effect is a one-sided bias ≈ $L\langle\theta^2\rangle/2$. Include it via the second-order term, as a correction with uncertainty, or by Monte Carlo.",
   "Look at the first derivative at θ = 0.", d=2)
MC('pr-7', r"Your sample-in and sample-out measurements both use the same laser frequency. How does a frequency error enter the difference?",
   r"Mostly cancels in the common path; only its effect on the extra path $(n-1)L$ remains",
   r"Adds twice, since the error appears in both measurements independently",
   r"Adds as the RSS of the two measurements, since they are uncorrelated",
   r"Doesn't enter at all, since the laser frequency is never part of the OPD measurement model",
   r"Both arms see the same frequency: the error is correlated and cancels in the common part, leaving $(n-1)L\,\delta\nu/\nu$. That's the payoff of a differential design.",
   "Correlated errors in a difference.", d=2)
MC('pr-8', r"When should you use a Monte Carlo evaluation (GUM-S1) instead of linear propagation?",
   r"When the model is strongly nonlinear over the input range or an input distribution is far from normal",
   r"Whenever there are more than three input quantities in the measurement model",
   r"Only when the inputs are all normally distributed and the model is linear",
   r"When there's no time to compute derivatives, since it always gives exactly the same answer as linear propagation",
   r"Linear propagation assumes the model is linear over ± a few u and summarizes with a normal distribution. Strong curvature or a dominant arcsine/rectangular term makes that inaccurate; sampling the inputs handles both.",
   "What does the linear method assume?")
TF('pr-9', r"n and L fitted from the same data set are often negatively correlated, so a reader combining them should be given their covariance.", True,
   r"If the data constrain $(n-1)L$ tightly, an error that lengthens L must shrink n−1. Ignoring the covariance overstates the uncertainty of $(n-1)L$ and understates others.",
   "What does the data constrain?")

# =====================================================================
U('comb', 'Combined & expanded uncertainty, and reporting', '🧾', "Building u_c, effective degrees of freedom, choosing k, rounding and writing the result.")
L('comb-1', 'From budget to a reported number', 7, r"""
# Steps
1. Model: $y=f(x_i)$, including corrections.
2. Estimate each $x_i$ and its standard uncertainty (Type A or B) and degrees of freedom $\nu_i$.
3. Sensitivity coefficients $c_i$; contributions $u_i(y)=|c_i|u(x_i)$.
4. Combine (with correlations): $u_c$.
5. **Effective degrees of freedom** (Welch–Satterthwaite):
$$\nu_\text{eff}=\frac{u_c^4}{\sum_i u_i(y)^4/\nu_i}.$$
Type B terms usually get $\nu_i=\infty$ (or a value from how uncertain you think the uncertainty is: $\nu\approx\frac12(\Delta u/u)^{-2}$).
6. Expanded $U=k\,u_c$, $k=t_{0.975}(\nu_\text{eff})$, often ≈2.
7. Report.

## Writing the result
- Round the uncertainty to **one or two significant figures**; round the value to the same decimal place.
- $n=1.444\,024\,3(12)$ means $u_c=1.2\times10^{-6}$ in the last digits (concise notation, standard uncertainty).
- Or: $n=1.444\,024\,3\pm0.000\,002\,4$ ($k=2$, ≈95%).
- State the measurand conditions (frequency, temperature, vacuum, polarization) and the budget.

## Budget table columns
Source | type (A/B) | distribution | value/estimate | $u(x_i)$ | $c_i$ | $u_i(y)$ | $\nu_i$ | notes. Sort by contribution; the top two or three usually set $u_c$.
""")
NQ('cb-1', r"Contributions: Type A $1.0\times10^{-7}$ with $\nu=9$; Type B $1.5\times10^{-7}$ with $\nu=\infty$. Combined $u_c$ in units of $10^{-7}$?", sqrt(1+1.5**2), '×10⁻⁷',
   r"$\sqrt{1.0^2+1.5^2}=1.80\times10^{-7}$.", "RSS.", tol=0.005, d=1)
NQ('cb-2', r"A budget has a Type A contribution of $1.0\times10^{-7}$ with $\nu=9$ and a Type B contribution of $1.5\times10^{-7}$ with $\nu=\infty$. What are the effective degrees of freedom by Welch–Satterthwaite?", (1+1.5**2)**2/(1**4/9), '',
   r"$\nu_\text{eff}=u_c^4/(u_A^4/9)=(3.25)^2/(1/9)=95$. Large, so $k=2$ is fine.", "u_c⁴ / Σ uᵢ⁴/νᵢ; infinite ν drops out.", tol=0.01, d=2)
NQ('cb-3', r"A budget where the Type A term dominates: $u_A=2.0\times10^{-7}$ ($\nu=4$), $u_B=0.5\times10^{-7}$ ($\nu=\infty$). Effective degrees of freedom?", (4+0.25)**2/(16/4), '',
   r"$u_c^2=4.25$; $\nu_\text{eff}=4.25^2/(2^4/4)=18.06/4=4.5$. Use $t_{0.975}(4.5)\approx2.7$, not 2.", "Same formula.", tol=0.01, d=2)
MC('cb-4', r"Which is a correctly rounded result?",
   r"$n=1.444\,024(3)$, i.e. $u_c=3\times10^{-6}$",
   r"$n=1.444\,024\,317(3)$, i.e. $u_c=3\times10^{-6}$",
   r"$n=1.44(3\times10^{-6})$, i.e. $u_c=3\times10^{-6}$",
   r"$n=1.444\,024\pm0.000\,003\,174\,2$ with $k=2$",
   r"Round the uncertainty to 1–2 significant figures and the value to the same decimal place. Extra digits beyond the uncertainty are noise; too few throw away information.",
   "Match the decimal places.", d=1)
MC('cb-5', r"Why isn't $k=2$ always right for a 95% interval?",
   r"With few effective degrees of freedom the t-distribution is wider, so $k$ must be larger",
   r"Because $k=2$ is reserved for Type B uncertainties, and Type A uncertainties need a different factor",
   r"Because the GUM requires $k=3$ for any result reported to more than six digits",
   r"Because a 95% interval always needs $k=1.96$ exactly, never a rounded value",
   r"$k=2$ assumes a normal output with large $\nu_\text{eff}$. When a Type A term from few readings dominates, use $t_{0.975}(\nu_\text{eff})$, e.g. 2.78 for ν = 4.",
   "Student's t.", d=2)
NQ('cb-6', r"You estimate that a Type B uncertainty is itself uncertain by about 25%. What degrees of freedom does $\nu\approx\frac12(\Delta u/u)^{-2}$ assign?", 0.5/0.25**2, '',
   r"$0.5/0.0625=8$.", "Plug in 0.25.", tol=0.001, d=2)

# =====================================================================
U('budget', 'Building & allocating an error budget', '🧮', "Bottom-up budgets, top-down allocation, worst case vs RSS, dominant terms and design trades.")
L('budget-1', 'Bottom-up and top-down', 9, r"""
# Bottom-up: what will my uncertainty be?
List **every** effect (brainstorm by category: source, beam path, sample, detection, environment, analysis, definition), write its model, estimate $u_i(y)$, combine. A useful order:
1. Write the measurement equation and every correction.
2. Sensitivity of $y$ to each input (analytic derivative, or perturb a simulation).
3. Size each input's uncertainty, citing a source (spec, calibration, measurement, physics).
4. Sort by contribution. The largest one or two typically set the total: in RSS, a term at 30% of the largest adds only ~4%.

## Top-down: what must each part achieve?
Start from the target (e.g. $u_c(n)=1\times10^{-7}$) and **allocate**. With $N$ comparable terms each may be $\approx\text{target}/\sqrt N$. Give hard-to-improve items a larger share; tighten cheap ones. The allocation turns into specs: δL ≤ 2 nm, δOPD ≤ 1 nm, δT ≤ 10 mK, tilt ≤ 0.8 mrad...

[[widget:nbudget]]

## Worst case vs RSS
- **RSS** (statistical): independent contributions rarely all peak together. Standard for uncertainty.
- **Worst case** (linear sum of bounds): used for tolerances and safety, or when effects are correlated. Always ≥ RSS; overly pessimistic for many terms.

## Budgets drive design
- If length dominates, every nm of length capability is worth more than any OPD improvement.
- If temperature dominates, a thinner sample doesn't help (dn/dT δT doesn't depend on L), but a thicker one helps OPD and length terms (they scale as 1/L).
- Thickness trade: OPD and length terms ∝ 1/L; tilt and temperature terms don't depend on L; inhomogeneity and gradients get worse with larger samples.

## Keep the budget alive
Update it when the apparatus changes; compare it with the observed reproducibility. If the observed scatter is larger than the budget predicts, something's missing.
""")
NQ('bu-1', r"Target $u_c(n)=1\times10^{-7}$ split equally among 5 independent terms. What may each term contribute, in units of $10^{-8}$?", 10/sqrt(5), '×10⁻⁸',
   r"$10^{-7}/\sqrt5=4.5\times10^{-8}$ each.", "target/√N.", tol=0.01, d=1)
NQ('bu-2', r"Terms of 10, 3, 3 and 2 (arbitrary units). By what percent does the RSS exceed the largest term alone?", 100*(sqrt(100+9+9+4)/10-1), '%',
   r"$\sqrt{122}=11.05$, only 10.5% above 10. Shrinking the three small terms barely helps; attack the 10.", "RSS vs largest.", tol=0.01, d=1)
NQ('bu-3', r"An error budget has four independent terms of 10, 3, 3 and 2 (arbitrary units). What is their worst-case (linear) sum divided by their root-sum-square?", (10+3+3+2)/sqrt(122), '',
   r"$18/11.05=1.63$. Worst case is 63% more pessimistic here.", "Linear sum / RSS.", tol=0.01, d=1)
MC('bu-4', r"Your budget is dominated by the temperature term $(dn/dT)\,\delta T$. Does a thicker sample help?",
   r"No: that term doesn't depend on L, though a thicker sample still shrinks the OPD and length terms",
   r"Yes: all terms scale as $1/L$, so doubling L halves the temperature term as well",
   r"Yes: a thicker sample has more thermal mass, which reduces $\delta T$ by the same factor that L increases",
   r"No: a thicker sample always makes every term in the budget larger",
   r"$\delta n=(dn/dT)\delta T$ is per unit length already. Only better temperature knowledge (or working where dn/dT is small) helps. OPD/L and (n−1)δL/L do improve with L.",
   "Which terms contain L?", d=2)
MC('bu-5', r"Observed reproducibility (day-to-day) is $8\times10^{-7}$ but your budget predicts $u_c=3\times10^{-7}$. What's the right conclusion?",
   r"An effect is missing or underestimated; find it before trusting the budget",
   r"The budget is right; the day-to-day scatter is just bad luck and can be ignored",
   r"Report $3\times10^{-7}$, since budgets are more reliable than measured scatter",
   r"Average more days until the scatter falls to the predicted value",
   r"Reproducibility is a direct test of the budget. A large excess means an unmodeled effect (alignment, mount stress, thermal history, drift). Average more only if the scatter is truly random, and report at least the observed spread.",
   "Data beat assumptions.", d=2)
MC('bu-6', r"When is a worst-case (linear) sum of error bounds the right choice instead of RSS?",
   r"For tolerancing to guarantee a spec, or when the effects are correlated",
   r"Whenever the measurement has more than ten independent contributions",
   r"For any uncertainty reported under the GUM, which requires linear sums of all contributions",
   r"Only when all inputs are normally distributed with identical widths",
   r"RSS estimates the likely spread of independent effects. A guarantee (fit, safety) or correlated effects call for linear addition.",
   "Guarantee vs likely spread.")
OR('bu-7', r"Walk through how you'd build the error budget for your absolute index measurement, from the measurement equation to the reported number.",
   r"""Define the measurand (phase index, frequency, temperature, vacuum, polarization). Model: $n=1+\Delta\text{OPD}/L$ with $\Delta\text{OPD}=(\varphi/2\pi+m)\,c/\nu$, plus corrections (tilt, ghosts, thermal expansion of L to temperature T). List inputs by category: source (ν, linewidth), path (tilt, ghosts, beam/Gouy, polarization leakage), sample (L, wedge, inhomogeneity, birefringence, surface layers, T and gradients), detection (phase noise, ADC, nonlinearity, I/Q imbalance), analysis (fit model, fringe order). Sensitivities: 1/L, (n−1)/L, (n−1)/ν, dn/dT. Assign u's (Type A from repeats/Allan; Type B from specs/certificates/physics, with distributions). Combine with correlations, ν_eff, k. Sort, find dominant terms, allocate targets top-down, redesign. Validate against reproducibility and independent checks. Report value(u) with conditions.""",
   ['Specify measurand', 'Measurement model with corrections', 'Categorized list of inputs', 'Sensitivity coefficients', 'Type A and B with distributions', 'Combine, ν_eff, k', 'Sort and allocate', 'Validate vs reproducibility', 'Report'], d=3)
