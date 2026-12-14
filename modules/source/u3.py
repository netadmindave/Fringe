from h import *
U=[]
# ============ 11. UNCERTAINTY ============
U.append(unit('unc','Uncertainty & traceability','📏',
r"GUM basics, Type A/B, propagation and sensitivity coefficients, traceability, and thermometry at 77 K.",
[lesson('unc-1','The GUM in practice',10,r"""
# The model
Write the measurand as a function of its inputs, $y=f(x_1,\dots,x_N)$. For you:
$$\frac{dn}{dT}=\frac{\lambda}{2\pi L}\frac{d\varphi}{dT}-(n-1)\alpha$$

# Standard uncertainties
- **Type A**: statistical, from repeated data. Standard error $s/\sqrt N$, or ADEV for time series.
- **Type B**: everything else, such as specs, calibration certificates, literature values. A bound $\pm a$ with no other information is a rectangular distribution, $u=a/\sqrt3$.

# Combining
$$u_c^2(y)=\sum_i c_i^2u^2(x_i)+2\sum_{i<j}c_ic_ju(x_i,x_j),\qquad c_i=\frac{\partial f}{\partial x_i}.$$
In relative terms for products and quotients, relative uncertainties add in quadrature. **Expanded uncertainty** $U=ku_c$, with $k=2$ (≈95%).

Your sensitivity coefficients:
- $c_{\varphi'}=\lambda/2\pi L$
- $c_L=-(\text{first term})/L$, so $L$ only scales
- $c_\alpha=-(n-1)$
- $c_\lambda$ comes from the comb, and is negligible
- **Temperature** enters through the $T$ axis itself. An error $\delta T$ in a $\Delta T$ span gives a relative error $\delta T/\Delta T$ in dn/dT, plus an offset in the temperature the result is assigned to.

# Traceability
An unbroken chain of calibrations to SI units, each with stated uncertainty:
- **Frequency:** laser → comb → GPS-disciplined oscillator → UTC/SI second. Length follows through $c$.
- **Temperature:** sensor calibration → ITS-90. Check at the LN₂ boiling point (77.35 K at 1 atm; it shifts with pressure).

# Thermometry pitfalls
- The sensor isn't the sample: gradients, contact resistance, radiation load.
- **Lag** during ramps shows up as **hysteresis** between cooling and warming curves. Dwell at setpoints, ramp slowly, compare directions.
- Sensor self-heating and wiring heat leaks (use 4-wire, thermally anchored leads).

> **Accuracy vs precision vs stability:** precision is scatter, accuracy is closeness to the true value (needs traceability and systematics control), stability is how either changes over time (ADEV).
""")],
[
num('u1',r"A Type B bound of ±0.5 K with a rectangular distribution has what standard uncertainty?",0.289,'K',r"$0.5/\sqrt3$.",tol=0.02,d=1),
num('u2',r"Three uncorrelated relative uncertainties of 1%, 2%, and 2%. What is the combined relative uncertainty?",3,'%',r"$\sqrt{1+4+4}$.",tol=0.01,d=1),
num('u3',r"Sample standard deviation $6\times10^{-7}$ from 9 repeated runs. What is the Type A standard uncertainty of the mean?",2e-7,'',r"$s/\sqrt9$.",d=1),
mcq('u4',r"Metrological traceability means…",["An unbroken chain of calibrations to SI units, each with stated uncertainty","Using an expensive instrument","Repeating a measurement many times","Logging data with timestamps"],0,"",d=1),
num('u5',r"dn/dT is measured over a ΔT = 10 K span whose endpoints are each uncertain by ±0.07 K (uncorrelated standard uncertainty). Relative uncertainty contribution?",1,'%',r"$\sqrt2\cdot0.07/10\approx1\%$.",tol=0.05,d=2),
mcq('u6',r"Cooling and warming curves of φ(T) don't overlap. Most likely cause and test?",["Thermal lag/gradient between sensor and sample: slow the ramp, add dwells, compare directions","Comb unlock","Shot noise","Wrong Sellmeier"],0,""),
tf('u7',r"Locking the laser to a GPS-referenced comb makes its optical frequency traceable to the SI second.",True,""),
mcq('u8',r"In $dn/dT=\frac{\lambda}{2\pi L}\varphi'-(n-1)\alpha$, the sensitivity coefficient for $\alpha$ is…",[r"$-(n-1)$",r"$\lambda/2\pi L$",r"$1/L$",r"$-\alpha$"],0,"",d=2),
num('u9',r"Normal boiling point of liquid nitrogen at 1 atm?",77.35,'K',"It shifts with ambient pressure, so record the barometric pressure.",atol=0.1,d=1),
oral('u-o1',r"Build the uncertainty budget for your dn/dT measurement. What dominates?",
r"""Model: $dn/dT=\frac{\lambda}{2\pi L}\varphi'-(n-1)\alpha$. Inputs: (1) phase slope φ′, Type A from fit residuals and run-to-run repeatability, plus systematics (cyclic errors, interferometer drift from the reference run, etalon ghosts); (2) temperature, meaning sensor calibration, sample-sensor gradient, and lag, which affect both slope and assigned T; (3) L, about 1e-4 relative, negligible; (4) α(T) from literature, a few-percent correction known to maybe 10 to 20%, which gives a small term; (5) λ from the comb, negligible; (6) n−1, small. I expect temperature (gradients and lag) and interferometer systematics to dominate, not statistics. Combine in quadrature and report U with k=2.""",
["Write the model","List inputs with Type A/B","Sensitivity coefficients","Temperature & interferometer drift dominate","L and λ negligible","α correction uncertainty","Expanded U (k=2)"],
["How would you reduce the dominant term?"],d=3),
oral('u-o2',r"How do you know your sample is at the temperature your sensor reads?",
r"""Mount the sensor on or next to the sample with good thermal contact (grease or varnish, clamping). Use 4-wire readout and thermally anchored leads. Reduce radiation load with shields. Check: (1) dwell at fixed setpoints until φ stops changing, then compare with ramp data; (2) ramp in both directions, and the hysteresis bounds the lag; (3) vary the ramp rate, since the lag error scales with rate; (4) use a second sensor elsewhere on the mount to estimate the gradient; (5) LN₂ fixed point at 77.35 K (pressure-corrected) and room-temperature agreement with literature dn/dT.""",
["Sensor placement/contact","4-wire, heat-sunk leads, shields","Dwell to equilibrium","Bidirectional ramps, ramp-rate test","Second sensor for gradient","Fixed-point checks"],d=2),
]))

# ============ 12. FIBER ============
U.append(unit('fiber','Fiber optics & components','🧵',
r"SMF-28, APC connectors, couplers, ITU grid, isolators, polarization drift, and fiber thermal phase.",
[lesson('fib-1','Fiber toolkit at 1550 nm',9,r"""
# Single-mode fiber (SMF-28)
- Single-mode above about 1260 nm. Mode-field diameter about 10.4 µm at 1550 nm. Loss about 0.2 dB/km.
- Spatial mode overlap is automatic, so heterodyne efficiency depends mostly on **polarization**.

# Connectors
**FC/APC** (8° angled polish) reflects much less than FC/PC: back-reflection about −60 dB or better, i.e. $10^{-6}$. Reflections make parasitic etalons and feed back into lasers. Never mate APC to PC.

# Couplers, filters, isolators
- **3 dB coupler**: 50/50 plus about 0.2 to 0.5 dB excess loss. It is also a beamsplitter with complementary outputs.
- **ITU DWDM grid**, anchored at 193.1 THz with 100 GHz spacing. Your **Ch.34 = 193.4 THz = 1550.12 nm**, a 100 GHz passband containing about 1000 comb teeth.
- **Isolator** (Faraday rotator plus polarizers): protects the laser from feedback.

# Polarization
Ordinary fiber has random, temperature- and stress-dependent birefringence, so the output polarization **drifts**. In an interferometer this means visibility fading and polarization-dependent phase. Fixes: PM fiber, polarization controllers, Faraday mirrors (Michelson), polarization diversity, or keeping fiber out of the arms (your arms are free-space inside the cryostat).

# Thermal phase of fiber
$$\frac{1}{L}\frac{d\varphi}{dT}=\frac{2\pi}{\lambda}\left(\frac{dn}{dT}+n\alpha\right)\approx\frac{2\pi}{1.55\ \mu\text{m}}(1.1\times10^{-5})\approx44\ \text{rad/(m·K)}.$$
**Any fiber inside the interferometer** (between the split and the recombination) is a huge thermometer. Fiber **before** the split or **after** the recombination is common-mode and doesn't matter for the phase.

# dB bookkeeping
Losses in dB add. 10 mW through a 3.2 dB coupler and a 0.8 dB filter leaves $10\times10^{-0.4}\approx4.0$ mW.
""")],
[
num('f1',r"ITU Ch.34 is 193.4 THz. What is its vacuum wavelength?",1550.12,'nm',r"$c/\nu=299792458/1.934\times10^{14}$.",atol=0.01,d=1),
num('f2',r"A return loss of 60 dB corresponds to what reflected power fraction?",1e-6,'',"10^(−60/10).",d=1),
mcq('f3',r"Why use FC/APC connectors in this system?",["The 8° angle sends reflections out of the core, so back-reflections are about −60 dB: fewer parasitic etalons and less laser feedback","Lower insertion loss than any other connector","They maintain polarization","They're required for single-mode operation"],0,""),
num('f4',r"Approximate thermal phase coefficient of silica fiber at 1550 nm is 44 rad/(m·K). Phase change of 1 m of fiber for a 0.1 K change?",4.4,'rad',"",tol=0.05),
mcq('f5',r"Visibility in a fiber interferometer slowly fades and recovers. Most likely cause?",["Temperature/stress-driven birefringence changing the relative polarization","Comb f_ceo drift","Shot noise","The AOM's frequency"],0,""),
num('f6',r"10 mW passes a 3.2 dB coupler then a 0.8 dB filter. Output power?",3.98,'mW',r"$10\times10^{-4/10}$.",tol=0.02,d=1),
tf('f7',r"SMF-28 is single-mode at 1550 nm.",True,"Cutoff about 1260 nm.",d=1),
mcq('f8',r"Which fiber sections matter for the cryostat MZI phase?",["Only fiber between the split and the recombination (non-common path); leads before/after are common mode","All fiber in the lab","Only the comb fiber","Only the fiber feedthrough"],0,""),
oral('f-o1',r"Light enters and leaves your cryostat by fiber. Which fiber sections affect the measured phase, which are common mode, and why does it matter?",
r"""Only optical paths that differ between the two arms affect $\Delta\varphi$. Fiber before the split carries both arms' light identically, so any phase change is common and cancels. Fiber after the recombining beamsplitter carries the already-interfered intensity, which affects power and polarization at the detector but not the arm phase difference. (With free-space detectors after the recombining BS, the output fibers aren't even in the path.) Any fiber **inside** the arms would be a disaster at about 44 rad/(m·K). That's why the arms are free-space inside the cryostat. Polarization drift in the input fiber can still change visibility and any polarization-dependent phase, so control the input polarization.""",
["Only non-common paths matter","Input fiber: common mode","After recombination: intensity only","Fiber in arms ≈ 44 rad/(m·K): avoid","Input polarization drift still affects visibility"],d=2),
]))

# ============ 13. CRYO ============
U.append(unit('cryo','Cryogenics & vacuum','❄️',
r"LN₂ temperatures, heat transfer in vacuum, differential contraction, time constants, thermometers, windowless design, and cold mechanisms.",
[lesson('cry-1','Getting a sample cold, still, and known',9,r"""
# Heat transfer
- **Convection and gas conduction** dominate at atmospheric pressure. High vacuum (about $10^{-5}$ mbar or better) removes them, and also prevents **frost** and condensation on optics.
- **Radiation**: $P=\varepsilon\sigma A(T_h^4-T_c^4)$. A 300 K surface radiates $(300/77)^4\approx230$ times more than a 77 K one. Use shields and low-emissivity surfaces.
- **Conduction** through supports, wiring, and fibers: use thin, low-conductivity leads, thermally anchored.

# Time constants
$\tau=C/G$ (heat capacity over thermal conductance). Heat capacities drop at low T, so things speed up, but slow ramps and dwells are still essential for equilibrium.

# Differential contraction (300 → 77 K)
Al about 0.4%, stainless about 0.3%, Cu about 0.3%, Invar small, **fused silica almost none** (its CTE is tiny and changes sign below about 200 K). Mismatched materials cause misalignment, stress (stress-induced birefringence in the sample), and lost clamping. Design mounts so the sample is held kinematically and stress-free.

# Thermometers at 77 K
Silicon diodes (wide range, simple), platinum RTDs (good near 77 K, ITS-90 calibratable), Cernox. Use 4-wire readout, keep excitation low (self-heating), and anchor the leads.

# Windowless design (yours)
The whole MZI is inside, with only fiber and coax feedthroughs. **Gains:** no window dn/dT or thermal-lens drift, no stress birefringence, no window etalons, and no window between the arms. **Costs:** alignment must survive cooldown, all components must work cold (beamsplitters, mounts, the AOM, detectors), and you can't touch anything once it's sealed.

# Cold mechanisms (your sample stage)
Room-temperature lubricants freeze, so use dry or cryo-rated lubrication. Motors dissipate heat. Steps can be lost, so use position feedback and repeatability checks. Insertion and removal of the sample must be repeatable at the level your reference subtraction needs.
""")],
[
mcq('k1',r"Which contracts least between 300 K and 77 K?",["Fused silica","Aluminum","Copper","Stainless steel"],0,"",d=1),
num('k2',r"Ratio of blackbody radiated power per area at 300 K vs 77 K (same emissivity)?",230,'×',r"$(300/77)^4$.",tol=0.02,d=1),
mcq('k3',r"Main reasons the sample space is under vacuum:",["Eliminate convection/gas conduction (thermal control and stable optical path) and prevent frost on optics","Make the laser single-mode","Increase the index","Reduce shot noise"],0,""),
num('k4',r"Heat capacity 50 J/K coupled through 0.1 W/K. Thermal time constant?",500,'s',r"$\tau=C/G$.",d=1),
mcq('k5',r"Good sensor choices for precise temperature near 77 K:",["Platinum RTD, silicon diode, or Cernox with 4-wire readout","A thermocouple taped to the cryostat wall","An IR thermometer through a window","The cryostat's pressure gauge"],0,""),
tf('k6',r"Standard room-temperature lubricants remain fine for a motorized stage at 77 K.",False,"They stiffen or freeze. Use dry or cryo-rated lubrication."),
mcq('k7',r"A main advantage of putting the whole MZI inside the cryostat with no windows:",["No window thermo-optic drift, stress birefringence, or etalons in the beam paths","Easier alignment during the run","Faster cooldown","Higher laser power"],0,""),
oral('k-o1',r"Why no windows, what problems would windows cause, and what does a windowless design cost you?",
r"""A window in the beam paths would have its own dn/dT, expansion, and stress birefringence as it changes temperature, plus surface reflections that form etalons. If the arms crossed different parts of it, or only one arm crossed it, that would add a temperature-dependent phase indistinguishable from the sample's. With the whole interferometer inside and only fiber and coax feedthroughs, the only differential element is the sample. The costs: every component must tolerate 77 K and vacuum, alignment must survive contraction (common baseplate, kinematic mounts), the AOM and detectors run cold, there's no access during a run, and the arm paths themselves change with temperature, which needs a no-sample reference run.""",
["Window dn/dT and expansion → fake phase","Stress birefringence, etalons","Windowless: only sample is differential","Costs: cold-compatible parts, alignment, access","Need no-sample reference run"],d=2),
oral('k-o2',r"Describe how you'll control and verify the sample temperature during the measurement.",
r"""LN₂ cooling to 77 K with controlled (slow) ramps or heater-stabilized setpoints. The sensor (Pt RTD or Si diode, 4-wire) sits on the sample mount near the sample, with good contact and anchored leads, inside radiation shielding. Verify with dwells until φ is stable, bidirectional ramps (hysteresis gives the lag), different ramp rates, a second sensor for gradients, the LN₂ fixed point (pressure-corrected), and agreement with literature dn/dT at room temperature.""",
["LN₂, slow ramps/setpoints","Sensor placement & 4-wire","Shields, anchored leads","Dwell & bidirectional checks","Fixed point & literature check"],d=2),
]))

# ============ 14. DSP ============
U.append(unit('dsp','Sampling & signal processing','💻',
r"Nyquist and aliasing, bandpass sampling, quantization and ENOB, FFT resolution, windows, Welch, and digitizer clock errors.",
[lesson('dsp-1','Digitizing without lying to yourself',9,r"""
# Sampling
- **Nyquist:** $f_s>2f_\text{max}$, or the signal aliases. An anti-alias filter belongs before the ADC.
- **Bandpass (under)sampling:** a narrowband signal at $f$ appears at $|f-kf_s|$, folded into $[0,f_s/2]$. That is usable if the band doesn't straddle a fold. 80 MHz sampled at 50 MSa/s shows up at 20 MHz.

# Quantization
Ideal SNR for a full-scale sine with an N-bit ADC: $6.02N+1.76$ dB. 8 bits gives about 50 dB. **ENOB** $=(\text{SINAD}-1.76)/6.02$ is the real number of bits.

**Processing gain:** if the signal occupies bandwidth $B$, filtering or decimating gains $10\log_{10}(f_s/2B)$. An 8-bit scope (your Rigol) can still resolve small phase changes after averaging.

# FFT and PSD
- Bin spacing $\Delta f=f_s/N$, set by record **length**.
- **Windows** (Hann, Blackman…) reduce spectral leakage at the cost of a wider main lobe. Hann ENBW is 1.5 bins. Correct PSD amplitudes for ENBW.
- **Welch:** average windowed, overlapping segments. That **lowers variance** but **coarsens resolution**.
- One-sided PSD: double all bins except DC and Nyquist. Units are V²/Hz (or rad²/Hz).

# The clock matters
The digitizer's time base defines every frequency you measure. An unreferenced scope clock off by 10 ppm shifts a 25 MHz beat by 250 Hz and adds its own phase noise. **Reference the scope to the 10 MHz house standard**, or measure its offset.

# Data hygiene
Record raw data plus metadata (sample rate, channel scales, temperatures, lock status) so the analysis is reproducible. Keep the conversions (Hilbert, unwrap, Heydemann) in versioned Python.
""")],
[
num('s1',r"Ideal quantization SNR of an 8-bit ADC (full-scale sine)?",49.9,'dB',r"$6.02(8)+1.76$.",tol=0.01,d=1),
num('s2',r"An 80 MHz signal sampled at 50 MSa/s appears at what frequency in the 0–25 MHz band?",20,'MHz',r"$|80-2\cdot50|=20$.",atol=0.1),
num('s3',r"$f_s=250$ MSa/s and a $10^6$-point FFT. What is the bin spacing?",250,'Hz',"fs/N.",d=1),
num('s4',r"Processing gain filtering a 1 kHz-wide signal sampled at 100 MSa/s?",47.0,'dB',r"$10\log_{10}(10^8/2\times10^3)$.",tol=0.01),
mcq('s5',r"Purpose of applying a Hann window before an FFT:",["Reduce spectral leakage from non-integer-period signals","Increase frequency resolution","Remove DC","Prevent aliasing"],0,""),
mcq('s6',r"Your scope isn't referenced to 10 MHz and its clock is off by δ ppm. Effect on a measured beat frequency f?",["A fractional error δ in f (and added clock phase noise)","None, because the FFT is exact","Only an amplitude error","A constant 1 Hz offset"],0,""),
num('s7',r"Scope clock off by 10 ppm; true beat 25 MHz. Frequency error?",250,'Hz',r"$25\times10^6\times10^{-5}$.",d=1),
tf('s8',r"Welch averaging improves frequency resolution.",False,"It reduces variance. Resolution is set by segment length, which gets shorter."),
num('s9',r"SINAD of 44 dB corresponds to what ENOB?",7.02,'bits',r"$(44-1.76)/6.02$.",tol=0.01),
oral('s-o1',r"How do you digitize the interferometer signal, and how do you make sure sampling doesn't corrupt the phase measurement?",
r"""After the analog IQ chain, I and Q are slow baseband signals digitized on Rigol channels. The sample rate is chosen so the phase changes by much less than π per sample, the record is long enough for the slow cooldown, and anti-alias low-pass filters come before the scope. The scope timebase is referenced to 10 MHz (or its offset measured). Channel gains and offsets go into the Heydemann fit. Equal cable delays keep the I/Q skew negligible. For phase-noise work on the raw beat I respect Nyquist or use known bandpass aliasing. 8-bit quantization is mitigated by filling the range and averaging/decimating (processing gain). Raw data and metadata are saved for reproducible Python analysis.""",
["Baseband I/Q digitized, LPF anti-alias","Sample rate vs phase slew (<π/sample)","Timebase referenced to 10 MHz","Gain/offset → Heydemann","Quantization vs processing gain","Raw data + metadata"],d=2),
]))

# ============ 15. THE WHOLE EXPERIMENT ============
U.append(unit('big','Your experiment end-to-end','🎯',
r"The questions that tie everything together: the full chain, the design choices, expected precision, and what could go wrong.",
[lesson('big-1','The one-page story',10,r"""
# The goal
Measure **dn/dT and absolute n(T)** of IR-transparent materials at **1550 nm**, from 300 K to 77 K, traceably and with high precision. First sample: **10 mm fused silica**, parallel-faced, uncoated.

# The chain, in order
1. **Reference:** GPS-disciplined oscillator → 10 MHz.
2. **Comb:** Vescent FFC-100, $f_\text{rep}=100$ MHz and $f_\text{ceo}$ locked (SLICE-OPL), so every tooth is known.
3. **Laser lock:** HP 8168 → Brimrose AOM → beat with Ch.34-filtered comb → SLICE-OPL #2 vs DDS offset → AOM driver. The laser light after the AOM is now a comb-referenced, known frequency. A slow offload loop handles laser drift beyond ±50 MHz.
4. **Coarse frequency:** a wavemeter at the ≤50 MHz level identifies tooth $n$. HCN cells verify the wavemeter calibration.
5. **Interferometer:** a fiber-fed, free-space MZI entirely inside a windowless cryostat. The 80 MHz Aero Diode AOM in the sample arm makes it a heterodyne MZI, with a balanced detector pair.
6. **Readout:** IQ demodulation against the AOM's own RF → Rigol → Python (Heydemann correction, unwrap, $\varphi(T)$).
7. **Physics:** $dn/dT=\frac{\lambda}{2\pi L}\frac{d\varphi}{dT}-(n-1)\alpha$.
8. **Absolute:** comb-referenced wavelength-scanning interferometry (method 3) plus the etalon FSR for $L$ → fringe order → absolute $n$ at 300 K, then tracked down to 77 K.
9. **Controls:** no-sample reference runs (motorized stage), bidirectional temperature ramps, an uncertainty budget.

# Why each choice (expect "why not X?")
| Choice | Because | Alternative and why not |
|---|---|---|
| Comb reference | traceable absolute $\nu$, calibrated scans | HCN lines: discrete, outside the Ch.34 band |
| AOM actuator | clean, fast, external, works with the HP 8168 | current/FSC: not available on this laser, mode hops |
| Heterodyne MZI | away from DC/1/f, unambiguous direction | homodyne: drift, sign ambiguity |
| Balanced PDs | RIN rejection, 2× signal | single PD |
| Windowless cryostat | no window drift or etalons | windows: fake phase |
| Interferometry | relative precision about $10^{-8}$ in $n$ | prism min-deviation: absolute n, but needs prisms and windows |

> Practice explaining this as a 5-minute talk at the whiteboard. Draw the block diagram from memory.
""")],
[
mcq('g1',r"Why is the comb needed at all, rather than just a free-running tunable laser?",["It makes the laser frequency known, stable, and traceable, and calibrates frequency scans for absolute n and L","It increases laser power","It narrows the sample's absorption","It's needed for balanced detection"],0,"",d=1),
mcq('g2',r"What does the motorized sample stage enable?",["Sample-in/sample-out reference measurements to separate sample phase from interferometer drift and to measure (n−1)L","Faster cooling","Laser locking","Comb tooth identification"],0,""),
mcq('g3',r"Why are the HCN cells not used for locking in the current design?",["Their absorption lines fall outside the ITU Ch.34 passband used for the comb beat, so they only check the wavemeter calibration","They're too narrow","They only work at 77 K","They saturate the photodiode"],0,""),
num('g4',r"Phase resolution 1 mrad on a 10 mm sample at 1550 nm corresponds to what index resolution?",2.47e-8,'',r"$\delta n=\lambda\delta\varphi/(2\pi L)$.",tol=0.03,d=2),
oral('g-o1',r"Give the committee a 3-minute overview of your experiment: goal, block diagram, and what's novel.",
r"""Goal: traceable, high-precision dn/dT and absolute n(T) of IR materials at 1550 nm from 300 to 77 K, which cryogenic IR instrument design needs. Chain: GPS → comb ($f_\text{rep}$, $f_\text{ceo}$ locked) → HP 8168 offset-locked to a tooth via an AOM actuator (with a slow offload loop) → windowless cryostat containing a heterodyne MZI (80 MHz AOM in the sample arm, balanced detection) → IQ demodulation referenced to the AOM drive → φ(T) → dn/dT. Absolute n from comb-referenced wavelength scanning plus an etalon-FSR length measurement on the same sample and spot. What's new: comb-referenced frequency traceability in a fully windowless cryogenic interferometer, giving both relative and absolute index from one setup, with systematic controls (reference runs, bidirectional ramps).""",
["Goal + motivation (cryogenic IR optics)","Reference → comb → laser lock (AOM)","Windowless cryo heterodyne MZI","IQ readout → φ(T) → dn/dT","Absolute n: scanning + etalon L","Novelty / contribution"],
["What precision do you expect at 77 K?","What's the biggest risk to the project?"],d=2),
oral('g-o2',r"What's the biggest technical risk in your experiment, and what's your mitigation?",
r"""Candidates: (1) maintaining the laser lock over hours given drift beyond the AOM range, mitigated by the slow offload loop with well-behaved hand-offs; (2) interferometer arm drift during cooldown masquerading as sample signal, mitigated by a symmetric design, common baseplate, sample-out reference runs, and bidirectional ramps; (3) alignment and visibility surviving cooldown with no access, mitigated by kinematic, cold-tested mounts, alignment tolerance margins, and room-temperature dry runs under vacuum; (4) thermometry and gradients, mitigated by sensor placement, dwells, a fixed point; (5) the cryogenic stage's reliability. I'd rank #2 as the hardest physics risk and #1 as the most immediate engineering risk, and show the specific tests that bound each.""",
["Lock range vs drift → offload loop","Arm drift vs sample signal → reference runs","Alignment through cooldown","Thermometry","Ranked with tests"],d=3),
oral('g-o3',r"Why not just stabilize the laser to an HCN absorption line and skip the comb?",
r"""An HCN line gives a fixed, roughly MHz-level-accurate frequency at discrete wavelengths, but (1) the lines fall outside my Ch.34 band and I need a specific frequency region; (2) locking to an absorption line can't provide calibrated, continuous frequency scanning, which the absolute-index and length methods depend on; (3) line centers have pressure shifts and lock offsets at the MHz level, while the comb gives GPS-traceable accuracy at any tooth; (4) the comb gives a direct path to SI traceability. HCN remains useful as an independent check of the wavemeter.""",
["HCN: discrete lines, outside Ch.34","No calibrated continuous scanning","Pressure shift / lock offset limits","Comb: any frequency, GPS-traceable","HCN still useful as a check"],d=2),
oral('g-o4',r"You add an optical single-sideband (SSB) modulator. What would it buy you, and what are the catches?",
r"""An SSB (IQ Mach–Zehnder) modulator shifts the optical frequency by the RF drive frequency over GHz ranges with fast response. That could extend the lock's actuator range far beyond the AOM's ±50 MHz, or provide calibrated frequency steps and scans for the wavelength-scanning measurement without retuning the laser. Catches: carrier and opposite-sideband suppression is finite (residual tones make parasitic beats and cyclic errors), it needs bias control against drift, there's insertion loss and polarization dependence (needs PM input), and its RF drive phase noise transfers to the light just as with an AOM.""",
["Shift = RF freq, GHz range, fast","Extends actuator range / calibrated scans","Finite carrier & image suppression → spurs","Bias drift control","Loss, polarization (PM)","RF phase noise transfer"],d=3),
]))
