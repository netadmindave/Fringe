from h import *
U=[]
# ============ 6. PHASE NOISE ============
U.append(unit('pn','Phase noise & frequency stability','〰️',
r"$S_\varphi$, $\mathcal L(f)$, $S_\nu$, jitter, multiplication, your Hilbert/Welch pipeline, Allan deviation, and linewidth.",
[lesson('pn-1','Phase noise and your measurement pipeline',10,r"""
# Definitions
$$v(t)=V_0[1+\alpha(t)]\cos\big(2\pi\nu_0t+\varphi(t)\big)$$
- $S_\varphi(f)$ is the one-sided PSD of $\varphi$, in rad²/Hz.
- $\mathcal L(f)\approx\tfrac12S_\varphi(f)$ (small angle), in **dBc/Hz**. So $S_\varphi[\text{dB}]=\mathcal L+3\ \text{dB}$.
- Frequency noise: $\delta\nu=\frac{1}{2\pi}\dot\varphi$, so
$$S_\nu(f)=f^2S_\varphi(f)\quad[\text{Hz}^2/\text{Hz}],\qquad S_y(f)=S_\nu(f)/\nu_0^2.$$
- **Integrated phase noise** $\sigma_\varphi^2=\int S_\varphi\,df$, and **rms jitter** $t_\text{rms}=\sigma_\varphi/(2\pi\nu_0)$.
- **Multiplying** a signal by $N$ multiplies $S_\varphi$ by $N^2$, i.e. $+20\log_{10}N$. Dividing by $N$ subtracts the same.

## Power-law noise types
| $S_\varphi\propto$ | Name |
|---|---|
| $f^0$ | white PM |
| $f^{-1}$ | flicker PM |
| $f^{-2}$ | white FM |
| $f^{-3}$ | flicker FM |
| $f^{-4}$ | random-walk FM |

# Your pipeline (digitized beat → $\mathcal L(f)$)
1. Digitize the beat. The sample rate must cover the carrier plus its noise bandwidth (or use known aliasing).
2. Band-pass around the carrier.
3. Make the **analytic signal** $z=x+i\,\mathcal H\{x\}$ with the Hilbert transform.
4. $\varphi(t)=\text{unwrap}(\arg z)$, then **remove the linear ramp** $2\pi f_ct$ (fit it, which also gives the exact carrier frequency).
5. **Welch** PSD of $\varphi$ with a window, using **one-sided** scaling → $S_\varphi$. Then $\mathcal L=S_\varphi/2$ and $S_\nu=f^2S_\varphi$.
6. Allan deviation from $x(t)=\varphi/(2\pi\nu_0)$.

**Pitfalls:** the digitizer clock (reference it to 10 MHz, or its error shows up as frequency offset and noise), ADC quantization and spurs, AM leaking in (normalize $|z|$ first), window ENBW and one/two-sided factors of 2, and unwrap errors when SNR is low.
"""),
lesson('pn-2','Allan deviation and linewidth',9,r"""
# Allan deviation
For averaged fractional frequency $\bar y_k$ over intervals $\tau$:
$$\sigma_y^2(\tau)=\tfrac12\big\langle(\bar y_{k+1}-\bar y_k)^2\big\rangle.$$
From phase or time data $x$: $\sigma_y^2(\tau)=\frac{1}{2\tau^2}\langle(x_{k+2}-2x_{k+1}+x_k)^2\rangle$.

**Why not the standard deviation?** For flicker and random-walk FM the ordinary variance **does not converge** as you take more data. The two-sample difference does.

| Slope of $\sigma_y(\tau)$ | Noise |
|---|---|
| $\tau^{-1}$ | white or flicker PM (use **modified** ADEV to separate them) |
| $\tau^{-1/2}$ | white FM |
| $\tau^{0}$ | flicker FM, the "flicker floor" |
| $\tau^{+1/2}$ | random-walk FM |
| $\tau^{+1}$ | linear drift |

A locked laser shows ADEV falling with $\tau$. A GPS-referenced system keeps improving at long $\tau$, while a free OCXO eventually rises from drift.

# Linewidth
- **White frequency noise** $S_\nu=h_0$ gives a **Lorentzian** with FWHM $\Delta\nu=\pi h_0$ (one-sided $S_\nu$).
- For flicker or $1/f$ frequency noise, "linewidth" depends on observation time. Use the **β-separation line** $S_\nu(f)=8\ln2\,f/\pi^2$: only noise above the line broadens the line, and noise below it only affects the wings.
- The beat of two independent lasers has the **sum** of their Lorentzian widths, because the noise powers add.
- The coherence length for a Lorentzian is $L_c\approx c/(\pi\Delta\nu)$.
""")],
[
num('p1',r"$\mathcal L(10\ \text{kHz})=-100$ dBc/Hz. What is $S_\varphi$ at 10 kHz in dB rad²/Hz?",-97,'dB',r"$S_\varphi=2\mathcal L\Rightarrow +3$ dB.",atol=0.2),
num('p2',r"A 10 MHz reference has $\mathcal L(1\ \text{kHz})=-140$ dBc/Hz. Ideally multiplied to 100 MHz, what is $\mathcal L(1\ \text{kHz})$?",-120,'dBc/Hz',r"$+20\log_{10}10=+20$ dB.",atol=0.5,d=1),
num('p3',r"At $f=1$ kHz, $S_\varphi=10^{-6}$ rad²/Hz. What is $S_\nu$?",1,'Hz²/Hz',r"$S_\nu=f^2S_\varphi=10^6\cdot10^{-6}$."),
mcq('p4',r"Which noise type gives Allan deviation $\propto\tau^{-1/2}$?",["White frequency noise","White phase noise","Flicker FM","Random-walk FM"],0,"White FM averages down like a random walk in phase."),
mcq('p5',r"Why use Allan deviation instead of the standard deviation of frequency?",["The standard variance doesn't converge for flicker and random-walk FM; ADEV does, and its slope identifies noise types","ADEV is always smaller","Std can't be computed on frequency data","ADEV removes drift automatically"],0,""),
num('p6',r"White frequency noise $h_0=1000$ Hz²/Hz. What is the Lorentzian FWHM?",3142,'Hz',r"$\Delta\nu=\pi h_0$."),
num('p7',r"$\sigma_\varphi=0.01$ rad integrated on a 100 MHz carrier. What is the rms timing jitter?",15.9,'ps',r"$\sigma_\varphi/(2\pi\nu_0)=0.01/(6.28\times10^8)=1.59\times10^{-11}$ s."),
mcq('p8',r"In your pipeline, the Hilbert transform is used to…",[r"Build the analytic signal so the instantaneous phase is $\arg z$","Low-pass filter the data","Remove the carrier frequency","Compute the PSD"],0,""),
mcq('p9',r"After $\varphi(t)=\arg z$, what must you do before taking the PSD?",[r"Unwrap and remove the linear $2\pi f_ct$ ramp (fit the carrier)",r"Square it",r"Take its derivative only",r"Nothing"],0,"Otherwise the ramp dominates the PSD as a huge $1/f^2$ leakage."),
tf('p10',r"A spectrum-analyzer trace of a beat note near the carrier shows only phase noise.",False,"It shows AM and PM sidebands together. Only a phase detector or IQ method separates them."),
num('p11',r"Two independent lasers each have a 10 kHz Lorentzian linewidth. What is the linewidth of their beat?",20,'kHz',"Lorentzian widths add.",d=1),
num('p12',r"Welch PSD with $f_s=1$ MSa/s and segments of $2^{16}$ samples. What is the bin spacing?",15.26,'Hz',r"$f_s/N=10^6/65536$."),
num('p13',r"A 1 kHz frequency deviation at 193.4 THz is what fractional frequency $y$?",5.17e-12,'',r"$10^3/1.934\times10^{14}$."),
mcq('p14',r"An Allan deviation plot flattens to $\tau^0$ at long times. That is…",["Flicker FM ('flicker floor')","White PM","Perfect locking","A cycle slip"],0,""),
oral('p-o1',r"Define phase noise and explain step by step how you measure it from your digitized beat note, including the pitfalls.",
r"""Phase noise is the PSD of the phase fluctuation $\varphi(t)$ of a carrier, $S_\varphi(f)$ in rad²/Hz. The usual quantity is $\mathcal L(f)\approx S_\varphi/2$ in dBc/Hz. I digitize the beat (clock referenced to 10 MHz), band-pass it, form the analytic signal with a Hilbert transform, take $\arg z$, unwrap, fit and remove $2\pi f_ct$, then compute a windowed, one-sided Welch PSD → $S_\varphi$, $\mathcal L$, and $S_\nu=f^2S_\varphi$. From $x=\varphi/2\pi\nu_0$ I get the ADEV. Pitfalls: digitizer clock error, AM-to-PM leakage (normalize the amplitude), quantization and spurs, window ENBW and one-sided scaling, unwrap errors at low SNR, aliasing, and the record length setting the lowest offset frequency.""",
["S_φ definition and units","ℒ = S_φ/2 dBc/Hz","Hilbert → analytic signal → unwrap","Remove carrier ramp","Welch, one-sided scaling, windows","S_ν = f²S_φ, ADEV","Pitfalls: clock, AM, unwrap, scaling"],
["How would you tell whether a spur comes from the laser or the digitizer?"],d=2),
oral('p-o2',r"Explain Allan deviation: what it is, why it's used, and how you'd interpret the slopes for your locked laser.",
r"""It's the two-sample variance of fractional frequency averaged over $\tau$: $\sigma_y^2=\frac12\langle(\bar y_{k+1}-\bar y_k)^2\rangle$. It converges for the divergent noises (flicker and random-walk FM) where the standard deviation doesn't, and its slope versus $\tau$ identifies the noise type: $\tau^{-1}$ PM, $\tau^{-1/2}$ white FM, flat flicker floor, $\tau^{+1/2}$ random walk, $\tau^{+1}$ drift. For a laser phase-locked to a GPS-referenced comb I expect $\tau^{-1}$ at short times (phase is held), approaching the comb/reference stability at long $\tau$. I'd use overlapping ADEV for better confidence and MDEV to separate white from flicker PM.""",
["Two-sample variance definition","Converges for flicker/RW noise","Slopes ↔ noise types","Locked laser ~τ⁻¹ to reference limit","Overlapping / modified ADEV"],d=2),
oral('p-o3',r"How are laser linewidth and phase noise related? Why does 'linewidth' become ill-defined for flicker noise?",
r"""The lineshape is the Fourier transform of the field autocorrelation, which depends on $S_\nu$. Pure white frequency noise $h_0$ gives a Lorentzian of FWHM $\pi h_0$. For $1/f$ frequency noise the phase variance grows faster with time, so the apparent width depends on the measurement or observation time. There's no single number. The β-separation line $8\ln2 f/\pi^2$ gives an engineering estimate: integrate $S_\nu$ above the line. For a phase-locked laser most power is in a coherent carrier, $e^{-\sigma_\varphi^2}$, plus a noise pedestal.""",
["Lineshape = FT of autocorrelation","White FM → Lorentzian, Δν = πh₀","Flicker → observation-time dependent","β-separation line","Locked: coherent carrier + pedestal"],d=3),
]))

# ============ 7. IQ ============
U.append(unit('iq','IQ demodulation','🧭',
r"Getting phase from a carrier: I and Q, atan2, unwrapping, analog vs digital IQ, imbalance ellipses, and the Heydemann correction.",
[lesson('iq-1','I, Q, and phase',8,r"""
# The math
Signal $s(t)=A\cos(\omega_ct+\varphi(t))$. Multiply by the LO in two phases and low-pass:
$$I=\text{LPF}\{s\cdot2\cos\omega_\text{LO}t\}=A\cos(\Delta\omega t+\varphi),$$
$$Q=\text{LPF}\{-s\cdot2\sin\omega_\text{LO}t\}=A\sin(\Delta\omega t+\varphi).$$
With $\omega_\text{LO}=\omega_c$:
$$\boxed{\varphi=\text{atan2}(Q,I)},\qquad A=\sqrt{I^2+Q^2}.$$
- **atan2**, not atan: you need all four quadrants.
- **Unwrap**: the phase change between samples must stay below $\pi$, so $f_s>|\dot\varphi|_\text{max}/\pi$.
- Phase to path: $\delta\text{OPL}=\lambda\,\delta\varphi/2\pi$ in a single-pass MZI. A Michelson (double pass) gives $\lambda/4\pi$.

## Analog vs digital
**Analog:** power splitter, 90° hybrid on the LO, two mixers, two LPFs, then a slow ADC (your IQ chain plus the Rigol). **Digital:** sample the 80 MHz IF directly (or alias it) and do the multiply and filter in software. That gives perfect quadrature, but it needs a fast, clean ADC.

## Choice of LO
Derive the LO from the **same RF source that drives the AOM**. Then the AOM's RF phase noise appears in both the signal and the LO and cancels. What remains is the **optical** phase difference between the arms.

[[widget:iq]]
"""),
lesson('iq-2','Imperfections and the Heydemann correction',8,r"""
# Real IQ outputs
$$I=a\cos\varphi+p,\qquad Q=b\sin(\varphi+\delta)+q$$
As $\varphi$ sweeps, $(I,Q)$ traces an **ellipse** instead of a centered circle. Using atan2 then gives a **periodic nonlinearity** (cyclic error):

| Imperfection | Error period | Peak size (small) |
|---|---|---|
| offset $p,q$ | once per fringe ($2\pi$) | $\approx p/a$ rad |
| gain ratio $b/a=g$ | twice per fringe | $(g-1)/2$ rad |
| quadrature $\delta$ | twice per fringe | $\delta/2$ rad (plus a constant $\delta/2$ bias) |

## Heydemann correction
Fit a general conic $AI^2+BIQ+CQ^2+DI+EQ=1$ to data that cover the **whole ellipse**. Recover $p,q,a,b,\delta$ and map each point back onto a circle. You need the phase to sweep at least $2\pi$ during the fit. Your cooldown sweeps many radians, and a laser frequency scan works too. Refit if the conditions drift (amplitude, temperature of the electronics).

## Other error sources
- I/Q path delay or skew (cable lengths): at 80 MHz, 1 ns is about 29° of LO phase.
- ADC: 8-bit digitizers limit phase resolution unless you average. Clipping is very bad.
- **Leakage**: in heterodyne interferometers, frequency or polarization mixing (reference light leaking into the measurement arm) causes cyclic errors that no Heydemann fit of the electronics can fully separate.
""")],
[
mcq('i1',r"Why compute phase with atan2(Q, I) rather than atan(Q/I)?",["atan2 resolves all four quadrants (−π to π)","atan2 is faster","atan is undefined for Q < 0","They give identical results"],0,"",d=1),
num('i2',r"$I=0.3$, $Q=-0.3$. What is the phase in radians?",-0.7854,'rad',r"$\text{atan2}(-0.3,0.3)=-\pi/4$.",atol=0.01,d=1),
mcq('i3',r"A DC offset on I produces a phase error that repeats…",["Once per fringe (period 2π)","Twice per fringe (period π)","Never (it's constant)","Four times per fringe"],0,"The circle's center is displaced."),
mcq('i4',r"Gain imbalance and quadrature error produce phase errors that repeat…",["Twice per fringe (period π)","Once per fringe","Only at φ = 0","Randomly"],0,"Ellipticity is symmetric under φ → φ + π."),
num('i5',r"Phase noise of 1 mrad in a single-pass MZI at 1550 nm equals how much optical path?",0.247,'nm',r"$\lambda\delta\varphi/2\pi=1550\times10^{-3}/6.283$."),
tf('i6',r"Correct phase unwrapping needs samples close enough that the true phase changes by less than π between samples.",True,""),
num('i7',r"The phase changes at up to 1000 rad/s. What is the minimum sample rate for reliable unwrapping?",318,'Sa/s',r"$f_s>1000/\pi$.",tol=0.03),
mcq('i8',r"Why use the AOM driver's own RF source as the IQ LO?",["Driver phase noise is common to signal and LO and cancels","It has a higher frequency","It avoids needing a 90° hybrid","It increases optical power"],0,""),
mcq('i9',r"A Heydemann ellipse fit requires…",["Data whose phase covers the full ellipse (≥2π sweep)","A single point","Perfect quadrature","A homodyne setup"],0,""),
num('i10',r"Quadrature error δ = 1°. What is the amplitude of the periodic (2nd-harmonic) phase error?",8.73,'mrad',r"Error $\approx\delta\cos^2\varphi=\tfrac{\delta}{2}(1+\cos2\varphi)$, so the amplitude is $\delta/2=0.5°$.",tol=0.03,d=3),
num('i11',r"Q-channel gain 2% higher than I ($g=1.02$). What is the amplitude of the periodic phase error?",10,'mrad',r"$(g-1)/2=0.01$ rad.",tol=0.05,d=3),
mcq('i12',r"Main advantage of heterodyne (80 MHz carrier) over homodyne (DC) detection:",["Signal away from DC drift and 1/f noise; intensity changes aren't mistaken for phase; direction is unambiguous","Better quantum efficiency","No need for a laser lock","No need for IQ demodulation"],0,""),
oral('i-o1',r"Explain IQ demodulation and how you get optical phase from your 80 MHz MZI signal.",
r"""The balanced detector gives a signal at 80 MHz (from the sample-arm AOM) whose phase is the optical phase difference plus the AOM's RF phase. I mix it with the LO (derived from the AOM driver source) in two mixers, one through a 90° hybrid, and low-pass. That gives $I=A\cos\varphi$, $Q=A\sin\varphi$. Then $\varphi=\text{atan2}(Q,I)$, unwrapped, and $A$ comes for free. With the LO from the same source, the RF phase cancels and $\varphi$ is the optical arm phase. Convert to path with $\lambda\varphi/2\pi$, or to index through $\varphi=2\pi\nu(n-1)L/c$.""",
["80 MHz beat from AOM","Mix with LO in-phase and quadrature, LPF","φ = atan2(Q, I), unwrap; amplitude","Same-source LO cancels RF phase","Convert φ to OPL / index"],d=1),
oral('i-o2',r"Your IQ ellipse isn't a circle. What causes that, what error does it produce in dn/dT, and how do you correct it?",
r"""Offsets, gain mismatch, and quadrature error between the I and Q paths (mixers, hybrid, filters, cables, ADC channels) give $I=a\cos\varphi+p$, $Q=b\sin(\varphi+\delta)+q$. atan2 then has a periodic error: first harmonic from offsets, second harmonic from gain and quadrature errors. During cooldown $\varphi(T)$ sweeps many radians, so this error appears as a ripple on $\varphi(T)$ and on its derivative. It would corrupt dn/dT locally and add apparent structure. I fit an ellipse (Heydemann) to the full sweep, correct each point, and verify by checking that the corrected radius is constant. Optical leakage cyclic errors need separate checks (e.g. block the arms).""",
["Ellipse from offset, gain, quadrature","1st/2nd-harmonic periodic phase error","Ripple on φ(T) → error in dφ/dT","Heydemann fit over full sweep","Check constant radius; optical leakage separate"],d=3),
oral('i-o3',r"Why heterodyne rather than homodyne detection in the cryostat interferometer?",
r"""Homodyne puts the signal at DC. There, 1/f noise, electronic offsets and drift, and laser intensity changes all look like phase changes, sensitivity varies with fringe position (zero at extrema), and the sign of the phase change is ambiguous. Heterodyne with the 80 MHz AOM puts the phase on a carrier: amplitude and phase are separable, sensitivity is uniform, direction is unambiguous, and the low-frequency electronic noise is avoided. The costs are an AOM in the arm (beam size limit, RF heating, possible leakage cyclic errors) and the IQ electronics.""",
["Homodyne: DC drift, 1/f, intensity ↔ phase confusion","Sensitivity zero at fringe extrema; sign ambiguity","Heterodyne: carrier, uniform sensitivity, direction","Costs: AOM in arm, leakage, electronics"],d=2),
]))

# ============ 8. MZI ============
U.append(unit('mzi','Mach–Zehnder interferometry','🔀',
r"Outputs and visibility, balanced detection, heterodyne MZIs, frequency-to-phase conversion, and the systematics that fake a signal.",
[lesson('mzi-1','The interferometer',8,r"""
# Two outputs, complementary
With arm powers $P_1,P_2$ and phase difference $\Delta\varphi$:
$$I_\pm=\tfrac12\Big[(P_1+P_2)\pm2\sqrt{P_1P_2}\,\gamma\cos\Delta\varphi\Big]$$
The outputs are **180° apart**. Energy conservation (unitarity of the beamsplitter) requires $I_++I_-=P_1+P_2$.

## Visibility
$$V=\frac{I_\text{max}-I_\text{min}}{I_\text{max}+I_\text{min}}=\frac{2\sqrt{P_1P_2}}{P_1+P_2}\cdot\gamma$$
The factor $\gamma$ is reduced by **polarization mismatch**, **spatial mode overlap** (alignment, wavefront), and **coherence** (OPD compared with $L_c\approx c/\pi\Delta\nu$). With a locked laser the coherence length is km-scale, so that term is irrelevant here.

## Phase
$$\Delta\varphi=\frac{2\pi\nu}{c}\Delta\text{OPL}$$

## Balanced detection (your two PDs, about 180° apart)
$$I_+-I_-=2\sqrt{P_1P_2}\,\gamma\cos\Delta\varphi$$
- Twice the signal.
- **Common-mode intensity noise on the DC terms cancels** (laser RIN, slow power drift). The CMRR depends on matching the detectors and the split.
- Laser *frequency* noise is not cancelled, because it is a real phase change.

## Heterodyne MZI
An AOM in the sample arm makes $\Delta\varphi(t)=2\pi f_\text{AOM}t+\varphi_\text{opt}$, giving an 80 MHz beat that you IQ-demodulate.

[[widget:mzi]]
"""),
lesson('mzi-2','Sensitivity and systematics',9,r"""
# Laser frequency noise becomes phase
With an arm imbalance $\Delta\text{OPL}$ (delay $\tau=\Delta\text{OPL}/c$):
$$\delta\varphi=2\pi\tau\,\delta\nu.$$
With your fused-silica sample in vacuum, $\Delta\text{OPL}=(n-1)L\approx0.444\times10\ \text{mm}=4.44$ mm, so $\tau\approx14.8$ ps. A 1 MHz laser jump gives $9.3\times10^{-5}$ rad. More usefully:
$$\frac{\delta n}{n-1}=-\frac{\delta\nu}{\nu}\quad\text{(at fixed measured phase)}$$
so a 300 MHz drift mimics $\delta n\approx7\times10^{-7}$. That is about 0.07 K of dn/dT signal for fused silica. **That's why the laser is locked.**

# Phase per kelvin (order of magnitude)
For 10 mm of fused silica, $d(\text{OPL})/dT\approx L(dn/dT)\sim10^{-7}$ m/K, so $d\varphi/dT\approx0.4$ rad/K at room temperature. A 300 K → 77 K run is many fringes, so **phase must be tracked continuously** (unwrapped) through the whole run.

# Systematics that can fake dn/dT
- **Arm path changes** from thermal contraction of mounts and baseplate inside the cryostat. Mitigate with a common baseplate, a symmetric design, and a reference run with **no sample** (or the sample moved out with the stage).
- **Fiber sections not common to both arms.** Only the light between the split and the recombination matters.
- **Etalon / ghost reflections** from the uncoated sample: $R=((n-1)/(n+1))^2\approx3.3\%$ per face. The double-bounce ghost has field ratio $\approx R$, giving cyclic errors up to about 0.03 rad. Use a slight tilt (the cost is second order in angle) or account for it.
- **Polarization changes** with temperature reduce visibility and can couple to phase.
- **Heterodyne leakage** (the AOM's 0th-order light or frequency mixing) causes periodic nonlinearity.
- **Sample tilt** changes path by $\approx L(n-1)\theta^2/2n$, which is about 1.5 nm at 1 mrad for 10 mm.
- **Temperature gradients and lag**: the sample isn't at the sensor temperature during a ramp. Check by ramping in both directions.
""")],
[
num('m1',r"Arm powers with $P_2/P_1=0.25$ (perfect coherence and polarization). What is the visibility?",0.8,'',r"$2\sqrt{0.25}/1.25=0.8$.",d=1),
mcq('m2',r"Why are the two MZI outputs 180° out of phase?",["Energy conservation / beamsplitter unitarity: the outputs must sum to the input","Because one detector is inverted","Because of the AOM","Because of the Gouy phase"],0,""),
mcq('m3',r"Balanced detection of the two outputs…",["Doubles the interference signal and cancels common-mode intensity noise on the DC terms","Removes laser frequency noise","Doubles the visibility","Makes the interferometer insensitive to arm length"],0,""),
num('m4',r"Arm imbalance 4.44 mm (sample $(n-1)L$). The laser frequency jumps by 1 MHz. What is the phase change?",9.31e-5,'rad',r"$2\pi(4.44\times10^{-3}/c)(10^6)$.",tol=0.03,d=2),
num('m5',r"If the unlocked laser drifts 300 MHz at 193.4 THz, what index error $\delta n$ does it mimic for fused silica ($n-1=0.444$)?",6.89e-7,'',r"$\delta n=(n-1)\delta\nu/\nu$.",tol=0.03,d=3),
num('m6',r"Coherence length of a 100 kHz Lorentzian laser?",954,'m',r"$c/(\pi\Delta\nu)$.",tol=0.03),
tf('m7',r"Balanced detection removes laser frequency noise from an unequal-arm MZI.",False,"Frequency noise is real differential phase, so it isn't common mode."),
mcq('m8',r"Which reduces MZI visibility?",["All of these","Unequal arm powers","Polarization mismatch between arms","Poor spatial overlap"],0,"",d=1),
num('m9',r"Normal-incidence Fresnel reflectance of an uncoated fused-silica face ($n=1.444$)?",0.033,'',r"$((0.444)/(2.444))^2$.",tol=0.03),
num('m10',r"For 10 mm of fused silica with $d(\text{OPL})/dT\approx1.0\times10^{-7}$ m/K, how many radians of phase per kelvin at 1550 nm?",0.405,'rad/K',r"$2\pi\times10^{-7}/1.55\times10^{-6}$.",tol=0.03),
num('m11',r"Extra optical path from tilting a 10 mm sample ($n=1.444$) by 1 mrad?",1.54,'nm',r"$\approx L(n-1)\theta^2/2n$.",tol=0.04,d=3),
mcq('m12',r"Best way to separate a real sample signal from interferometer-arm drift during cooldown:",["A reference run with the sample out of the beam (stage) under the same thermal cycle","Higher laser power","Faster cooling","A wider bandpass filter"],0,""),
oral('m-o1',r"Derive the MZI output and explain balanced detection. What does the 180° relationship between the outputs buy you?",
r"""Each output is the coherent sum of the two arms with relative phase $\Delta\varphi$. The beamsplitter's unitarity makes the two outputs complementary: $I_\pm=\frac12[P_1+P_2\pm2\sqrt{P_1P_2}\gamma\cos\Delta\varphi]$. Subtracting cancels the DC terms and with them common-mode intensity noise (RIN, power drift), and doubles the interference term. The result is independent of total power to first order, and the CMRR depends on detector matching. It doesn't remove frequency noise or real path changes.""",
["Coherent sum, relative phase","Unitarity → complementary outputs","I± formula with visibility","Subtract: double signal, cancel RIN/DC","Doesn't cancel frequency noise; CMRR matching"],d=1),
oral('m-o2',r"Why must the laser frequency be stabilized for this interferometer if the arms are nominally equal? Quantify with your sample.",
r"""The arms are not equal in optical path: the sample adds $(n-1)L\approx4.4$ mm. Phase is $2\pi\nu\Delta\text{OPL}/c$, so $\delta\varphi=2\pi\tau\delta\nu$ with $\tau\approx15$ ps. Equivalently $\delta n/(n-1)=\delta\nu/\nu$. The HP 8168 drifts 200 to 300 MHz, which mimics $\delta n\sim7\times10^{-7}$, comparable to dn/dT over about 0.1 K. Locking to the comb fixes $\nu$ to GPS accuracy, and also gives a calibrated, known frequency for the wavelength-scanning absolute measurements.""",
["Sample makes OPL unequal: (n−1)L","δφ = 2πτδν, τ ≈ 15 ps","δn/(n−1) = δν/ν","300 MHz drift ≈ 7×10⁻⁷ in n","Locking also enables calibrated frequency scans"],d=2),
oral('m-o3',r"What systematic errors could produce a fake dn/dT signal in your cryostat MZI?",
r"""(1) Thermal contraction of mounts and baseplate changing arm lengths differently. Use a no-sample reference run and a symmetric design. (2) Non-common fiber paths. (3) Etalon or ghost reflections from the uncoated faces (R ≈ 3.3%), giving cyclic errors that change as $\varphi$ sweeps. (4) Polarization and visibility changes. (5) AOM leakage cyclic errors and IQ imbalance (Heydemann). (6) Laser frequency drift if unlocked. (7) Sample tilt or motion as the mount contracts. (8) Thermometry: the sensor isn't the sample, lag during ramps, calibration at 77 K. (9) Thermal expansion correction: need α(T). Each has a test: reference runs, both ramp directions, tilt scans, comparing with literature at 300 K.""",
["Mount/arm contraction → reference run","Fiber non-common paths","Etalons/ghosts from uncoated faces","Polarization/visibility","IQ and AOM leakage cyclic errors","Thermometry, lag, gradients","α(T) correction","Tests for each"],
["Which of these do you expect to dominate, and why?"],d=3),
]))

# ============ 9. PHOTODETECTORS ============
U.append(unit('pd','Photodetectors & detection noise','🔦',
r"InGaAs PDs, responsivity, bandwidth, TIAs, shot and thermal noise, NEP, balanced detectors, and the heterodyne shot-noise limit.",
[lesson('pd-1','Photodiodes',7,r"""
# Responsivity
Each absorbed photon (energy $h\nu$) gives an electron with probability $\eta$:
$$\mathcal R=\frac{\eta q}{h\nu}=\eta\frac{\lambda[\mu\text{m}]}{1.24}\ \text{A/W}.$$
At 1550 nm with $\eta\approx0.8$, $\mathcal R\approx1.0$ A/W. A photon has energy 0.80 eV.

**InGaAs** (bandgap about 0.75 eV, cutoff about 1.7 µm) is the 1550 nm workhorse. **Silicon**'s 1.12 eV gap cuts off near 1.1 µm, so it is blind at 1550.

# Speed
- RC limit: $f_{3\text{dB}}=1/(2\pi RC)$. 1 pF into 50 Ω gives 3.2 GHz.
- Carrier transit time across the depletion region.
- **Transimpedance amplifier** (TIA): $V=i R_f$. Higher gain means less bandwidth (gain-bandwidth trade-off) but lower relative noise.
- Free-space detectors (yours, after the recombining BS) trade active area (easy alignment) against capacitance (speed).

# Linearity
Saturation and space-charge effects at high photocurrent compress and distort the signal and can convert AM to PM. Keep the DC photocurrent in the linear range, which is another reason to filter the comb.

# The PD as a mixer
It responds to $|E|^2$, so it is a square-law mixer of every optical frequency pair. See the beat-note unit.
"""),
lesson('pd-2','Noise',8,r"""
# Noise currents (one-sided, per √Hz)
- **Shot noise:** $i_n=\sqrt{2qI}$. At 1 mA this is 17.9 pA/√Hz.
- **Thermal (Johnson):** $i_n=\sqrt{4kT/R}$. For 50 Ω at 300 K this is 18.2 pA/√Hz.
- Shot noise equals 50 Ω thermal noise at $I=2kT/(qR)\approx1$ mA.
- **TIA input noise** (current and voltage noise times source capacitance) usually dominates at low light.
- **RIN**: laser intensity noise, which grows as $I^2$. Balanced detection cancels it.
- **Dark current** adds its own shot noise.

# NEP
$$\text{NEP}=\frac{i_n}{\mathcal R}\quad[\text{W}/\sqrt{\text{Hz}}]$$
This is the optical power that gives SNR = 1 in a 1 Hz bandwidth.

# Heterodyne signal and SNR
Beat current amplitude $2\mathcal R\sqrt{P_\text{LO}P_s}$. With a strong LO, the LO's shot noise dominates every other noise, and
$$\text{SNR}=\frac{\eta P_s}{h\nu B}.$$
Raising the LO further doesn't help once you're shot-noise limited.

# Balanced detectors
Two matched PDs subtract before amplification. The **CMRR** (often 25 to 30 dB or more) sets how much common intensity noise is rejected. Shot noise from both diodes **adds**; it does not cancel.

> **Check which noise dominates:** block the light and you see the electronic floor. Unblock with no interference (one arm blocked): if the floor rises by the shot-noise amount predicted from the DC photocurrent, you're shot-noise limited.
""")],
[
num('d1',r"Responsivity at 1550 nm for quantum efficiency 0.8?",1.0,'A/W',r"$0.8\times1.55/1.24$.",tol=0.02,d=1),
num('d2',r"Photon energy at 1550 nm?",0.80,'eV',r"$1.24/1.55$.",tol=0.02,d=1),
num('d3',r"Shot-noise current density for 1 mA DC photocurrent?",17.9,'pA/√Hz',r"$\sqrt{2\cdot1.6\times10^{-19}\cdot10^{-3}}$.",tol=0.03),
num('d4',r"Johnson noise current density of 50 Ω at 300 K?",18.2,'pA/√Hz',r"$\sqrt{4kT/R}$.",tol=0.03),
num('d5',r"Photocurrent at which shot noise equals 50 Ω thermal noise (300 K)?",1.03,'mA',r"$I=2kT/(qR)=2(0.02585)/50$.",tol=0.03,d=3),
num('d6',r"RC bandwidth for 1 pF into 50 Ω?",3.18,'GHz',r"$1/(2\pi RC)$."),
num('d7',r"$\mathcal R=1$ A/W, $P_1=1$ mW, $P_2=10$ µW, perfect overlap. Beat current amplitude?",200,'µA',r"$2\mathcal R\sqrt{P_1P_2}=2\sqrt{10^{-8}}$ A.",tol=0.02),
mcq('d8',r"Why InGaAs rather than Si for 1550 nm?",["Si's bandgap (1.12 eV) is too large to absorb 0.8 eV photons; InGaAs absorbs to ~1.7 µm","Si is too fast","InGaAs has lower capacitance always","Si can't be fiber-coupled"],0,"",d=1),
mcq('d9',r"Heterodyne detection reaches the shot-noise limit when…",["The LO is strong enough that its shot noise dominates thermal/TIA noise","The signal is stronger than the LO","The PD is cooled","The beat frequency is zero"],0,""),
tf('d10',r"In the shot-noise limit, noise current grows as the square root of the photocurrent.",True,r"$i_n=\sqrt{2qIB}$."),
num('d11',r"A detector has 10 pA/√Hz noise and $\mathcal R=1$ A/W. What is its NEP?",10,'pW/√Hz',"NEP = i_n/R.",d=1),
mcq('d12',r"In a balanced detector, shot noise from the two photodiodes…",["Adds (it is uncorrelated), while classical common-mode intensity noise cancels","Cancels like RIN","Disappears at high power","Doubles the signal"],0,"",d=2),
oral('d-o1',r"What noise sources are in your detection chain, which dominates, and how would you check?",
r"""Optical: laser RIN (common-mode, cancelled by balancing up to the CMRR), comb-light shot noise, and shot noise of the photocurrents. Electrical: TIA input noise, Johnson noise, amplifier NF, mixer loss, LO phase noise (cancels against the AOM source), and ADC quantization. Test: dark (electronics floor) → one arm only (shot plus RIN, compared with $\sqrt{2qI}$ from the measured DC) → both arms with fringes (signal). If the noise with light exceeds the dark floor by the predicted shot noise, I'm shot-noise limited. If it's higher than that, RIN or imbalance dominates. For a phase measurement, compare the resulting phase noise with $\sqrt{2h\nu B/\eta P}$.""",
["RIN vs balancing/CMRR","Shot noise √(2qI)","TIA/thermal floor","ADC quantization","Dark / one-arm / both-arm test","Compare to predicted shot level"],d=2),
oral('d-o2',r"Explain responsivity and quantum efficiency, and how a photodiode acts as a mixer.",
r"""Quantum efficiency is the probability that a photon creates a collected electron-hole pair. Responsivity is current per watt, $\eta q/h\nu$, about 1 A/W at 1550 nm in InGaAs. The photocurrent follows optical intensity, the square of the total field, so two fields produce a cross term at their difference frequency. The PD is a square-law mixer whose output bandwidth limits which difference frequencies survive.""",
["η = electrons per photon","R = ηq/hν ≈ 1 A/W","Current ∝ |E₁+E₂|²","Cross term at Δν: mixer","Bandwidth selects products"],d=1),
]))

# ============ 10. INDEX & dn/dT ============
U.append(unit('index','Refractive index & dn/dT','🧊',
r"The heart of your dissertation: what n and dn/dT are physically, how the interferometer measures them, group vs phase index, absolute n, and length.",
[lesson('idx-1','Index, dispersion, and why n changes with T',10,r"""
# Phase index and group index
$n=c/v_\phi$ sets phase accumulation, $\varphi=2\pi\nu nL/c$. Pulses and frequency scans see the **group index**:
$$n_g=n-\lambda\frac{dn}{d\lambda}=n+\nu\frac{dn}{d\nu}.$$
Fused silica at 1550 nm: $n\approx1.444$, $n_g\approx1.463$.

**Sellmeier:** $n^2=1+\sum_i\frac{B_i\lambda^2}{\lambda^2-C_i}$. These are Lorentz oscillators (UV electronic resonances and IR lattice resonances) summed. Kramers–Kronig ties $n(\lambda)$ to absorption.

# Microscopic picture
**Lorentz–Lorenz (Clausius–Mossotti):**
$$\frac{n^2-1}{n^2+2}=\frac{N\alpha_p}{3\varepsilon_0}.$$
Two effects compete when $T$ rises:
1. **Density falls** (thermal expansion), so $N$ falls and $n$ falls.
2. **Polarizability rises** (the UV bandgap red-shifts and lattice anharmonicity), so $\alpha_p$ rises and $n$ rises.

Differentiating gives the Prod'homme form:
$$\frac{dn}{dT}=\frac{(n^2-1)(n^2+2)}{6n}\,(\phi-\gamma),\qquad\gamma=3\alpha_L,\ \ \phi=\frac{1}{\alpha_p}\frac{d\alpha_p}{dT}.$$
**Fused silica** has a tiny expansion coefficient ($\alpha_L\sim0.5\times10^{-6}$/K at room temperature), so the polarizability term wins. Its dn/dT is **positive**, about $10^{-5}$/K at room temperature in the near IR, and it gets smaller as you cool. Many crystals and other glasses differ in sign and size.

# Why it matters (the "so what")
Cryogenic infrared instruments (cameras, spectrographs, like those built in astronomical instrumentation groups) are cooled to suppress thermal background. Their lenses are designed with index data that are often measured only at room temperature or are sparse at cryogenic T. Errors of $10^{-4}$ in $n$ shift focus and degrade image quality. Accurate $n(T)$ and $dn/dT$ at 1550 nm (and beyond) feed directly into optical design.
"""),
lesson('idx-2','Measuring n(T) with your interferometer',12,r"""
# Phase and dn/dT
With the sample in one arm, in vacuum, compared with the same path without it:
$$\varphi=\frac{2\pi\nu}{c}(n-1)L.$$
Differentiate with respect to temperature (L also changes, $dL/dT=\alpha L$):
$$\frac{d\varphi}{dT}=\frac{2\pi\nu}{c}L\Big[\frac{dn}{dT}+(n-1)\alpha\Big]$$
$$\boxed{\frac{dn}{dT}=\frac{\lambda}{2\pi L}\frac{d\varphi}{dT}-(n-1)\alpha}$$
- For fused silica $(n-1)\alpha\approx0.2\times10^{-6}$/K, a few-percent correction at 300 K. It becomes relatively larger at low T as dn/dT shrinks, and $\alpha(T)$ is itself small and changes sign at cryogenic temperatures, so take it from literature or measure it.
- $L$ enters only as a **scale factor**. A 1 µm micrometer error on 10 mm is $10^{-4}$ relative, which is negligible for dn/dT.
- The phase must be **tracked continuously** from 300 K to 77 K (many fringes).

# Absolute n: the fringe-order problem
The phase is known only mod $2\pi$: $(n-1)L=(N+\epsilon)\lambda$. To get $N$ you need $(n-1)L$ to better than $\lambda/2\approx0.78$ µm, which with L from a micrometer (about ±1 µm) is borderline.

**Frequency scanning (your method 3, comb-referenced)** gives
$$\frac{d\varphi}{d\nu}=\frac{2\pi}{c}(n_g-1)L$$
which is the **group** index, not the phase index. Then convert using dispersion (Sellmeier), or use **excess fractions** at several known (comb-referenced) frequencies to pin $N$.

# Independent length, same laser, same spot
An uncoated parallel sample is a weak **Fabry–Pérot etalon** ($R\approx3.3\%$). Scanning the laser frequency through its fringes gives
$$\text{FSR}=\frac{c}{2n_gL}\ \Rightarrow\ n_gL.$$
The MZI scan gives $(n_g-1)L$. **Subtract:** $n_gL-(n_g-1)L=L$. That is a length measurement with the same laser, at the same point, traceable through the comb.

# Other methods (know the comparison)
- **Minimum-deviation prism refractometry**, e.g. NASA Goddard's **CHARMS** for cryogenic absolute index: $n=\sin\frac{A+\delta}{2}/\sin\frac{A}{2}$. It gives the absolute index directly at high accuracy, but needs a prism-shaped sample, a large cryostat with windows, and angle metrology.
- Interferometric methods (yours, Fizeau, Michelson) give outstanding **relative** precision (dn/dT), and the absolute index takes extra work.
""")],
[
num('x1',r"Fused silica at 1.55 µm: $n=1.444$, $dn/d\lambda=-0.0119\ \mu\text{m}^{-1}$. What is $n_g$?",1.4624,'',r"$n_g=n-\lambda\,dn/d\lambda=1.444+1.55(0.0119)$.",atol=0.0005,d=2),
mcq('x2',r"Scanning the laser frequency and measuring $d\varphi/d\nu$ of the sample-arm phase gives…",[r"$(n_g-1)L$: the **group** index",r"$(n-1)L$: the phase index",r"$nL$",r"$dn/dT$"],0,r"$\varphi=2\pi\nu(n-1)L/c\Rightarrow d\varphi/d\nu=2\pi(n+\nu\,dn/d\nu-1)L/c$.",d=3),
num('x3',r"$L=10$ mm, $\lambda=1550$ nm, measured $d\varphi/dT=0.40$ rad/K, $n-1=0.444$, $\alpha=0.5\times10^{-6}$/K. What is dn/dT?",9.65e-6,'K⁻¹',r"$\lambda/(2\pi L)\cdot0.40-0.444\cdot0.5\times10^{-6}=9.87\times10^{-6}-0.22\times10^{-6}$.",tol=0.01,d=3),
mcq('x4',r"Physically, two competing effects set dn/dT. Which pair?",["Density decrease from thermal expansion (lowers n) vs polarizability increase as the band gap shifts (raises n)","Fresnel loss vs absorption","Group vs phase velocity","Photoelastic vs electro-optic effect"],0,"See Lorentz–Lorenz / Prod'homme."),
num('x5',r"Etalon FSR of a 10 mm parallel fused-silica plate ($n_g=1.4626$)?",10.25,'GHz',r"$c/(2n_gL)$.",tol=0.01),
num('x6',r"The etalon scan gives $n_gL=14.6262$ mm and the MZI scan gives $(n_g-1)L=4.6258$ mm. What is L?",10.0004,'mm',"Subtract.",atol=0.00005,d=2),
tf('x7',r"For fused silica near room temperature, the $(n-1)\alpha$ expansion term is a small correction compared with dn/dT.",True,r"$\sim0.2\times10^{-6}$ vs $\sim10^{-5}$ K⁻¹."),
mcq('x8',r"Why does measuring the *absolute* index need more than tracking phase?",["Phase is only known modulo 2π; you must find the integer fringe order","The laser isn't stable enough","dn/dT is undefined at 300 K","The comb can't measure absolute frequency"],0,""),
num('x9',r"Absolute (n−1)L measurement: L uncertain by 1 µm out of 10 mm. Resulting δn for fused silica?",4.44e-5,'',r"$\delta n=(n-1)\delta L/L$.",tol=0.03),
mcq('x10',r"The Lorentz–Lorenz relation links…",["Macroscopic index to number density × molecular polarizability","Index to absorption via causality","Group index to phase index","Index to temperature directly"],0,"Kramers–Kronig is the causality one."),
mcq('x11',r"Why are cryogenic index data needed for IR astronomy instruments?",["Instruments are cooled to cut thermal background; lens designs need n at operating T, and room-T data give focus/aberration errors","Cooling improves the comb","Indices don't change with T","To reduce Fresnel losses"],0,"",d=1),
mcq('x12',r"Advantage of minimum-deviation (CHARMS-style) over interferometric index measurement:",["Directly yields absolute n without a fringe-order ambiguity","Better relative precision for dn/dT","No prism needed","Works without windows"],0,"Interferometry wins on relative precision; prisms on directness of absolute n."),
oral('x-o1',r"Derive the relationship between measured phase and dn/dT for your experiment, including thermal expansion.",
r"""With the sample in vacuum in one arm, $\varphi=2\pi\nu(n-1)L/c$ (relative to no sample). At fixed, locked $\nu$, both $n$ and $L$ depend on T: $d\varphi/dT=(2\pi\nu/c)[L\,dn/dT+(n-1)dL/dT]$, with $dL/dT=\alpha L$. So $dn/dT=\frac{\lambda}{2\pi L}\frac{d\varphi}{dT}-(n-1)\alpha$. L is a scale factor (micrometer, or the etalon+MZI method). The α correction is a few percent for fused silica at 300 K. Phase is unwrapped continuously through the cooldown, and the interferometer's own drift is removed with a no-sample reference.""",
["φ = 2πν(n−1)L/c in vacuum","Differentiate n and L with T","dn/dT = λ/(2πL)·dφ/dT − (n−1)α","L as scale factor","α(T) needed; small for silica","Continuous unwrap; reference run"],d=2),
oral('x-o2',r"How will you get absolute n(T), not just dn/dT? Address the fringe-order problem and the length measurement.",
r"""The phase gives $(n-1)L$ modulo λ. First, L: use the uncoated sample as an etalon. A comb-referenced frequency scan gives FSR $=c/2n_gL$, so $n_gL$. The MZI scan gives $(n_g-1)L$, and the difference is L, at the same spot with the same laser. A micrometer cross-check is good to about 1 µm. Next, the fringe order: with L and a Sellmeier estimate I predict $(n-1)L/\lambda$ to well under half a fringe and pick $N$, or use excess fractions at several comb-referenced frequencies. Frequency scans give the group index, so I convert using dispersion. Then I track $\varphi(T)$ continuously from that anchored room-temperature value down to 77 K, including L(T) via α.""",
["Phase known mod 2π → integer N","Etalon FSR → n_g L; MZI scan → (n_g−1)L; subtract → L","Scan gives group index; convert with dispersion","Excess fractions / Sellmeier for N","Anchor at 300 K, track to 77 K","Micrometer cross-check"],
["What's your expected absolute index uncertainty, and what dominates it?","Inserting/removing the sample with the stage: how do you avoid losing count?"],d=3),
oral('x-o3',r"Physically, why does the refractive index change with temperature? Why is fused silica's dn/dT positive?",
r"""Index comes from the material's polarization response, $n^2-1\propto N\alpha_p$ (Lorentz–Lorenz). Heating lowers the density $N$ (expansion), which lowers n. It also changes the electronic and lattice resonances: the UV absorption edge red-shifts and the polarizability rises, which raises n. dn/dT is the balance, $\propto(\phi-3\alpha_L)$. Fused silica has a very small expansion coefficient, so the polarizability term dominates and dn/dT is positive, about $10^{-5}$/K at room temperature. As T falls, both terms shrink and dn/dT drops.""",
["Lorentz–Lorenz: n ↔ N α_p","Expansion lowers N → lowers n","Resonances shift → α_p rises → raises n","Net ∝ (φ − 3α_L)","Silica: tiny α_L → positive","Decreases at low T"],d=2),
oral('x-o4',r"Why does anyone care about cryogenic dn/dT? Who uses it?",
r"""IR instruments for astronomy and remote sensing run cold (e.g. 77 K or below) to suppress thermal emission. Lenses, prisms, and grisms are designed with an index that must be correct at operating temperature. Design tolerances on n are about $10^{-4}$ or better, and many materials have sparse or poorly characterized cold data near 1.5 µm. A traceable, precise n(T) and dn/dT measurement directly improves instrument design (focus, chromatic correction) and reduces the need for cold-refocus mechanisms.""",
["Cryogenic IR instruments (thermal background)","Optical design needs n at T","Data sparse/inaccurate","Errors → focus/aberration","Traceable measurement improves designs"],d=1),
oral('x-o5',r"Compare your method with minimum-deviation refractometry such as CHARMS.",
r"""CHARMS measures the deviation angle of a prism in a cryostat: $n=\sin((A+\delta)/2)/\sin(A/2)$. It gives absolute index directly at many wavelengths with no fringe-order problem, but needs prisms, windows, large cryostats, and precise angle metrology. My interferometric approach has much finer **relative** sensitivity (a milliradian of phase is $\sim2.5\times10^{-8}$ in $n$ for 10 mm), uses simple parallel plates, and is traceable in frequency through the comb and GPS. Absolute n needs extra steps (L measurement, fringe order), and it currently works at one wavelength region (1550 nm). The two are complementary, and comparing them at overlapping points would validate both.""",
["Min deviation formula; absolute n directly","Needs prisms, windows, angles","Interferometry: high relative precision, plates","Traceable via comb","Absolute n needs L and N","Complementary; cross-validate"],d=2),
]))
