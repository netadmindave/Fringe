from common import *

begin('bench-components', 'Optical Parts: Paddles, AOMs, Detectors', '🧩', '#36d399', '1.1.1',
      r"Fiber polarization paddles, the Brimrose fiber AOM (your lock actuator), the AeroDIODE free-space 80 MHz AOM and its driver, "
      r"and your InGaAs amplified photodetectors: how each works, what the settings and specs mean, correct configuration, limits, "
      r"and how to calculate power, beat amplitude and SNR through them.")

# =====================================================================
U('pad', 'Polarization paddles', '🌀',
  r"Stress birefringence as wave plates, the Poincaré sphere, how many loops, how to adjust for a beat, and why paddles can't hold polarization.")
L('pad-1', 'Three wave plates made of bent fiber', 10, r"""
# How a paddle works
Bending fiber squeezes it, and stress makes the glass **birefringent**: light polarized in the bend plane travels at a slightly different speed than light perpendicular to it. A coil of fiber is therefore a **wave plate**. Its retardance grows with the number of loops $N$ and shrinks with the loop diameter $D$:
$$\varphi=\frac{2\pi^2 a N d^2}{\lambda D},\qquad a=0.133\ (\text{silica}),\ d=\text{cladding diameter}.$$
Rotating the paddle rotates that wave plate's **fast axis** around the fiber.

## Three paddles = QWP, HWP, QWP
A standard three-paddle controller (Thorlabs FPC series) is loaded as quarter-wave, half-wave, quarter-wave:
1. The first QWP turns any elliptical input into linear.
2. The HWP rotates that linear state to any angle.
3. The last QWP turns it into whatever elliptical state the output needs.
Together they can reach **any** polarization from any input. Real paddles aren't exact λ/4 or λ/2 at every wavelength, so you iterate.

## The Poincaré sphere view
Every polarization is a point on a sphere: linear states on the equator, circular at the poles. A wave plate rotates the sphere about an axis on the equator (set by the paddle angle) by its retardance. Your job is to rotate the laser's point onto the point that best matches the comb (for a beat) or the PM fiber's axis (for the AOM).

Try it: rotate the paddles one at a time and watch the output point move toward the comb's state. The bar is the beat power.
[[widget:poincare]]

## What polarization does to a beat
Only the matching components interfere. For linear states at angle $\theta$:
$$P_\text{beat}\propto P_1P_2\cos^2\theta.$$
45° costs 3 dB, 60° costs 6 dB, 90° kills the beat. On the Poincaré sphere, a separation angle $\Theta$ gives $\cos^2(\Theta/2)$.

## How to adjust them
1. Watch a single number: beat peak height on the 8563E (fixed RBW, max hold, lock off), or optical power through a polarizer or PM component on a power meter.
2. Rotate paddle 1 to a maximum, then paddle 2, then paddle 3.
3. Repeat the cycle; it usually converges in 2–3 passes.
4. Don't pull the fiber tight in the grooves (adds loss and stress).

## The limit: paddles don't hold anything
Standard single-mode fiber (SMF-28) changes polarization with temperature, bending and vibration. Paddles set the state **now**; the fiber after them keeps drifting. Expect to re-optimize, and keep fibers taped down and away from air currents. **PM fiber** pins polarization to its slow axis instead, but only if light is launched onto that axis. The **polarization extinction ratio (PER)** says how well: 18 dB means about 1.6% of the power is in the wrong axis.

> **On your bench:** paddles before the Brimrose set how much light its PM input diffracts *and* how well the shifted light matches the comb at the coupler. With one set, maximize the beat; with two sets, use the first for AOM throughput (power meter) and the second for beat height.
""")
NQ('pa-1', r"Using $\varphi=2\pi^2aNd^2/(\lambda D)$ with $a=0.133$, $d=125\ \mu\text{m}$, $\lambda=1550$ nm and $D=56$ mm (FPC560), what is the retardance of one loop, in radians?",
   2*pi**2*0.133*(125e-6)**2/(1550e-9*0.056), 'rad',
   r"$2\pi^2(0.133)(1.25\times10^{-4})^2/(1.55\times10^{-6}\times0.056)=0.473\ \text{rad}$ per loop. A quarter wave ($\pi/2=1.571$ rad) needs about 3.3 loops; a half wave about 6.6.",
   "Plug in, keeping meters throughout.", tol=0.01)
NQ('pa-2', r"A fiber paddle's retardance per loop is $\varphi=2\pi^2aNd^2/(\lambda D)$ (per loop, N = 1) with $a=0.133$, cladding diameter $d=125\ \mu\text{m}$, $\lambda=1550$ nm. For the small paddles with loop diameter $D=27$ mm (FPC030), how many loops give a quarter wave ($\pi/2$)?",
   (pi/2)/(2*pi**2*0.133*(125e-6)**2/(1550e-9*0.027)), 'loops',
   r"Per loop: $2\pi^2(0.133)(1.25\times10^{-4})^2/(1.55\times10^{-6}\times0.027)=0.981$ rad. Loops for $\pi/2$: $1.571/0.981=1.60$. Smaller loops give more retardance per loop (but more bend loss).",
   "Retardance ∝ 1/D.", tol=0.02)
NQ('pa-3', r"The laser and comb are linearly polarized 60° apart at the coupler. How many dB is the beat power below its maximum?", -10*log10(cos(radians(60))**2), 'dB',
   r"$\cos^2 60°=0.25$, so $10\log_{10}0.25=-6.0$ dB. Paddles can recover all of it.",
   "Beat power ∝ cos²θ.", tol=0.01)
MC('pa-4', r"Why does a three-paddle controller use a quarter, half, quarter arrangement?",
   r"The first QWP linearizes, the HWP rotates, the last QWP sets any output state",
   r"The first QWP filters, the HWP amplifies, the last QWP removes the depolarization",
   r"The QWPs cancel each other, so the HWP alone rotates the polarization angle",
   r"Three equal plates average out wavelength errors, so any order works the same",
   r"QWP → linear, HWP → rotate the linear state, QWP → convert to the required elliptical state. That combination can map any input state to any output state on the Poincaré sphere.",
   "What does each plate do to the polarization state?")
TF('pa-5', r"Once you've optimized the paddles, the polarization at the coupler stays fixed indefinitely, as long as nobody touches the paddles.", False,
   r"Standard SMF after the paddles keeps changing polarization with temperature, stress and vibration. Paddles set the state at one moment; PM fiber (launched on axis) or periodic re-optimization is needed for stability.",
   "What does the fiber after the paddles do?")
NQ('pa-6', r"A PM fiber input has a polarization extinction ratio of 18 dB. What fraction of the power is in the wrong axis, in percent?", 100*10**(-18/10), '%',
   r"$10^{-1.8}=0.0158$, so about 1.6%. Higher PER means cleaner launch onto the slow axis.",
   "PER = 10·log10(P_right/P_wrong).", tol=0.01)
MC('pa-7', r"While adjusting paddles for the beat, what should you watch on the 8563E?",
   r"Peak height of the beat at a fixed RBW, lock off, max hold cleared often",
   r"Width of the beat at the narrowest RBW, lock on, video averaging on",
   r"Noise floor beside the beat at the widest RBW, lock on, peak detector",
   r"Frequency of the beat with the marker counter, lock off, sample detector",
   r"Polarization changes the beat amplitude, not its width or frequency. Fix RBW so the floor doesn't move, keep the lock off (amplitude changes loop gain), and use max hold to follow the drifting unlocked beat.",
   "Polarization changes which property of the beat?")
MC('pa-8', r"On the Poincaré sphere, what does turning one paddle do?",
   r"Rotates the state about an equatorial axis set by that paddle's angle",
   r"Moves the state toward the north pole by an amount set by the loops",
   r"Shrinks the state toward the center, lowering the degree of polarization",
   r"Rotates the state about the polar axis by twice the paddle's angle",
   r"A linear retarder rotates the sphere about an axis in the equatorial plane (its fast axis); turning the paddle changes that axis, while the loops set the rotation amount (retardance). Depolarization would move states inside the sphere, which ideal paddles don't do.",
   "Wave plates are rotations about axes on the equator.")

MC('pd-sim1', r"In the Poincaré-sphere simulator, why does moving a single paddle trace a circle on the sphere?",
   r"A paddle is a fixed wave plate whose fast axis you rotate, which turns the state about an axis on the equator",
   r"A paddle changes the retardance continuously, which moves the state along a meridian toward a pole",
   r"A paddle changes the optical power, which moves the state toward the center of the sphere",
   r"A paddle adds a fixed phase to both polarizations, which spins the state around the polar axis",
   r"Each paddle has fixed retardance (λ/4 or λ/2). Rotating it changes the axis direction $(\cos2\theta,\sin2\theta,0)$, and the state rotates about that axis by the retardance, so you sweep an arc. Power is not on the sphere; a common phase moves nothing.",
   "What stays fixed in a paddle, and what does rotating it change?", d=2)

# =====================================================================
U('brim', 'The Brimrose fiber AOM (lock actuator)', '🎚️',
  r"Acousto-optic frequency shifting, the 450 MHz ± 50 MHz driver, tuning vs modulation inputs, insertion loss and its roll-off, PM input and safety rules.")
L('brim-1', 'Your actuator, inside out', 11, r"""
# What an AOM does
An RF signal drives a piezo transducer on a crystal, launching a sound wave that forms a moving index grating. Light diffracting from that moving grating is **Doppler-shifted by exactly the RF frequency**:
$$\nu_\text{out}=\nu_\text{in}+m\,f_\text{RF},\qquad m=+1\ \text{or}\ -1.$$
Your Brimrose is a **fiber-coupled** unit centered at **450 MHz** with a driver tunable **±50 MHz** (400–500 MHz). Because the optical shift equals the RF frequency, changing the RF by 1 MHz moves the light by exactly 1 MHz. That makes it a clean, fast **frequency actuator** for the OPL.

## The driver's two inputs (don't mix them up)
| Input | What it is | Use |
|---|---|---|
| **Tuning voltage** | VCO frequency control (analog) | **OPL #2 output goes here** |
| **Modulation / trigger** | Amplitude gate, 0–5 V TTL (330 Ω, DC–50 MHz) | Leave unconnected or at +5 V |

If the modulation input sits near 0 V (e.g., an unused cable), the RF drops by about 26 dB and the diffracted light nearly disappears. Read your driver's test sheet for the actual voltage-to-frequency map before setting the OPL's output limits.

## Insertion loss and why it changes with frequency
- **Measured: 7.7 dB** at center (spec 8–10 dB), at 32 dBm RF, excluding connector losses.
- Diffraction efficiency depends on how well the Bragg condition is met. Moving the RF away from center changes the diffraction angle, so coupling into the output fiber drops. Over ±50 MHz expect up to about **3 dB more loss at the band edges** (worst case ≈ 11 dB with driver flatness).
- So the light reaching the coupler, the beat amplitude and the MZI power all vary a few dB as the lock moves the AOM across its range. Your lock-hop keeps it away from the very edges.

## PM input fiber
The AOM's fiber is polarization-maintaining (PER ~18 dB). Light must be launched on the right axis or efficiency drops. Paddles before it set this: maximize the AOM's output on a power meter.

## Speed
The light responds to an RF change once the new sound wave crosses the beam, tens of ns, and the VCO tunes fast. The loop bandwidth you can reach is set mostly by the OPL and cabling delays, not the AOM, which is why the AOM can follow fast laser noise that the laser's own tuning couldn't.

## Safety and good practice (from the manual)
- **Max optical power: 80 mW.** An EDFA in front must be turned down.
- **Never run the driver more than 15 s without the AOM or a 50 Ω load.**
- **Warm up 15 minutes** before measurements; efficiency and phase drift while heating.
- Use FC/APC on both ends; mating to FC/UPC costs several dB and damages faces.
- Monitor RF only through a directional coupler or a power-rated attenuator.
- Continuous operation is better than cycling: thermal cycling stresses the transducer bond more than steady running.

## Range is the real limit
±50 MHz is half the comb spacing in each direction, enough to reach any beat target. It's far less than the laser's hourly drift (hundreds of MHz to >1 GHz), hence hopping or offloading.
""")
MC('br-1', r"The Brimrose driver's RF frequency changes by +2 MHz. How does the diffracted light's optical frequency change (+1 order)?",
   r"It rises by exactly 2 MHz", r"It rises by about 4 MHz", r"It rises by 2 MHz times n_crystal", r"It stays fixed while the angle changes",
   r"First-order diffraction from a moving grating adds exactly the acoustic frequency to the light. The angle changes too (which is why loss rises at the band edges), but the frequency shift is exactly $f_\text{RF}$.",
   "Doppler shift from the moving grating.")
MC('br-2', r"Your OPL #2 output is connected to the wrong driver BNC and the lock does nothing but blink the light. Which input did you use?",
   r"The modulation/trigger input, which gates the RF amplitude",
   r"The tuning-voltage input, which sets the VCO frequency",
   r"The 50 Ω RF output, which drives the AOM transducer",
   r"The power input, which supplies the driver's amplifier",
   r"The modulation input is an amplitude gate (TTL, 0–5 V). Feeding it the servo voltage switches the RF on and off, blinking the diffracted light. The tuning-voltage input is the frequency actuator.",
   "Frequency vs amplitude input.")
NQ('br-3', r"With 7.7 dB insertion loss, what fraction of the input light leaves the Brimrose, in percent?", 100*10**(-7.7/10), '%',
   r"$10^{-0.77}=0.170$, so 17%. At the band edges (~11 dB) it's about 8%.",
   "10^(−loss/10).", tol=0.01)
MC('br-4', r"You measure much less light out of the AOM than the 7.7 dB loss predicts. Which is the most likely cause to check first?",
   r"Input polarization not on the PM axis; adjust the paddles for maximum output",
   r"RF frequency exactly at 450 MHz center; detune by 50 MHz for more output",
   r"Driver warmed up for over an hour; power-cycle it to reset efficiency",
   r"FC/APC connectors on both ends; switch to FC/UPC for lower loss",
   r"The input fiber is PM, so polarization mismatch is the classic extra loss. Also check the modulation input isn't near 0 V, the tuning voltage is near center, and connectors are clean FC/APC. Detuning to the edge adds loss; FC/UPC mated to APC loses several dB.",
   "What does a PM input demand?")
TF('br-5', r"Leaving the Brimrose driver powered for 30 s with nothing connected to its RF output is fine because it's only a few watts.", False,
   r"The manual says never more than 15 s without the AOM or a 50 Ω load. An open output reflects the power back into the amplifier.",
   "Where does the RF power go with no load?")
NQ('br-6', r"An EDFA after the laser gives 100 mW. How many dB of attenuation are needed before the Brimrose to stay at its 80 mW limit?", 10*log10(100/80), 'dB',
   r"$10\log_{10}(100/80)=0.97$ dB at minimum. In practice keep a margin of a few dB.",
   "10·log10(P_in/P_max).", tol=0.01)
MC('br-7', r"Why does the beat amplitude change by a few dB as the lock moves the AOM across 400–500 MHz?",
   r"Diffraction efficiency and fiber coupling fall off away from the Bragg center",
   r"The photodetector's responsivity changes with the optical frequency shift",
   r"The comb tooth power changes as the OPL moves to a different comb tooth",
   r"The spectrum analyzer's flatness error changes across the beat frequency",
   r"Off-center RF changes the diffraction angle and the Bragg match, so less light couples into the output fiber (≈3 dB at the edges). The optical frequency change (±50 MHz out of 193 THz) is far too small to affect detector responsivity.",
   "Bragg condition and output coupling.")
NQ('br-8', r"The driver delivers 32 dBm to the AOM. How many watts is that?", 10**(32/10)/1e3, 'W',
   r"$10^{3.2}\ \text{mW}=1585\ \text{mW}=1.58\ \text{W}$. To look at it on the 8563E (≤ +30 dBm), use at least a 20 dB, power-rated attenuator or a coupler.",
   "P(mW) = 10^(dBm/10).", tol=0.01)

# =====================================================================
U('aero', 'The AeroDIODE free-space AOM and driver', '💠',
  r"The 80 MHz shifter in the cryostat MZI sample arm: Bragg angle, beam size vs aperture, efficiency vs RF power, rise time, driver settings and the 10 MHz sync.")
L('aero-1', 'A fixed 80 MHz heterodyne shifter', 11, r"""
# Its job
In the cryostat Mach–Zehnder, the **AeroDIODE 1550FSAOM-80-0.5** shifts the sample-arm light by **80 MHz**. When the arms recombine, the detectors see an **80 MHz beat** whose **phase** carries the optical path difference (heterodyne instead of homodyne). That gets the signal away from DC drift and 1/f noise, keeps intensity changes from looking like phase, and gives the phase an unambiguous sign.

[[diagram:mzi]]


## Free-space Bragg AOM
Unlike the Brimrose, it's a bare TeO₂ crystal: you align a beam through it.
- **Bragg angle:** $\theta_B\approx\dfrac{\lambda f}{2v}$. With $v\approx4200$ m/s, $f=80$ MHz, $\lambda=1550$ nm: $\theta_B\approx15$ mrad; the 0th and 1st orders separate by $2\theta_B\approx30$ mrad (≈1.7°).
- Tilt the crystal so the input meets the Bragg angle; the +1 order brightens and the 0 order dims. Block or dump the 0 order.
- **Aperture: 0.5 mm.** The beam must fit, with margin. A Gaussian of radius $w$ through a circular aperture of radius $a$ transmits $T=1-e^{-2a^2/w^2}$. Keep the beam diameter at most about 2/3 of the aperture (≈0.33 mm) to lose almost nothing.
- **Efficiency:** for this family, 75–80% with an optimized beam. It follows
$$\eta=\sin^2\!\left(\frac{\pi}{2}\sqrt{\frac{P_\text{RF}}{P_\text{sat}}}\right),$$
rising with RF power to a maximum and then **falling** if overdriven.
- **Rise time:** $t_r\approx0.64\,d/v$ for beam diameter $d$: about 40 ns for a 250 µm beam. Irrelevant for a CW shifter, but it shows why focusing tighter makes faster modulators.
- **Optical power limits** are high (watts), far above your microwatts.

## The driver (RFAOM family)
| Setting/spec | Meaning | Correct use |
|---|---|---|
| Output frequency | 80 MHz (fixed, quartz) | Must match the AOM (80 MHz) |
| RF power | 0.1–3 W, set by a multi-turn screw | Raise slowly while watching +1 order power; stop at the maximum |
| Modulation input | TTL (T) or analog 0–5 V (A) | Hold at "on" for CW shifting |
| Output | 50 Ω SMA | **Never power up with the output open or shorted** |
| Supply | 24 V | Heatsink the driver |

## The 10 MHz sync version
The standard driver's 80 MHz comes from its own quartz oscillator, so its phase wanders relative to your GPS reference. Any drift of the 80 MHz phase looks exactly like optical phase in the MZI. The **SYNC** driver you're ordering should lock its 80 MHz to your GPS 10 MHz. Confirm with the vendor that the port is a **phase-lock reference input** (not an analog modulation input named "synchro"), what level it needs, and whether there's a low-level RF monitor output to use as the I/Q LO. Even locked, take the LO from the driver output (via a coupler) so remaining driver phase drift cancels in the demodulation.

## Why the phase reference matters so much
One cycle of 80 MHz phase error is $2\pi$ of interferometer phase, which is $1.55\ \mu\text{m}$ of optical path. A slow 80 MHz phase drift of a few degrees over a multi-hour cooldown would look like nanometers of sample path.
""")
NQ('ae-1', r"Estimate the Bragg angle $\theta_B=\lambda f/(2v)$ for 1550 nm, 80 MHz, $v=4200$ m/s, in mrad.", 1550e-9*80e6/(2*4200)*1e3, 'mrad',
   r"$1.55\times10^{-6}\times8\times10^7/8400=1.48\times10^{-2}$ rad $=14.8$ mrad. The +1 and 0 orders separate by about 30 mrad, so 1 m away they're 3 cm apart.",
   "θ_B = λf/(2v).", tol=0.01)
NQ('ae-2', r"A Gaussian beam of 0.4 mm diameter ($w=0.2$ mm) passes the 0.5 mm aperture ($a=0.25$ mm). What fraction is transmitted, $T=1-e^{-2a^2/w^2}$, in percent?",
   100*(1-exp(-2*0.25**2/0.2**2)), '%',
   r"$2a^2/w^2=2(0.0625)/0.04=3.125$; $T=1-e^{-3.125}=0.956$, so 95.6%. Clipping also distorts the beam and lowers diffraction efficiency, so aim smaller (≈0.33 mm).",
   "Compute the exponent first.", tol=0.01)
MC('ae-3', r"You raise the driver's RF power and the +1 order first brightens, then dims. What's happening?",
   r"Overdriving past the efficiency maximum, so light returns to the 0 order",
   r"Thermal lensing in the crystal, so the +1 order defocuses at high power",
   r"Detector saturation, so the power meter reads lower at high power",
   r"Driver compression, so its output drops when set above 3 W",
   r"$\eta=\sin^2(\frac{\pi}{2}\sqrt{P/P_\text{sat}})$ peaks at $P=P_\text{sat}$ and falls beyond it. Set the RF power at the maximum of the +1 order, not at the screw's limit.",
   "Look at the shape of η(P).")
TF('ae-4', r"It's fine to power up the AeroDIODE driver briefly with its RF output disconnected to check it turns on.", False,
   r"The manual warns not to power the output open or shorted: risk of permanent damage. Always connect the AOM or a 50 Ω load first.",
   "Same rule as the Brimrose.")
NQ('ae-5', r"An uncorrected 80 MHz phase drift of 3° appears as how many nm of optical path in the MZI at 1550 nm?", 3/360*1550, 'nm',
   r"Phase is shared one-to-one: $3°/360°\times1550\ \text{nm}=12.9\ \text{nm}$ of path. That's why the driver should be locked to GPS and the LO tapped from it.",
   "Fraction of a cycle × wavelength.", tol=0.01)
MC('ae-6', r"Why is the AeroDIODE shift useful in the MZI even though it's 'just' a fixed 80 MHz?",
   r"It turns the fringe into an 80 MHz beat whose phase carries the path, away from DC drift",
   r"It locks the laser to a comb tooth, so the MZI light is GPS-referenced at 80 MHz",
   r"It filters the comb light, so a single tooth reaches the MZI detectors at 80 MHz",
   r"It raises the optical power, so the MZI detectors reach shot-noise-limited SNR",
   r"Heterodyning moves the measurement to 80 MHz, where low-frequency drift and 1/f noise don't matter, intensity changes don't masquerade as phase, and the phase sign is unambiguous. Locking to the comb is OPL #2 and the Brimrose's job.",
   "Homodyne vs heterodyne.")
NQ('ae-7', r"Rise time $t_r\approx0.64\,d/v$: for a 0.33 mm beam and $v=4200$ m/s, in ns?", 0.64*0.33e-3/4200*1e9, 'ns',
   r"$0.64\times3.3\times10^{-4}/4200=5.0\times10^{-8}$ s $=50$ ns. For CW frequency shifting the rise time doesn't matter.",
   "Acoustic transit across the beam.", tol=0.01)
MC('ae-8', r"What should you confirm with AeroDIODE before relying on the 'SYNC' driver?",
   r"That the port is a reference input that phase-locks the 80 MHz to your 10 MHz",
   r"That the port is a TTL output that marks each 80 MHz cycle for your scope",
   r"That the port is an analog input that sets RF power from 0 to 5 V",
   r"That the port is a 24 V supply input that also synchronizes the fan",
   r"On some AeroDIODE drivers 'Synchro Input' means an analog/TTL modulation input. Feeding 10 MHz into that would modulate the RF, not lock it. Ask whether it's a phase-lock reference, what level/waveform it needs, and whether there's an RF monitor output for the LO.",
   "Names can mislead; what function do you need?")

DG('mzi')
DQ('azd', 'mzi', [
 ('Beam splitter 1', 'Splits the light into the two arms.',
  r"It splits the locked light into the sample arm and the reference arm."),
 ('Sample', 'Its optical path changes with temperature.',
  r"The sample's index $n(T)$ and length $L(T)$ set the phase you measure; $dn/dT$ is what you are after."),
 ('AeroDIODE AOM', 'Shifts one arm by 80 MHz.',
  r"The free-space AOM shifts the sample arm by 80 MHz, so the recombined light beats at 80 MHz (heterodyne)."),
 ('Beam splitter 2', 'Recombines the two arms.',
  r"Its two outputs carry the 80 MHz beat 180° apart."),
 ('180° combine', 'Subtracts the two detector signals.',
  r"Combining the two outputs 180° apart doubles the beat and cancels common intensity noise."),
 ('I/Q demodulator', 'Turns the 80 MHz beat into a phase.',
  r"Mixing with the AOM drive (as LO) in quadrature gives I and Q; $\varphi=\operatorname{atan2}(Q,I)$ tracks the optical path."),
 ('Rigol (GPS clock)', 'Records the result on a traceable time base.',
  r"The scope digitizes the outputs on the GPS-referenced clock."),
])

# =====================================================================
U('det', 'Your InGaAs amplified photodetectors', '🔆',
  r"Responsivity, transimpedance gain, bandwidth, NEP and noise, saturation, active area, the beat-amplitude formula, shot vs electronic noise and balanced detection.")
L('det-1', 'From photons to volts', 12, r"""
# The detector
Your MZI detectors are Thorlabs-style **150 MHz InGaAs amplified photodetectors** (PDA05CF2-class specs): a reverse-biased InGaAs PIN photodiode feeding a fixed-gain **transimpedance amplifier (TIA)**.

| Spec | Value | Meaning |
|---|---|---|
| Wavelength | 800–1700 nm | Covers 1550 nm |
| Responsivity $\mathcal R$ | 1.04 A/W at 1590 nm, ≈1.0 A/W at 1550 nm | Amps per watt of light |
| Gain $G$ | 5,000 V/A into 50 Ω; 10,000 V/A into high-Z | Volts per amp |
| Bandwidth | DC–150 MHz | Passes your 80 MHz beat |
| NEP | $1.26\times10^{-11}\ \text{W}/\sqrt{\text{Hz}}$ | Light that gives SNR = 1 in 1 Hz |
| Output noise | ~2 mV rms (full bandwidth) | Electronic noise floor |
| Active area | Ø0.5 mm | Focus the beam inside it |
| Max output | ≈5 V | Saturates near 1 mW at 50 Ω gain |

## DC level
$$V_\text{DC}=G\,\mathcal R\,P.$$
At 5,000 V/A and 1 A/W, 10 µW gives 50 mV. Read the DC level to check alignment and power.

## The beat
Two fields at $P_1$ and $P_2$, frequency difference $\Delta f$, polarization overlap $\eta_p$:
$$i(t)=\mathcal R\bigl[P_1+P_2+2\eta_p\sqrt{P_1P_2}\cos(2\pi\Delta f\,t+\varphi)\bigr].$$
The beat's **peak** current is $2\mathcal R\eta_p\sqrt{P_1P_2}$ and its voltage $V_\text{pk}=G\times$ that. Its RF power into 50 Ω is $V_\text{pk}^2/(2\cdot50)$. The beat grows with $\sqrt{P_1P_2}$: a strong local oscillator lifts a weak signal.

## Noise sources and which dominates
- **Electronic (TIA) noise:** current density $\text{NEP}\times\mathcal R\approx12.6\ \text{pA}/\sqrt{\text{Hz}}$.
- **Shot noise:** $\sqrt{2qI_\text{DC}}$ per $\sqrt{\text{Hz}}$; grows with light.
- **Laser intensity noise (RIN):** grows with $P$; common to both MZI outputs.

Shot noise beats the electronics only when $2qI>(\text{NEP}\,\mathcal R)^2$, i.e., $I\gtrsim0.5$ mA, about **0.5 mW** of light. At your microwatt levels the **TIA noise dominates**, so more light (or more gain) directly improves SNR.

## SNR in a bandwidth
$$\text{SNR}=\frac{\langle i_\text{beat}^2\rangle}{i_n^2B}=\frac{2\mathcal R^2\eta_p^2P_1P_2}{(\text{NEP}\,\mathcal R)^2B}\quad(\text{electronics-limited}).$$
After I/Q demodulation to a narrow bandwidth (Hz to kHz), the SNR is enormous even when the full-bandwidth beat looks small on the scope.

## Balanced combination
The two MZI outputs carry the beat 180° apart. Subtracting them (or combining with a 180° hybrid):
- the beat **doubles** (+6 dB signal power),
- common-mode intensity noise (RIN) **cancels**,
- uncorrelated electronic noise adds in power (+3 dB),
- net +3 dB SNR against electronic noise, plus the RIN rejection.

## Correct use
- 50 Ω termination for RF (gain 5,000 V/A); high-Z doubles the gain but the 150 MHz spec assumes 50 Ω.
- Keep the DC + beat peak below ~5 V; with your µW levels you're far below.
- Focus the beam into the Ø0.5 mm area (a short focal-length lens), or you lose light to clipping.
- Use a linear (not switching) ±12 V supply; switching supplies inject noise.
- Expect beats of a few mV to tens of mV: plan RF gain before the mixers and keep the scope at 50 Ω.
""")
NQ('de-1', r"5 µW reaches a detector with $\mathcal R=1.0$ A/W and $G=5000$ V/A (50 Ω). What DC voltage does it put out, in mV?", 5e-6*1.0*5000*1e3, 'mV',
   r"$V=G\mathcal RP=5000\times1.0\times5\times10^{-6}=25\ \text{mV}$.",
   "V = G·R·P.")
NQ('de-2', r"Two beams of 1.0 µW and 1.5 µW, perfectly matched in polarization, beat on that detector. What is the beat's peak voltage at 50 Ω, in mV?",
   5000*2*1.0*sqrt(1.0e-6*1.5e-6)*1e3, 'mV',
   r"$i_\text{pk}=2\mathcal R\sqrt{P_1P_2}=2\sqrt{1.5\times10^{-12}}=2.45\ \mu\text{A}$; $V_\text{pk}=5000\times2.45\ \mu\text{A}=12.2\ \text{mV}$.",
   "i_pk = 2R√(P1P2), then × G.", tol=0.01)
P1 = 1.0e-6
P2 = 1.5e-6
NQ('de-3', r"What RF power does that 12.2 mV-peak beat deliver into 50 Ω, in dBm?", 10*log10(((5000*2*1.0*sqrt(P1*P2))**2/(2*50))/1e-3), 'dBm',
   r"$P=V_\text{pk}^2/(2\times50)=(0.01225)^2/100=1.5\times10^{-6}\ \text{W}=1.5\times10^{-3}\ \text{mW}$, so $-28.2\ \text{dBm}$. That's what the 8563E should show.",
   "P = V_pk²/(2·50).", tol=0.005)
NQ('de-4', r"At what DC photocurrent does shot noise $\sqrt{2qI}$ equal the TIA noise $\text{NEP}\times\mathcal R=1.26\times10^{-11}$ A/√Hz? Give mA.", (1.26e-11)**2/(2*q)*1e3, 'mA',
   r"$I=(1.26\times10^{-11})^2/(2\times1.602\times10^{-19})=4.95\times10^{-4}\ \text{A}\approx0.50\ \text{mA}$, i.e., about 0.5 mW of light. Below that, electronics dominate.",
   "Square both sides: 2qI = (NEP·R)².", tol=0.01)
MC('de-5', r"At your microwatt power levels, which noise dominates these detectors?",
   r"The transimpedance amplifier's electronic noise",
   r"The photocurrent's shot noise from the light",
   r"The laser's relative intensity noise on the light",
   r"The spectrum analyzer's own displayed noise floor",
   r"Shot noise only overtakes the TIA noise near 0.5 mA (~0.5 mW). At µW levels the electronics dominate, so SNR improves directly with optical power (∝ P₁P₂ for the beat).",
   "Compare µW with the 0.5 mW crossover.")
MC('de-6', r"What does combining the two MZI outputs 180° out of phase do?",
   r"Doubles the beat and cancels common-mode intensity noise",
   r"Doubles the DC level and cancels the electronic noise",
   r"Halves the beat and cancels the shot noise of both",
   r"Doubles the noise and cancels the polarization drift",
   r"The beat terms are opposite in sign at the two outputs, so subtraction doubles them, while RIN on the DC terms is common and cancels. Uncorrelated electronic noise adds in power, giving +3 dB net SNR against it.",
   "Which parts are anti-correlated and which are common?")
NQ('de-7', r"A 0.5 mW beam is focused to a spot. Why must you worry, given the detector saturates at about 5 V output with 5000 V/A and 1 A/W? Compute the DC output in V.", 0.5e-3*1.0*5000, 'V',
   r"$V=5000\times1.0\times5\times10^{-4}=2.5\ \text{V}$. Add a beat peak of similar size and you're near the 5 V limit. Your µW levels are far from this, but an EDFA could get you there.",
   "V = G·R·P.")
TF('de-8', r"Using the detector into a 1 MΩ scope input doubles its gain to 10,000 V/A, but the 150 MHz bandwidth and clean response are specified for a 50 Ω load.", True,
   r"The output stage has 50 Ω series resistance, so high-Z sees twice the voltage. For RF beats, terminate in 50 Ω so levels match the spectrum analyzer and the response is as specified.",
   "Same voltage-divider idea as the scope lesson.")
NQ('de-9', r"With electronics-limited noise $\text{NEP}=1.26\times10^{-11}\ \text{W}/\sqrt{\text{Hz}}$, $P_1=1\ \mu\text{W}$, $P_2=1.5\ \mu\text{W}$, $\mathcal R=1$, what is the beat SNR in a 1 kHz bandwidth, in dB? Use $\text{SNR}=2P_1P_2/(\text{NEP}^2B)$.",
   10*log10(2*1e-6*1.5e-6/((1.26e-11)**2*1e3)), 'dB',
   r"$2(1.5\times10^{-12})/(1.588\times10^{-22}\times10^3)=1.89\times10^7$, so 72.8 dB. A small beat on the scope still gives a very clean phase after narrowband demodulation.",
   "Plug in; responsivity cancels when R = 1.", tol=0.005)
MC('de-10', r"Your MZI detector shows a much smaller DC level than your power budget predicts, but the power meter right before it agrees with the budget. The likely cause:",
   r"Beam larger than the Ø0.5 mm active area, so part of it misses",
   r"Responsivity at 1550 nm is ten times lower than at 1590 nm",
   r"Bandwidth limit of 150 MHz filters out the DC component",
   r"NEP is too high, so the DC level is buried in noise",
   r"If the light arrives but the detector doesn't see it, it's missing the small active area. Focus with a short lens. Responsivity at 1550 is only a few percent below peak; DC passes the TIA; NEP matters for small AC signals, not a DC level.",
   "Light arrives; detector doesn't see it all.")

# =====================================================================
U('budget', 'Power, polarization and SNR through the chain', '🧾',
  r"Building a power budget in dB, where polarization enters, the SNR you actually need, and a configuration checklist for every part.")
L('budget-1', 'Running the numbers end to end', 10, r"""
# Work in dB, add the losses
Start from the source in dBm and subtract each loss:
| Element | Typical loss |
|---|---|
| Mated FC/APC pair | ~0.3 dB each |
| Paddles | ~0.1 dB |
| Brimrose AOM | 7.7 dB center, ~11 dB at edges |
| 1×4 coupler port (incl. connectors) | ~7.4 dB |
| 50/50 coupler or beam splitter | 3 dB per output |
| Clipping at a 0.5 mm aperture | 0 to >6 dB, depends on beam size |

Count connector loss **per mated pair**, not per connector end. Measure power at a few points with a power meter and compare with the budget; the first place where they disagree is where to look.

## Polarization in the budget
Polarization doesn't change optical power, but it changes the **beat**: amplitude ∝ $\eta_p$, beat power ∝ $\eta_p^2$. Treat it as a separate line, "polarization overlap," with a few dB of allowance for drift in SMF.

## The SNR you need
- **For the OPL lock:** ~30 dB in 100 kHz at the OPL input (check on the 8563E).
- **For phase measurement:** the phase noise from additive noise is $\sigma_\varphi\approx1/\sqrt{2\,\text{SNR}}$ in the measurement bandwidth. For $\sigma_\varphi=1$ mrad you need SNR ≈ $5\times10^5$ (57 dB) in that bandwidth.
- Electronics-limited detectors mean SNR ∝ $P_1P_2$: 3 dB more light in each arm is 6 dB more SNR.

## Configuration checklist
**Paddles:** optimized for AOM throughput (power meter) and beat height (8563E); fibers taped down.
**Brimrose:** modulation input open or +5 V; tuning voltage from OPL #2 within limits; warmed up 15 min; ≤80 mW in; FC/APC.
**AeroDIODE:** beam ≤0.33 mm through the aperture, Bragg angle set, RF power at the efficiency maximum, 0 order dumped, driver never run open, 80 MHz locked to GPS (SYNC) with LO tapped from the driver.
**Detectors:** beams focused inside Ø0.5 mm, 50 Ω loads, linear supply, DC levels logged, outputs combined 180° for balance.
**Measure, don't assume:** replace every estimate in the budget with a measured or datasheet number as you go.
""")
NQ('bu-1', r"Laser at −4 dBm; losses: 0.3 (mating) + 0.1 (paddles) + 0.3 (mating) + 7.7 (AOM) + 0.3 (mating) + 7.4 (1×4 port). What reaches one 1×4 output, in dBm?", -4-0.3-0.1-0.3-7.7-0.3-7.4, 'dBm',
   r"Sum of losses: 16.1 dB. $-4-16.1=-20.1\ \text{dBm}\approx9.8\ \mu\text{W}$.",
   "Add the losses in dB, subtract from the source.", tol=0.002)
NQ('bu-2', r"For an rms phase noise of 1 mrad from additive noise, $\sigma_\varphi\approx1/\sqrt{2\,\text{SNR}}$. What SNR is needed, in dB?", 10*log10(1/(2*(1e-3)**2)), 'dB',
   r"$\text{SNR}=1/(2\sigma^2)=1/(2\times10^{-6})=5\times10^5$, so 57 dB in the measurement bandwidth. 1 mrad at 1550 nm is $1550/(2\pi)\times10^{-3}\approx0.25$ nm of path.",
   "Solve for SNR, then 10·log10.", tol=0.005)
MC('bu-3', r"Your measured power after the AOM is 6 dB below the budget, but before the AOM it matches. Which item belongs at the top of your checklist?",
   r"Polarization into the PM input, the modulation input, and the tuning voltage",
   r"The 1×4 coupler split ratio, the MZI beam splitter, and the detector gain",
   r"The laser's output power setting, its warm-up time, and its coherence control",
   r"The spectrum analyzer's attenuation, its RBW, and its reference level",
   r"The loss appears across the AOM, so check what changes AOM throughput: PM-axis launch (paddles), modulation input not near 0 V, RF near band center, and clean FC/APC connectors. Items downstream or upstream can't explain a drop that starts at the AOM.",
   "Where does the discrepancy start?")
TF('bu-4', r"With electronics-limited detectors, raising the light in both MZI arms by 3 dB raises the beat SNR by about 6 dB.", True,
   r"Beat power ∝ $P_1P_2$ and the noise doesn't depend on light (TIA-limited), so ×2 in each arm gives ×4 in SNR = 6 dB.",
   "SNR ∝ P₁P₂ when noise is fixed.")
MC('bu-5', r"How should connector losses be counted in a budget?",
   r"Once per mated pair, about 0.3 dB, not once per connector end",
   r"Twice per mated pair, since each connector end adds 0.3 dB",
   r"At the source and detector, since the others are included in part specs",
   r"Not at all, since FC/APC connectors have negligible loss at 1550 nm",
   r"Loss happens at the interface between two ferrules: one mating, one loss. Counting each end double-counts. Some components (like the 1×4 port spec) already include their connectors.",
   "Where does the light actually leave the core?")
OR('bu-6', r"Walk through how you'd verify that each part in the laser → AOM → coupler → MZI → detector chain is configured correctly before a cryogenic run.",
   r"""Measure power at the laser, after the paddles, after the Brimrose (adjust paddles for maximum; modulation input open or +5 V; tuning near center; 15 min warm-up) and after the 1×4, comparing with the budget. On the 8563E check the lock beat: SNR ≥ 30 dB in 100 kHz, image filtered, lock clean with modest servo bumps. In the MZI: beam ≤0.33 mm through the AeroDIODE aperture, Bragg angle and RF power at maximum +1 order, 0 order dumped, driver locked to GPS with LO tapped from the driver; detectors with beams focused inside Ø0.5 mm, 50 Ω loads, DC levels logged, outputs combined 180°. Check the 80 MHz beat level and SNR, then capture a test record on the GPS-referenced Rigol and confirm the phase is quiet and free of 2π jumps.""",
   ['Power at each stage vs budget', 'Paddles for AOM throughput and beat', 'Brimrose inputs and warm-up', 'Lock beat SNR and cleanliness on 8563E', 'AeroDIODE beam size, Bragg angle, RF power, 0 order dumped', 'Driver locked to GPS, LO from driver', 'Detectors focused, 50 Ω, DC logged, balanced', 'Test capture on GPS-locked scope'])
