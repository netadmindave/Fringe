S = {
# ================= uncertainty =================
'u1':r"""**Formula:** for a rectangular distribution of half-width $a$,
$$u=\frac{a}{\sqrt3}=\frac{0.5\ \text{K}}{1.732}=0.289\ \text{K}$$
**Meaning:** every value inside ±0.5 K is equally likely. The standard deviation of that distribution is $a/\sqrt3$.""",
'u2':r"""**Formula:** uncorrelated relative uncertainties of a product or quotient add in quadrature:
$$u_\text{rel}=\sqrt{1^2+2^2+2^2}\ \%=\sqrt9\ \%=3\%$$""",
'u3':r"""**Formula:** standard uncertainty of the mean
$$u=\frac{s}{\sqrt N}=\frac{6\times10^{-7}}{\sqrt9}=\frac{6\times10^{-7}}{3}=2\times10^{-7}$$""",
'u4':r"""**Reasoning.** Traceability is a documented, unbroken chain of calibrations back to SI units, each link with a stated uncertainty. For you: laser → comb → GPS-disciplined oscillator → UTC → the SI second, with length following through $c$. Expensive instruments, repetition or timestamps don't create traceability.""",
'u5':r"""**Given:** $\Delta T=10\ \text{K}$, each endpoint $u=0.07\ \text{K}$, uncorrelated.

**Uncertainty of the span:**
$$u(\Delta T)=\sqrt{0.07^2+0.07^2}=0.07\sqrt2=0.099\ \text{K}$$
**Relative effect on dn/dT** ($\propto1/\Delta T$):
$$\frac{u(\Delta T)}{\Delta T}=\frac{0.099}{10}\approx1\%$$
**Note:** if the errors were fully correlated (the same offset at both ends), they would cancel in $\Delta T$.""",
'u6':r"""**Reasoning.** If the sample lags the sensor, then while cooling the sample is warmer than the sensor reads, and while warming it's colder. The curves split in opposite directions, which is hysteresis. Test by slowing the ramp, dwelling at setpoints until $\varphi$ stops changing, and comparing directions; the gap should shrink as the ramp rate falls. A comb unlock or shot noise wouldn't produce systematic, direction-dependent offsets.""",
'u7':r"""**Answer: true.** The laser is locked to tooth $n$ at a known offset. The tooth is $nf_\text{rep}+f_\text{ceo}$, both locked to the GPS-disciplined reference, and GPS time is steered to UTC, which realizes the SI second. Every link has a known ratio and uncertainty, so the frequency is traceable.""",
'u8':r"""**Formula:** the sensitivity coefficient is the partial derivative:
$$\frac{\partial}{\partial\alpha}\left[\frac{\lambda}{2\pi L}\varphi'-(n-1)\alpha\right]=-(n-1)$$
So $u_{dn/dT}$ from $\alpha$ is $(n-1)\,u(\alpha)=0.444\,u(\alpha)$.""",
'u9':r"""**Fact:** liquid nitrogen boils at **77.35 K** at 1 atm (101.325 kPa). Its boiling point shifts by about 0.1 K per 10 mbar change in pressure, so record the barometric pressure when using it as a check.""",
# ================= fiber =================
'f1':r"""**Formula:**
$$\lambda=\frac{c}{\nu}=\frac{299{,}792{,}458}{1.934\times10^{14}}=1.55012\times10^{-6}\ \text{m}$$
**Result:** 1550.12 nm. ITU channels are labeled by frequency (193.1 THz + multiples of 100 GHz), and the wavelengths follow from that.""",
'f2':r"""**Formula:**
$$\frac{P_r}{P_i}=10^{-\text{RL}/10}=10^{-60/10}=10^{-6}$$
**Meaning:** one part per million reflected, typical of a clean FC/APC connector.""",
'f3':r"""**Reasoning.** An 8° polish tilts the glass–air interface, so the Fresnel reflection (about 4%) leaves at an angle outside the fiber's acceptance cone and escapes the core. Return loss improves from about −40 dB (PC) to about −60 dB or better. That means fewer parasitic etalons (cyclic errors, fringes on beat notes) and less feedback that destabilizes lasers. It isn't lower insertion loss, and it isn't polarization maintaining.""",
'f4':r"""**Formula:**
$$\Delta\varphi=\left(\frac{1}{L}\frac{d\varphi}{dT}\right)L\,\Delta T=44\ \tfrac{\text{rad}}{\text{m·K}}\times1\ \text{m}\times0.1\ \text{K}=4.4\ \text{rad}$$
**Meaning:** 0.1 K on one meter of fiber moves the phase by 0.7 of a fringe. Fiber inside interferometer arms would swamp a dn/dT measurement.""",
'f5':r"""**Reasoning.** Ordinary single-mode fiber has weak birefringence that changes with temperature and stress, so the output polarization wanders. When the two arms' polarizations drift apart, $\hat e_1\cdot\hat e_2$ drops and the fringes fade. When they drift back, the fringes recover. This is polarization fading. $f_\text{ceo}$, shot noise and the AOM frequency don't cause it.""",
'f6':r"""**Add losses in dB:** $3.2+0.8=4.0\ \text{dB}$.
$$P_\text{out}=10\ \text{mW}\times10^{-4.0/10}=10\times0.398=3.98\ \text{mW}$$""",
'f7':r"""**Answer: true.** SMF-28's cutoff wavelength is about 1260 nm. Above cutoff only the fundamental LP01 mode propagates, so at 1550 nm it's single-mode, with a mode-field diameter of about 10.4 µm.""",
'f8':r"""**Reasoning.** The measured phase is the **difference** between the two arms. Fiber before the split carries light that later becomes both arms, so its phase changes are common and cancel. Fiber after recombination carries an intensity, not a phase difference. Only paths between the split and recombination that differ between arms matter. With free-space arms inside the cryostat, no fiber is in that critical region.""",
# ================= cryo =================
'k1':r"""**Reasoning.** Approximate integrated contraction from 300 to 77 K:

| Material | $\Delta L/L$ |
|---|---|
| Aluminum | ≈0.39% |
| Copper | ≈0.30% |
| Stainless | ≈0.28% |
| Fused silica | ≈0.00% (tiny, changes sign) |

Fused silica barely changes, which is why it's a good first sample and a common reference material.""",
'k2':r"""**Formula:** Stefan–Boltzmann, $P/A=\varepsilon\sigma T^4$:
$$\frac{P_{300}}{P_{77}}=\left(\frac{300}{77}\right)^4=(3.896)^4\approx230$$
**Meaning:** room-temperature surfaces that see the cold stage dump a lot of radiated heat on it. That's why radiation shields are used.""",
'k3':r"""**Reasoning.** Vacuum:
1. removes **convection and gas conduction**, so the sample's temperature is set by controlled conduction and the optical paths aren't disturbed by gas index fluctuations;
2. prevents **frost** and condensation on cold optics.

It doesn't affect the laser's modes, the sample's index, or shot noise.""",
'k4':r"""**Formula:**
$$\tau=\frac{C}{G}=\frac{50\ \text{J/K}}{0.1\ \text{W/K}}=500\ \text{s}$$
**Meaning:** about 8 minutes to settle by $1/e$, and about 40 minutes (5τ) to settle well. Ramps must be slow compared with this, or you need dwells.""",
'k5':r"""**Reasoning.** Near 77 K, platinum RTDs (calibratable to ITS-90), silicon diodes and Cernox sensors give mK-level precision with 4-wire readout. That removes lead resistance and avoids self-heating with low excitation. A thermocouple on the wall measures the wrong place with poor accuracy. An IR thermometer needs a window. Pressure isn't temperature.""",
'k6':r"""**Answer: false.** Ordinary greases and oils stiffen or freeze at 77 K. That increases friction, stalls motors and causes lost steps. Cryogenic stages use dry lubricants (MoS₂, PTFE, DLC coatings) or cryo-rated greases, plus position feedback to catch missed steps.""",
'k7':r"""**Reasoning.** A window in the beam paths would have its own dn/dT and thermal expansion, stress birefringence that changes as it cools, and reflections that form etalons. All of that would add temperature-dependent phase you can't separate from the sample's. With everything inside and no windows, the sample is the only differential element. The cost is that alignment can't be touched during a run.""",
# ================= dsp =================
's1':r"""**Formula:** ideal quantization SNR for a full-scale sine:
$$\text{SNR}=6.02N+1.76\ \text{dB}=6.02(8)+1.76=49.9\ \text{dB}$$
Real 8-bit scopes have a lower ENOB, typically around 7 bits.""",
's2':r"""**Formula:** a tone at $f$ appears at $|f-kf_s|$ folded into $[0,f_s/2]$.
- $k=1$: $|80-50|=30\ \text{MHz}$, above the 25 MHz Nyquist limit.
- $k=2$: $|80-100|=20\ \text{MHz}$, inside $[0,25]$.

**Result:** 20 MHz. This is bandpass sampling. It works if the signal band doesn't straddle a multiple of $f_s/2$.""",
's3':r"""**Formula:**
$$\Delta f=\frac{f_s}{N}=\frac{2.5\times10^{8}}{10^{6}}=250\ \text{Hz}$$
Resolution depends on record length ($N/f_s=4$ ms), not on the sample rate alone.""",
's4':r"""**Formula:** filtering to bandwidth $B$ removes noise outside it:
$$G=10\log_{10}\frac{f_s}{2B}=10\log_{10}\frac{10^{8}}{2\times10^{3}}=10\log_{10}(5\times10^{4})=47.0\ \text{dB}$$
**Meaning:** an 8-bit digitizer (about 50 dB SNR) can reach roughly 97 dB SNR in a 1 kHz band.""",
's5':r"""**Reasoning.** An FFT assumes the record repeats. If it doesn't contain a whole number of cycles, the wrap-around makes a discontinuity that spreads energy across many bins (leakage). A Hann window tapers the ends to zero, which strongly suppresses the far sidelobes. The cost is a wider main lobe (ENBW 1.5 bins). It doesn't add resolution, remove DC, or prevent aliasing.""",
's6':r"""**Reasoning.** Every frequency an FFT reports is in units of the digitizer's sample clock. If that clock is off by a fraction $\delta$, all measured frequencies are scaled by $(1-\delta)$, a fractional error $\delta$. The clock's own jitter and phase noise also add to the measured phase noise. Fix it by referencing to the house 10 MHz.""",
's7':r"""**Formula:**
$$\delta f=\delta\cdot f=10\times10^{-6}\times25\times10^{6}=250\ \text{Hz}$$
**Meaning:** 250 Hz is far larger than the beat's real frequency error when locked, so an unreferenced scope would dominate the measurement.""",
's8':r"""**Answer: false.** Welch splits the record into shorter segments and averages their periodograms. That reduces the **variance** of the PSD estimate, but each segment is shorter, so the bins are **wider** ($f_s/N_\text{seg}$). Welch trades resolution for smoothness.""",
's9':r"""**Formula:**
$$\text{ENOB}=\frac{\text{SINAD}-1.76}{6.02}=\frac{44-1.76}{6.02}=\frac{42.24}{6.02}=7.02\ \text{bits}$$""",
# ================= big =================
'g1':r"""**Reasoning.** A free-running HP 8168 drifts 200 to 300 MHz over the hour that a measurement takes. That mimics $\delta n\sim7\times10^{-7}$. Its absolute frequency is also only known to the laser's spec. Locking to the GPS-referenced comb fixes $\nu$ and makes it traceable. Comb-referenced steps also make the frequency scans for absolute $n$ and $L$ calibrated. Laser power, sample absorption and balanced detection don't depend on the comb.""",
'g2':r"""**Reasoning.** Moving the sample in and out:
1. gives **reference runs** that record the interferometer's own thermal drift without the sample, which you subtract;
2. measures the sample's total contribution $(n-1)L$ (for absolute index work) by comparing in and out.

It doesn't speed up cooling, lock the laser, or identify comb teeth.""",
'g3':r"""**Reasoning.** The comb beat uses light through the ITU Ch.34 filter (193.4 THz ± 50 GHz). The HCN P10/P11 lines lie about 47 to 50 GHz away, at or beyond the filter edges, so a lock through that path is impractical. The cells are kept as an independent check of the wavemeter's calibration. They aren't too narrow, they work at room temperature, and they don't saturate detectors.""",
'g4':r"""**Formula:**
$$\delta n=\frac{\lambda\,\delta\varphi}{2\pi L}$$
**Substitute:**
$$\delta n=\frac{1.55\times10^{-6}\times10^{-3}}{2\pi\times0.01}=\frac{1.55\times10^{-9}}{0.0628}=2.47\times10^{-8}$$
**Meaning:** milliradian phase resolution corresponds to index resolution of a few parts in $10^8$, and dn/dT to about $10^{-8}$/K over a 1 K step.""",
}
