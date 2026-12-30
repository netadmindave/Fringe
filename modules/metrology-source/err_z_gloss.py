# Symbol glossary and key ideas for Errors, Uncertainty & Error Budgets.
GLOSS({
 r'y': r'the measurement result (output of the model)', r'x_i': r'input quantity number i of the measurement model', r'x_1': r'first input quantity', r'x_2': r'second input quantity', r'x_N': r'last input quantity', r'x_j': r'input quantity number j',
 r'x': r'a measured or input quantity', r'f': r'the measurement model function, $y=f(x_1,\dots,x_N)$ (or frequency in the noise lesson)',
 r'u': r'standard uncertainty (one standard deviation)', r'u_c': r'combined standard uncertainty of the result', r'u_i': r'contribution of input i to the uncertainty of the result, $|c_i|\,u(x_i)$',
 r'u_1': r'first uncertainty contribution', r'u_2': r'second uncertainty contribution', r'u_x': r'uncertainty of x', r'u_y': r'uncertainty of y',
 r'U': r'expanded uncertainty, $k\,u_c$', r'U_1': r'expanded uncertainty of the first result', r'U_2': r'expanded uncertainty of the second result',
 r'k': r'coverage factor (usually 2 for ≈95%)', r'c_i': r'sensitivity coefficient: how much the result changes per unit change of input i, $\partial f/\partial x_i$',
 r'r': r'correlation coefficient between two inputs, from −1 to +1', r'\nu': r'degrees of freedom (or optical frequency in the interferometry lessons)', r'\nu_i': r'degrees of freedom of contribution i', r'\nu_\text{eff}': r'effective degrees of freedom (Welch–Satterthwaite)',
 r'N': r'number of readings or samples', r'q_k': r'reading number k', r'\bar q': r'mean of the readings', r's': r'sample standard deviation of the readings', r's_{\bar q}': r'standard uncertainty of the mean, $s/\sqrt N$',
 r't': r'Student t factor (or time)', r't_{0.975,\nu}': r'Student t value for a two-sided 95% interval with ν degrees of freedom', r't_{0.975}': r'Student t value for a two-sided 95% interval',
 r'a': r'half-width of an interval of possible values', r'q': r'resolution step (smallest display or ADC increment)',
 r'n': r'refractive index', r'L': r'length (e.g. sample thickness)', r'\Delta\text{OPD}': r'change of optical path difference (sample in minus sample out)', r'n_g': r'group index',
 r'\varphi': r'phase (radians)', r'\sigma_\varphi': r'RMS phase uncertainty (radians)', r'\lambda': r'wavelength', r'\theta': r'angle (tilt or pitch)',
 r'E_n': r'normalized error for comparing two results: $|x_1-x_2|/\sqrt{U_1^2+U_2^2}$', r'\chi^2': r'chi-squared: sum of squared, uncertainty-weighted residuals', r'\chi^2_\nu': r'reduced chi-squared, $\chi^2/(N-p)$',
 r'p': r'number of fitted parameters', r'y_i': r'data value i', r'\sigma_i': r'uncertainty of data point i', r'\sigma': r'standard deviation of the noise on each point', r'r_i': r'residual i: data minus model',
 r'b': r'fitted slope', r'\sigma_y': r'Allan deviation (fractional stability)', r'\sigma_y(\tau)': r'Allan deviation at averaging time τ', r'\tau': r'averaging time',
 r'\bar y_k': r'average over the k-th block of length τ', r'y_k': r'average over block k', r'y_{k+1}': r'average over the next block',
 r'h': r'offset between the measurement axis and the line of motion (Abbe error)', r'\alpha': r'thermal expansion coefficient (1/K)', r'T': r'temperature', r'\delta T': r'temperature change or uncertainty',
 r'\delta': r'small change or uncertainty in the quantity that follows', r'\Delta\ell': r'path-length difference between the two interferometer arms', r'\delta\nu': r'laser frequency fluctuation',
 r'\epsilon': r'relative amplitude of a leakage or ghost field', r'R': r'reflectance of a surface', r'd': r'distance (dead path)',
 r'i_n': r'noise current', r'q_1': r'first reading', r'B': r'measurement bandwidth (Hz)', r'I': r'photocurrent', r'C': r'a constant factor', r'k': r'coverage factor (or Boltzmann constant in noise formulas)', r'i': r'index counting inputs or data points', r'j': r'second index counting inputs', r'\text{SNR}': r'signal-to-noise ratio (power ratio unless stated)', r'c': r'speed of light',
})
SYMS('fit-1', [[r'a', r'fitted intercept'], [r'b', r'fitted slope'], [r'\sigma', r'uncertainty of each data point']])
SYMS('noise-1', [[r'f', r'offset frequency'], [r'\tau', r'averaging time']])
SYMS('interf-1', [[r'\theta', r'small angular error'], [r'L', r'measured length'], [r'\alpha', r'thermal expansion coefficient (1/K)']])
KEY('voc-1', "Uncertainty is what you can evaluate; error you can't know. Name the measurand completely (frequency, temperature, vacuum, polarization) and start from a measurement model.")
KEY('types-1', "Random errors shrink with averaging; systematic ones don't. You find systematic errors by changing things that shouldn't matter. 'Type A/B' only says how an uncertainty was evaluated.")
KEY('stats-1', "Standard deviation describes the scatter of single readings; divide by √N for the uncertainty of the mean, but only if the readings are independent.")
KEY('typeb-1', "Turn a bound into a standard uncertainty with a divisor: √3 for 'anywhere in ±a', √2 for a sinusoidal error, √12 for a resolution step, k for a certificate.")
KEY('prop-1', "Multiply each input's uncertainty by how strongly it moves the result, then add in quadrature. Correlated errors add linearly; a differential design makes them cancel.")
KEY('comb-1', "Combine, expand with k (usually 2), round the uncertainty to 1–2 digits, and match the value's decimals. Always state k and the conditions.")
KEY('budget-1', "A budget lists every effect, shows which one dominates, and turns a target into specs for each part. Compare it with real reproducibility: if scatter is bigger, something is missing.")
KEY('noise-1', "Averaging helps only while the noise is white. The Allan deviation shows the best averaging time: the bottom of the curve. Past it, drift wins.")
KEY('fit-1', "Spread your x values to pin down a slope, look at the residuals, and check reduced χ² ≈ 1. Extra fit parameters always lower χ² but can overfit.")
KEY('syst-1', "Expose hidden errors by reversing, substituting, nulling and varying things, and by comparing with independent methods. E_n ≤ 1 means two results agree.")
KEY('interf-1', "Know the classic interferometer errors: Abbe (first order in angle), cosine (second order), thermal expansion, dead path, cyclic nonlinearity and wrong fringe order.")
KEY('trace-1', "Traceability is an unbroken, documented chain of calibrations to the SI. Your length traces through the comb's GPS-referenced frequency.")
