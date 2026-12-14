from h import *
U=[]
# ============ 1. COMBS ============
U.append(unit('comb','How a frequency comb works','🌈',
r"Mode-locked pulse trains, the comb equation, $f_\text{ceo}$, f-2f self-referencing, and what GPS referencing really buys you.",
[lesson('comb-1','From pulse train to comb',8,r"""
# A ruler made of light
A mode-locked laser emits a train of short pulses, one per cavity round trip, so the period is $T_\text{rep}=1/f_\text{rep}$. A train that repeats in time has a spectrum made of discrete lines. That set of lines is the **comb**.

- Line spacing is set by the repetition rate: $\Delta f = f_\text{rep}$.
- The width of the comb's envelope is roughly the inverse of the pulse duration. A 100 fs pulse spans several THz, and nonlinear broadening extends it much further.

## The carrier-envelope offset
Dispersion in the cavity means the **group** velocity (of the envelope) and the **phase** velocity (of the carrier) differ. After every round trip the carrier has slipped against the envelope by $\Delta\varphi_\text{ce}$. In the frequency domain this slip moves every line by the same amount:

$$f_\text{ceo} = \frac{\Delta\varphi_\text{ce}}{2\pi}\, f_\text{rep}$$

This gives the **comb equation**:

$$\boxed{f_n = n\,f_\text{rep} + f_\text{ceo}}$$

Two radio frequencies fix about a million optical frequencies. With $f_\text{rep}=100\ \text{MHz}$ at 193.4 THz (1550 nm),

$$n \approx \frac{193.4\times10^{12}}{100\times10^{6}} \approx 1.934\times10^{6}.$$

[[widget:comb]]

> **Committee tip:** say "teeth are equally spaced in **frequency**, not in wavelength." At 1550 nm a 100 MHz spacing is $\Delta\lambda=\lambda^2\Delta\nu/c\approx 0.80\ \text{pm}$, and that value changes across the band.

## Er:fiber combs (yours: Vescent FFC-100)
A mode-locked Er-doped fiber oscillator near 1560 nm is amplified and then broadened in highly nonlinear fiber (HNLF) to about an octave, roughly 1 to 2 µm, so that $f_\text{ceo}$ can be detected. $f_\text{rep}$ is set by cavity length; it is trimmed with a piezo or an intracavity element. $f_\text{ceo}$ depends on intracavity power and dispersion, so it is usually steered with the **pump current**.
"""),
lesson('comb-2','Locking and referencing the comb',8,r"""
# Detecting the two degrees of freedom
**$f_\text{rep}$** is easy: put the pulse train on a photodiode and you get harmonics $m f_\text{rep}$. Phase-lock one harmonic to an RF reference. A higher harmonic gives a bigger phase signal per unit of timing jitter.

**$f_\text{ceo}$** needs the **f-2f interferometer**. Frequency-double tooth $n$ from the red side of an octave-spanning spectrum and beat it against tooth $2n$ on the blue side:

$$2f_n - f_{2n} = 2(nf_\text{rep}+f_\text{ceo}) - (2nf_\text{rep}+f_\text{ceo}) = f_\text{ceo}.$$

This is why the spectrum must span an **octave**.

# What referencing buys you
Once both are locked to a reference (GPS-disciplined 10 MHz in your lab), each tooth is a known multiple of the reference:

$$\frac{\delta f_n}{f_n}\approx\frac{\delta f_\text{rep}}{f_\text{rep}}\quad(\text{the }f_\text{ceo}\text{ term is negligible}).$$

- **Accuracy and long-term stability** come from GPS, which is traceable to UTC and the SI second. The comb transfers that accuracy; it does not improve it.
- **Phase noise is multiplied.** Tooth $n$ carries $n^2$ times the phase-noise PSD of $f_\text{rep}$ (for noise inside the lock bandwidth):
$$S_{\varphi,n}(f)=n^2 S_{\varphi,\text{rep}}(f)\;\Rightarrow\;+20\log_{10} n \approx +126\ \text{dB}.$$
So an RF-referenced comb has much broader optical teeth than an optically referenced comb. For a static-frequency interferometer, long-term accuracy matters more than tooth linewidth.

| Quantity | Your bench |
|---|---|
| $f_\text{rep}$ | 100 MHz, locked with SLICE-OPL |
| $f_\text{ceo}$ | locked |
| Reference | GPS-disciplined |
| Teeth in ITU Ch.34 (100 GHz) | $\approx 1000$ |

> **Committee tip:** if asked "what limits your absolute frequency accuracy?", answer the reference chain (GPS → 10 MHz → comb), plus your knowledge of $n$ and of the beat sign, not "the comb."
""")],
[
mcq('c1',r"Which expression gives the frequency of comb tooth $n$?",[r"$f_n=n f_\text{rep}+f_\text{ceo}$",r"$f_n=n f_\text{ceo}+f_\text{rep}$",r"$f_n=f_\text{rep}/n+f_\text{ceo}$",r"$f_n=c/(n f_\text{rep})$"],0,r"Teeth are spaced by $f_\text{rep}$, and the whole comb is offset from zero by $f_\text{ceo}$."),
num('c2',r"With $f_\text{rep}=100\ \text{MHz}$ and $f_\text{ceo}=20\ \text{MHz}$, what is the index $n$ of the tooth nearest 193.4 THz?",1934000,'',r"$n=(193.4\times10^{12}-2\times10^{7})/10^{8}\approx1{,}934{,}000$.",tol=0.001,d=1),
mcq('c3',r"What physically causes a nonzero $f_\text{ceo}$?",["Group and phase velocities differ in the cavity, so the carrier slips against the envelope every round trip","The pump laser's frequency noise","Thermal drift of the cavity length","Spontaneous emission in the gain fiber"],0,r"The slip per pulse, $\Delta\varphi_\text{ce}$, shows up as a common frequency offset $f_\text{ceo}=f_\text{rep}\Delta\varphi_\text{ce}/2\pi$."),
num('c4',r"If $f_\text{ceo}=25\ \text{MHz}$ and $f_\text{rep}=100\ \text{MHz}$, what is the carrier-envelope phase slip per pulse in radians?",1.5708,'rad',r"$\Delta\varphi=2\pi f_\text{ceo}/f_\text{rep}=2\pi(0.25)=\pi/2$."),
mcq('c5',r"Why must an f-2f self-referenced comb span an octave?",[r"You beat the doubled tooth $2f_n$ against tooth $f_{2n}$, and both must exist in the spectrum",r"To make $f_\text{rep}$ detectable",r"To reduce the timing jitter",r"An octave is needed to lock to GPS"],0,r"$2f_n-f_{2n}=f_\text{ceo}$ only works if light exists at both $f_n$ and $2f_n$."),
num('c6',r"With $f_\text{ceo}$ fixed, $f_\text{rep}$ increases by 1 Hz. How far does the tooth near 194 THz move ($f_\text{rep}=100$ MHz)?",1.94e6,'Hz',r"$\delta f_n=n\,\delta f_\text{rep}\approx1.94\times10^6\times1\ \text{Hz}$. This lever arm is why tiny $f_\text{rep}$ changes move teeth by MHz.",tol=0.02),
tf('c7',r"A GPS-referenced comb's teeth can be more accurate than the GPS reference itself.",False,r"The comb transfers the reference's fractional accuracy to the optical domain; it can't exceed it."),
num('c8',r"How many dB is the phase noise of $f_\text{rep}=100\ \text{MHz}$ multiplied by when it is transferred to a tooth at 193.4 THz (inside the lock bandwidth)?",125.7,'dB',r"$20\log_{10}(1.934\times10^6)\approx125.7\ \text{dB}$.",tol=0.01),
num('c9',r"How many comb teeth fall inside a 100 GHz-wide ITU filter at $f_\text{rep}=100\ \text{MHz}$?",1000,'',r"$100\ \text{GHz}/100\ \text{MHz}=1000$.",d=1),
num('c10',r"What wavelength spacing between teeth does $f_\text{rep}=100\ \text{MHz}$ give at 1550 nm?",0.801,'pm',r"$\Delta\lambda=\lambda^2\Delta\nu/c=(1.55\times10^{-6})^2(10^8)/(3\times10^8)\approx0.80\ \text{pm}$."),
mcq('c11',r"Usual actuators: $f_\text{rep}$ is controlled by ___ and $f_\text{ceo}$ by ___.",["cavity length (piezo/intracavity element); pump current","pump current; cavity length","temperature of the HNLF; pump current","an external AOM; a piezo"],0,r"Cavity length sets the round-trip time. Pump power changes the intracavity dispersion and nonlinearity, and with them the CE phase slip."),
num('c12',r"What is the time between pulses for $f_\text{rep}=100\ \text{MHz}$?",10,'ns',r"$T=1/f_\text{rep}=10\ \text{ns}$.",d=1),
oral('c-o1',r"Explain to the committee how an optical frequency comb works, from the mode-locked pulse train to the comb equation.",
r"""A mode-locked laser emits a periodic pulse train with period $1/f_\text{rep}$. A Fourier series of a periodic signal is a set of discrete lines spaced by $f_\text{rep}$, and the envelope width is about the inverse pulse width. Cavity dispersion makes the carrier slip against the envelope by $\Delta\varphi_\text{ce}$ per round trip, which offsets every line by $f_\text{ceo}=f_\text{rep}\Delta\varphi_\text{ce}/2\pi$. So $f_n=nf_\text{rep}+f_\text{ceo}$. Detect $f_\text{rep}$ directly on a photodiode and $f_\text{ceo}$ with an f-2f interferometer, lock both to a reference, and every tooth is known in terms of that reference. That gives a phase-coherent link between RF and optical frequencies.""",
[r"Periodic pulse train ↔ discrete spectrum spaced $f_\text{rep}$","Envelope width ~ 1/pulse duration",r"CE phase slip from group/phase velocity mismatch → $f_\text{ceo}$",r"Comb equation $f_n=nf_\text{rep}+f_\text{ceo}$",r"f-2f gives $f_\text{ceo}$; needs an octave","Locking both to a reference makes every tooth known"],
["Why does the pulse train have to be phase-coherent from pulse to pulse to give sharp lines?","How big is $n$ for your comb at 1550 nm?"]),
oral('c-o2',r"Your comb is GPS-referenced. What sets the absolute accuracy and the short-term stability of the tooth your laser is locked to?",
r"""Long-term accuracy comes from the reference chain: GPS disciplines an oscillator (typically an OCXO), which provides the 10 MHz that $f_\text{rep}$ and $f_\text{ceo}$ are locked to. Fractional stability is transferred unchanged, $\delta f_n/f_n\approx\delta f_\text{rep}/f_\text{rep}$. Short-term, the oscillator's phase noise is multiplied by $n^2$ (+126 dB) inside the lock bandwidth, and outside it the free-running comb noise dominates. So the teeth are broad compared with an optically referenced comb, but their mean frequency is very accurate over long averaging. For my measurement the laser sits at a fixed frequency and I average, so long-term accuracy matters most. Absolute frequency enters dn/dT only as a scale factor.""",
["GPS → disciplined OCXO → 10 MHz → comb","Fractional stability is transferred, not improved",r"Phase noise multiplied by $n^2$ ($20\log n$)","Short-term = OCXO/comb loop; long-term = GPS","Absolute frequency is only a scale factor for dn/dT"],
["What would change if you referenced the comb to an optical cavity instead?","Over what averaging time does GPS beat the OCXO?"],d=3),
oral('c-o3',r"Why lock $f_\text{ceo}$ at all for your measurement? What happens if it drifts?",
r"""$f_\text{ceo}$ shifts every tooth by the same amount. My laser is offset-locked to a tooth, so any $f_\text{ceo}$ drift moves the laser's frequency one-for-one. An unknown $f_\text{ceo}$ also makes the absolute frequency $\nu_L=nf_\text{rep}+f_\text{ceo}\pm f_b$ uncertain. The effect on interferometer phase is $\delta\varphi=2\pi\tau\delta\nu$ with $\tau=(n-1)L/c\approx15\ \text{ps}$, so even MHz drifts give only about $10^{-4}$ rad. The main reason to lock it is a known, stable absolute laser frequency for the wavelength-scanning (absolute-length and absolute-index) part of the experiment, where the frequency step size sets the scale.""",
[r"$f_\text{ceo}$ shifts all teeth equally → moves the locked laser",r"Needed for absolute frequency $\nu_L$",r"Converts to phase via $2\pi\tau\delta\nu$, small for a short OPD","Matters most for frequency-scanning / absolute measurements"]),
]))

# ============ 2. BEAT NOTES ============
U.append(unit('beat','Beat notes & heterodyne detection','📡',
r"The photodiode as a square-law mixer, beating a CW laser against a comb, tooth number and sign, and the absolute frequency.",
[lesson('beat-1','Optical heterodyne',7,r"""
# The photodiode is a mixer
Two fields at the detector, $E_1\cos(2\pi\nu_1t+\varphi_1)$ and $E_2\cos(2\pi\nu_2t+\varphi_2)$. The photocurrent follows **intensity**, $|E_1+E_2|^2$, averaged over optical cycles:

$$i(t)=\mathcal R\Big[P_1+P_2+2\eta_m\sqrt{P_1P_2}\cos\!\big(2\pi(\nu_1-\nu_2)t+\varphi_1-\varphi_2\big)\Big]$$

- The sum frequency ($\sim$400 THz) is far beyond the detector bandwidth, so it averages to zero.
- The **beat** at $|\nu_1-\nu_2|$ keeps the **optical phase difference**. Heterodyning is a phase-preserving downconversion from 194 THz to MHz.
- $\eta_m$ is the mixing efficiency: **polarization** overlap ($\cos\theta$ between field vectors) times spatial mode overlap. Single-mode fiber matches the spatial mode automatically, so polarization is what you have to manage.

## Heterodyne gain
The beat amplitude goes as $\sqrt{P_\text{LO}P_s}$. A weak signal is "amplified" by a strong local oscillator. With enough LO power the LO's own shot noise dominates, and the SNR reaches the quantum limit:

$$\text{SNR}=\frac{\eta P_s}{h\nu B}.$$
"""),
lesson('beat-2','Beating against a comb: n, the sign, and the absolute frequency',9,r"""
# One laser, a million teeth
A CW laser at $\nu_L$ beats with **every** tooth, but only the nearest teeth give beats inside the detector bandwidth below $f_\text{rep}$. In the RF spectrum (0 to $f_\text{rep}$) you see:

- $f_b$, the beat with the nearest tooth
- $f_\text{rep}-f_b$, the beat with the tooth on the other side
- $f_\text{rep}$ and its harmonics, from the comb's own pulse train
- $f_\text{rep}\pm f_b$, and so on

So the laser frequency is

$$\nu_L = n f_\text{rep} + f_\text{ceo} \pm f_b.$$

Three things must be determined: **$n$**, **the sign** (is the laser above or below tooth $n$?), and the sign convention of $f_\text{ceo}$.

## Finding n
You need a coarse measurement of $\nu_L$ with error well below $f_\text{rep}/2=50\ \text{MHz}$. That is why your wavemeter requirement is about 50 MHz or better (WA-7600 / AQ6151 class). Without a wavemeter, use **two repetition rates**. Changing $f_\text{rep}$ by $\delta$ changes the beat by $n\delta$:

$$n=\frac{|f_{b,1}-f_{b,2}|}{|\delta|}.$$

## Finding the sign
Raise $f_\text{rep}$ slightly. Tooth $n$ moves **up** by $n\,\delta f_\text{rep}$.
- If $f_b$ **decreases**, the tooth moved toward the laser, so the laser is **above** the tooth.
- If $f_b$ **increases**, the laser is **below** it.
(You can step $f_\text{ceo}$ instead, or the DDS offset of your lock.)

## Getting a clean beat
- **Optical filtering** (ITU Ch.34, 100 GHz) keeps about 1000 of the roughly $10^5$+ teeth. Teeth that don't contribute to the beat only add DC photocurrent, saturation, and shot noise.
- **Park the beat away from DC and from $f_\text{rep}/2$.** At $f_b=f_\text{rep}/2$ the beat and its image $f_\text{rep}-f_b$ coincide. You park at **25 MHz**.
- **Rule of thumb:** about 30 to 40 dB SNR in a 100 kHz RBW gives cycle-slip-free tracking for counters and PLLs.

[[widget:comb]]
""")],
[
mcq('b1',r"A photodiode illuminated by two lasers at $\nu_1$ and $\nu_2$ outputs a current at $|\nu_1-\nu_2|$ but not at $\nu_1+\nu_2$ because…",["The sum frequency is far beyond the detector's bandwidth and averages out","The sum term cancels by energy conservation","The photodiode is linear in field","Only one polarization contributes"],0,r"Square-law detection produces both terms. Only the difference falls inside the electrical bandwidth."),
num('b2',r"$f_\text{rep}=100\ \text{MHz}$, $f_\text{ceo}=+20\ \text{MHz}$, $n=1{,}934{,}000$, and the laser is **above** tooth $n$ with $f_b=25\ \text{MHz}$. By how many MHz is $\nu_L$ above exactly 193.4 THz?",45,'MHz',r"$\nu_L=193.4\ \text{THz}+20\ \text{MHz}+25\ \text{MHz}$.",atol=0.5,d=2),
mcq('b3',r"For a 100 MHz comb, what coarse-frequency accuracy do you need to identify the tooth unambiguously?",[r"Comfortably better than $\pm f_\text{rep}/2=\pm50\ \text{MHz}$ (in practice $\lesssim$25 to 50 MHz)",r"Better than $\pm1\ \text{GHz}$",r"Better than $\pm1\ \text{kHz}$",r"Better than the tooth linewidth"],0,r"The coarse estimate only has to pick the right integer $n$, which means landing within half a tooth spacing with margin."),
mcq('b4',r"You raise $f_\text{rep}$ slightly and the beat note $f_b$ **decreases**. Where is the laser relative to tooth $n$?",["Above it","Below it","Exactly on it",r"Can't tell without changing $f_\text{ceo}$"],0,r"Tooth $n$ moved up. The gap shrank, so the tooth moved toward the laser, which means the laser sits above it.",d=2),
num('b5',r"The power in the comb tooth is quadrupled (LO unchanged). By what factor does the **RF power** of the beat note increase?",4,'×',r"$i_\text{beat}\propto\sqrt{P_1P_2}$, so $P_\text{RF}\propto i^2\propto P_1P_2$.",tol=0.01),
tf('b6',r"Two beams with orthogonal linear polarizations on the same photodiode produce no beat note.",True,r"The interference term is $\propto \hat e_1\cdot\hat e_2=\cos\theta$."),
mcq('b7',r"Why put the ITU Ch.34 filter on the comb light before the beat photodiode?",["To remove teeth that don't contribute, cutting DC photocurrent, saturation, and shot noise so the beat SNR improves","To narrow each tooth's linewidth",r"To lock $f_\text{ceo}$","To convert the comb into a CW laser"],0,r"Only the nearest tooth makes your beat. The other teeth add noise and use up the detector's dynamic range."),
num('b8',r"Two-rep-rate method: at $f_\text{rep}$ the beat is 25.000 MHz; after raising $f_\text{rep}$ by 10 Hz it is 5.660 MHz. What is $n$?",1934000,'',r"$n=\Delta f_b/\delta f_\text{rep}=19.34\times10^6/10$.",tol=0.001,d=3),
mcq('b9',r"Besides $f_b$, which line is always present in the RF spectrum of a comb–CW beat, even with the CW laser blocked?",[r"$f_\text{rep}$ (and its harmonics)",r"$f_\text{rep}-f_b$",r"$f_\text{ceo}$",r"$2f_b$"],0,r"The pulse train itself makes $mf_\text{rep}$ on any photodiode."),
mcq('b10',r"Why park the lock's beat at 25 MHz rather than near 0 or 50 MHz (for $f_\text{rep}=100$ MHz)?",[r"Away from DC/1/f noise, and away from $f_\text{rep}/2$ where $f_b$ and its image $f_\text{rep}-f_b$ overlap",r"25 MHz is the only frequency the DDS can make",r"It maximizes the photodiode responsivity",r"It cancels $f_\text{ceo}$"],0,r"At $f_\text{rep}/2$ the two beats can't be separated by filtering, and near DC there is 1/f noise and drift."),
num('b11',r"The two fields' polarizations differ by 60°. By what factor is the beat **amplitude** reduced relative to aligned polarizations?",0.5,'',r"Amplitude $\propto\cos60°=0.5$; RF power $\propto0.25$."),
oral('b-o1',r"Derive the heterodyne beat note and explain what information it carries.",
r"""Write the total field as the sum of two fields. The photocurrent goes as the cycle-averaged intensity: $i=\mathcal R[P_1+P_2+2\eta_m\sqrt{P_1P_2}\cos(2\pi\Delta\nu t+\Delta\varphi)]$. The sum-frequency term is outside the bandwidth. The beat frequency is the optical frequency difference, and the **beat phase is the optical phase difference**. That is why a heterodyne measurement can track optical phase with RF electronics. The amplitude gives $\sqrt{P_1P_2}$ and the mixing efficiency (polarization and mode overlap).""",
["Square-law detection of the summed field","DC terms + cross term","Sum frequency averages out","Beat frequency = Δν, beat phase = Δφ (phase-preserving)","Amplitude ∝ √(P₁P₂), mixing efficiency/polarization"],
["What happens to the beat if one laser's phase jitters?","Why is the SNR better than direct detection of the weak beam?"],d=1),
oral('b-o2',r"How do you know which comb tooth your laser is locked to, and on which side of it?",
r"""The beat only gives $|\nu_L-f_n|$. Then $\nu_L=nf_\text{rep}+f_\text{ceo}\pm f_b$. To get $n$ I need a coarse frequency good to well under $f_\text{rep}/2$, about 50 MHz. That's the reason for the wavemeter (WA-7600/AQ6151 class). Without one, I can change $f_\text{rep}$ by $\delta$ and use $n=\Delta f_b/\delta$. For the sign, I step $f_\text{rep}$ (or $f_\text{ceo}$, or the lock offset) and watch which way $f_b$ moves. If the tooth moves up and $f_b$ shrinks, the laser is above it. The HCN cells can verify the wavemeter calibration, but their lines fall outside the Ch.34 filter.""",
["Beat gives only |ν_L − f_n|","Need coarse ν to ≪ f_rep/2 (wavemeter ~50 MHz)","Alternative: two rep rates, n = Δf_b/δ","Sign by stepping f_rep / f_ceo and watching f_b","HCN only for wavemeter calibration check"],
["What is your wavemeter's absolute accuracy versus its resolution, and which one matters here?"],d=2),
oral('b-o3',r"Why is heterodyne detection better than direct detection for a weak optical signal?",
r"""In direct detection the weak signal competes with detector thermal noise. In heterodyne detection the signal term scales as $\sqrt{P_\text{LO}P_s}$, so a strong LO raises it above the thermal noise. Eventually the LO's own shot noise dominates, giving the shot-noise-limited SNR $=\eta P_s/(h\nu B)$, independent of LO power. It also moves the signal to an RF carrier, away from 1/f noise, and keeps the phase.""",
["Signal ∝ √(P_LO P_s): heterodyne gain","LO shot noise dominates over thermal","SNR = ηP_s/(hνB) quantum limit","RF carrier avoids 1/f; phase preserved"],d=2),
]))

# ============ 3. LOCKING ============
U.append(unit('lock','Laser locking & feedback','🔒',
r"PI control, loop bandwidth, phase margin, OPLLs to a comb, actuators, limit cycles, and why your AOM-actuated lock needs a slow second loop.",
[lesson('lock-1','Feedback in one page',9,r"""
# The loop
Sensor → error signal $e$ → controller $C(s)$ → actuator → plant (laser) → back to the sensor. With open-loop gain $G(s)$, a disturbance is suppressed by

$$\frac{1}{1+G(s)}.$$

Where $|G|\gg1$, the noise is suppressed by about $|G|$. A loop with 40 dB of gain at 1 kHz suppresses 1 kHz noise by about 40 dB.

## PI control
$$C(s)=K_p\left(1+\frac{\omega_i}{s}\right)$$
- **P** sets the gain and, together with the plant, the **unity-gain frequency** (UGF), which is the loop bandwidth.
- **I** gives infinite DC gain, so the **steady-state error is zero**. The PI corner (your 50 Hz) sets where the integrator takes over.
- **Integrator windup:** if the actuator saturates, the integrator keeps accumulating. Clamp it, or reset it when lock is lost.

## Stability
At the UGF the loop's phase must be more than $-180^\circ$. The **phase margin** is the remainder, and 45 to 60° is healthy. Every delay $\tau$ adds lag $360^\circ f\tau$. With an integrator ($-90^\circ$) plus delay, you hit $-180^\circ$ at $f=1/(4\tau)$, which caps the UGF. Small phase margin produces a **servo bump**: noise *amplified* near the UGF, visible as shoulders on the beat-note spectrum.

## Limit cycles
A nonlinearity (saturation, dead band, quantized output, hysteresis) combined with high gain can produce a stable **oscillation** instead of a fixed point. Your earlier FSC lock had a ±3 to 4 MHz limit cycle. The fix is to **reduce the actuator gain** with a resistive divider. With 250 MHz/V, 1 mV of servo noise is already 250 kHz. A divider trades range for resolution and lower noise.

> **In-loop vs out-of-loop:** a small in-loop error signal only proves the loop is suppressing what *it* sees. Verify with an independent (out-of-loop) measurement.
"""),
lesson('lock-2','Offset phase-locking to a comb tooth',9,r"""
# OPLL architecture (your bench)
HP 8168 → **Brimrose AOM** → 3 dB coupler with Ch.34-filtered comb light → photodiode → **SLICE-OPL** compares the beat with a **DDS offset** in a phase-frequency detector → loop filter → **AOM driver** frequency. The AOM is the actuator.

## Why the actuator looks like an integrator
The detector measures **phase**, but the actuator changes **frequency**, and phase $=\int 2\pi\,\delta\nu\,dt$. So the actuator contributes a $1/s$. P-only control already gives a type-1 loop with zero frequency error. PI gives type-2, which tracks frequency **ramps** (drift) with zero phase error.

## Phase lock vs frequency lock
- **FLL:** the average frequency matches, but the phase random-walks.
- **PLL:** the phase is held, so the frequency is exactly right on average, except for **cycle slips** (the phase error jumps by $2\pi$, one cycle lost). Count beat cycles against the reference to detect slips.
- **Capture (pull-in) range:** offsets from which the loop can acquire lock. **Hold range:** how far it can track once locked. A phase-frequency detector greatly widens the capture range.
- Residual phase noise $\sigma_\varphi$ leaves a fraction $e^{-\sigma_\varphi^2}$ of the power in the coherent carrier.

## Actuators compared
| Actuator | Speed | Range | Catch |
|---|---|---|---|
| Diode current | MHz | GHz | AM coupling, mode hops |
| Piezo | ~kHz | GHz | resonances, hysteresis |
| FSC input (TUNICS) | ~kHz–MHz | ±2.5 GHz | high gain → noise |
| **AOM** | ~100 kHz–MHz | **±50 MHz** | pointing/coupling vs. f |
| EOM / SSB | >MHz | GHz | complexity, sidebands |

## Your range problem
The HP 8168 drifts **200 to 300 MHz** in 15 min to 1 h, which is more than the AOM's ±50 MHz. The fast loop will rail and unlock. You need a **slow offload loop**: watch the AOM drive frequency (or servo output), and when it leaves the middle of its range, nudge the laser back over GPIB with fine wavelength steps (1 pm ≈ 125 MHz, which is coarse), or with temperature/piezo if available, so the AOM stays centered. This is standard "fast actuator plus slow actuator" design.
""")],
[
mcq('l1',r"Why add an integrator (the I in PI) to a laser lock?",["Infinite DC gain → zero steady-state error against constant offsets/drift","It increases the loop bandwidth","It adds phase margin","It removes the need for an actuator"],0,"Proportional-only loops leave a residual error proportional to the disturbance."),
num('l2',r"At some frequency the open-loop gain is 40 dB. How much (in dB) is a disturbance at that frequency suppressed?",40,'dB',r"$1/(1+G)=1/101\approx-40.1\ \text{dB}$.",tol=0.02,d=1),
num('l3',r"A loop has an integrator and a pure delay of $\tau=1\ \mu\text{s}$. At what frequency does the total phase reach $-180^\circ$?",250e3,'Hz',r"Integrator $-90^\circ$ + delay $-360^\circ f\tau$ → $f=1/(4\tau)=250\ \text{kHz}$. The UGF must sit well below this.",d=2),
mcq('l4',r"In an OPLL where the actuator changes laser **frequency**, the actuator appears in the phase loop as…",[r"An integrator ($1/s$), because phase is the integral of frequency","A differentiator","A pure gain","A delay"],0,"This is why P-only control already gives zero frequency error."),
mcq('l5',r"Your FSC lock showed a steady ±3–4 MHz oscillation. What is the most sensible first fix?",["Reduce actuator gain (resistive divider on FSC), trading range for resolution/noise","Increase the servo gain","Remove the integrator","Raise the beat frequency to 49 MHz"],0,r"At 250 MHz/V, millivolts of servo noise are hundreds of kHz. High gain plus a nonlinearity gives a limit cycle."),
tf('l6',r"An in-loop error signal near zero proves the laser is stable relative to the comb at all Fourier frequencies.",False,"The loop suppresses only what it senses, inside its bandwidth. Sensor noise is written onto the laser. Verify out of loop."),
mcq('l7',r"A 'servo bump' in the locked beat spectrum is…",["Noise peaking near the unity-gain frequency from low phase margin",r"Harmonics of $f_\text{rep}$","A cycle slip","The DDS spur"],0,"Near the UGF, $|1+G|$ can drop below 1 and noise is amplified."),
num('l8',r"Actuator tuning coefficient 250 MHz/V; servo output noise 1 mV rms. What rms frequency noise does this inject?",250e3,'Hz',r"$250\times10^6\ \text{Hz/V}\times10^{-3}\ \text{V}$. A 10:1 divider would cut it to 25 kHz.",d=1),
mcq('l9',r"The laser drifts 300 MHz/h but the AOM actuator covers only ±50 MHz. The right architecture is…",["A slow second loop that offloads the AOM's average correction to the laser (GPIB step, temperature, or piezo)","More gain on the AOM loop","A wider beat filter","Locking to a different tooth every few minutes by hand"],0,"Fast actuator for bandwidth, slow actuator for range."),
mcq('l10',r"Capture range vs hold range:",["Capture: initial offsets from which the loop acquires lock; hold: how far it tracks once locked","They are the same thing","Capture is always larger","Hold range applies only to FLLs"],0,"A PFD greatly extends the capture range."),
num('l11',r"A PLL leaves $\sigma_\varphi=0.3\ \text{rad}$ rms residual phase noise. What fraction of the beat power is in the coherent carrier?",0.914,'',r"$e^{-\sigma_\varphi^2}=e^{-0.09}\approx0.914$.",d=3),
mcq('l12',r"What is a cycle slip?",[r"The phase error jumps by $2\pi$: one cycle is gained or lost, a frequency-count error of 1 cycle",r"A mode hop of the laser",r"Loss of $f_\text{ceo}$ lock",r"A change of comb tooth by $n$"],0,"Count beat cycles against the reference over the same gate to detect them."),
oral('l-o1',r"Walk us through your locking scheme: laser, AOM, beat, OPL, and back. What's the error signal, what's the actuator, and what limits the bandwidth?",
r"""HP 8168 light passes through the Brimrose AOM and is combined in a 3 dB coupler with comb light filtered to ITU Ch.34. The photodiode beat (parked at 25 MHz) goes to the SLICE-OPL, which phase-compares it with a DDS offset. The phase error is filtered (PI) and steers the AOM driver frequency. The AOM's optical frequency shift tracks the RF one-for-one, so the light *after* the AOM is phase-locked to tooth $n$ plus the offset. Bandwidth is limited by the AOM's acoustic transit time (beam diameter/velocity), the driver's FM bandwidth, and loop delay (cables, digital filter latency). Delay sets $f_\text{UGF}<1/(4\tau)$. Range is limited to about ±50 MHz by the AOM.""",
["Signal path: laser → AOM → coupler w/ filtered comb → PD","Error: phase of beat vs DDS offset (PFD)","Actuator: AOM driver frequency (1:1 to optical)","Locked light is AOM output","Bandwidth limits: acoustic transit, driver FM BW, delays","Range ±50 MHz"],
["Why is the light before the AOM not locked?","What sets the DDS offset value?"],d=2),
oral('l-o2',r"Why do you need a second, slow loop, and how would you implement it with your equipment?",
r"""The laser drifts 200 to 300 MHz over 15 min to an hour, far beyond the AOM's ±50 MHz. The fast loop would saturate and drop lock. I would monitor the servo output or the AOM drive frequency, and when its average leaves a central window, correct the laser itself: GPIB wavelength steps (1 pm ≈ 125 MHz, so coarse; each step needs a hand-off so the fast loop can re-center), or a slower analog actuator if available. The slow loop's bandwidth must sit well below the fast loop's to avoid fighting it. The integrator should be clamped so it doesn't wind up during hand-offs.""",
["Drift (200–300 MHz) ≫ AOM range (±50 MHz)","Monitor AOM drive / servo output average","Offload to laser (GPIB step, temp, piezo)","Slow loop BW ≪ fast loop BW","Handle steps / integrator windup"],
["What happens to the interferometer phase during a hand-off step?"],d=3),
oral('l-o3',r"How would you show the committee that the lock works (an out-of-loop verification)?",
r"""In-loop error only shows that the loop cancels what it measures. For out-of-loop evidence: (1) count the beat note on an independent, reference-locked counter and compute Allan deviation and the frequency offset against the DDS setpoint, checking for cycle slips; (2) measure a second beat of the locked light (after the AOM) with a separate photodiode and filter; (3) record the residual phase-noise spectrum with the digitizer pipeline and integrate it for $\sigma_\varphi$. Show the servo bump and UGF. Show the lock holds through the slow-loop hand-offs.""",
["In-loop error ≠ proof","Independent counter on GPS reference, ADEV + slips","Second detector out of loop","Residual phase-noise spectrum, σ_φ, servo bump"],d=2),
oral('l-o4',r"Your earlier FSC lock had a ±3–4 MHz oscillation. Explain the likely physics and the fix.",
r"""It was a limit cycle. The FSC input is very sensitive (250 MHz/V with ±2.5 GHz range). With the servo gain needed to close the loop, the effective loop gain at some frequency was too high for the available phase margin, or a nonlinearity (output quantization, saturation, actuator hysteresis) produced a self-sustained oscillation. A resistive divider on the FSC line lowers the actuator gain: the same servo output step gives smaller frequency steps (better resolution) and less injected noise, at the cost of range. Then retune P/I for phase margin.""",
["Limit cycle: gain + nonlinearity / low phase margin","FSC 250 MHz/V too sensitive","Divider reduces actuator gain, improves resolution & noise","Trade range for resolution; retune PI"],d=2),
]))

# ============ 4. AOM ============
U.append(unit('aom','Acousto-optic modulators','🔊',
r"Bragg diffraction, the frequency shift (energy and momentum), amplitude control, rise time, tuning limits, and RF phase transfer.",
[lesson('aom-1','How an AOM shifts frequency',9,r"""
# A moving grating
A piezo transducer launches an acoustic wave at RF frequency $f$ into a crystal (TeO₂, quartz, fused silica…). The strain modulates the index, which makes a **traveling** phase grating with period
$$\Lambda=v/f.$$

## Bragg condition
Light diffracts strongly when it enters at the Bragg angle:
$$\sin\theta_B=\frac{\lambda}{2\Lambda}=\frac{\lambda f}{2v}.$$
The 0 and +1 orders separate by $2\theta_B\approx\lambda f/v$. At 1550 nm, 80 MHz, and $v=4200$ m/s, that is about 30 mrad.

Use the **Klein–Cook parameter** $Q=2\pi\lambda Lf^2/(nv^2)$ to tell the regimes apart. When $Q\gg1$ you are in the Bragg regime with essentially one diffracted order. When $Q\lesssim1$ you get Raman–Nath diffraction into many orders.

## Why the frequency shifts by exactly f
**Photon–phonon picture.** The photon absorbs (or emits) a phonon:
$$\nu'=\nu\pm f,\qquad \vec k'=\vec k\pm\vec K.$$
**Doppler picture.** Light reflects off a grating moving at $v$, and the Doppler shift works out to exactly $f$.

Order +1 is up-shifted and −1 is down-shifted; geometry chooses which. A double pass gives $2f$.

## Amplitude control
In the Bragg regime the diffraction efficiency is
$$\eta=\sin^2\!\left(\frac{\pi}{2}\sqrt{\frac{P}{P_\text{sat}}}\right).$$
- It rises with RF power, peaks at $P_\text{sat}$, and **falls** if you overdrive.
- Varying the RF amplitude gives intensity modulation and noise-eater servos.
- **Rise time** $\sim d/v$, the acoustic transit across the beam diameter. Focusing the beam into the crystal makes it faster.

[[widget:aom]]
"""),
lesson('aom-2','AOMs in your experiment',8,r"""
# Tuning range and pointing
Changing $f$ changes $\theta_B$, so the output beam **steers**. In a fiber-coupled AOM, coupling into the output fiber drops off away from the center frequency. That is the origin of the Brimrose's roughly ±50 MHz usable range. A **double-pass cat-eye** (lens plus retro-mirror at the focus) cancels the angle change and doubles the shift; free-space locks often use it.

# RF to optical, one-for-one
The diffracted light carries the RF **phase** as well as its frequency:
$$E_{+1}\propto E_0\,e^{i(2\pi(\nu+f)t+\phi_\text{RF}(t))}.$$
So **driver phase noise, spurs, and frequency errors appear directly on the light**. That is exactly what makes the AOM a clean lock actuator: you write a correction into the RF and it appears optically. It also means the driver (VCO vs DDS) and its reference must be clean.

# The 80 MHz Aero Diode AOM in the cryostat MZI
It sits in the **sample arm**, so the recombined beams beat at 80 MHz. This is heterodyne interferometry:
- the phase is measured on an 80 MHz carrier, away from DC drift and 1/f noise
- the direction of phase change is unambiguous
- if the **same RF source** that drives the AOM is the IQ demodulator's LO, the driver's phase noise is **common-mode** and cancels (up to cable-delay decorrelation)

Its 0.5 mm aperture limits the beam size in the cryostat MZI.

# Practical notes
- RF power heats the crystal, which causes pointing drift. Keep the average RF power constant.
- Back-reflections pass the AOM twice and come back shifted by $2f$, so they don't coherently disturb the laser. This is a mild bonus for isolation.
- Rated attenuators matter: a 2.8 W driver needs a 10 W-rated 20 dB attenuator for measurement.
- Some AOMs (TeO₂ slow-shear) are polarization-sensitive.
""")],
[
num('a1',r"Separation angle between 0 and +1 orders for $\lambda=1550$ nm, $f=80$ MHz, $v=4200$ m/s?",29.5,'mrad',r"$2\theta_B\approx\lambda f/v=1.55\times10^{-6}\cdot8\times10^7/4200$.",tol=0.02),
mcq('a2',r"The +1 diffracted order has optical frequency…",[r"$\nu+f_\text{RF}$",r"$\nu+2f_\text{RF}$",r"$\nu\,(1+v/c)$",r"$\nu$ (only the direction changes)"],0,"Energy conservation in photon + phonon absorption.",d=1),
mcq('a3',r"How does Bragg diffraction efficiency behave as RF power increases past $P_\text{sat}$?",[r"It decreases (overdriving): $\eta=\sin^2(\tfrac{\pi}{2}\sqrt{P/P_\text{sat}})$","It saturates flat at 100%","It increases linearly","It becomes Raman–Nath"],0,"The sin² form oscillates. Past the first maximum, light is driven back into the 0 order."),
num('a4',r"What is the diffraction efficiency at $P=P_\text{sat}/4$?",0.5,'',r"$\sin^2(\tfrac{\pi}{2}\cdot\tfrac12)=\sin^2(\pi/4)=0.5$."),
num('a5',r"Acoustic transit time for a 0.5 mm beam in TeO₂ (longitudinal $v\approx4200$ m/s)?",119,'ns',r"$d/v=5\times10^{-4}/4200\approx119\ \text{ns}$. This sets the rise time and limits the actuator bandwidth.",tol=0.03),
mcq('a6',r"Main purpose of a double-pass (cat-eye) AOM configuration:",["Cancel the beam-angle change with frequency and double the shift","Increase efficiency above 100%","Remove the frequency shift","Convert AM to FM"],0,r"The retro-reflected beam retraces its path regardless of $\theta_B$."),
tf('a7',r"Phase noise of the AOM's RF driver is transferred one-for-one onto the diffracted optical field.",True,r"$E_{+1}\propto e^{i\phi_\text{RF}(t)}$. That's why a clean DDS/reference matters, and why it's a good actuator."),
mcq('a8',r"Why is a fiber-coupled AOM's frequency tuning range limited (e.g., ±50 MHz)?",["Deflection angle changes with frequency, reducing coupling into the output fiber","The piezo can't oscillate off resonance at all","The crystal's index changes",r"The optical frequency can't exceed $\nu+50$ MHz by physics"],0,"Bandwidth is set by angular acceptance versus beam divergence and by fiber coupling."),
num('a9',r"Acoustic wavelength for $f=80$ MHz, $v=4200$ m/s?",52.5,'µm',r"$\Lambda=v/f$.",d=1),
mcq('a10',r"Why put the 80 MHz AOM in one arm of the cryostat MZI?",["To create an 80 MHz heterodyne carrier: phase measured away from DC/1/f, with unambiguous direction","To lock the laser","To filter the comb","To increase optical power"],0,"Heterodyne interferometry."),
num('a11',r"Double-pass AOM driven at 80 MHz, +1 order on both passes. Total shift?",160,'MHz',"Each pass adds f.",d=1),
mcq('a12',r"In the Bragg regime, the Klein–Cook parameter $Q$ is…",[r"$\gg1$, giving a single dominant diffracted order",r"$\ll1$, giving many orders",r"Exactly 1",r"Irrelevant"],0,r"$Q=2\pi\lambda Lf^2/(nv^2)$. A long interaction length and high frequency put you in the Bragg regime.",d=2),
oral('a-o1',r"Explain how an AOM shifts frequency and how you control amplitude with it, using both the energy-momentum and the Doppler pictures.",
r"""An RF-driven transducer launches an acoustic wave and creates a moving index grating of period $\Lambda=v/f$. In the Bragg regime, light at $\theta_B$ ($\sin\theta_B=\lambda f/2v$) diffracts into one order. As photon–phonon scattering, energy and momentum conservation give $\nu'=\nu\pm f$ and $\vec k'=\vec k\pm\vec K$. As Doppler reflection from a grating moving at $v$, the shift is exactly $f$. Efficiency follows $\eta=\sin^2(\frac{\pi}{2}\sqrt{P/P_\text{sat}})$, so RF amplitude controls diffracted power. Speed is limited by the acoustic transit time across the beam, $\sim d/v$.""",
["Moving acoustic grating Λ = v/f","Bragg angle and single order (Q ≫ 1)","ν′ = ν ± f from energy conservation / Doppler","Momentum: k′ = k ± K → angle","η = sin²(π/2 √(P/P_sat)), overdrive reduces","Rise time ~ d/v"],
["Why exactly f and not something depending on angle?","What happens to the shift in a double pass?"],d=1),
oral('a-o2',r"Why did you choose an AOM as the lock actuator, and what are its limitations?",
r"""It acts on the light **outside** the laser cavity, so no mode hops, no current-induced AM, and a clean, linear, calibrated tuning coefficient (optical shift = RF frequency). It's fast, limited by acoustic transit and driver FM bandwidth, so roughly hundreds of kHz. It also works for any laser, including my HP 8168 with no FSC input. Limitations: about ±50 MHz range (fiber-coupling/angle limited), much less than laser drift, so a slow offload loop is needed. Efficiency and pointing vary with frequency, so amplitude changes during tuning. RF power heats the crystal. The driver's FM capability and phase noise matter (one of my procurement risks).""",
["External to laser: no mode hops/AM","1:1 calibrated, linear actuator","Fast (transit-time limited)","Range ±50 MHz ≪ drift → slow loop","Efficiency/pointing vary with f","Driver FM capability & phase noise"],d=2),
oral('a-o3',r"What happens to your measured interferometer phase if the 80 MHz AOM driver's phase fluctuates, and how does your choice of IQ reference handle it?",
r"""The sample-arm light picks up $\phi_\text{RF}(t)$, so the 80 MHz beat phase is $\varphi_\text{opt}+\phi_\text{RF}$. If I demodulate against an independent LO, driver phase noise looks like sample phase. If the IQ demodulator's LO is derived from the **same** source that drives the AOM, $\phi_\text{RF}$ appears in both and cancels in $\varphi=\text{atan2}(Q,I)$. What remains is decorrelation from the cable-delay difference $\Delta\tau$, an error of about $2\pi\,\delta f_\text{RF}\,\Delta\tau$, which is negligible for ns delays and a stable source.""",
["Driver phase adds directly to beat phase","Independent LO → error","Same source as LO → common-mode cancellation","Residual from delay mismatch"],d=3),
]))

# ============ 5. RF ============
U.append(unit('rf','RF engineering essentials','📶',
r"dBm and dBc, 50 Ω, reflections, thermal noise, noise figure, mixers, DDS, references, spectrum-analyzer RBW, cable phase.",
[lesson('rf-1','Power, impedance, noise',9,r"""
# Units you'll be asked about
- $P_\text{dBm}=10\log_{10}(P/1\ \text{mW})$. **0 dBm** into 50 Ω is $0.224\ \text{V}_\text{rms}$ ($0.632\ \text{V}_\text{pp}$). **+20 dBm** is 100 mW, **+30 dBm** is 1 W.
- **dBc** is relative to the carrier. **dBc/Hz** is relative to the carrier, per Hz of bandwidth (phase noise).

# Reflections
$$\Gamma=\frac{Z_L-Z_0}{Z_L+Z_0},\qquad \text{VSWR}=\frac{1+|\Gamma|}{1-|\Gamma|},\qquad \text{RL}=-20\log_{10}|\Gamma|.$$
$\Gamma=0.2$ gives VSWR 1.5 and RL ≈ 14 dB.

# Thermal noise and noise figure
Available noise power is $kTB$. At 290 K that is **−174 dBm/Hz**, so −124 dBm in a 100 kHz RBW.

Noise figure $F=\text{SNR}_\text{in}/\text{SNR}_\text{out}$. For cascaded stages, the **Friis** formula:
$$F=F_1+\frac{F_2-1}{G_1}+\frac{F_3-1}{G_1G_2}+\cdots$$
The first amplifier dominates, so put a low-noise, high-gain stage first.

# Cables
Coax velocity factor is about 0.66–0.7, giving roughly **5 ns/m**. Phase is $\phi=360^\circ f\tau$. At 30 MHz, 1° ≈ 93 ps. At 80 MHz, 1 m of extra cable is about 144°.

# Power handling
Attenuators and loads have power ratings. A 2.8 W driver needs a ≥10 W-rated 20 dB pad. A **directional coupler** samples a live line (e.g. −20 dB) without interrupting it.
"""),
lesson('rf-2','Mixers, synthesis, and the spectrum analyzer',9,r"""
# Mixers
An ideal mixer multiplies:
$$\cos a\cos b=\tfrac12[\cos(a-b)+\cos(a+b)].$$
RF and LO in, IF out at $|f_\text{RF}\pm f_\text{LO}|$. The **image**: $f_\text{LO}\pm f_\text{IF}$ both land on the same IF, so filter before the mixer. Passive diode mixers lose about 6 to 7 dB and need a specified LO drive (e.g. +7 dBm). Feed equal frequencies and the DC output $\propto\cos\Delta\phi$, so the mixer works as a **phase detector**.

# DDS
$$f_\text{out}=\text{FTW}\cdot\frac{f_\text{clk}}{2^N}.$$
- Resolution is $f_\text{clk}/2^N$. For 1 GHz and 32 bits that is 0.23 Hz.
- Usable output is up to about 40% of $f_\text{clk}$, with images at $f_\text{clk}\pm f_\text{out}$, so a reconstruction filter is needed.
- Spurs come from phase truncation and DAC nonlinearity.
- Phase-continuous frequency changes make it a clean offset source for an OPLL.

# References
A **GPSDO** disciplines an OCXO. The OCXO gives excellent short-term stability; GPS gives long-term accuracy and traceability. The crossover is typically 10 to 1000 s. Distribute 10 MHz to the comb lock, DDS, counters, and ideally the digitizer.

# Spectrum analyzer
The displayed noise floor scales as $10\log_{10}(\text{RBW})$. Going from 100 kHz to 1 kHz RBW lowers it by 20 dB, but a CW tone doesn't change. To read noise density in dBm/Hz, subtract $10\log(\text{RBW})$ and apply the detector and ENBW corrections, or use the noise marker. Narrow RBW means slow sweeps.
""")],
[
num('r1',r"0 dBm into 50 Ω corresponds to what rms voltage?",0.2236,'V',r"$V=\sqrt{PR}=\sqrt{10^{-3}\cdot50}$.",d=1),
num('r2',r"+20 dBm in watts?",0.1,'W',"10^(20/10) mW = 100 mW.",d=1),
num('r3',r"Thermal noise floor at 290 K in a 100 kHz RBW?",-124,'dBm',r"$-174+10\log_{10}(10^5)=-124$.",atol=0.5),
num('r4',r"VSWR for $|\Gamma|=0.2$?",1.5,'',r"$(1.2)/(0.8)$.",d=1),
num('r5',r"Return loss for $|\Gamma|=0.2$?",13.98,'dB',r"$-20\log_{10}0.2$."),
num('r6',r"Friis: stage 1 has $G=20$ dB, NF $=2$ dB; stage 2 has NF $=10$ dB. Total NF?",2.24,'dB',r"$F=1.585+(10-1)/100=1.675\Rightarrow 2.24\ \text{dB}$.",d=3),
mcq('r7',r"An ideal mixer with inputs at $f_\text{RF}$ and $f_\text{LO}$ produces…",[r"$f_\text{RF}-f_\text{LO}$ and $f_\text{RF}+f_\text{LO}$",r"Only $f_\text{RF}-f_\text{LO}$",r"$f_\text{RF}\cdot f_\text{LO}$",r"$2f_\text{RF}$ only"],0,"Product of cosines.",d=1),
num('r8',r"32-bit DDS, 1 GHz clock: tuning word for 25 MHz (nearest integer)?",107374182,'',r"$25\times10^6/10^9\times2^{32}=107{,}374{,}182.4$.",atol=1,d=2),
num('r9',r"Frequency resolution of a 32-bit DDS clocked at 1 GHz?",0.2328,'Hz',r"$10^9/2^{32}$."),
num('r10',r"Extra 1 m of coax (5 ns/m) on a 30 MHz signal adds how much phase?",54,'°',r"$360\times30\times10^6\times5\times10^{-9}$.",d=1),
mcq('r11',r"Why measure a ~2.8 W AOM driver through a 10 W-rated 20 dB attenuator rather than a 2 W part?",["The attenuator absorbs ~99% of the input power (~2.8 W), above a 2 W rating","20 dB pads only exist in 10 W versions","To improve the return loss","The spectrum analyzer needs 10 W"],0,"The pad dissipates nearly all the power."),
num('r12',r"Changing a spectrum analyzer's RBW from 100 kHz to 1 kHz changes the displayed noise floor by how many dB (enter a negative number for a decrease)?",-20,'dB',r"$10\log(10^3/10^5)$. A CW tone's level stays the same.",atol=0.5),
mcq('r13',r"Why combine an OCXO with GPS in a GPSDO?",["OCXO: low short-term noise; GPS: long-term accuracy/traceability","GPS has better short-term stability","The OCXO provides traceability","To double the frequency"],0,"Each covers the other's weakness across averaging time."),
oral('r-o1',r"Explain how a mixer works and how you'd use one as a phase detector.",
r"""A mixer is a nonlinear device (a diode ring) driven hard by the LO, so it acts as a switch that multiplies the RF by approximately $\pm1$ at the LO rate, which to first order is multiplication. $\cos a\cos b$ gives sum and difference frequencies. Filter the one you want. If RF and LO are at the same frequency, the low-pass output is $\propto\cos\Delta\phi$, a phase detector that is most sensitive near quadrature ($\Delta\phi=90°$) and ambiguous by sign, hence IQ. Practicalities: LO drive level, conversion loss, isolation and LO leakage, image frequencies, linearity (P1dB, IP3).""",
["Multiplication via switching diode ring","Sum & difference, filter","Same frequency → DC ∝ cos Δφ","Max sensitivity at quadrature; sign ambiguity → IQ","LO drive, conversion loss, image, isolation"],d=1),
oral('r-o2',r"Walk through the RF chain from photodiode to digitizer for your MZI. Where does noise enter, and how do you set levels?",
r"""PD (balanced) → TIA → filtering around 80 MHz → amplifier (low NF first, per Friis) → IQ demodulator, with its LO split from the AOM driver's source at the correct level, e.g. +7 dBm → low-pass filters → Rigol channels. Noise enters as optical shot noise and RIN (partly cancelled by balancing), TIA/thermal noise, amplifier NF, LO phase noise (common-mode with the AOM, so it mostly cancels), mixer conversion loss, and digitizer quantization. Set the gain so the signal sits well above the TIA and amp noise but below compression (P1dB) of the amps and mixer, and uses most of the ADC range without clipping. Match cable lengths in I/Q paths. Reference all clocks to 10 MHz.""",
["Balanced PD/TIA","Bandpass + low-NF amp first","IQ demod, LO from AOM source","LPF → digitizer","Noise sources ranked","Levels: above noise, below P1dB, fill ADC"],d=2),
]))
