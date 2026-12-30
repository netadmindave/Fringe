# Focus-friendly rewrites: units comb, beat, lock, AOM, RF, phase noise.
B={}
B['comb-1']=r"""
# A ruler made of light
A **mode-locked laser** sends out short pulses, one per trip around its cavity.
- **Repetition rate** $f_\text{rep}$ = pulses per second. Yours: 100 MHz.
- **Pulse period** $T_\text{rep}=1/f_\text{rep}$ = time between pulses (10 ns).

A signal that repeats in time has a spectrum made of **separate lines**. Those lines are the **comb**, and each line is a **tooth**.
- Tooth spacing = $f_\text{rep}$.
- Shorter pulses → wider comb. A 100 fs pulse spans several THz; nonlinear fiber widens it much further.

# The offset frequency
Inside the cavity, the pulse **envelope** (group velocity) and the light wave under it (**carrier**, phase velocity) travel at slightly different speeds.
- Each round trip, the carrier slips against the envelope by a phase $\Delta\varphi_\text{ce}$ (the **carrier-envelope phase slip**).
- In frequency, that slip shifts **every** tooth by the same amount, the **carrier-envelope offset frequency**:
$$f_\text{ceo}=\frac{\Delta\varphi_\text{ce}}{2\pi}\,f_\text{rep}$$

# The comb equation
$$\boxed{f_n=n\,f_\text{rep}+f_\text{ceo}}$$
- $f_n$ = frequency of tooth number $n$.
- $n$ = a whole number (the tooth's index).

Two radio frequencies pin down about a million optical frequencies.

:::tip Example
At 193.4 THz (1550 nm) with $f_\text{rep}=100$ MHz:
$$n\approx\frac{193.4\times10^{12}}{100\times10^{6}}\approx1.934\times10^{6}$$
:::

[[widget:comb]]

:::note Committee tip
Teeth are evenly spaced in **frequency**, not wavelength. At 1550 nm, 100 MHz is $\Delta\lambda=\lambda^2\Delta\nu/c\approx0.80$ pm, and that wavelength spacing changes across the band. ($\lambda$ = wavelength, $\Delta\nu$ = frequency spacing, $c$ = speed of light.)
:::

# Your comb: Vescent FFC-100 (Er:fiber)
- An erbium-doped fiber oscillator near 1560 nm, amplified.
- Broadened in **highly nonlinear fiber (HNLF)** to about one octave (≈1–2 µm), so $f_\text{ceo}$ can be detected.
- $f_\text{rep}$ is set by cavity length; trimmed by a piezo or an element inside the cavity.
- $f_\text{ceo}$ depends on power and dispersion inside the cavity, so it's steered with the **pump current**.

# Why it matters for you
The comb is the frequency ruler that makes your index **absolute**: every laser frequency you report is a known multiple of the GPS reference.
"""

B['comb-2']=r"""
# Two numbers to control
The comb equation $f_n=nf_\text{rep}+f_\text{ceo}$ has two free knobs: $f_\text{rep}$ (repetition rate) and $f_\text{ceo}$ (offset frequency). Both must be measured and locked.

# Detecting $f_\text{rep}$: easy
- Shine the pulse train on a photodiode → you get harmonics $m\,f_\text{rep}$ ($m$ = harmonic number).
- Phase-lock one harmonic to an RF reference.
- A **higher** harmonic gives more phase signal per unit of timing jitter → tighter lock.

# Detecting $f_\text{ceo}$: the f-2f interferometer
1. Take tooth $n$ from the red end of an octave-wide spectrum.
2. Frequency-double it → $2f_n$.
3. Beat it against tooth $2n$ from the blue end.

$$2f_n-f_{2n}=2(nf_\text{rep}+f_\text{ceo})-(2nf_\text{rep}+f_\text{ceo})=f_\text{ceo}$$

:::note
That's why the spectrum must span a full **octave** (a factor of 2 in frequency).
:::

# What locking to GPS gives you
With both locked to a GPS-disciplined 10 MHz reference, every tooth is a known multiple of that reference:
$$\frac{\delta f_n}{f_n}\approx\frac{\delta f_\text{rep}}{f_\text{rep}}$$
- $\delta f_n$ = error in tooth $n$; $\delta f_\text{rep}$ = error in the repetition rate. (The $f_\text{ceo}$ part is negligible.)

**Accuracy** comes from GPS, traceable to UTC and the SI second. The comb **transfers** that accuracy; it doesn't improve it.

# The catch: phase noise gets multiplied
Inside the lock bandwidth, tooth $n$ carries $n^2$ times the phase noise of $f_\text{rep}$:
$$S_{\varphi,n}(f)=n^2\,S_{\varphi,\text{rep}}(f)$$
- $S_\varphi$ = phase-noise spectral density (rad²/Hz); $f$ = offset frequency from the carrier.
- In dB: $+20\log_{10}n\approx+126$ dB for $n\approx2\times10^6$.

So an RF-referenced comb has much broader optical teeth than an optically referenced one.

:::tip Why that's OK for you
Your interferometer measures a **static** index. Long-term accuracy matters more than how narrow each tooth is.
:::

# Your bench

| Quantity | Value |
|---|---|
| $f_\text{rep}$ | 100 MHz, locked with SLICE-OPL |
| $f_\text{ceo}$ | locked |
| Reference | GPS-disciplined |
| Teeth inside ITU Ch.34 (100 GHz wide) | ≈ 1000 |

:::note Committee tip
"What limits your absolute frequency accuracy?" Answer: the reference chain (GPS → 10 MHz → comb), plus knowing the tooth number $n$ and the beat sign. Not "the comb".
:::
"""

B['beat-1']=r"""
# The photodiode is a mixer
Two light fields hit one detector:
- Field 1: amplitude $E_1$, frequency $\nu_1$, phase $\varphi_1$.
- Field 2: amplitude $E_2$, frequency $\nu_2$, phase $\varphi_2$.

A photodiode responds to **intensity** (field squared), averaged over optical cycles. The photocurrent is:
$$i(t)=\mathcal R\Big[P_1+P_2+2\eta_m\sqrt{P_1P_2}\cos\big(2\pi(\nu_1-\nu_2)t+\varphi_1-\varphi_2\big)\Big]$$
- $i(t)$ = photocurrent; $\mathcal R$ = responsivity (A/W).
- $P_1$, $P_2$ = the two beam powers.
- $\eta_m$ = **mixing efficiency** (0 to 1): how well the beams overlap.

# What survives
- The **sum** frequency (~400 THz) is far too fast for any detector. It averages away.
- The **beat** at $|\nu_1-\nu_2|$ survives, **and it keeps the optical phase difference** $\varphi_1-\varphi_2$.

So heterodyning shifts the optical phase from 194 THz down to MHz, where electronics can measure it.

# Mixing efficiency
$\eta_m$ = polarization overlap × spatial-mode overlap.
- Polarization: $\cos\theta$, where $\theta$ = angle between the two field directions.
- Single-mode fiber matches the spatial mode for free.

:::warn
In fiber, **polarization** is what you must manage. Misaligned polarization shrinks the beat.
:::

# Heterodyne gain
The beat amplitude grows as $\sqrt{P_\text{LO}\,P_s}$:
- $P_\text{LO}$ = strong **local oscillator** power; $P_s$ = weak signal power.

A strong LO "amplifies" a weak signal. With enough LO power, the LO's own shot noise dominates and you reach the quantum limit:
$$\text{SNR}=\frac{\eta P_s}{h\nu B}$$
- $\eta$ = detector quantum efficiency; $h$ = Planck's constant; $\nu$ = optical frequency; $B$ = detection bandwidth.

# Why it matters for you
Every phase you measure (comb beat, interferometer at 80 MHz) comes through this equation.
"""

B['beat-2']=r"""
# One laser, a million teeth
A CW laser at frequency $\nu_L$ beats with **every** comb tooth. Only the nearest teeth give beats your detector can see (below $f_\text{rep}$).

In the RF spectrum from 0 to $f_\text{rep}$ you see:
- $f_b$: the beat with the **nearest** tooth.
- $f_\text{rep}-f_b$: the beat with the tooth on the **other** side.
- $f_\text{rep}$ and its harmonics: the comb's own pulse train.
- $f_\text{rep}\pm f_b$, and so on.

# The laser frequency
$$\nu_L=n\,f_\text{rep}+f_\text{ceo}\pm f_b$$
- $n$ = tooth number; $f_\text{ceo}$ = offset frequency; $f_b$ = beat frequency.

Three things to pin down:
1. **$n$**
2. **The sign**: is the laser above or below tooth $n$?
3. The sign convention of $f_\text{ceo}$.

# Finding $n$
**Option A: a wavemeter.** It must read $\nu_L$ with an error well below $f_\text{rep}/2=50$ MHz. That's why you need a wavemeter good to about 50 MHz (WA-7600 / AQ6151 class).

**Option B: two repetition rates.** Change $f_\text{rep}$ by $\delta$. The beat moves by $n\delta$:
$$n=\frac{|f_{b,1}-f_{b,2}|}{|\delta|}$$
- $f_{b,1}$, $f_{b,2}$ = beat frequencies before and after; $\delta$ = change in $f_\text{rep}$.

# Finding the sign
Raise $f_\text{rep}$ a little. Tooth $n$ moves **up** by $n\,\delta f_\text{rep}$.
- $f_b$ **decreases** → the tooth moved toward the laser → laser is **above** the tooth.
- $f_b$ **increases** → laser is **below** the tooth.

You can step $f_\text{ceo}$ or your lock's DDS offset instead.

# Getting a clean beat
- **Filter the comb optically** (ITU Ch.34, 100 GHz). It keeps about 1000 of the 10⁵+ teeth. The rest only add DC current, saturation, and shot noise.
- **Park the beat** away from DC and from $f_\text{rep}/2$. At $f_\text{rep}/2$ the beat and its mirror image $f_\text{rep}-f_b$ land on top of each other. You park at **25 MHz**.
- **Rule of thumb:** 30–40 dB SNR in a 100 kHz resolution bandwidth → counters and PLLs track without cycle slips.

[[widget:comb]]
"""

B['lock-1']=r"""
# The loop
Sensor → **error signal** $e$ → **controller** $C(s)$ → actuator → laser → back to the sensor.
- $s$ = Laplace variable (complex frequency).
- $G(s)$ = **open-loop gain**: the total gain once around the loop.

A disturbance is suppressed by:
$$\frac{1}{1+G(s)}$$
Where $|G|\gg1$, noise drops by about $|G|$.

:::tip Example
40 dB of loop gain at 1 kHz → 1 kHz noise suppressed by about 40 dB.
:::

# PI control
$$C(s)=K_p\left(1+\frac{\omega_i}{s}\right)$$
- $K_p$ = **proportional** gain.
- $\omega_i$ = **integrator** corner frequency (rad/s).

What each part does:
- **P:** sets the gain, and with the laser it sets the **unity-gain frequency (UGF)**, where $|G|=1$. That's the loop bandwidth.
- **I:** infinite gain at DC → **zero steady-state error**. Your PI corner is 50 Hz.

:::warn Integrator windup
If the actuator hits its limit, the integrator keeps accumulating. Clamp it, or reset it when lock is lost.
:::

# Stability
- At the UGF the loop phase must stay above $-180^\circ$. What's left over is the **phase margin**. 45–60° is healthy.
- Every time delay $\tau$ adds phase lag $360^\circ\cdot f\tau$ ($f$ = frequency).
- Integrator ($-90^\circ$) + delay hits $-180^\circ$ at $f=1/(4\tau)$. That caps the UGF.
- Small phase margin → **servo bump**: noise **amplified** near the UGF. It shows as shoulders on the beat spectrum.

# Limit cycles
A nonlinearity (saturation, dead band, quantized output, hysteresis) plus high gain can make the loop **oscillate steadily** instead of settling.

:::note Your FSC lock
It showed a ±3–4 MHz limit cycle. With 250 MHz/V actuator gain, just 1 mV of servo noise = 250 kHz. Fix: a **resistive divider** to lower the actuator gain. You trade range for resolution and lower noise.
:::

# In-loop vs out-of-loop
A small **in-loop** error only proves the loop suppresses what **it** sees. Check with an independent (**out-of-loop**) measurement.
"""

B['lock-2']=r"""
# Your offset phase lock (OPLL)
1. HP 8168 laser → **Brimrose AOM** (the actuator).
2. 3 dB coupler combines it with the Ch.34-filtered comb light.
3. Photodiode → beat note.
4. **SLICE-OPL** compares the beat with a **DDS offset** in a phase-frequency detector.
5. Loop filter → **AOM driver** frequency.

# Why the actuator acts like an integrator
- The detector measures **phase**.
- The AOM changes **frequency**.
- Phase is the integral of frequency: $\varphi=\int2\pi\,\delta\nu\,dt$ ($\delta\nu$ = frequency offset).

So the actuator adds a $1/s$ term ($s$ = Laplace variable).
- P-only control → **type-1** loop: zero frequency error.
- PI control → **type-2** loop: tracks frequency **ramps** (drift) with zero phase error.

# Phase lock vs frequency lock
- **FLL (frequency-locked loop):** average frequency matches; phase wanders (random walk).
- **PLL (phase-locked loop):** phase is held, so the average frequency is exact, except for **cycle slips** (the phase jumps by $2\pi$, one cycle lost). Detect them by counting beat cycles against the reference.
- **Capture range:** offsets from which the loop can grab lock. **Hold range:** how far it can follow once locked. A phase-frequency detector widens the capture range a lot.
- Residual phase noise $\sigma_\varphi$ (rms, radians) leaves a fraction $e^{-\sigma_\varphi^2}$ of the power in the clean carrier.

# Actuators compared

| Actuator | Speed | Range | Catch |
|---|---|---|---|
| Diode current | MHz | GHz | amplitude coupling, mode hops |
| Piezo | ~kHz | GHz | resonances, hysteresis |
| FSC input (TUNICS) | kHz–MHz | ±2.5 GHz | high gain → noise |
| **AOM** | 100 kHz–MHz | **±50 MHz** | fiber coupling drops with frequency |
| EOM / single sideband | >MHz | GHz | complexity, sidebands |

# Your range problem
:::warn
The HP 8168 drifts **200–300 MHz** in 15 min to 1 h. That's more than the AOM's ±50 MHz. The fast loop will hit its limit and unlock.
:::

**Fix: add a slow offload loop.**
- Watch the AOM drive frequency (or servo output).
- When it drifts away from the center of its range, nudge the laser back over GPIB. Fine wavelength steps are 1 pm ≈ 125 MHz, which is coarse; use temperature or piezo tuning if available.
- The AOM stays centered.

This is standard **fast actuator + slow actuator** design.
"""

B['aom-1']=r"""
# A moving grating
An **acousto-optic modulator (AOM)**:
- A piezo transducer launches a sound wave at RF frequency $f$ into a crystal (TeO₂, quartz, fused silica).
- The strain changes the refractive index → a **traveling** phase grating.
- Grating period = acoustic wavelength:
$$\Lambda=v/f$$
  $v$ = speed of sound in the crystal.

# The Bragg condition
Light diffracts strongly when it enters at the **Bragg angle** $\theta_B$:
$$\sin\theta_B=\frac{\lambda}{2\Lambda}=\frac{\lambda f}{2v}$$
- $\lambda$ = optical wavelength.
- The 0 and +1 output beams separate by $2\theta_B\approx\lambda f/v$.

:::tip Example
1550 nm, 80 MHz, $v=4200$ m/s → separation ≈ 30 mrad.
:::

# Bragg or Raman–Nath?
The **Klein–Cook parameter** tells you:
$$Q=\frac{2\pi\lambda Lf^2}{n v^2}$$
- $L$ = acoustic interaction length; $n$ = crystal index.
- $Q\gg1$: **Bragg** regime, essentially one diffracted beam.
- $Q\lesssim1$: **Raman–Nath** regime, many orders.

# Why the shift is exactly $f$
**Photon–phonon picture:** the photon absorbs or emits a sound quantum (phonon):
$$\nu'=\nu\pm f,\qquad\vec k'=\vec k\pm\vec K$$
- $\nu$, $\nu'$ = light frequency before and after; $\vec k$ = light wave vector; $\vec K$ = sound wave vector.

**Doppler picture:** light reflects off a grating moving at speed $v$. The Doppler shift comes out to exactly $f$.

- Order +1 shifts up; order −1 shifts down. The geometry picks which.
- A double pass gives $2f$.

# Amplitude control
In the Bragg regime, the fraction of light diffracted is:
$$\eta=\sin^2\!\left(\frac{\pi}{2}\sqrt{\frac{P}{P_\text{sat}}}\right)$$
- $P$ = RF drive power; $P_\text{sat}$ = power for peak efficiency.
- It rises with RF power, peaks at $P_\text{sat}$, then **falls** if you overdrive.
- Changing RF amplitude → intensity modulation, noise-eater servos.
- **Rise time** ≈ $d/v$, with $d$ = beam diameter. Focus tighter for speed.

[[widget:aom]]
"""

B['aom-2']=r"""
# Tuning range and pointing
- Changing $f$ (RF frequency) changes the Bragg angle → the output beam **steers**.
- In a fiber-coupled AOM, coupling into the output fiber drops away from center. That's why the Brimrose has about ±50 MHz usable range.
- A **double-pass cat-eye** (lens + mirror at the focus) cancels the steering and doubles the shift.

# RF phase goes straight onto the light
The diffracted beam carries the RF **phase** as well as its frequency:
$$E_{+1}\propto E_0\,e^{i(2\pi(\nu+f)t+\phi_\text{RF}(t))}$$
- $E_0$ = input field; $E_{+1}$ = diffracted field; $\nu$ = optical frequency; $\phi_\text{RF}$ = phase of the RF drive.

So:
- **Good:** you write a correction into the RF and it appears on the light. That's why an AOM is a clean lock actuator.
- **Bad:** driver phase noise, spurs, and frequency errors also appear on the light. The driver (VCO vs DDS) and its reference must be clean.

# The 80 MHz Aero Diode AOM in your cryostat MZI
It's in the **sample arm**, so the two arms recombine with an 80 MHz beat. That's **heterodyne interferometry**:
- Phase is measured on an 80 MHz carrier, far from DC drift and 1/f noise.
- The direction of phase change is unambiguous.
- If the **same RF source** drives the AOM and serves as the IQ demodulator's LO, driver phase noise is **common** to both and cancels (except for cable-delay differences).

:::note
Its 0.5 mm aperture limits the beam size in the cryostat MZI.
:::

# Practical notes
- RF power heats the crystal → pointing drift. Keep average RF power constant.
- Back-reflections pass the AOM twice and return shifted by $2f$, so they don't coherently disturb the laser. A small isolation bonus.
- Use properly rated attenuators: a 2.8 W driver needs a 10 W-rated 20 dB pad for measurements.
- Some AOMs (TeO₂ slow-shear) are polarization-sensitive.
"""

B['rf-1']=r"""
# dBm and dBc
**dBm** = power relative to 1 mW:
$$P_\text{dBm}=10\log_{10}\frac{P}{1\ \text{mW}}$$

| dBm | Power | Into 50 Ω |
|---|---|---|
| 0 | 1 mW | 0.224 V rms (0.632 V peak-to-peak) |
| +20 | 100 mW | |
| +30 | 1 W | |

- **dBc** = relative to the carrier.
- **dBc/Hz** = relative to the carrier, per Hz of bandwidth (used for phase noise).

# Reflections
When a load doesn't match the line, some power bounces back.
$$\Gamma=\frac{Z_L-Z_0}{Z_L+Z_0},\qquad\text{VSWR}=\frac{1+|\Gamma|}{1-|\Gamma|},\qquad\text{RL}=-20\log_{10}|\Gamma|$$
- $\Gamma$ = reflection coefficient; $Z_L$ = load impedance; $Z_0$ = line impedance (50 Ω).
- VSWR = voltage standing-wave ratio; RL = return loss (dB).

:::tip Example
$\Gamma=0.2$ → VSWR 1.5, return loss ≈ 14 dB.
:::

# Thermal noise
Available noise power = $kTB$:
- $k$ = Boltzmann's constant; $T$ = temperature (K); $B$ = bandwidth (Hz).
- At 290 K: **−174 dBm/Hz**. In a 100 kHz bandwidth: −124 dBm.

# Noise figure
**Noise factor** $F=\text{SNR}_\text{in}/\text{SNR}_\text{out}$ (noise figure = $10\log_{10}F$).

For stages in a chain, the **Friis formula**:
$$F=F_1+\frac{F_2-1}{G_1}+\frac{F_3-1}{G_1G_2}+\cdots$$
- $F_1, F_2, F_3$ = noise factors of stages 1, 2, 3; $G_1, G_2$ = their gains (linear).

:::tip
The first amplifier dominates. Put a low-noise, high-gain stage first.
:::

# Cables
- Coax velocity ≈ 0.66–0.7 × c → about **5 ns per meter**.
- Phase from delay $\tau$: $\phi=360^\circ\cdot f\tau$.
- At 30 MHz, 1° ≈ 93 ps. At 80 MHz, 1 m of extra cable ≈ 144°.

# Power handling
- Attenuators and loads have power ratings. A 2.8 W driver needs a ≥10 W-rated 20 dB pad.
- A **directional coupler** samples a live line (e.g. −20 dB) without breaking it.
"""

B['rf-2']=r"""
# Mixers
An ideal mixer multiplies two signals:
$$\cos a\cos b=\tfrac12[\cos(a-b)+\cos(a+b)]$$
- Inputs: RF at $f_\text{RF}$ and local oscillator (LO) at $f_\text{LO}$.
- Output (IF, intermediate frequency): $f_\text{IF}=|f_\text{RF}\pm f_\text{LO}|$.

Things to know:
- **Image:** both $f_\text{LO}+f_\text{IF}$ and $f_\text{LO}-f_\text{IF}$ land on the same IF. Filter **before** the mixer.
- Passive diode mixers lose about 6–7 dB and need a set LO drive (e.g. +7 dBm).
- Feed equal frequencies → DC output ∝ $\cos\Delta\phi$ ($\Delta\phi$ = phase difference). The mixer becomes a **phase detector**.

# DDS (direct digital synthesis)
$$f_\text{out}=\text{FTW}\cdot\frac{f_\text{clk}}{2^N}$$
- $f_\text{out}$ = output frequency; $\text{FTW}$ = frequency tuning word (an integer); $f_\text{clk}$ = clock; $N$ = phase accumulator bits.

Key facts:
- Resolution = $f_\text{clk}/2^N$. For 1 GHz and 32 bits: 0.23 Hz.
- Usable output up to about 40% of $f_\text{clk}$. Images at $f_\text{clk}\pm f_\text{out}$ → needs a reconstruction filter.
- Spurs from phase truncation and DAC nonlinearity.
- Frequency changes are phase-continuous → a clean offset source for your OPLL.

# References
A **GPSDO** (GPS-disciplined oscillator) steers an **OCXO** (oven-controlled crystal oscillator).
- OCXO: excellent **short-term** stability.
- GPS: **long-term** accuracy and traceability.
- Handover typically at 10–1000 s.

Send the 10 MHz to the comb lock, DDS, counters, and ideally the digitizer.

# Spectrum analyzer
- The displayed noise floor scales with $10\log_{10}(\text{RBW})$ (RBW = resolution bandwidth).
- 100 kHz → 1 kHz RBW lowers the floor by 20 dB. A pure tone stays the same height.
- To read noise density in dBm/Hz: subtract $10\log_{10}(\text{RBW})$ and apply detector and ENBW corrections, or use the noise marker.

:::warn
Narrow RBW = slow sweeps.
:::
"""

B['pn-1']=r"""
# A noisy signal
$$v(t)=V_0[1+\alpha(t)]\cos\big(2\pi\nu_0t+\varphi(t)\big)$$
- $V_0$ = nominal amplitude; $\alpha(t)$ = fractional **amplitude** noise.
- $\nu_0$ = carrier frequency; $\varphi(t)$ = **phase** noise (radians).

# Ways to describe phase noise
- $S_\varphi(f)$ = one-sided power spectral density of $\varphi$, in rad²/Hz. $f$ = offset frequency from the carrier.
- $\mathcal L(f)\approx\tfrac12S_\varphi(f)$, in **dBc/Hz** (single-sideband phase noise). So $S_\varphi$ in dB = $\mathcal L$ + 3 dB.

**Frequency noise:** $\delta\nu=\frac{1}{2\pi}\dot\varphi$ ($\dot\varphi$ = rate of change of phase), so
$$S_\nu(f)=f^2S_\varphi(f)\ [\text{Hz}^2/\text{Hz}],\qquad S_y(f)=\frac{S_\nu(f)}{\nu_0^2}$$
- $S_y$ = **fractional** frequency noise (1/Hz).

# Integrated numbers
- **Integrated phase noise:** $\sigma_\varphi^2=\int S_\varphi\,df$.
- **RMS jitter:** $t_\text{rms}=\sigma_\varphi/(2\pi\nu_0)$.

# Multiplying frequency
Multiply a signal's frequency by $N$ → multiply $S_\varphi$ by $N^2$ (+$20\log_{10}N$ dB). Dividing subtracts the same.

# Noise types

| $S_\varphi\propto$ | Name |
|---|---|
| $f^0$ | white phase |
| $f^{-1}$ | flicker phase |
| $f^{-2}$ | white frequency |
| $f^{-3}$ | flicker frequency |
| $f^{-4}$ | random-walk frequency |

# Your pipeline: digitized beat → $\mathcal L(f)$
1. **Digitize** the beat. Sample fast enough to cover the carrier plus its noise (or use known aliasing).
2. **Band-pass** around the carrier.
3. Make the **analytic signal** $z=x+i\,\mathcal H\{x\}$ ($x$ = signal, $\mathcal H$ = Hilbert transform).
4. $\varphi(t)=\text{unwrap}(\arg z)$. **Remove the linear ramp** $2\pi f_ct$ by fitting it; that also gives the exact carrier frequency $f_c$.
5. **Welch** PSD of $\varphi$, windowed, one-sided → $S_\varphi$. Then $\mathcal L=S_\varphi/2$, $S_\nu=f^2S_\varphi$.
6. **Allan deviation** from $x(t)=\varphi/(2\pi\nu_0)$.

:::warn Pitfalls
- Digitizer clock: lock it to 10 MHz, or its error shows up as frequency offset and noise.
- ADC quantization and spurs.
- Amplitude noise leaking in: normalize $|z|$ first.
- Window ENBW and one- vs two-sided factors of 2.
- Unwrap errors at low SNR.
:::
"""

B['pn-2']=r"""
# Allan deviation
Average the fractional frequency over blocks of length $\tau$ (the **averaging time**). Call block $k$'s average $\bar y_k$. Then:
$$\sigma_y^2(\tau)=\tfrac12\big\langle(\bar y_{k+1}-\bar y_k)^2\big\rangle$$
- $\sigma_y(\tau)$ = **Allan deviation**; $\langle\,\rangle$ = average over all neighboring pairs.

From time-error samples $x_k$ (spaced $\tau$ apart):
$$\sigma_y^2(\tau)=\frac{1}{2\tau^2}\big\langle(x_{k+2}-2x_{k+1}+x_k)^2\big\rangle$$

# Why not the standard deviation?
For flicker and random-walk frequency noise, the ordinary variance **keeps growing** as you take more data. The two-sample difference settles.

# Reading the slope

| Slope of $\sigma_y(\tau)$ | Noise |
|---|---|
| $\tau^{-1}$ | white or flicker phase (use **modified** ADEV to separate) |
| $\tau^{-1/2}$ | white frequency |
| $\tau^{0}$ | flicker frequency ("flicker floor") |
| $\tau^{+1/2}$ | random-walk frequency |
| $\tau^{+1}$ | linear drift |

- A locked laser: ADEV falls with $\tau$.
- GPS-referenced: keeps improving at long $\tau$.
- Free-running OCXO: eventually rises from drift.

# Linewidth
**White frequency noise** at level $h_0$ (one-sided $S_\nu=h_0$, in Hz²/Hz) gives a **Lorentzian** line with full width at half max:
$$\Delta\nu=\pi h_0$$

**Flicker (1/f) frequency noise:** "linewidth" depends on how long you look. Use the **β-separation line**:
$$S_\nu(f)=\frac{8\ln2}{\pi^2}f$$
- Noise **above** the line broadens the line.
- Noise **below** it only affects the wings.

# Two more facts
- Beat two independent lasers → the beat's Lorentzian width is the **sum** of their widths (noise powers add).
- Coherence length for a Lorentzian: $L_c\approx c/(\pi\Delta\nu)$ ($c$ = speed of light).
"""
