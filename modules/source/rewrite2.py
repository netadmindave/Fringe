# Focus-friendly rewrites: IQ, MZI, photodiodes, index, uncertainty, fiber, cryo, DSP, story.
B={}
B['iq-1']=r"""
# The signal
$$s(t)=A\cos(\omega_ct+\varphi(t))$$
- $A$ = amplitude; $\omega_c$ = carrier angular frequency (rad/s); $\varphi(t)$ = the phase you want.

# Two multiplies
Multiply by the local oscillator (LO, angular frequency $\omega_\text{LO}$) in two phases, then low-pass filter (LPF):
$$I=\text{LPF}\{s\cdot2\cos\omega_\text{LO}t\}=A\cos(\Delta\omega t+\varphi)$$
$$Q=\text{LPF}\{-s\cdot2\sin\omega_\text{LO}t\}=A\sin(\Delta\omega t+\varphi)$$
- $I$ = **in-phase** output; $Q$ = **quadrature** (90°) output; $\Delta\omega=\omega_c-\omega_\text{LO}$.

# Getting phase and amplitude
With $\omega_\text{LO}=\omega_c$:
$$\boxed{\varphi=\text{atan2}(Q,I)},\qquad A=\sqrt{I^2+Q^2}$$

:::warn Two rules
- Use **atan2**, not atan. You need all four quadrants.
- **Unwrap** needs the phase to change by less than $\pi$ between samples: $f_s>|\dot\varphi|_\text{max}/\pi$ ($f_s$ = sample rate, $\dot\varphi$ = rate of phase change).
:::

# Phase → path length
- Single-pass MZI: $\delta\text{OPL}=\lambda\,\delta\varphi/2\pi$.
- Michelson (double pass): $\lambda\,\delta\varphi/4\pi$.

($\delta\text{OPL}$ = change in optical path length; $\lambda$ = wavelength; $\delta\varphi$ = phase change.)

# Analog vs digital
- **Analog:** splitter, 90° hybrid on the LO, two mixers, two low-pass filters, then a slow ADC. That's your IQ chain + Rigol.
- **Digital:** sample the 80 MHz signal directly (or alias it) and multiply/filter in software. Perfect 90°, but needs a fast, clean ADC.

# Which LO?
Use the **same RF source that drives the AOM**.
- The AOM's RF phase noise is in both the signal and the LO → it cancels.
- What's left is the **optical** phase difference between the arms.

[[widget:iq]]
"""

B['iq-2']=r"""
# Real IQ outputs aren't perfect
$$I=a\cos\varphi+p,\qquad Q=b\sin(\varphi+\delta)+q$$
- $a$, $b$ = gains of the I and Q channels.
- $p$, $q$ = DC offsets.
- $\delta$ = quadrature error (how far from exactly 90°).
- $\varphi$ = true phase.

As $\varphi$ sweeps, $(I,Q)$ traces an **ellipse**, not a centered circle. atan2 then gives a **cyclic error** that repeats every fringe.

# Size of each error

| Imperfection | Repeats | Peak error (small) |
|---|---|---|
| offsets $p$, $q$ | once per fringe ($2\pi$) | ≈ $p/a$ rad |
| gain ratio $g=b/a$ | twice per fringe | $(g-1)/2$ rad |
| quadrature error $\delta$ | twice per fringe | $\delta/2$ rad, plus a constant $\delta/2$ bias |

# Heydemann correction
1. Collect data that cover the **whole ellipse** (phase sweeps at least $2\pi$).
2. Fit a general conic: $A'I^2+B'IQ+C'Q^2+D'I+E'Q=1$.
3. Recover $p,q,a,b,\delta$.
4. Map each point back onto a circle.

:::tip
Your cooldown sweeps many radians, so it gives full ellipses. A laser frequency scan works too. Refit if conditions drift (amplitudes, electronics temperature).
:::

# Other error sources
- **I/Q skew** (different cable lengths): at 80 MHz, 1 ns ≈ 29° of LO phase.
- **ADC:** 8-bit digitizers limit phase resolution unless you average. Clipping is very bad.
- **Optical leakage:** reference light leaking into the measurement arm (frequency or polarization mixing) causes cyclic errors that fitting the electronics can't fully remove.
"""

B['mzi-1']=r"""
# Two outputs, complementary
A Mach–Zehnder interferometer (MZI) recombines two arms on a beamsplitter.
$$I_\pm=\tfrac12\Big[(P_1+P_2)\pm2\sqrt{P_1P_2}\,\gamma\cos\Delta\varphi\Big]$$
- $I_+$, $I_-$ = powers at the two outputs.
- $P_1$, $P_2$ = arm powers.
- $\Delta\varphi$ = phase difference between the arms.
- $\gamma$ = coherence/overlap factor (0 to 1).

The outputs are **180° apart**, and energy is conserved: $I_++I_-=P_1+P_2$.

# Visibility
How deep the fringes are:
$$V=\frac{I_\text{max}-I_\text{min}}{I_\text{max}+I_\text{min}}=\frac{2\sqrt{P_1P_2}}{P_1+P_2}\cdot\gamma$$

$\gamma$ drops from:
- **Polarization mismatch.**
- **Spatial mode overlap** (alignment, wavefront).
- **Coherence:** path difference compared with coherence length $L_c\approx c/\pi\Delta\nu$ ($\Delta\nu$ = linewidth). Your locked laser has km-scale coherence, so this one doesn't matter.

# Phase
$$\Delta\varphi=\frac{2\pi\nu}{c}\Delta\text{OPL}$$
- $\nu$ = optical frequency; $c$ = speed of light; $\Delta\text{OPL}$ = optical path difference.

# Balanced detection (your two photodiodes)
Subtract the outputs:
$$I_+-I_-=2\sqrt{P_1P_2}\,\gamma\cos\Delta\varphi$$
- **Twice** the signal.
- **Common intensity noise cancels** (laser RIN, slow power drift). How well depends on matching detectors and split ratio (the CMRR).

:::warn
Laser **frequency** noise doesn't cancel. It's a real phase change.
:::

# Heterodyne MZI
The AOM in the sample arm makes
$$\Delta\varphi(t)=2\pi f_\text{AOM}t+\varphi_\text{opt}$$
- $f_\text{AOM}$ = 80 MHz drive; $\varphi_\text{opt}$ = the optical phase you want.

That gives an 80 MHz beat, which you IQ-demodulate.

[[widget:mzi]]
"""

B['mzi-2']=r"""
# Laser frequency noise becomes phase
If the arms differ in optical path by $\Delta\text{OPL}$, the delay is $\tau=\Delta\text{OPL}/c$. A laser frequency change $\delta\nu$ gives a phase change:
$$\delta\varphi=2\pi\tau\,\delta\nu$$

:::tip Your numbers
Fused silica, 10 mm, in vacuum: $\Delta\text{OPL}=(n-1)L\approx0.444\times10$ mm = 4.44 mm → $\tau\approx14.8$ ps.
A 1 MHz laser jump → $9.3\times10^{-5}$ rad.
:::

More useful form (at fixed measured phase):
$$\frac{\delta n}{n-1}=-\frac{\delta\nu}{\nu}$$
- $n$ = index; $\nu$ = optical frequency.

So a 300 MHz drift fakes $\delta n\approx7\times10^{-7}$. That's about 0.07 K worth of dn/dT signal in fused silica. **That's why the laser is locked.**

# Phase per kelvin
10 mm of fused silica: $d(\text{OPL})/dT\approx L\,(dn/dT)\sim10^{-7}$ m/K → $d\varphi/dT\approx0.4$ rad/K at room temperature.

A 300 K → 77 K run is many fringes, so **track the phase continuously** (unwrap) through the whole run.

# Effects that can fake dn/dT
- **Arm length changes** from mounts and baseplate shrinking in the cryostat. Fix: common baseplate, symmetric design, and a **no-sample reference run** (move the sample out with the stage).
- **Fiber not common to both arms.** Only the light between split and recombination matters.
- **Ghost reflections** from the uncoated sample. Each face reflects $R=((n-1)/(n+1))^2\approx3.3\%$. The double-bounce ghost has field ratio ≈ $R$ → cyclic errors up to about 0.03 rad. Tilt slightly (costs only second order in angle), or model it.
- **Polarization changes** with temperature: lower visibility, can couple to phase.
- **Heterodyne leakage** (AOM 0th-order light, frequency mixing) → cyclic error.
- **Sample tilt** $\theta$ adds path ≈ $L(n-1)\theta^2/2n$. About 1.5 nm at 1 mrad for 10 mm.
- **Temperature gradients and lag:** during a ramp, the sample isn't at the sensor temperature. Ramp both directions and compare.
"""

B['pd-1']=r"""
# Responsivity
Each photon (energy $h\nu$) frees an electron with probability $\eta$ (quantum efficiency):
$$\mathcal R=\frac{\eta q}{h\nu}=\eta\,\frac{\lambda[\mu\text{m}]}{1.24}\ \text{A/W}$$
- $\mathcal R$ = responsivity; $q$ = electron charge; $h$ = Planck's constant; $\nu$ = optical frequency; $\lambda$ = wavelength in µm.

:::tip Example
1550 nm, $\eta\approx0.8$ → $\mathcal R\approx1.0$ A/W. One photon = 0.80 eV.
:::

# Which material
- **InGaAs:** bandgap ≈ 0.75 eV, cutoff ≈ 1.7 µm. The 1550 nm workhorse.
- **Silicon:** 1.12 eV gap, cutoff ≈ 1.1 µm. Blind at 1550 nm.

# Speed
- **RC limit:** $f_{3\text{dB}}=1/(2\pi RC)$ ($R$ = load resistance, $C$ = capacitance). 1 pF into 50 Ω → 3.2 GHz.
- **Transit time** of carriers across the depletion region.
- **Transimpedance amplifier (TIA):** output $V=i\,R_f$ ($i$ = photocurrent, $R_f$ = feedback resistor). More gain → less bandwidth, but lower relative noise.
- Free-space detectors (yours, after the recombining beamsplitter): bigger area = easier alignment but more capacitance = slower.

# Linearity
:::warn
Too much photocurrent → saturation and space-charge effects. They compress and distort the signal and can turn amplitude noise into phase noise. Keep DC current in the linear range (another reason to filter the comb).
:::

# The photodiode is a mixer
It responds to $|E|^2$ ($E$ = total field), so it mixes every pair of optical frequencies. See the beat-note lessons.
"""

B['pd-2']=r"""
# Noise currents (per √Hz)
- **Shot noise:** $i_n=\sqrt{2qI}$. At 1 mA: 17.9 pA/√Hz.
- **Thermal (Johnson):** $i_n=\sqrt{4kT/R}$. 50 Ω at 300 K: 18.2 pA/√Hz.
- They're equal at $I=2kT/(qR)\approx1$ mA (for 50 Ω).
- **TIA input noise:** usually dominates at low light.
- **RIN** (laser relative intensity noise): grows as $I^2$. Balanced detection cancels it.
- **Dark current:** adds its own shot noise.

($i_n$ = noise current density; $q$ = electron charge; $I$ = DC photocurrent; $k$ = Boltzmann's constant; $T$ = temperature; $R$ = resistance.)

# NEP
**Noise-equivalent power:** the optical power giving SNR = 1 in 1 Hz.
$$\text{NEP}=\frac{i_n}{\mathcal R}\quad[\text{W}/\sqrt{\text{Hz}}]$$
- $\mathcal R$ = responsivity (A/W).

# Heterodyne SNR
Beat current amplitude = $2\mathcal R\sqrt{P_\text{LO}P_s}$ ($P_\text{LO}$ = local-oscillator power, $P_s$ = signal power).

With a strong LO, its shot noise beats every other noise:
$$\text{SNR}=\frac{\eta P_s}{h\nu B}$$
- $\eta$ = quantum efficiency; $h\nu$ = photon energy; $B$ = bandwidth.

:::note
Once shot-noise limited, more LO power doesn't help.
:::

# Balanced detectors
- Two matched photodiodes subtract before amplification.
- **CMRR** (often 25–30 dB or more) sets how much common intensity noise is removed.
- Shot noise from both diodes **adds**. It doesn't cancel.

# Which noise dominates? A quick test
1. **Block the light** → you see the electronic floor.
2. **Unblock one arm only** (no interference). If the floor rises by the shot noise predicted from the DC photocurrent, you're shot-noise limited.
"""

B['idx-1']=r"""
# Phase index and group index
**Phase index** $n=c/v_\phi$ ($v_\phi$ = phase velocity). It sets how phase builds up:
$$\varphi=\frac{2\pi\nu nL}{c}$$
- $\nu$ = frequency; $L$ = thickness; $c$ = speed of light.

Pulses and frequency scans see the **group index**:
$$n_g=n-\lambda\frac{dn}{d\lambda}=n+\nu\frac{dn}{d\nu}$$
- $\lambda$ = wavelength.

:::tip Fused silica at 1550 nm
$n\approx1.444$, $n_g\approx1.463$.
:::

# Sellmeier equation
$$n^2=1+\sum_i\frac{B_i\lambda^2}{\lambda^2-C_i}$$
- $B_i$ = strength of resonance $i$; $C_i$ = its position (µm²).
- Each term is a Lorentz oscillator: UV electronic resonances and IR lattice resonances.
- Kramers–Kronig links $n(\lambda)$ to absorption.

# Why $n$ changes with temperature
**Lorentz–Lorenz (Clausius–Mossotti):**
$$\frac{n^2-1}{n^2+2}=\frac{N\alpha_p}{3\varepsilon_0}$$
- $N$ = number of polarizable units per volume; $\alpha_p$ = polarizability; $\varepsilon_0$ = vacuum permittivity.

Heating does two things that fight:
1. **Density drops** (expansion) → $N$ drops → $n$ drops.
2. **Polarizability rises** (UV bandgap shifts red, lattice anharmonicity) → $\alpha_p$ rises → $n$ rises.

# The Prod'homme form
$$\frac{dn}{dT}=\frac{(n^2-1)(n^2+2)}{6n}\,(\phi-\gamma)$$
- $\gamma=3\alpha_L$: volume expansion ($\alpha_L$ = linear expansion coefficient).
- $\phi=\frac{1}{\alpha_p}\frac{d\alpha_p}{dT}$: fractional polarizability change per kelvin.

:::note Fused silica
Tiny expansion ($\alpha_L\sim0.5\times10^{-6}$/K at room temperature), so polarizability wins. dn/dT is **positive**, about $10^{-5}$/K at room temperature in the near IR, and shrinks as you cool. Other glasses and crystals differ in sign and size.
:::

# Why it matters for you
Cryogenic IR cameras and spectrographs (like astronomical instruments) are cooled to cut thermal background. Their lenses are designed with index data often measured only at room temperature, or sparse when cold. An error of $10^{-4}$ in $n$ shifts focus and blurs images. Accurate $n(T)$ and dn/dT at 1550 nm feed straight into optical design.
"""

B['idx-2']=r"""
# Phase from the sample
Sample in one arm, in vacuum, compared with the same path without it:
$$\varphi=\frac{2\pi\nu}{c}(n-1)L$$
- $\nu$ = laser frequency; $c$ = speed of light; $n$ = index; $L$ = thickness.

# Take the temperature derivative
Thickness also changes: $dL/dT=\alpha L$ ($\alpha$ = linear expansion coefficient).
$$\frac{d\varphi}{dT}=\frac{2\pi\nu}{c}L\Big[\frac{dn}{dT}+(n-1)\alpha\Big]$$
Solve for dn/dT ($\lambda=c/\nu$ = wavelength):
$$\boxed{\frac{dn}{dT}=\frac{\lambda}{2\pi L}\frac{d\varphi}{dT}-(n-1)\alpha}$$

What this tells you:
- **Expansion correction:** for fused silica $(n-1)\alpha\approx0.2\times10^{-6}$/K, a few percent at 300 K. It grows relatively at low T as dn/dT shrinks. $\alpha(T)$ is small and changes sign when cold, so take it from literature or measure it.
- **$L$ is only a scale factor.** A 1 µm micrometer error on 10 mm = $10^{-4}$ relative. Negligible for dn/dT.
- **Track phase continuously** from 300 K to 77 K (many fringes).

# Absolute $n$: the fringe-order problem
Phase is only known modulo $2\pi$:
$$(n-1)L=(N+\epsilon)\lambda$$
- $N$ = whole number of fringes; $\epsilon$ = measured fraction of a fringe.

To get $N$ you need $(n-1)L$ better than $\lambda/2\approx0.78$ µm. With $L$ from a micrometer (±1 µm), that's borderline.

# Frequency scanning (your method 3, comb-referenced)
$$\frac{d\varphi}{d\nu}=\frac{2\pi}{c}(n_g-1)L$$
- $n_g$ = **group** index, not the phase index.

Then either convert with dispersion (Sellmeier), or use **excess fractions** at several comb-referenced frequencies to pin down $N$.

# Length from the same laser, same spot
An uncoated parallel sample is a weak **Fabry–Pérot etalon** ($R\approx3.3\%$ per face). Scanning the laser through its fringes gives the free spectral range:
$$\text{FSR}=\frac{c}{2n_gL}\ \Rightarrow\ n_gL$$

The MZI scan gives $(n_g-1)L$. **Subtract:**
$$n_gL-(n_g-1)L=L$$
A length measurement with the same laser, at the same point, traceable through the comb.

# Other methods (know the comparison)
- **Minimum-deviation prism**, e.g. NASA Goddard's **CHARMS** for cryogenic absolute index:
$$n=\frac{\sin\frac{A+\delta_m}{2}}{\sin\frac{A}{2}}$$
  ($A$ = prism apex angle; $\delta_m$ = minimum deviation angle.) Gives absolute $n$ directly, but needs a prism sample, a big windowed cryostat, and angle metrology.
- **Interferometry** (yours, Fizeau, Michelson): outstanding **relative** precision (dn/dT). Absolute $n$ takes extra work.
"""

B['unc-1']=r"""
# Start with the model
Write the result as a function of its inputs: $y=f(x_1,\dots,x_N)$.
- $y$ = result; $x_1\dots x_N$ = inputs; $f$ = formula.

Yours:
$$\frac{dn}{dT}=\frac{\lambda}{2\pi L}\frac{d\varphi}{dT}-(n-1)\alpha$$
($\lambda$ = wavelength; $L$ = thickness; $\varphi$ = phase; $n$ = index; $\alpha$ = expansion coefficient.)

# Two ways to get an uncertainty
- **Type A:** statistics of repeated data. Standard error $s/\sqrt N$ ($s$ = standard deviation, $N$ = readings), or Allan deviation for time series.
- **Type B:** everything else: specs, certificates, literature. A bound $\pm a$ with nothing else known → rectangular distribution, $u=a/\sqrt3$.

# Combining
$$u_c^2(y)=\sum_i c_i^2\,u^2(x_i)+2\sum_{i<j}c_ic_j\,u(x_i,x_j),\qquad c_i=\frac{\partial f}{\partial x_i}$$
- $u_c$ = combined standard uncertainty; $u(x_i)$ = uncertainty of input $i$.
- $c_i$ = **sensitivity coefficient**; $u(x_i,x_j)$ = covariance of two inputs.

For products and quotients, relative uncertainties add in quadrature.

**Expanded uncertainty:** $U=k\,u_c$, with coverage factor $k=2$ (≈95%).

# Your sensitivity coefficients
- Phase slope: $c_{\varphi'}=\lambda/2\pi L$.
- Thickness: $c_L=-(\text{first term})/L$. $L$ only scales.
- Expansion: $c_\alpha=-(n-1)$.
- Wavelength: from the comb, negligible.
- **Temperature** enters through the $T$ axis. An error $\delta T$ over a span $\Delta T$ gives relative error $\delta T/\Delta T$ in dn/dT, plus an error in which temperature the result belongs to.

# Traceability
An unbroken chain of calibrations to SI units, each with a stated uncertainty.
- **Frequency:** laser → comb → GPS-disciplined oscillator → UTC / SI second. Length follows through $c$.
- **Temperature:** sensor calibration → ITS-90. Check at the LN₂ boiling point (77.35 K at 1 atm; shifts with pressure).

# Thermometry pitfalls
- The sensor isn't the sample: gradients, contact resistance, radiation load.
- **Lag** during ramps shows up as **hysteresis** between cooling and warming. Dwell at setpoints, ramp slowly, compare directions.
- Sensor self-heating and heat leaking down wires. Use 4-wire, thermally anchored leads.

:::note Three words
- **Precision:** scatter.
- **Accuracy:** closeness to the true value (needs traceability and control of systematic errors).
- **Stability:** how either changes over time (Allan deviation).
:::
"""

B['fib-1']=r"""
# Single-mode fiber (SMF-28)
- Single-mode above about 1260 nm.
- Mode-field diameter ≈ 10.4 µm at 1550 nm.
- Loss ≈ 0.2 dB/km.
- Spatial mode overlap is automatic → heterodyne efficiency depends mostly on **polarization**.

# Connectors
- **FC/APC** (8° angled polish): back-reflection about −60 dB or better ($10^{-6}$).
- **FC/PC** (flat): reflects much more.
- Reflections make parasitic etalons and feed back into lasers.

:::warn
Never mate APC to PC.
:::

# Couplers, filters, isolators
- **3 dB coupler:** 50/50 plus 0.2–0.5 dB extra loss. Also a beamsplitter with complementary outputs.
- **ITU DWDM grid:** anchored at 193.1 THz, 100 GHz spacing. Your **Ch.34 = 193.4 THz = 1550.12 nm**, a 100 GHz passband holding about 1000 comb teeth.
- **Isolator** (Faraday rotator + polarizers): protects the laser from feedback.

# Polarization drift
Ordinary fiber has random birefringence that changes with temperature and stress → output polarization **drifts**.

In an interferometer that means fading visibility and polarization-dependent phase. Fixes:
- PM (polarization-maintaining) fiber
- polarization controllers
- Faraday mirrors (Michelson)
- polarization diversity
- keeping fiber out of the arms (yours are free-space in the cryostat)

# Fiber is a thermometer
Phase change per meter per kelvin:
$$\frac{1}{L}\frac{d\varphi}{dT}=\frac{2\pi}{\lambda}\left(\frac{dn}{dT}+n\alpha\right)\approx\frac{2\pi}{1.55\ \mu\text{m}}(1.1\times10^{-5})\approx44\ \text{rad/(m·K)}$$
- $L$ = fiber length; $\varphi$ = phase; $\lambda$ = wavelength; $n$ = fiber index; $\alpha$ = expansion coefficient.

:::warn
**Fiber inside the interferometer** (between split and recombination) is a huge thermometer. Fiber **before** the split or **after** recombination is common to both arms and doesn't matter.
:::

# dB bookkeeping
Losses in dB add.

:::tip Example
10 mW through a 3.2 dB coupler and a 0.8 dB filter (4.0 dB total) → $10\times10^{-0.4}\approx4.0$ mW.
:::
"""

B['cry-1']=r"""
# Three ways heat moves
- **Convection and gas conduction:** dominate at atmospheric pressure. High vacuum (≈$10^{-5}$ mbar or better) removes them, and stops **frost** on optics.
- **Radiation:**
$$P=\varepsilon\sigma A(T_h^4-T_c^4)$$
  $\varepsilon$ = emissivity; $\sigma$ = Stefan–Boltzmann constant; $A$ = area; $T_h$, $T_c$ = hot and cold temperatures.
  A 300 K surface radiates $(300/77)^4\approx230$ times more than a 77 K one. Use shields and low-emissivity surfaces.
- **Conduction** through supports, wires, fibers: use thin, low-conductivity leads, thermally anchored.

# Time constants
$$\tau=C/G$$
- $C$ = heat capacity; $G$ = thermal conductance.
- Heat capacities drop when cold, so things speed up. Still, slow ramps and dwells are essential for equilibrium.

# Shrinkage, 300 → 77 K
| Material | Contraction |
|---|---|
| Aluminum | ≈ 0.4% |
| Stainless | ≈ 0.3% |
| Copper | ≈ 0.3% |
| Invar | small |
| **Fused silica** | almost none (tiny CTE, changes sign below ≈200 K) |

Mismatched materials → misalignment, stress (stress birefringence in the sample), lost clamping.

:::tip
Hold the sample **kinematically** and stress-free.
:::

# Thermometers at 77 K
- **Silicon diodes:** wide range, simple.
- **Platinum RTDs:** good near 77 K, ITS-90 calibratable.
- **Cernox.**

Use 4-wire readout, low excitation (avoid self-heating), anchored leads.

# Your windowless design
The whole MZI is inside; only fiber and coax pass through.

**Gains:**
- no window dn/dT or thermal-lens drift
- no stress birefringence
- no window etalons
- no window between the arms

**Costs:**
- alignment must survive cooldown
- every part must work cold (beamsplitters, mounts, AOM, detectors)
- no touching anything once sealed

# Your cold sample stage
- Normal lubricants freeze → dry or cryo-rated lubrication.
- Motors dissipate heat.
- Steps can be lost → use position feedback and repeatability checks.
- Insertion and removal must repeat as well as your reference subtraction needs.
"""

B['dsp-1']=r"""
# Sampling
- **Nyquist:** sample rate $f_s>2f_\text{max}$ ($f_\text{max}$ = highest frequency present), or the signal aliases. Put an anti-alias filter before the ADC.
- **Bandpass (under)sampling:** a narrow signal at $f$ shows up at $|f-kf_s|$ ($k$ = whole number), folded into 0 to $f_s/2$. Fine if the band doesn't straddle a fold.

:::tip Example
80 MHz sampled at 50 MSa/s appears at 20 MHz.
:::

# Quantization
Ideal SNR for a full-scale sine with an $N$-bit ADC:
$$6.02N+1.76\ \text{dB}$$
8 bits → about 50 dB.

**ENOB** (effective number of bits) $=(\text{SINAD}-1.76)/6.02$: the real number of bits. (SINAD = signal to noise-and-distortion ratio, dB.)

**Processing gain:** a signal in bandwidth $B$ gains $10\log_{10}(f_s/2B)$ dB from filtering or decimating. So your 8-bit Rigol can still resolve small phase changes after averaging.

# FFT and PSD
- **Bin spacing** $\Delta f=f_s/N$ ($N$ = number of samples here). Set by record **length**.
- **Windows** (Hann, Blackman…) cut leakage but widen the main peak. Hann ENBW = 1.5 bins. Correct PSD levels for ENBW.
- **Welch:** average windowed, overlapping segments → **less scatter**, **coarser resolution**.
- **One-sided PSD:** double all bins except DC and Nyquist. Units: V²/Hz or rad²/Hz.

# The clock matters
The digitizer's time base defines every frequency you measure.

:::warn
An unlocked scope clock off by 10 ppm shifts a 25 MHz beat by 250 Hz and adds its own phase noise. **Lock the scope to the 10 MHz house reference**, or measure its offset.
:::

# Data hygiene
- Save raw data plus metadata: sample rate, channel scales, temperatures, lock status.
- Keep the processing (Hilbert, unwrap, Heydemann) in versioned Python.
"""

B['big-1']=r"""
# The goal
Measure **dn/dT and absolute n(T)** of IR-transparent materials at **1550 nm**, from 300 K to 77 K, traceably and precisely.

First sample: **10 mm fused silica**, parallel faces, uncoated.

# The chain, step by step
1. **Reference:** GPS-disciplined oscillator → 10 MHz.
2. **Comb:** Vescent FFC-100. $f_\text{rep}=100$ MHz (repetition rate) and $f_\text{ceo}$ (offset frequency) locked with SLICE-OPL → every tooth is known.
3. **Laser lock:** HP 8168 → Brimrose AOM → beat with Ch.34-filtered comb → SLICE-OPL #2 vs DDS offset → AOM driver. The light after the AOM is now at a known, comb-referenced frequency. A slow offload loop handles laser drift beyond ±50 MHz.
4. **Coarse frequency:** a wavemeter (≤50 MHz) identifies tooth number $n$. HCN gas cells check the wavemeter.
5. **Interferometer:** fiber-fed, free-space MZI fully inside a windowless cryostat. The 80 MHz Aero Diode AOM in the sample arm makes it heterodyne. Balanced detector pair.
6. **Readout:** IQ demodulation against the AOM's own RF → Rigol → Python (Heydemann, unwrap, $\varphi(T)$).
7. **Physics:**
$$\frac{dn}{dT}=\frac{\lambda}{2\pi L}\frac{d\varphi}{dT}-(n-1)\alpha$$
   ($\lambda$ = wavelength, $L$ = thickness, $\varphi$ = phase, $\alpha$ = expansion coefficient.)
8. **Absolute index:** comb-referenced wavelength scanning (method 3) + etalon FSR for $L$ → fringe order → absolute $n$ at 300 K, then tracked down to 77 K.
9. **Controls:** no-sample reference runs (motorized stage), ramps in both directions, an uncertainty budget.

# Why each choice ("why not X?")

| Choice | Because | Alternative, and why not |
|---|---|---|
| Comb reference | traceable absolute frequency, calibrated scans | HCN lines: discrete, outside Ch.34 |
| AOM actuator | clean, fast, external, works with the HP 8168 | current/FSC: not on this laser, mode hops |
| Heterodyne MZI | away from DC and 1/f, unambiguous direction | homodyne: drift, sign ambiguity |
| Balanced detectors | cancels intensity noise, 2× signal | single detector |
| Windowless cryostat | no window drift or etalons | windows add fake phase |
| Interferometry | relative precision ≈ $10^{-8}$ in $n$ | prism: absolute $n$, but needs prisms and windows |

:::tip Practice
Give this as a 5-minute whiteboard talk. Draw the block diagram from memory.
:::
"""
