# Focus-friendly rewrites, part 3.
BODY('meas-1', r"""
# Different methods, different answers
Each index method measures something slightly different, with its own accuracy.

| Method | What it gives | Typical accuracy |
|---|---|---|
| Minimum-deviation prism | absolute phase index | $\pm5\times10^{-6}$; about $10^{-6}$ at national labs |
| V-block (Hilger–Chance) | index relative to a reference block | about $10^{-5}$ |
| Abbe refractometer | index from the critical angle | $\pm2\times10^{-4}$ |
| Prism coupler | index of films or bulk | $10^{-4}$ to $5\times10^{-5}$ |
| Ellipsometry | index and thickness of films | depends on the model |
| Becke line | match to an immersion oil | about $10^{-3}$ |
| Low-coherence / pulse timing | group index × thickness | depends on thickness |
| Interferometry | index × thickness | can beat $10^{-6}$ |

# The reference: minimum deviation
Shine light through a prism and rotate it until the beam bends the least.
$$n=\frac{\sin\frac{A+\delta}{2}}{\sin\frac A2}$$
- $A$ = prism **apex angle** (the angle between its two faces).
- $\delta$ = **minimum deviation** angle: how much the beam bends at that setting.

Only angles are needed, and angles can be measured very precisely. That's why national labs (NIST, PTB) and NASA's cryogenic CHARMS use it. The catch: you need a well-made prism of the material.

:::note How sensitive?
A 1 arcsecond error in $\delta$ changes $n$ by a few $10^{-6}$. Labs measure both directions (rotate the prism 180°) to get $2\delta$.
:::

# Other quick methods
- **V-block:** the sample sits in a V-shaped notch in a block of known index; the beam deviation gives the difference. Fast; used in glass factories.
- **Abbe refractometer:** finds the critical angle for total internal reflection. Only works if the sample's index is **below** the instrument prism's (about 1.6–1.8).
- **Becke line:** put a fragment in oil under a microscope. Raise the focus: the bright line moves into the higher-index material. Change oils until it vanishes.

# Air gets in the way
If any beam path is in air:
- $n_\text{air}-1\approx2.7\times10^{-4}$ at 1550 nm (Ciddor or Edlén formulas).
- It changes by $-0.93\times10^{-6}$ per kelvin and $+2.7\times10^{-9}$ per pascal.
- Catalog indices are relative to air. **Vacuum removes the problem.**

# Measuring index and thickness together
- **Low-coherence + focus shift:** an OCT-type scan gives $n_gL$ ($n_g$ = group index, $L$ = thickness); the focus shift through the slab gives roughly $L/n$. Together: both.
- **Tilting the plate** and counting fringes: the fringe count depends on both $n$ and $L$.
- **Etalon fringes:** fringe spacing in frequency is $\Delta\nu=c/(2n_gL)$ ($c$ = speed of light).
- The next unit goes deep on this.
""")

BODY('metro-1', r"""
# Every interferometer measures a product
Light passing through a slab of thickness $L$ picks up phase
$$\varphi=\frac{2\pi\nu nL}{c}$$
- $\varphi$ = phase (radians); $\nu$ = laser frequency; $n$ = index; $c$ = speed of light.

Compare with the same path in vacuum (sample in vs out):
$$\Delta\text{OPD}=(n-1)L$$
$\Delta\text{OPD}$ = change in optical path difference. So **index needs length.**

# How errors add up
$$\delta n=\frac{\delta(\Delta\text{OPD})}{L}\ \oplus\ (n-1)\frac{\delta L}{L}\ \oplus\ (n-1)\frac{\delta\nu}{\nu}$$
- $\delta$ means "uncertainty in". $\oplus$ means "add in quadrature" (square, sum, square root).

**For 10 mm of fused silica** ($n-1=0.444$), reaching $\delta n=10^{-7}$ needs:
- Optical path to **1 nm**.
- Thickness to **2.3 nm**.
- Laser frequency to about **43 MHz** (out of 193 THz). The comb lock is far better than this.

:::warn The micrometer problem
A good micrometer (±1 µm) limits you to $4\times10^{-5}$. That's why measuring thickness **inside the cryostat, at temperature** is the heart of the project.
:::

# The fringe-order problem
A phase meter only sees the **fraction** of a fringe. For 10 mm of silica at 1550 nm, $(n-1)L/\lambda\approx2865$ fringes. You must find the whole number too.

Three ways:
1. **Synthetic wavelength.** Measure at two frequencies $\Delta\nu$ apart. The phase difference repeats every $\Lambda=c/\Delta\nu$ of path. 100 GHz → 3 mm. Use bigger and bigger steps to pin down the count.
2. **Frequency scanning.** The phase slope gives a **group** path, $(n_g-1)L$. Converting to phase index needs the dispersion (and its uncertainty).
3. **Prior knowledge.** If you know $n$ from literature to better than $\lambda/(2L)$ (about $8\times10^{-5}$ for 10 mm), and $L$ well enough, you can pick the whole number directly.

# Getting L inside the cryostat
1. **Platen / step height.** Put the sample on a mirror. One beam measures the step from the sample top to the mirror (that's $L$, in vacuum). Another goes through the glass to the mirror ($nL$). Same laser, same interferometer.
2. **Etalon echo.** The beam that bounces twice inside the slab is delayed by $2n_gL$. Combined with $(n-1)L$, that gives two equations, but they mix $n$ and $n_g$, so you need the dispersion very accurately.
3. **Room-temperature length + expansion data.** Limited by how well you know the expansion integral down to 77 K.
4. **Dual-comb or multi-wavelength ranging** of both faces.
""")

BODY('metro-2', r"""
# The recipe
1. Write the measurement equation (here $n=1+\Delta\text{OPD}/L$).
2. List every input and every effect that could shift the result.
3. For each, find its **sensitivity**: how much $n$ moves per unit change.
4. Multiply each uncertainty by its sensitivity.
5. Add the results **in quadrature** (GUM method):
$$u_c(n)=\sqrt{\sum_i\left(\frac{\partial n}{\partial x_i}\,u(x_i)\right)^2}$$
- $u_c$ = combined standard uncertainty.
- $x_i$ = input number $i$; $u(x_i)$ = its standard uncertainty.
- $\partial n/\partial x_i$ = sensitivity of $n$ to that input.

# Your budget's rows

| Source | Sensitivity | Notes |
|---|---|---|
| Optical path (phase) | $1/L$ | phase noise, detector nonlinearity, cyclic errors |
| Thickness $L$ | $(n-1)/L$ | the hard one: in situ, at temperature |
| Laser frequency | $(n-1)/\nu$ | negligible with the comb lock |
| Temperature | $dn/dT$ | sensor calibration, gradients |
| Sample tilt θ | fractional error $\approx(n-1)\theta^2/2n$ | align by back-reflection |
| Etalon ghost | about $R$ radians of phase | 3.3% per uncoated face |
| Wedge | thickness varies with beam position | keep the beam in the same spot |
| Inhomogeneity | ppm across the sample | the beam samples a small area |
| Birefringence | nm/cm | use one defined polarization |
| Air | $2.7\times10^{-4}$ | zero in vacuum |
| Focused beam (Gouy phase) | depends on the beam | extra phase through a focus |
| Surface layers | nm scale | polishing damage, adsorbed water |

$\nu$ = laser frequency, $R$ = reflectance per face.

[[widget:nbudget]]

# Play with it
Try the sliders above:
- Which term is biggest at your current setup?
- How thick a sample makes the length term smaller than the temperature term?

# A budget isn't enough on its own
Independent checks catch what you forgot:
- A sample with a known index.
- A different piece of the same glass.
- Several thicknesses: surface effects don't grow with thickness, bulk effects do.
- Flip or rotate the sample.
- Repeat after a thermal cycle.

:::tip
If your day-to-day scatter is bigger than the budget predicts, the budget is missing something.
:::
""")
