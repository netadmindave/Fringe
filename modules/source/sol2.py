S = {
# ================= lock =================
'l1':r"""**Reasoning.** With a constant disturbance $d$ and proportional gain $K$, the closed-loop error settles at $e=d/(1+K)$, which is never zero. An integrator has transfer function $\omega_i/s$, so its gain $\to\infty$ as $s\to0$, and any nonzero steady error keeps growing the output until the error is exactly zero.

**Why not the others.** Bandwidth is set mainly by $K_p$ and the plant. An integrator *removes* phase margin (it adds $-90^\circ$). The actuator is still needed.""",
'l2':r"""**Given:** $|G|=40\ \text{dB}=100$.

**Formula:**
$$\text{suppression}=\frac{1}{|1+G|}\approx\frac{1}{101}$$
**Convert to dB:**
$$20\log_{10}(101)\approx40.1\ \text{dB}$$
**Result:** about 40 dB. When $|G|\gg1$, suppression in dB is just the loop gain in dB.""",
'l3':r"""**Given:** integrator ($-90^\circ$) plus pure delay $\tau=1\ \mu\text{s}$ ($-360^\circ f\tau$).

**Condition:** total phase $=-180^\circ$:
$$-90^\circ-360^\circ f\tau=-180^\circ\;\Rightarrow\;f=\frac{90}{360\,\tau}=\frac{1}{4\tau}$$
**Substitute:**
$$f=\frac{1}{4\times10^{-6}}=2.5\times10^{5}\ \text{Hz}=250\ \text{kHz}$$
**Meaning:** with any useful phase margin, the unity-gain frequency must sit well below 250 kHz. Every 100 ns of cable or digital latency matters.""",
'l4':r"""**Reasoning.** The phase detector senses phase $\varphi$, but the actuator sets frequency $\delta\nu$. Since
$$\varphi(t)=2\pi\int\delta\nu\,dt\;\Rightarrow\;\frac{\Phi(s)}{V(s)}=\frac{2\pi K_\text{act}}{s},$$
the actuator is an integrator in the loop. So even a P-only controller gives a type-1 loop (zero steady frequency error), and PI gives type 2.""",
'l5':r"""**Reasoning.** A steady oscillation is a **limit cycle**: too much loop gain plus a nonlinearity (saturation, quantization, hysteresis). The FSC input is very sensitive (250 MHz/V), so tiny servo-output steps and noise become MHz frequency jumps. A resistive divider lowers the actuator gain. You can then run healthier servo gain and get finer effective resolution, at the cost of range you don't need.

**Why not the others.** More servo gain makes it worse. Removing the integrator loses lock accuracy. Moving the beat to 49 MHz puts it next to its image at $f_\text{rep}/2$.""",
'l6':r"""**Answer: false.**
1. The loop drives the *sensor's* reading to zero. Sensor noise (detector, phase-detector offsets, reference noise) is written onto the laser.
2. Outside the loop bandwidth there's no suppression at all.
3. Errors outside the loop, like fiber path changes after the beat point, aren't seen.

Verify with an **out-of-loop** measurement.""",
'l7':r"""**Reasoning.** Suppression is $1/|1+G|$. Near the unity-gain frequency, $|G|\approx1$. With low phase margin, $G\approx-1+\epsilon$, so $|1+G|<1$ and noise is **amplified** there. In the spectrum this shows as shoulders, the servo bump, at about $\pm f_\text{UGF}$ around the carrier. More phase margin (less gain, less delay) flattens it.""",
'l8':r"""**Formula:**
$$\delta\nu_\text{rms}=K_\text{act}\,\delta V_\text{rms}$$
**Substitute:**
$$\delta\nu=250\times10^{6}\ \tfrac{\text{Hz}}{\text{V}}\times1\times10^{-3}\ \text{V}=2.5\times10^{5}\ \text{Hz}$$
**Result:** 250 kHz rms. A 10:1 divider gives 25 kHz, which is why lowering the actuator gain helps.""",
'l9':r"""**Reasoning.** Drift of 300 MHz against a ±50 MHz range means the AOM loop will rail within minutes. Use **two actuators**: the AOM handles fast corrections, and a slow loop watches the AOM's average command and moves the laser itself (GPIB step, temperature, piezo) to bring the AOM back to center. Its bandwidth must be well below the fast loop's.

**Why not the others.** More gain doesn't add range. A wider filter doesn't fix drift. Manually hopping teeth breaks the measurement's continuity.""",
'l10':r"""**Reasoning.**
- **Capture (pull-in) range:** how far apart the frequencies can start and still have the loop acquire lock on its own.
- **Hold (lock) range:** how far the frequency can be pushed while staying locked once acquired. It's limited by actuator range and saturation.

Hold is usually larger than capture. A phase-frequency detector greatly widens capture because it gives a frequency-sensitive error far from lock.""",
'l11':r"""**Given:** $\sigma_\varphi=0.3\ \text{rad}$ rms.

**Formula:** the fraction of power left in the coherent carrier is
$$\eta=e^{-\sigma_\varphi^2}$$
**Substitute:**
$$\eta=e^{-0.09}\approx0.914$$
**Result:** about 91% in the carrier and about 9% in the noise pedestal.""",
'l12':r"""**Reasoning.** A phase detector can only tell the phase modulo $2\pi$. A big enough noise kick pushes the error over the edge, and the loop relocks one cycle ahead or behind. The phase has jumped by $2\pi$, so a frequency counted over that gate is off by one cycle. Detect slips by counting beat cycles against the reference or by watching for $2\pi$ steps in the unwrapped phase.""",
# ================= aom =================
'a1':r"""**Given:** $\lambda=1.55\ \mu\text{m}$, $f=80\ \text{MHz}$, $v=4200\ \text{m/s}$.

**Formula:** $\sin\theta_B=\lambda f/2v$, and the separation between orders is $2\theta_B$:
$$2\theta_B\approx\frac{\lambda f}{v}$$
**Substitute:**
$$2\theta_B=\frac{1.55\times10^{-6}\times8\times10^{7}}{4200}=\frac{124}{4200}=2.95\times10^{-2}\ \text{rad}$$
**Result:** $\approx29.5\ \text{mrad}$ ($1.7^\circ$). At 1 m the spots are about 3 cm apart.""",
'a2':r"""**Reasoning.** In the +1 order a photon absorbs an acoustic phonon. Energy conservation gives $h\nu'=h\nu+hf$, so
$$\nu'=\nu+f_\text{RF}.$$
**Why not the others.** $2f$ needs a double pass. $\nu(1+v/c)$ treats it as a mirror moving at the sound speed, which isn't the geometry. The frequency definitely changes.""",
'a3':r"""**Formula:** in the Bragg regime
$$\eta=\sin^2\!\left(\frac{\pi}{2}\sqrt{P/P_\text{sat}}\right).$$
At $P=P_\text{sat}$ the argument is $\pi/2$, so $\eta=1$ (maximum). Above that the sine passes its peak and $\eta$ **falls**: light is coupled back into the 0 order. So overdriving lowers efficiency. It doesn't saturate flat.""",
'a4':r"""**Substitute** $P/P_\text{sat}=1/4$:
$$\eta=\sin^2\!\left(\frac{\pi}{2}\cdot\sqrt{\tfrac14}\right)=\sin^2\!\left(\frac{\pi}{4}\right)=\left(\tfrac{\sqrt2}{2}\right)^2=0.5$$
**Result:** 50%. A quarter of the saturation power already gives half the maximum efficiency.""",
'a5':r"""**Given:** beam diameter $d=0.5\ \text{mm}$, $v=4200\ \text{m/s}$.

**Formula:** acoustic transit time
$$\tau=\frac{d}{v}$$
**Substitute:**
$$\tau=\frac{5\times10^{-4}}{4200}=1.19\times10^{-7}\ \text{s}$$
**Result:** $\approx119\ \text{ns}$. The 10–90% rise time is a bit shorter ($\approx0.64\,d/v\approx76$ ns for a Gaussian beam). This limits the AOM's speed as an actuator.""",
'a6':r"""**Reasoning.** Retro-reflect the +1 order back through the AOM with a lens and a mirror at its focus (a cat-eye). On the return pass:
- it diffracts again, for a total shift of $2f$,
- the angle change from tuning $f$ is undone, because the beam retraces its path whatever $\theta_B$ is.

So you can tune over a wide range without the output beam walking. Efficiency can't exceed 100%, and the shift isn't removed.""",
'a7':r"""**Answer: true.** The diffracted field is $E_{+1}\propto E_0\exp[i(2\pi(\nu+f)t+\phi_\text{RF}(t))]$. Any phase noise, spur or frequency error on the RF drive appears directly on the light. That's what makes the AOM an ideal actuator, and also why the driver and its reference must be clean.""",
'a8':r"""**Reasoning.** The diffraction angle is $\approx\lambda f/v$, so changing $f$ swings the output beam. In a fiber-coupled AOM the output collimator only accepts a narrow range of angles, so coupling drops away from the center frequency. The Bragg condition also becomes mismatched off-center. Together these set the usable band (±50 MHz for the Brimrose). Nothing in the physics forbids larger shifts; it's a geometry limit.""",
'a9':r"""**Formula:**
$$\Lambda=\frac{v}{f}=\frac{4200\ \text{m/s}}{8\times10^{7}\ \text{Hz}}=5.25\times10^{-5}\ \text{m}$$
**Result:** $52.5\ \mu\text{m}$, about 34 optical wavelengths at 1550 nm.""",
'a10':r"""**Reasoning.** Shifting one arm by 80 MHz makes the recombined light beat at 80 MHz: $\Delta\varphi(t)=2\pi(80\ \text{MHz})t+\varphi_\text{opt}$. The optical phase is now the phase of an RF carrier, so:
- it's measured far from DC drift and 1/f noise,
- intensity changes don't masquerade as phase,
- the direction of the phase change is unambiguous,
- IQ demodulation gives phase directly.""",
'a11':r"""**Formula:** each pass in the +1 order adds $f$:
$$\Delta\nu=2f=2\times80\ \text{MHz}=160\ \text{MHz}$$""",
'a12':r"""**Reasoning.** $Q=2\pi\lambda Lf^2/(nv^2)$ compares the interaction length with the grating's diffraction spread.
- $Q\gg1$ (long, thick grating): only the Bragg-matched order builds up. This is the **Bragg regime**, with one dominant order.
- $Q\lesssim1$ (thin grating): Raman–Nath, with many orders.

Telecom AOMs at tens of MHz with mm-long crystals are well into the Bragg regime.""",
# ================= rf =================
'r1':r"""**Given:** $0\ \text{dBm}=1\ \text{mW}$, $R=50\ \Omega$.

**Formula:** $P=V_\text{rms}^2/R$, so
$$V_\text{rms}=\sqrt{PR}=\sqrt{10^{-3}\times50}=\sqrt{0.05}=0.2236\ \text{V}$$
**Extra:** $V_\text{pp}=2\sqrt2\,V_\text{rms}=0.632\ \text{V}$.""",
'r2':r"""**Formula:**
$$P=1\ \text{mW}\times10^{P_\text{dBm}/10}=1\ \text{mW}\times10^{2}=100\ \text{mW}=0.1\ \text{W}$$""",
'r3':r"""**Formula:** thermal noise power $=kTB$. At 290 K, $kT=-174\ \text{dBm/Hz}$.
$$P_n=-174+10\log_{10}(1\times10^{5})=-174+50=-124\ \text{dBm}$$
**Note:** a real analyzer adds its own noise figure on top, so its floor sits higher.""",
'r4':r"""**Formula:**
$$\text{VSWR}=\frac{1+|\Gamma|}{1-|\Gamma|}=\frac{1.2}{0.8}=1.5$$""",
'r5':r"""**Formula:**
$$\text{RL}=-20\log_{10}|\Gamma|=-20\log_{10}(0.2)=-20(-0.699)=13.98\ \text{dB}$$
**Meaning:** $|\Gamma|^2=4\%$ of the power is reflected.""",
'r6':r"""**Convert to linear:** $F_1=10^{0.2}=1.585$, $G_1=10^{2}=100$, $F_2=10^{1.0}=10$.

**Friis:**
$$F=F_1+\frac{F_2-1}{G_1}=1.585+\frac{9}{100}=1.675$$
**Back to dB:**
$$\text{NF}=10\log_{10}(1.675)=2.24\ \text{dB}$$
**Meaning:** a noisy second stage (10 dB) barely matters behind 20 dB of low-noise gain.""",
'r7':r"""**Reasoning.** An ideal mixer multiplies:
$$\cos(\omega_\text{RF}t)\cos(\omega_\text{LO}t)=\tfrac12\cos[(\omega_\text{RF}-\omega_\text{LO})t]+\tfrac12\cos[(\omega_\text{RF}+\omega_\text{LO})t]$$
So you get both the difference and the sum, and filter the one you want. Real mixers also leak harmonics and some LO/RF.""",
'r8':r"""**Formula:**
$$\text{FTW}=\frac{f_\text{out}}{f_\text{clk}}\,2^{N}$$
**Substitute:**
$$\text{FTW}=\frac{25\times10^{6}}{10^{9}}\times4{,}294{,}967{,}296=0.025\times4{,}294{,}967{,}296=107{,}374{,}182.4$$
**Result:** 107,374,182, giving $f_\text{out}=24.99999991\ \text{MHz}$.""",
'r9':r"""**Formula:**
$$\Delta f=\frac{f_\text{clk}}{2^{N}}=\frac{10^{9}}{4{,}294{,}967{,}296}=0.2328\ \text{Hz}$$""",
'r10':r"""**Given:** 1 m extra at $5\ \text{ns/m}$, so $\tau=5\ \text{ns}$; $f=30\ \text{MHz}$.

**Formula:**
$$\phi=360^\circ f\tau=360\times3\times10^{7}\times5\times10^{-9}=54^\circ$$
**Meaning:** cable lengths must match closely in IQ and reference paths.""",
'r11':r"""**Reasoning.** A 20 dB pad passes $10^{-2}$ of the input and absorbs about 99%. With 2.8 W in, it must dissipate about 2.77 W, above a 2 W rating. A 10 W part has margin. Only about 28 mW (+14.5 dBm) reaches the analyzer.""",
'r12':r"""**Formula:** displayed noise power $\propto$ RBW:
$$\Delta=10\log_{10}\frac{1\ \text{kHz}}{100\ \text{kHz}}=10\log_{10}(10^{-2})=-20\ \text{dB}$$
**Meaning:** narrowing the RBW lowers the noise floor, but a CW tone's level doesn't change. That's how you dig a weak tone out of the noise.""",
'r13':r"""**Reasoning.** An OCXO has very low short-term noise (ADEV around $10^{-12}$ at 1 s) but drifts and ages. GPS has poor short-term jitter but near-perfect long-term accuracy, traceable to UTC. The GPSDO steers the OCXO with a slow loop (time constant 10 to 1000 s), giving the best of each across averaging time.""",
}
