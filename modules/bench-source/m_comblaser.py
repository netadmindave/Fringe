from common import *

begin('bench-comb-laser', 'Comb & Laser: Vescent FFC-100, SLICE-FPGA, SLICE-OPL, HP 8168D', '🌈', '#a07cff', '1.1.0',
      r"Your comb, its digital lock box, the offset phase-lock servos and the tunable laser: how each works, what every setting means, "
      r"what a correct configuration looks like, their limits, and how they fit together to put the laser on a GPS-referenced comb tooth.")

# =====================================================================
U('ffc', 'The Vescent FFC-100 comb', '🌈',
  r"Oscillator, amplifier, supercontinuum and f-2f; the front panel and power-up sequence; oscillator current, PZT and what 'mode-locked' really means.")
L('ffc-1', 'Inside the FFC-100', 11, r"""
# What's in the box
The FFC-100-100 is an erbium fiber frequency comb at $f_\text{rep}=100$ MHz, centered near 1560 nm.
1. **MLL-100 oscillator.** A mode-locked Er:fiber laser using a **SESAM** (semiconductor saturable absorber mirror) to start and hold mode-locking. It emits sub-100 fs pulses every 10 ns. Cavity length sets $f_\text{rep}$; a **PZT** (piezo) stretches the cavity to trim it.
2. **Amplifier (EDFA).** Boosts the pulses.
3. **Highly nonlinear fiber (HNLF).** Broadens the spectrum to more than an **octave** (supercontinuum, >30 mW total) so $f_\text{ceo}$ can be detected.
4. **f-2f interferometer and detectors.** Doubles the long-wavelength end and beats it with the short end to give $f_\text{ceo}$.
5. **$f_\text{opt}$ port and detector.** Combines comb light with an external laser and detects their beat. On your bench this is where the laser–tooth beat is made (through the ITU Ch.34 filter). The $f_\text{opt}$ input takes **under 1.5 mW**.

$$f_n=n\,f_\text{rep}+f_\text{ceo},\qquad n\approx\frac{193.4\ \text{THz}}{100\ \text{MHz}}\approx1.93\times10^6\ \text{at 1550 nm}.$$

## Three things to lock, two degrees of freedom
The comb has only two free parameters ($f_\text{rep}$, $f_\text{ceo}$). Vescent lets you stabilize any two of $f_\text{rep}$, $f_\text{ceo}$, $f_\text{opt}$:
- **Your bench:** $f_\text{rep}$ locked to GPS through a SLICE-OPL (OPL #1) acting on the PZT, and $f_\text{ceo}$ locked through the SLICE-FPGA acting on the oscillator pump current. Every tooth is then a known multiple of GPS.
- **Optical reference option:** lock $f_\text{opt}$ (a beat with an ultra-stable laser) instead of $f_\text{rep}$, for narrower teeth.

## Power-up sequence
1. Power on the FFC, the SLICE-FPGA and the references.
2. On the touchscreen, **System Off → Standby.** This starts temperature control of the pump diodes and the oscillator cavity. Wait until "Standby" stops blinking.
3. **Laser On.** The **mode-locked** indicator turns green.
4. Enable the **PZT servo** (PZT → "Full Range ×20") so the PZT can be driven by the lock.

## Front-panel parameters
| Parameter | What it does | Correct setting |
|---|---|---|
| Oscillator current | Pump power of the oscillator; also moves $f_\text{ceo}$ (and slightly $f_\text{rep}$) | Inside the range on your test sheet/CoC |
| Cavity temperature | Slow, large tuning of cavity length, so $f_\text{rep}$ | As shipped, or adjusted to center the PZT |
| PZT | Fast, small tuning of $f_\text{rep}$ | Mid-range at lock, not railed |

> **Warning from the manual:** the mode-lock indicator **can't detect CW breakthrough** (the oscillator lasing CW alongside, or instead of, pulsing). Keep the oscillator current inside the range given in your final test documentation. Outside it, the comb can look "on" but be wrong.

## Limits to remember
- Teeth are equally spaced in **frequency**: 100 MHz is 0.80 pm at 1550 nm.
- With an RF reference, tooth phase noise is the reference's multiplied by $n^2$: about +126 dB. Teeth are narrow in long-term average (GPS accuracy) but not narrow in short-term linewidth.
- Operating range 15–30 °C, humidity below 60%. Don't block the fans; airflow affects temperature control and $f_\text{rep}$ drift.
""")
MC('ff-1', r"What sets the FFC-100's tooth spacing, and which element trims it quickly?",
   r"The cavity length sets f_rep; the PZT trims it quickly",
   r"The HNLF length sets f_rep; the pump current trims it quickly",
   r"The SESAM recovery time sets f_rep; the TEC trims it quickly",
   r"The EDFA gain sets f_rep; the f-2f delay trims it quickly",
   r"Tooth spacing equals $f_\text{rep}=c/(n_gL_\text{cav})$ for a ring (or $c/2n_gL$ linear). A PZT stretching the fiber changes $L$ fast; cavity temperature changes it slowly over a larger range. Pump current mainly moves $f_\text{ceo}$.",
   "Round-trip time ↔ cavity length.")
NQ('ff-2', r"About which tooth number $n$ sits at ITU Ch.34, 193.414 THz, with $f_\text{rep}=100$ MHz? Ignore $f_\text{ceo}$; give $n$ in millions.", 193.414e12/100e6/1e6, 'million',
   r"$n=193.414\times10^{12}/10^8=1.93414\times10^6$. Knowing $n$ exactly needs a frequency reading better than ±50 MHz (half the spacing), which is why a wavemeter matters.",
   "n ≈ ν / f_rep.", tol=0.0005)
NQ('ff-3', r"How large is a 100 MHz tooth spacing in wavelength at 1550 nm? Give pm.", (1550e-9)**2*100e6/c*1e12, 'pm',
   r"$\Delta\lambda=\lambda^2\Delta\nu/c=(1.55\times10^{-6})^2\times10^8/(3\times10^8)=8.0\times10^{-13}\ \text{m}=0.80\ \text{pm}$. Your HP 8168D steps in 0.1 nm, which is 125 teeth per step.",
   "Δλ = λ²Δν/c.")
MC('ff-4', r"Why does the FFC-100 broaden its spectrum to more than an octave?",
   r"So f-2f can beat a doubled red tooth against a blue tooth and give f_ceo",
   r"So the f_opt port can lock lasers from 1000 to 2000 nm without filters",
   r"So the pulses shorten below 10 fs, which lowers the comb's phase noise",
   r"So the EDFA saturates more evenly, which flattens the power per tooth",
   r"$2f_n-f_{2n}=f_\text{ceo}$ needs light at both $f_n$ and $2f_n$, i.e., an octave. That's the only way to measure the carrier-envelope offset directly.",
   "What does the f-2f beat compute?")
TF('ff-5', r"A green mode-locked indicator guarantees the oscillator is pulsing correctly, whatever the oscillator current.", False,
   r"The manual warns that the indicator can't detect CW breakthrough. Keep the oscillator current inside the range given in your test documentation.",
   "Read the warning in the lesson.")
MC('ff-6', r"On your bench, which pair of comb parameters is locked, and to what?",
   r"f_rep to GPS through SLICE-OPL #1, and f_ceo through the SLICE-FPGA",
   r"f_opt to the HP 8168D through OPL #2, and f_rep through the SLICE-FPGA",
   r"f_ceo to GPS through SLICE-OPL #1, and f_opt through the SLICE-FPGA",
   r"f_rep and f_opt to GPS through the FPGA, with f_ceo left free-running",
   r"OPL #1 phase-locks $f_\text{rep}$ (on the PZT) to a GPS-referenced DDS; the FPGA locks $f_\text{ceo}$. OPL #2 then locks your laser's light to a tooth by moving the AOM. Locking $f_\text{opt}$ to your free-running laser would just make the comb follow it.",
   "Which two make every tooth a known multiple of GPS?")
NQ('ff-7', r"With $f_\text{rep}$ locked to GPS, a fractional error of $10^{-12}$ on $f_\text{rep}$ moves a 193.4 THz tooth by how many Hz?", 193.4e12*1e-12, 'Hz',
   r"$\delta f_n\approx n\,\delta f_\text{rep}=f_n\times10^{-12}=193\ \text{Hz}$. The comb transfers the reference's fractional accuracy to the optical domain.",
   "Fractional error is the same for every tooth.", tol=0.01)
NQ('ff-8', r"Tooth phase noise is the $f_\text{rep}$ reference's multiplied by $n^2$. With $n=1.934\times10^6$, how many dB higher is it?", 20*log10(1.934e6), 'dB',
   r"$10\log_{10}(n^2)=20\log_{10}(1.934\times10^6)=125.7\ \text{dB}$. An RF reference at −140 dBc/Hz becomes about −14 dBc/Hz on a tooth within the lock bandwidth, so teeth are broad short-term even though they're accurate long-term.",
   "20·log10(n).", tol=0.003)

# =====================================================================
U('fpga', 'The SLICE-FPGA (your "FPGA II")', '🧮',
  r"A dual-channel digital phase-lock box: digital down-conversion, the baseband IQ plot, offset DACs, VCO sign, gains and the slow loop.")
L('fpga-1', 'How a digital lock box works', 10, r"""
# What it does
The SLICE-FPGA is Vescent's **dual-channel digital offset phase-lock servo** that runs the comb's own locks (on your bench, $f_\text{ceo}$; it can also lock $f_\text{opt}$). It's controlled from a Python GUI on the PC.

## Digital down-conversion (DDC)
1. The beat (e.g., $f_\text{ceo}$) is digitized.
2. A **DDC** channel multiplies it by a digital reference at the target frequency and low-pass filters, giving complex **baseband** samples $I+jQ$.
3. If the beat sits at target + $\Delta f$, the baseband phasor rotates at $\Delta f$. If $\Delta f=0$ and the phase is locked, it sits still.

The **filter setting** (e.g., "Narrowband 6 MHz") is the DDC's low-pass. Narrower rejects more noise, but the beat must already be within that band to be seen.

## Reading the baseband IQ plot
| What you see | What it means |
|---|---|
| A clean **circle** | Beat is inside the filter band with steady amplitude, rotating at $\Delta f$. Ready to lock. |
| A small fuzzy blob near the origin | Beat outside the filter band, too weak, or absent |
| A thick ring | Beat present but noisy (low SNR) |
| A small stationary arc/point after locking | Phase locked; arc length shows residual phase noise |

The manual's procedure: move the actuator bias (**Offset DAC** slider, or the oscillator current on the FFC front panel for $f_\text{ceo}$) until the IQ plot is circular, then press **Lock**.

## Settings that matter
| Setting | Meaning | If wrong |
|---|---|---|
| Offset DAC 0 / 1 | DC bias on the actuator for channel 0 ($f_\text{ceo}$) / 1 ($f_\text{opt}$) | Beat outside filter; lock can't acquire |
| VCO sign | Sign of the feedback | Positive feedback: runs away to a rail |
| Kp (and I, D) | Loop gains (PID) | Too high: oscillation, servo bumps; too low: loose lock |
| DDC filter | Baseband bandwidth | Too narrow to see the beat, or too wide and noisy |

If the lock fails: **flip the VCO sign; if it still fails, lower Kp.** Then tune the PID to minimize **integrated phase noise**, starting from the software defaults.

## The slow loop
Fast actuators have small range. The **slow loop** watches the fast actuator (PZT) and moves a slow one (cavity temperature) to keep the PZT near its set-point (50 V by default) so it never rails. It talks to the FFC over a COM port. It's the same idea as your lock-hop: offload the fast actuator's average to something with more range.

> **Correct configuration, in short:** mode-locked, beat visible as a circle within the DDC filter, VCO sign correct, Kp below oscillation, slow loop keeping the PZT mid-range.
""")
MC('fg-1', r"In the SLICE-FPGA GUI, the baseband IQ plot shows a clean circle. What does that tell you?",
   r"The beat is inside the DDC filter band with steady amplitude, still rotating",
   r"The beat is phase-locked, so its phasor is fixed at one angle and amplitude",
   r"The beat is outside the DDC filter band, so mostly filtered noise is plotted",
   r"The beat has two equal frequency components that interfere into a circle",
   r"After down-conversion, a beat offset by $\Delta f$ from the reference becomes a phasor rotating at $\Delta f$. Steady amplitude traces a circle. Once locked, it stops rotating and collapses to a small arc or point.",
   "A rotating phasor of constant length traces what?")
MC('fg-2', r"You press Lock on the f_ceo channel and the actuator runs to a rail immediately. What's the first thing to change?",
   r"Flip the VCO sign", r"Raise Kp by 20 dB", r"Widen the DDC filter", r"Raise the oscillator current",
   r"Immediate runaway is the signature of positive feedback. The manual says: flip the VCO sign; if it still fails, lower Kp. Raising gain would make an unstable loop worse.",
   "Runaway = wrong sign.")
MC('fg-3', r"What does the DDC filter setting (e.g., 'Narrowband 6 MHz') control?",
   r"The low-pass bandwidth applied to the down-converted baseband signal",
   r"The RF bandwidth of the photodetector that produces the f_ceo beat",
   r"The bandwidth of the feedback signal sent to the oscillator current",
   r"The optical bandwidth of the filter in front of the f-2f detector",
   r"The DDC mixes the beat to baseband, then low-pass filters it. That filter sets how far from target the beat can be and still be seen, and how much noise gets in. It isn't the loop bandwidth or an optical filter.",
   "DDC = digital down-converter; then what?")
TF('fg-4', r"The slow loop keeps the fast PZT near its set-point by moving the cavity temperature, so the PZT doesn't run out of range.", True,
   r"A fast actuator with small range plus a slow actuator with large range is the standard pairing. The slow loop offloads the average correction, like your lock-hop software offloading the AOM.",
   "Fast-small vs slow-large actuators.")
MC('fg-5', r"Which knob moves f_ceo onto the reference before locking, according to the FFC manual?",
   r"Offset DAC 0, or the oscillator current on the FFC front panel",
   r"Offset DAC 1, or the cavity temperature on the FFC front panel",
   r"The VCO sign, or the PZT gain setting on the FFC front panel",
   r"The DDC filter, or the EDFA pump current on the FFC front panel",
   r"$f_\text{ceo}$ depends strongly on pump power. The CEO channel's Offset DAC 0 biases that actuator; adjusting oscillator current by hand does the same. Offset DAC 1 is the optical channel.",
   "f_ceo is controlled through pump power.")
MC('fg-6', r"You've locked f_ceo. How do you judge whether the PID settings are good?",
   r"Minimize the integrated phase noise of the locked beat",
   r"Maximize the proportional gain until the IQ circle grows",
   r"Maximize the DDC filter width until the arc disappears",
   r"Minimize the oscillator current while keeping lock",
   r"The manual's goal is lowest integrated phase noise (the spread of the locked phasor, or the area under the phase-noise spectrum). Too much gain adds servo bumps and raises it; too little leaves noise unsuppressed.",
   "What figure of merit summarizes a phase lock?")

# =====================================================================
U('opl', 'The SLICE-OPL offset phase-lock servo', '🔒',
  r"Signal path (prescaler, PFD, DDS), every screen and setting, the specs, and the step-by-step lock procedure.")
L('opl-1', 'How the SLICE-OPL locks a beat', 12, r"""
# Job
Hold an RF beat at a **target frequency** set by its internal DDS, by feeding back to an actuator. You have two:
- **OPL #1:** $f_\text{rep}$ (100 MHz photodetected pulse train) → target from DDS referenced to GPS → output to the FFC's PZT.
- **OPL #2:** laser–tooth beat (from the $f_\text{opt}$ detector, through your 50 MHz low-pass) → DDS target → output to the **Brimrose AOM driver's tuning voltage**.

## Signal path
1. **Input** (−10 to +10 dBm, 10 MHz–9.5 GHz). Choose the **frequency range**: low (<1 GHz), mid (<3 GHz) or high (<10 GHz). Use the smallest that fits.
2. **N1 prescaler:** divides the input; keep $f_\text{in}/N_1<175$ MHz.
3. **N2 divider** then the **phase-frequency detector (PFD)**. It compares the divided beat with the divided reference.
4. **Reference:** the internal **DDS** (clocked by its TCXO or an **external clock**, e.g., GPS 10 MHz) or an external reference (10–300 MHz, −10 to +10 dBm), divided by **M2**.
5. **PID loop filter** → output (±10 V range, with **user voltage limits**) → actuator.

[[diagram:opl-inside]]

A PFD acts as a **frequency** detector when the beat is far from target (it pushes the right way) and a **phase** detector once close. That's why your error swings through zero as the beat crosses the target.

## The screens
**Channel Detail:** beat readout ("---" if too weak or out of range), **target frequency**, **Invert**, output bars, **phase-error graph** (center line = zero, dotted = lock range), **Servo enable** (green = in lock range, white = close, flashing red = far out/railed), **Bias**, **Sweep** (OFF/ON/Tune/Tap Lock; 45 Hz triangle default) and **Range**.

**PLL settings (PID):**
| Setting | Meaning |
|---|---|
| Gain | Proportional gain $K_p$ (doesn't move the corners) |
| PI corner | Below this frequency the integrator dominates (OFF disables it); 50 Hz–5 MHz |
| PD corner | Above this frequency derivative (phase lead) dominates (OFF disables it); 150 Hz–6 MHz |
| LFGL | Low-frequency gain limit: caps integral gain at 20 dB above proportional, below $f_\text{PI}/10$ |
| Invert | Flips the error sign |
| Lock range | Error window counted as "locked" |

**AUX servo:** a second, slow integrator that drives the AUX output to hold the **PLL output** at a **set-point**. It's built for exactly the problem of a fast actuator with small range: AUX moves a slow, wide-range actuator so the fast one stays centered.

**Channel Settings:** monitor output (PFD error, divided beat, DDS reference or DDS output on the rear SMA), AUX on/off, which output Sweep drives, and the **PLL/AUX output voltage limits**.

**I/O:** front BNC inputs A/B are summed into the output (modulation); BNC outputs can show sweep, PLL/AUX output or phase error; **Trigger in** can hold the integrator (5 V TTL), useful while hopping.

## Lock procedure (from the manual)
1. Settings: set **output voltage limits for your actuator** (the Brimrose tuning input: within its allowed range), Sweep Channel = PLL.
2. Reference: PFD ref = DDS, DDS ref = internal or external GPS.
3. Set the **target frequency** (this auto-sets range, N1, N2, M2).
4. PLL/AUX toggle = PLL.
5. Sweep = **Tune**. Adjust **Bias** and **Range** until the error crosses zero; narrow and center. The crossing should go **high to low**; if not, press **Invert**.
6. Sweep = OFF, then **Servo enable**. Steady green = locked.

## Tuning the PID (manual's method)
Integral and derivative OFF → raise gain until it oscillates → back off ~20 dB → enable the PI corner (start low) → add PD only if needed. Watch servo bumps on the 8563E as you go.

## Specs to remember
| Spec | Value |
|---|---|
| Beat input | −10 to +10 dBm, 10 MHz–9.5 GHz |
| Output | ±10 V into 50 Ω loads |
| PI corners | 50 Hz–5 MHz (16 steps) |
| PD corners | 150 Hz–6 MHz (15 steps) |
| Open-loop bandwidth | > 8 MHz |
""")
NQ('op-1', r"Your laser–tooth beat is at 25 MHz and $-30\ \text{dBm}$. How many dB of RF gain do you need, at minimum, to reach the bottom of the SLICE-OPL's input range?", -10-(-30), 'dB',
   r"The input range starts at −10 dBm, so you need at least 20 dB. In practice aim for the middle of the range (around 0 dBm) and check SNR, not just level: an amplifier can't fix SNR lost earlier.",
   "Input range is −10 to +10 dBm.", tol=0.001)
MC('op-2', r"In Tune mode the error crosses zero going from low to high as the sweep raises the output. What should you do?",
   r"Press Invert so the crossing goes high to low", r"Raise the gain until the crossing reverses", r"Lower the PI corner to 50 Hz before locking", r"Turn on LFGL so the integrator holds the sign",
   r"The manual specifies a high-to-low crossing for the correct feedback sign. If it's the other way, press Invert. Gain, PI corner and LFGL don't change the sign.",
   "Which control flips the error sign?")
MC('op-3', r"What does the AUX servo do?",
   r"Slowly drives a second output to hold the PLL output at a set-point",
   r"Quickly drives the PLL output to hold the beat at the target frequency",
   r"Slowly sweeps the DDS target to follow a drifting beat frequency",
   r"Quickly clamps the PLL output so it stays inside the voltage limits",
   r"AUX is an integrator on the PLL output voltage: it moves another (slow, wide-range) actuator so the fast actuator stays near a set-point. It's the hardware version of offloading, if you have a second actuator to drive.",
   "AUX watches the PLL output, not the beat.")
MC('op-4', r"What does LFGL do on the SLICE-OPL?",
   r"Caps integral gain at 20 dB above proportional at low frequency",
   r"Caps proportional gain at 20 dB below integral at low frequency",
   r"Limits the output voltage to 20% of range at low frequency",
   r"Raises the PD corner by 20 dB to add phase lead at low frequency",
   r"Without LFGL the integrator's gain grows without bound toward DC, which can wind up and limit-cycle when the actuator saturates. LFGL clamps it below $f_\text{PI}/10$. On your bench it turned a beat smeared over ~60 MHz into a clean lock.",
   "Low-Frequency Gain Limit.")
NQ('op-5', r"An 80 MHz beat goes into the OPL. What is the smallest integer N1 that keeps $f_\text{in}/N_1$ below 175 MHz?", 1, '',
   r"$80/1=80<175$, so $N_1=1$. A 400 MHz input would need $N_1=3$ ($133$ MHz). Setting the target frequency picks these automatically.",
   "Check 80/N1 < 175.", tol=0.001)
MC('op-6', r"The Servo enable button flashes red. What state is the loop in?",
   r"Far outside the lock range, likely with the output railed",
   r"Inside the lock range, with the phase error near zero",
   r"Close to the lock range, while the integrator settles",
   r"Locked, but the AUX servo has reached its set-point",
   r"Green = inside lock range; white = close; flashing red = far outside, likely railed. Check sign, bias and whether the beat is present and strong enough.",
   "Green, white, flashing red: which is worst?")
MC('op-7', r"What's the manual's recommended starting order for tuning the PID?",
   r"I and D off, raise gain to oscillation, back off ~20 dB, then add PI",
   r"I and D on, lower gain from maximum until the servo bumps disappear",
   r"P off, raise the PI corner to maximum, then add gain until locked",
   r"D first at the highest corner, then I, then P until it oscillates",
   r"Find the proportional gain limit first (oscillation), back off about 20 dB for margin, then add integral gain with the PI corner, and derivative only if more phase margin is needed.",
   "Find the gain limit first.")
TF('op-8', r"A phase-frequency detector pushes in the right direction even when the beat is far from the target, which helps acquisition.", True,
   r"When the inputs differ in frequency, the PFD's output averages to the sign of the frequency difference, so it acts as a frequency discriminator until the beat is close enough to phase-lock.",
   "PFD = phase AND frequency detector.")
MC('op-9', r"Why set the PLL output voltage limits to match the Brimrose driver's tuning input?",
   r"So the servo can't drive the actuator outside its rated or useful range",
   r"So the DDS reference tracks the actuator's frequency-to-voltage curve",
   r"So the error signal is scaled to the actuator's tuning coefficient",
   r"So the beat input is attenuated when the actuator nears its edge",
   r"Limits protect the driver input and keep the servo within the range where the VCO actually tunes. They don't scale the error or affect the reference. Your lock-hop watches how close the output gets to these limits.",
   "What can a ±10 V output do to a 0–10 V input?")
NQ('op-10', r"With the PI corner at 50 Hz and LFGL on, below about what frequency is the integral gain clamped? Give Hz.", 50/10, 'Hz',
   r"The manual says LFGL applies below $f_\text{PI}/10=5\ \text{Hz}$.",
   "f_PI / 10.", tol=0.001)
OR('op-11', r"Explain, step by step, how you lock OPL #2 to put the AOM-shifted laser light on a comb tooth.",
   r"""Set PLL output limits to the Brimrose tuning input's range and Sweep channel = PLL. Reference: DDS, clocked from GPS. Enter the target (e.g., 25 MHz); the OPL picks range and dividers. Make sure the beat is −10 to +10 dBm with ≥30 dB SNR in 100 kHz, and that the 50 MHz low-pass removes the $f_\text{rep}-f_b$ image. PLL/AUX = PLL. Sweep = Tune; adjust Bias (AOM frequency) and Range until the error crosses zero high→low; press Invert if it's low→high. Sweep off, Servo enable. Green = locked; confirm on the 8563E that the beat sits at 25 MHz with sensible servo bumps. Tune: gain to oscillation, back off 20 dB, PI corner, LFGL on. Then the lock-hop software watches the PLL output near the limits.""",
   ['Output limits match the actuator', 'GPS-referenced DDS target', 'Beat level and SNR check, image filtered', 'Tune sweep: zero crossing high to low, Invert if needed', 'Enable servo; green means locked', 'Verify on the spectrum analyzer', 'PID: gain, back off, PI, LFGL'])

DG('opl-inside')
DQ('opd', 'opl-inside', [
 ('Beat input', 'Its level must sit between −10 and +10 dBm.',
  r"The RF beat being locked. Too weak gives cycle slips and a '---' readout; too strong distorts."),
 ('N1 prescaler', 'Divides first, so the frequency reaching the next stage stays under 175 MHz.',
  r"The prescaler keeps $f_\text{in}/N_1<175$ MHz. Dividing also divides phase excursions, which widens the capture range."),
 ('N2 divider', 'A second divider on the signal side, right before the comparison.',
  r"It divides the prescaled beat before the phase-frequency detector."),
 ('Phase-freq detector', 'Compares the divided beat with the divided reference.',
  r"The PFD steers by frequency when the beat is far from target and by phase once it is close, so the lock pulls in from far away."),
 ('M2 divider', 'Divides the reference side before the comparison.',
  r"The reference-side divider; the target frequency setting chooses it automatically."),
 ('DDS', 'This block sets the target frequency.',
  r"The direct digital synthesizer makes the reference frequency, so it sets where the beat is locked."),
 ('Reference (TCXO / GPS)', 'The clock that the target frequency is made from.',
  r"The DDS clock. With the GPS 10 MHz as external clock, the locked beat frequency is traceable."),
 ('PID loop filter', 'Turns the error signal into a correction.',
  r"Proportional, integral and derivative gain shape the loop: bandwidth, steady-state error and phase margin."),
 ('Output limits', 'Keeps the correction inside what the actuator can take.',
  r"User voltage limits stop the output from driving the AOM tuning input out of range."),
 ('Actuator (AOM tuning)', 'The physical thing the OPL output moves.',
  r"OPL #2 drives the Brimrose AOM driver's tuning voltage, which shifts the laser light."),
])

# =====================================================================
U('loop', 'Tuning locks and reading them', '🎯',
  r"PID in plain terms, integrator windup and LFGL, servo bumps, cycle slips, actuator range, and offloading the AOM.")
L('loop-1', 'Feedback you can see', 10, r"""
# The loop in one picture
Beat → PFD (error ∝ phase difference) → PID → actuator (AOM frequency) → beat. The loop gain $G(f)$ is the product of all of these. Where $|G|\gg1$ the loop suppresses noise by $|G|$; where $|G|=1$ (**unity-gain frequency**, the loop bandwidth) it stops helping.

## What each PID term buys
| Term | Does | Too much |
|---|---|---|
| P (gain) | Immediate correction, sets bandwidth | Oscillation near the bandwidth |
| I (PI corner) | Removes steady error, huge gain at low $f$ | Windup, slow oscillation, limit cycles |
| D (PD corner) | Phase lead near bandwidth, more margin | Amplifies high-frequency noise |

A phase lock is already "integrating" once (phase is the integral of frequency, and the AOM is a frequency actuator), so the loop has a natural $1/f$ slope. Adding the PI integrator makes it $1/f^2$ at low frequency: excellent tracking of drift, but less phase margin.

## Try it
Slide the loop bandwidth, PI corner and delay. Watch the servo bump grow as phase margin shrinks, and find the delay that makes the loop unstable.
[[widget:servo]]

## Windup and LFGL
When the actuator saturates (rail), the integrator keeps integrating error. When the beat comes back, the stored integral overshoots, and the loop can swing rail to rail (limit cycle). **LFGL** caps the low-frequency integral gain, so stored error stays bounded. **Trigger in → integrator hold** lets you freeze the integrator during a deliberate jump.

## Reading it on the 8563E
- **Servo bumps** at ± loop bandwidth: taller = less phase margin. If raising gain grows the bumps, back off.
- **Limit cycle:** sidebands at a fixed offset, or a smeared beat. Usually too much integral gain, windup, or actuator saturation.
- **Cycle slips:** the PFD loses a whole $2\pi$; on the spectrum the carrier looks fine but the phase record shows jumps. Low SNR is the usual cause. Count them in the scope phase data.

## Reading it on the OPL
The **phase-error graph** should sit flat on the center line inside the lock range. The **PLL output bar** shows where the actuator is. Drifting toward a limit means the laser is walking away; your lock-hop jumps before it hits the edge.

## Actuator range is a hard limit
The Brimrose moves the light ±50 MHz. The laser drifts 600 MHz to more than 1 GHz over hours. No gain setting fixes that; it needs offloading:
- **AUX servo** to a slow laser actuator (if the laser had an analog tuning input),
- or **lock-hop**: jump the target by 50 MHz (half the tooth spacing) when the output nears an edge, discard data around jumps.

> **Correct lock, summarized:** green indicator steady; error flat inside the range; output bar away from the limits; 8563E shows a narrow carrier at target with modest bumps and no periodic sidebands; scope phase record without $2\pi$ jumps.
""")
MC('lp-1', r"Raising the OPL gain makes the servo bumps on the 8563E grow taller. What does that tell you?",
   r"Phase margin is shrinking; back the gain off",
   r"Loop bandwidth is shrinking; raise the gain more",
   r"Beat SNR is improving; the floor is dropping",
   r"Integrator is winding up; lower the PI corner",
   r"Taller bumps mean the loop is closer to instability (less phase margin): it amplifies noise near unity gain. Back off a few dB.",
   "Bump height ↔ phase margin.")
MC('lp-2', r"The lock jumps between rails every few seconds after the beat briefly vanished. The most likely cause is:",
   r"Integrator windup while the actuator was saturated",
   r"Derivative gain amplifying high-frequency noise",
   r"Proportional gain too low to reach the target",
   r"DDS reference drifting with the GPS signal",
   r"While saturated the integrator kept accumulating error; when the beat returned, it overshot, causing rail-to-rail swings. LFGL or integrator hold (Trigger in) prevents this.",
   "What stores error while the output is stuck?")
NQ('lp-3', r"The AOM covers ±50 MHz. Your laser drifts 800 MHz in an hour. If you hop the lock 50 MHz each time, about how many hops per hour is that?", 800/50, 'hops',
   r"$800/50=16$ hops per hour, about one every 4 minutes. That's why throwing away a little data around each jump is cheap, while trying to widen the actuator isn't.",
   "Total drift ÷ hop size.")
TF('lp-4', r"Cycle slips can happen even when the spectrum analyzer shows a clean-looking locked carrier.", True,
   r"A slip is a sudden $2\pi$ jump; the averaged spectrum barely changes. Look for jumps in the unwrapped phase from a scope capture. Low SNR in the PFD bandwidth is the usual cause.",
   "Is a 2π jump visible in a power spectrum?")
MC('lp-5', r"Why does adding a PI integrator to a phase lock reduce phase margin?",
   r"The loop already integrates once, so a second integrator adds another 90° lag",
   r"The integrator raises the bandwidth, so the PFD's delay becomes dominant",
   r"The integrator lowers the gain, so the loop falls short of unity gain",
   r"The integrator adds noise, so the phase margin is masked by the floor",
   r"Phase is the integral of frequency, so a frequency actuator in a phase lock already gives $1/s$ (90° lag). An extra integrator adds another 90°, approaching 180°. Keep the PI corner well below the unity-gain frequency.",
   "Count the integrators.")
MC('lp-6', r"In a correct lock, where should the OPL's PLL output bar sit?",
   r"Away from both limits, with room to correct either way",
   r"At the upper limit, so drift tends to pull it downward",
   r"At the lower limit, where the AOM efficiency is highest",
   r"Exactly at 0 V, since the error signal must be zero",
   r"The output is the actuator command. Near a limit, the loop has no room left and will lose lock as the laser drifts. Zero error doesn't mean zero output: the output holds whatever the actuator needs.",
   "The output is the actuator command, not the error.")

MC('lp-sim1', r"In the servo simulator, you raise the loop delay at a fixed loop bandwidth. What happens first, before the loop goes unstable?",
   r"Phase margin drops and the servo bump near the unity-gain frequency grows",
   r"The unity-gain frequency moves lower and the servo bump disappears",
   r"Low-frequency noise suppression gets weaker while the bump stays the same",
   r"The free-running noise curve rises across all offsets",
   r"Delay adds phase lag $2\pi f\tau$ that grows with frequency. At the unity-gain frequency that eats phase margin, so noise is amplified there more (taller bump). When the margin reaches 0°, the loop oscillates. Gain far below the bandwidth is almost unchanged.",
   "Delay is pure phase lag that grows with frequency.", d=2)
MC('lp-sim2', r"In the servo simulator, moving the PI corner from far below the unity-gain frequency up close to it mainly…",
   r"cuts phase margin and makes the servo bump taller",
   r"raises the loop bandwidth to the PI corner frequency",
   r"removes the integrator so steady-state error returns",
   r"lowers the free-running noise of the laser itself",
   r"The PI zero adds up to 90° of extra lag below the corner. Near unity gain that lag reduces phase margin, so peaking grows. Kept a decade below, it adds low-frequency gain with little cost.",
   "The integrator's extra 90° lag extends up to its corner.", d=2)

# =====================================================================
U('hp8168', 'The HP 8168D tunable laser', '🔦',
  r"External-cavity design, range and power, resolution vs accuracy, coherence control, modulation, drift and mode hops, and correct settings for beating and locking.")
L('hp-1', 'What the 8168D can and can\'t do', 11, r"""
# Architecture
The HP 8168D is an **external-cavity tunable laser**: an InGaAsP gain chip with a grating in an external cavity. Rotating the grating (and adjusting the cavity length together) tunes the wavelength. A long external cavity gives a narrow linewidth.

## Specs that matter (HP 8168D)
| Spec | Value |
|---|---|
| Range | about 1490–1565 nm |
| Output power | about −4 dBm (0.4 mW) over most of the range |
| Wavelength step (your 8168D) | 0.1 nm (≈12.5 GHz at 1550 nm); the 8168E/F step in 1 pm (≈125 MHz) |
| Absolute accuracy | a few tenths of a nm at best (≈±0.1 nm class): tens of GHz |
| Linewidth, coherence control **off** | ~100 kHz class |
| Effective linewidth, coherence control **on** | 50–500 MHz (deliberately broadened) |
| Laser class | 1 (low power) |

## Resolution vs accuracy vs stability
- **Resolution** (0.1 nm on the 8168D): the smallest step you can command. At 1550 nm, 0.1 nm = 12.5 GHz = **125 comb teeth** and 125 times the AOM's ±50 MHz range. GPIB steps are only for coarse placement inside the ITU Ch.34 window; they can't re-center a lock. (The 8168E/F step in 1 pm, 125 MHz, which is still more than one tooth.)
- **Accuracy**: how close the displayed wavelength is to the truth, about 0.1 nm = 12.5 GHz. That's why you need a wavemeter (better than ±50 MHz) to know which tooth you're on.
- **Stability**: how much it wanders when left alone. HP quotes ~100 MHz-class over an hour at constant temperature for the family; you've seen 600 MHz to over 1 GHz in practice, plus 200–300 MHz in 15 minutes to an hour. Temperature, air currents and fiber movement all matter.

## Coherence control: must be OFF
Coherence control dithers the laser to broaden its effective linewidth to 50–500 MHz, which suppresses interference fringes in component testing. For heterodyne beats, locking and interferometry it would **destroy** the beat. Make sure it's off.

## Modulation
The 8168D has internal and external **amplitude** modulation (for chopped measurements). It has no fast analog **frequency** input like the TUNICS FSC, which is why the AOM is your actuator. Don't put the OPL output on the modulation input: it modulates power, not frequency.

## Tuning behavior
- After a wavelength step the grating needs time to settle (hundreds of ms to seconds for larger steps). Take data only after settling.
- External-cavity lasers can **mode-hop**: the frequency jumps by a cavity mode spacing instead of tuning smoothly. A sudden jump of the beat (often hundreds of MHz to GHz) or a step in power is the sign.
- Output power varies with wavelength; set power with the built-in control, and remember the beat amplitude scales with $\sqrt{P}$.

## Correct configuration for your lock
1. Warm up (≥1 h) with the output on; the drift is worst early.
2. Coherence control **off**; modulation **off**.
3. Set wavelength by GPIB near 1550.12 nm (ITU Ch.34). With 0.1 nm (12.5 GHz) steps there are only about eight settings inside the 100 GHz filter; pick the one that puts the light near its center, then let the AOM lock to whichever tooth is closest.
4. Power: enough for ≥30 dB beat SNR after the AOM's 8–11 dB loss, without exceeding downstream limits.
5. Leave the fiber still, shield from air currents; every meter of moving fiber is a phase/frequency disturbance.

> **Committee-style summary:** the 8168D gives a clean, narrow, tunable line but not an accurate or stable absolute frequency. The comb supplies accuracy; the AOM lock supplies stability; the wavemeter tells you which tooth.
""")
NQ('hp-1', r"Your 8168D steps in 0.1 nm. How many GHz is one step at 1550 nm?", c*0.1e-9/(1550e-9)**2/1e9, 'GHz',
   r"$\Delta\nu=c\,\Delta\lambda/\lambda^2=3\times10^8\times10^{-10}/(1.55\times10^{-6})^2=12.5\ \text{GHz}$. One GPIB step is 125 comb teeth and 125 times the AOM's ±50 MHz range, so GPIB tuning is only coarse placement.",
   "Δν = cΔλ/λ².", tol=0.01)
MC('hp-2', r"Why must coherence control be off for your beat and lock?",
   r"It broadens the effective linewidth to 50–500 MHz, smearing the beat",
   r"It shifts the wavelength by 0.1 nm, moving the beat out of the filter",
   r"It modulates the output power at 100%, chopping the beat on and off",
   r"It narrows the linewidth below 1 kHz, making the lock too sensitive",
   r"Coherence control deliberately dithers the laser so interference averages out in component tests. A 50–500 MHz effective linewidth would spread the beat across the whole band.",
   "What is coherence control designed to suppress?")
NQ('hp-3', r"How many ITU Ch.34 positions does a 0.1 nm step give you? The filter is 100 GHz wide; count the 12.5 GHz steps that fit.", 100/(c*0.1e-9/(1550e-9)**2/1e9), 'steps',
   r"$100\ \text{GHz}/12.5\ \text{GHz}=8$ steps. You choose the one closest to the filter center; the lock then holds the AOM-shifted light on whichever tooth is nearest. Knowing which tooth (out of about 1000 in the filter) still needs a wavemeter, since the laser's absolute accuracy is also around 0.1 nm.",
   "Filter width ÷ step size.", tol=0.01)
MC('hp-4', r"Your beat suddenly jumps by about 1 GHz and the optical power steps slightly. The most likely cause is:",
   r"A mode hop of the external-cavity laser", r"A cycle slip of the OPL phase detector",
   r"A change of the comb's f_ceo by one tooth", r"An image from the spectrum analyzer's mixer",
   r"A mode hop jumps the laser by a cavity mode spacing (often GHz) and can step the power. A cycle slip is a $2\pi$ phase jump, not a frequency jump; $f_\text{ceo}$ changes wouldn't move by 1 GHz.",
   "Sudden frequency jump + power step.")
TF('hp-5', r"The 8168D's external modulation input can be used as a fast frequency actuator for the OPL lock.", False,
   r"Its modulation is amplitude modulation. It has no fast analog frequency input, which is why the Brimrose AOM is the actuator.",
   "Amplitude or frequency?")
MC('hp-6', r"Which statement about your 8168D's tuning is correct?",
   r"Its 0.1 nm step is 12.5 GHz, so GPIB can place it in the filter but not re-center a lock",
   r"Its 0.1 nm step is 125 MHz, so GPIB can hop the lock to the next comb tooth on demand",
   r"Its 0.1 nm step is 1.25 GHz, so GPIB can re-center the AOM after every lock hop",
   r"Its 0.1 nm step is 12.5 MHz, so GPIB can replace the AOM as the lock actuator",
   r"$c\times0.1\ \text{nm}/\lambda^2=12.5$ GHz: 125 teeth and far more than the AOM's ±50 MHz. GPIB steps only place the laser inside the 100 GHz Ch.34 window; drift is handled by the AOM lock and hopping. (The 8168E/F step in 1 pm, 125 MHz.)",
   "Convert 0.1 nm to frequency first.")
NQ('hp-7', r"The laser puts out −4 dBm. After 11 dB of AOM loss (worst case) and a 3 dB coupler, what reaches the beat detector, in µW?", 1e3*10**((-4-11-3)/10), 'µW',
   r"$-4-11-3=-18\ \text{dBm}=10^{-1.8}\ \text{mW}=15.8\ \mu\text{W}$. Every dB here costs beat SNR, so connectors, paddles and the AOM's position in its band matter.",
   "Add the dB, then convert.", tol=0.01)

# =====================================================================
U('chain', 'Putting the lock chain together', '🔗',
  r"From laser to locked light: tooth arithmetic, beat sign, choosing the DDS target, filtering the image, and where each instrument fits.")
L('chain-1', 'One equation for the whole bench', 10, r"""
# The chain
HP 8168D → paddles → **Brimrose AOM** (+$f_\text{AOM}$, 400–500 MHz) → coupler with comb light → **ITU Ch.34 filter** → $f_\text{opt}$ detector → beat → **50 MHz low-pass** → **OPL #2** → AOM driver tuning voltage.

[[diagram:lock-chain]]


The light leaving the AOM is what's locked:
$$\nu_\text{out}=\nu_\text{laser}+f_\text{AOM}=n f_\text{rep}+f_\text{ceo}\pm f_\text{target}.$$
The laser itself still drifts; the AOM absorbs the drift (within ±50 MHz) so $\nu_\text{out}$ stays on the tooth + offset. Your experiment gets light from after the AOM.

## Knowing every term
| Term | Known from | Uncertainty |
|---|---|---|
| $f_\text{rep}$ | OPL #1 DDS, GPS | GPS-level |
| $f_\text{ceo}$ | FPGA lock target | Exact (sign must be known) |
| $f_\text{target}$ | OPL #2 DDS | Exact |
| $n$ | Wavemeter reading ÷ $f_\text{rep}$ | Needs < ±50 MHz reading |
| ± sign | Beat direction test | Must be determined |

## Finding the sign of the beat
Increase the laser (or AOM) frequency slightly and watch the beat. If $f_b$ **rises**, the light is **above** the tooth (+); if it **falls**, it's below (−). Or step $f_\text{rep}$ slightly: the tooth moves by $n\,\delta f_\text{rep}$ and the beat moves the opposite way if the light is above.

## Choosing the target frequency
- Keep it away from DC and 1/f noise, and from $f_\text{rep}/2=50$ MHz, where the beat and its image $f_\text{rep}-f_b$ meet.
- 25 MHz is a sensible choice: the image sits at 75 MHz, cleanly removed by your 50 MHz low-pass.
- The target must be inside the OPL range (≥10 MHz).

## Why the image filter matters
Without it, both 25 MHz and 75 MHz reach the PFD. The OPL could lock to the wrong one, or the second one could corrupt the phase detector. The 50 MHz low-pass guarantees only one beat.

## Hopping
When the OPL output nears a limit, step the target so the lock moves to the equivalent point on the other side (with a 100 MHz tooth spacing and ±50 MHz AOM range, jumps of 50 MHz keep the AOM inside its band), wait, and mark the data. Because every term above is known, $\nu_\text{out}$ remains known after each hop.

## What each instrument confirms
- **8563E:** beat present, SNR ≥ 30 dB in 100 kHz, image removed, lock clean.
- **Rigol:** phase records, cycle slips, long-term behavior.
- **Wavemeter (when you have it):** $n$.
""")
NQ('ch-1', r"Light at 193.414 000 025 THz; $f_\text{rep}=100$ MHz, $f_\text{ceo}=0$. What beat frequency do you see against the nearest tooth, in MHz?",
   ((193.414000025e12) % 100e6)/1e6, 'MHz',
   r"$193{,}414{,}000{,}025\ \text{MHz}$ modulo 100 MHz leaves 25 MHz: the light is 25 MHz above tooth $n=1{,}934{,}140$. Against the next tooth up it's 75 MHz below (the image).",
   "Take the remainder after dividing by f_rep.", tol=0.001)
MC('ch-2', r"You nudge the laser frequency up and the beat falls from 25 MHz to 24 MHz. Where is the light relative to the tooth?",
   r"Below the tooth: ν = n f_rep + f_ceo − f_b", r"Above the tooth: ν = n f_rep + f_ceo + f_b",
   r"Exactly on the tooth: the beat is an image", r"Above the next tooth: ν = (n+1) f_rep + f_b",
   r"If raising $\nu$ lowers $f_b$, then $f_b=f_n-\nu$: the light is below the tooth. Light above the tooth would give a beat that rises with $\nu$.",
   "Does f_b rise or fall as ν rises?")
MC('ch-3', r"Why is 25 MHz a better OPL target than 48 MHz on your bench?",
   r"At 48 MHz the image f_rep − f_b sits at 52 MHz, too close to filter out",
   r"At 48 MHz the OPL needs an N1 prescaler that adds phase noise to the lock",
   r"At 48 MHz the photodetector's response is 3 dB lower than at 25 MHz",
   r"At 48 MHz the Brimrose AOM runs out of range before the laser drifts",
   r"The beat and its image are symmetric about 50 MHz. At 48 MHz the image is at 52 MHz, only 4 MHz away; a 50 MHz low-pass can't separate them. At 25 MHz the image is at 75 MHz, easily removed.",
   "Where's the image for each choice?")
MC('ch-4', r"In your lock, what is actually held on the comb tooth?",
   r"The AOM-shifted light, while the laser itself still drifts",
   r"The laser's own output, while the AOM frequency stays fixed",
   r"The comb tooth, which the OPL moves to follow the laser",
   r"The AOM drive frequency, which stays fixed at 450 MHz",
   r"The OPL moves the AOM frequency so that laser + AOM stays at tooth + offset. The laser drifts freely (within the AOM's ±50 MHz). That's why the experiment's light must be taken after the AOM.",
   "Which frequency appears in the beat?")
NQ('ch-5', r"The locked light is at $n f_\text{rep}+f_\text{target}$ with $n=1{,}934{,}140$, $f_\text{rep}=100$ MHz, $f_\text{ceo}=0$, $f_\text{target}=+25$ MHz. What is the optical frequency in THz?",
   (1934140*100e6+25e6)/1e12, 'THz',
   r"$1{,}934{,}140\times100\ \text{MHz}+25\ \text{MHz}=193{,}414{,}025\ \text{MHz}=193.414025\ \text{THz}$.",
   "ν = n·f_rep + f_ceo + f_target.", tol=1e-9)
OR('ch-6', r"Your committee asks: 'How do you know the absolute frequency of the light in your interferometer?' Answer for your bench.",
   r"""The light after the AOM is phase-locked to a comb tooth plus a known offset: $\nu=n f_\text{rep}+f_\text{ceo}\pm f_\text{target}$. $f_\text{rep}$ is locked to a GPS-referenced DDS (OPL #1), $f_\text{ceo}$ is locked by the FPGA, and $f_\text{target}$ is set by OPL #2's DDS, so all RF terms are traceable to GPS. The sign comes from moving the laser and watching the beat direction. The tooth number $n$ needs a coarse frequency reading better than ±50 MHz (a wavemeter like the WA-7600); the 8168D's own ~0.1 nm accuracy isn't enough. The ITU Ch.34 filter restricts which teeth can beat, and a 50 MHz low-pass picks one of the two beats. During hops the target steps by known amounts, so ν stays known.""",
   ['Comb equation with offset', 'f_rep locked to GPS', 'f_ceo locked', 'Target from DDS', 'Sign from beat direction', 'Tooth number from wavemeter better than ±50 MHz', 'Image filtering', 'Hops keep ν known'])

DG('lock-chain')
DQ('chd', 'lock-chain', [
 ('Polarization paddles', 'Sets the polarization before a part that cares about it.',
  r"The paddles align polarization for the Brimrose AOM and for the beat with the comb; beat power follows the polarization overlap."),
 ('Brimrose AOM', 'Shifts the light by a few hundred MHz and is the fast actuator.',
  r"The fiber AOM adds its drive frequency (+400 to 500 MHz) to the light. The lock moves this shift."),
 ('AOM driver (VCO)', 'Its tuning voltage comes from the servo.',
  r"A voltage-controlled oscillator: OPL #2 output sets the RF frequency that drives the AOM."),
 ('3 dB coupler', 'Puts two lights on one fiber so they can beat.',
  r"It combines the shifted laser light with the comb light."),
 ('FFC-100 comb', 'The frequency ruler.',
  r"The comb gives teeth at $f_\text{ceo}+n f_\text{rep}$; the laser is locked to an offset from the nearest tooth."),
 ('ITU Ch.34 filter', 'Throws away comb light far from the laser.',
  r"The optical bandpass keeps only teeth near the laser, so the detector isn't saturated by the whole comb and far teeth add no noise."),
 ('f_opt photodetector', 'Converts the optical beat into an RF signal.',
  r"It outputs the beat between the laser and the comb teeth that reach it."),
 ('50 MHz low-pass', 'Lets the wanted beat through and blocks the beats with other teeth.',
  r"With $f_\text{rep}$ = 100 MHz, beats with the other neighboring teeth land above 50 MHz; the low-pass removes them before the OPL."),
 ('SLICE-OPL #2', 'Compares the beat with a DDS target and drives the actuator.',
  r"The offset phase lock: PFD against the DDS target, then PID, then the AOM driver tuning input."),
 ('GPS 10 MHz', 'Makes every frequency in the chain traceable.',
  r"The reference that clocks the OPL DDS, so the locked offset is known absolutely."),
])
