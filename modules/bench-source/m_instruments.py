from common import *

begin('bench-instruments', 'RF Instruments: HP 8563E & Rigol MHO5104', '📡', '#ffb020', '1.1.0',
      r"How your spectrum analyzer and oscilloscope work inside, what every important setting does and what it costs you, "
      r"how to read their output correctly, and their real limits. Includes dB/dBm/linear units, sampling and aliasing, "
      r"and how to set both instruments up for beat notes, locks and phase-noise captures on your bench.")

# =====================================================================
U('units', 'dB, dBm, dBc and linear units', '🔢',
  r"Why RF people talk in decibels, how dBm relates to volts in 50 Ω, and the traps (10 vs 20 log, 1 MΩ inputs, noise per Hz).")
L('units-1', 'Decibels without the confusion', 9, r"""
# Why logarithms?
Your signals span enormous ranges. A locked beat might be $-20\ \text{dBm}$ while the noise floor next to it is $-110\ \text{dBm}$, a power ratio of $10^9$. On a linear axis the noise would be invisible. On a log axis both fit on one screen, and **multiplying gains becomes adding dB**.

## The two definitions
A decibel always compares **powers**:
$$\text{ratio in dB} = 10\log_{10}\frac{P_2}{P_1}$$
Because $P\propto V^2$ in a fixed impedance, the same ratio written with voltages is
$$10\log_{10}\frac{V_2^2}{V_1^2}=20\log_{10}\frac{V_2}{V_1}.$$
So **10 log for power, 20 log for voltage or current**. Both give the same dB number for the same physical change.

| Change | Power ratio | Voltage ratio |
|---|---|---|
| +3 dB | ×2 | ×1.41 |
| +6 dB | ×4 | ×2 |
| +10 dB | ×10 | ×3.16 |
| +20 dB | ×100 | ×10 |

## Absolute units: a dB with a reference
- **dBm**: power relative to 1 mW. $P_\text{dBm}=10\log_{10}(P/1\,\text{mW})$. So $0\ \text{dBm}=1\ \text{mW}$, $-30\ \text{dBm}=1\ \mu\text{W}$.
- **dBV**: rms voltage relative to 1 V. $20\log_{10}(V_\text{rms}/1\,\text{V})$.
- **dBc**: relative to the carrier. "Spurs at $-60\ \text{dBc}$" means 60 dB below your beat.
- **dBc/Hz**: noise density relative to the carrier, per hertz of bandwidth. This is how phase noise $\mathcal L(f)$ is quoted.
- **dBm/Hz**: absolute noise density. Thermal noise at 290 K is $kT=-174\ \text{dBm/Hz}$.

## From dBm to volts in 50 Ω
Your RF chain is 50 Ω. Then
$$P=\frac{V_\text{rms}^2}{50\ \Omega},\qquad V_\text{rms}=\sqrt{50\,P},\qquad V_\text{pp}=2\sqrt2\,V_\text{rms}\ \ (\text{for a sine}).$$
$0\ \text{dBm}$ is $0.224\ \text{V}_\text{rms}=0.632\ \text{V}_\text{pp}$. Memorize that one, and every 20 dB is a factor of 10 in voltage: $-20\ \text{dBm}\approx 63\ \text{mV}_\text{pp}$, $-40\ \text{dBm}\approx 6.3\ \text{mV}_\text{pp}$.

In 50 Ω, $P_\text{dBm}=P_\text{dBV}+13.0$.

[[widget:db]]

## Trap: the 1 MΩ input
A 50 Ω source (your photodetector, a mixer, a generator) into a **1 MΩ** scope input is not terminated. The voltage you see is about **twice** the voltage it would deliver into 50 Ω, and the "power" you'd compute from it is 6 dB high. For RF work on the Rigol, select **50 Ω** input or put a feed-through terminator on it. The spectrum analyzer is always 50 Ω.

## Trap: noise is per bandwidth
A sine has all its power at one frequency; noise is spread out. If the noise density is $N_0$ (dBm/Hz), the noise power in a bandwidth $B$ is
$$N = N_0 + 10\log_{10}(B/1\,\text{Hz}).$$
That's why the spectrum analyzer's noise floor moves when you change RBW but a clean sine does not. SNR numbers **must** quote the bandwidth: "30 dB SNR in 100 kHz RBW" is the same signal as "80 dB in 1 Hz."

## Adding powers in dB
You can't add dB values directly. Two equal uncorrelated noises at $-90\ \text{dBm}$ sum to $-87\ \text{dBm}$ (power doubles, +3 dB). Convert to linear, add, convert back.

> **Bench habit:** write every level with its unit and bandwidth: "beat −28 dBm, floor −98 dBm in 100 kHz RBW, SNR 70 dB in 100 kHz."
""")
MC('un-1', r"A ratio of 20 dB means what in power and in voltage?",
   r"×100 in power, ×10 in voltage", r"×20 in power, ×4.47 in voltage", r"×100 in power, ×100 in voltage", r"×10 in power, ×100 in voltage",
   r"Power uses $10\log_{10}$: $10^{20/10}=100$. Voltage uses $20\log_{10}$: $10^{20/20}=10$. Same physical change, two ways of writing it, since $P\propto V^2$.",
   "Power → 10 log, voltage → 20 log.")
NQ('un-2', r"Convert $-23\ \text{dBm}$ to microwatts.", 1e3*10**(-23/10), 'µW',
   r"$P=1\ \text{mW}\times10^{-23/10}=10^{-2.3}\ \text{mW}=5.01\times10^{-3}\ \text{mW}=5.01\ \mu\text{W}$.",
   "P(mW) = 10^(dBm/10); 1 mW = 1000 µW.")
P_beat = 10**(-20/10)*1e-3
NQ('un-3', r"Your beat reads $-20\ \text{dBm}$ on the 8563E (50 Ω). What peak-to-peak voltage is that on a terminated 50 Ω scope input? Give mV.",
   2*sqrt(2)*sqrt(50*P_beat)*1e3, 'mV',
   r"""$P=10^{-2}\ \text{mW}=10\ \mu\text{W}$. $V_\text{rms}=\sqrt{50\times10^{-5}}=22.4\ \text{mV}$. For a sine $V_\text{pp}=2\sqrt2\,V_\text{rms}=63.2\ \text{mV}$.
Shortcut: $0\ \text{dBm}=632\ \text{mV}_\text{pp}$ and $-20$ dB divides voltage by 10.""",
   "V_rms = √(50·P); V_pp = 2√2·V_rms.")
NQ('un-4', r"A sine of $400\ \text{mV}_\text{pp}$ from a 50 Ω source goes into the 8563E. What does the analyzer read, in dBm?",
   10*log10(((0.4/(2*sqrt(2)))**2/50)/1e-3), 'dBm',
   r"""$V_\text{rms}=0.4/(2\sqrt2)=0.1414\ \text{V}$, $P=V_\text{rms}^2/50=0.4\ \text{mW}$, so $10\log_{10}(0.4)=-3.98\ \text{dBm}$.""",
   "Vpp → Vrms → P = V²/50 → dBm.", tol=0.01)
MC('un-5', r"You look at a 50 Ω detector output on the Rigol with the input left at 1 MΩ. Compared with a 50 Ω input, the sine you see is…",
   r"about twice the amplitude, so a power computed from it is 6 dB high",
   r"about half the amplitude, so a power computed from it is 6 dB low",
   r"the same amplitude, but the noise floor rises by 6 dB from reflections",
   r"about 1.41× the amplitude, so a power computed from it is 3 dB high",
   r"""An unterminated 50 Ω source sees almost no load current, so there's no drop across its 50 Ω output resistance. The open-circuit voltage is twice the voltage it puts across a matched 50 Ω load. Twice the voltage is $20\log_{10}2=6\ \text{dB}$. Use 50 Ω input (or a feed-through terminator) for RF levels.""",
   "Think voltage divider: source 50 Ω into load 50 Ω vs into ~∞.")
NQ('un-6', r"The 8563E shows a noise floor of $-95\ \text{dBm}$ in a 100 kHz RBW. What is the noise density in dBm/Hz (ignore the analyzer's log and noise-bandwidth corrections)?",
   -95-10*log10(100e3), 'dBm/Hz',
   r"Density = measured power − $10\log_{10}(\text{RBW})$ = $-95-50=-145\ \text{dBm/Hz}$. The real instrument adds about +2.5 dB (log averaging under-reads noise) and about −0.5 dB (noise bandwidth vs 3 dB RBW); the noise marker applies those for you.",
   "Subtract 10·log10(RBW in Hz).", tol=0.005)
NQ('un-7', r"Two uncorrelated noise sources are $-90\ \text{dBm}$ and $-96\ \text{dBm}$. What is their total in dBm?",
   10*log10(10**(-9.0)+10**(-9.6)), 'dBm',
   r"Convert to linear: $10^{-9.0}+10^{-9.6}=1.0\times10^{-9}+0.251\times10^{-9}=1.251\times10^{-9}\ \text{mW}$. Back to dB: $-89.03\ \text{dBm}$. A source 6 dB weaker adds only about 1 dB.",
   "Never add dB numbers; add the mW values.", tol=0.003)
MC('un-8', r"Which statement about dBc/Hz is right?",
   r"It's noise density relative to the carrier power, per 1 Hz of bandwidth",
   r"It's carrier power relative to 1 mW, measured in a 1 Hz resolution bandwidth",
   r"It's noise power relative to 1 mW, measured in the RBW currently selected",
   r"It's carrier power relative to the noise, summed over all offset frequencies",
   r"""dBc/Hz is a **relative density**: how far below the carrier the noise sits, normalized to 1 Hz. Phase noise $\mathcal L(f)$ is quoted this way. To get it from a spectrum analyzer: (noise level in dBm) − (carrier in dBm) − $10\log_{10}(\text{RBW})$, plus the analyzer's noise corrections.""",
   "'c' = carrier, '/Hz' = per unit bandwidth.")
TF('un-9', r"If you switch the 8563E from 100 kHz RBW to 10 kHz RBW, a clean CW beat stays at the same height while the noise floor drops about 10 dB.",
   True, r"A CW tone fits inside either filter, so its full power still passes. Noise power scales with bandwidth, so a 10× narrower RBW passes 10 dB less noise. That's how narrowing RBW improves displayed SNR, at the cost of sweep time.",
   "Where does each kind of power live: at one frequency, or spread out?")
NQ('un-10', r"In 50 Ω, a signal is $-10\ \text{dBV}$. What is it in dBm?", -10+10*log10(1/(50*1e-3)), 'dBm',
   r"$P_\text{dBm}=P_\text{dBV}+10\log_{10}\!\left(\frac{1\ \text{V}^2}{50\ \Omega\cdot1\ \text{mW}}\right)=P_\text{dBV}+13.01$, so $+3.0\ \text{dBm}$.",
   "1 V rms into 50 Ω is 20 mW = +13 dBm.", tol=0.01)

# =====================================================================
U('sa-how', 'How the 8563E works inside', '🧭',
  r"The swept superheterodyne: mixer, LO, IF, RBW filter, log amp, envelope detector, VBW and the display detector.")
L('sa-how-1', 'A tunable radio with a screen', 10, r"""
# What the 8563E is
The HP 8563E is a **swept-tuned superheterodyne** spectrum analyzer covering 30 Hz (9 kHz without option 006) to 26.5 GHz. It's essentially a very good radio receiver whose tuning knob is swept across the span, plotting received power versus frequency.

## The signal path
[[diagram:sa-path]]

1. **Input attenuator** (0–70 dB in 10 dB steps). Protects and sets the level reaching the mixer.
2. **Mixer + local oscillator (LO).** The mixer multiplies your input by a swept LO. A signal at $f_\text{in}$ appears at a fixed intermediate frequency $f_\text{IF}=|f_\text{LO}-f_\text{in}|$. As the LO sweeps, each input frequency takes its turn passing through the IF.
3. **IF amplifiers and the resolution-bandwidth (RBW) filter.** The narrow bandpass at the IF decides how much spectrum is "heard" at each instant. This is the **resolution**.
4. **Log amplifier** (for dB scales) and **envelope detector.** The detector turns the IF sine into its amplitude.
5. **Video bandwidth (VBW) filter.** A low-pass on the detected signal; it smooths the trace.
6. **Display detector and trace memory.** The sweep is divided into **601 points** (600 buckets). Each bucket covers span/600 of frequency and must be reduced to one number: peak, sample, negative peak or normal.

## What this means for you
- **Each bucket is span/600 wide.** At 100 MHz span that's 167 kHz per point, so a narrow peak can fall between points unless RBW is comparable to the bucket width. The analyzer auto-couples RBW to span to keep this sensible.
- **The RBW filter has a shape.** Its 3 dB width is the RBW; its 60 dB width is up to 15× wider (shape factor <15:1 for RBW ≥ 300 Hz, <5:1 for the digital RBWs ≤ 100 Hz). A small signal close to a big one hides under the big one's filter skirt.
- **The analyzer itself has a noise floor** (DANL) and its own LO **phase noise**, which puts skirts on every strong tone. Anything below those is invisible, no matter how you set it.
- **It only measures power.** No phase. For phase you need the scope (or I/Q).
- **Sweeping takes time.** The RBW filter needs time to respond to each frequency, about $1/\text{RBW}$. Sweep too fast and peaks read low and shift.

## The analog vs digital RBWs
For RBW ≥ 300 Hz the 8563E uses analog filters. For RBW ≤ 100 Hz (down to 1 Hz) it uses digital filters, which have a sharper shape and better log fidelity at small ratios but need much longer sweeps. Narrow digital RBWs are for looking very close in, with spans of a few kHz.

## Frequency reference
Every frequency reading comes from the internal 10 MHz reference (±1×10⁻⁷/yr aging standard). With the **10 MHz REF IN** on the rear fed from your GPS reference, the analyzer's frequency axis becomes GPS-accurate. Readout accuracy is still limited by the span and RBW terms (about 1% of span for spans ≤ 2 MHz, 5% above), so for an exact frequency use a narrow span or the marker counter.

> **Mental model:** RBW decides *what you can separate and how much noise you see*; VBW decides *how smooth the trace looks*; the detector decides *which value in each bucket gets plotted*; attenuation decides *whether the analyzer distorts or drowns your signal*.
""")
MC('sh-1', r"In the 8563E, which block sets the frequency resolution, meaning how close two tones can be and still be separated?",
   r"The IF resolution-bandwidth filter after the mixer", r"The video-bandwidth filter after the envelope detector",
   r"The input attenuator in front of the first mixer", r"The display detector that reduces each bucket to a point",
   r"Only signals that fall inside the IF filter at a given instant are passed, so the IF (RBW) filter decides what can be separated. VBW only smooths the detected trace afterward; the detector only chooses which value per bucket is drawn.",
   "Resolution = which filter is in the IF path?")
NQ('sh-2', r"The 8563E draws 601 points (600 buckets). At a 30 MHz span, how wide in frequency is one bucket, in kHz?", 30e6/600/1e3, 'kHz',
   r"Bucket width = span/600 = 30 MHz/600 = 50 kHz. An RBW much narrower than that can let a CW peak fall between points; the sample detector would then miss it, while the peak detector would still catch it.",
   "Span divided by the number of buckets.")
MC('sh-3', r"What does the VBW filter actually do?",
   r"Low-pass filters the detected signal, smoothing noise on the trace",
   r"Band-pass filters the IF signal, narrowing the frequency resolution",
   r"Low-pass filters the input, removing signals above the start frequency",
   r"High-pass filters the detected signal, removing the DC offset of noise",
   r"VBW sits **after** detection. It averages the fluctuating detected noise so the trace looks smoother and the mean is easier to read. It doesn't change what's resolved or the true SNR within the RBW, and narrow VBW slows the sweep.",
   "Before or after the detector?")
TF('sh-4', r"The 8563E shows phase as well as amplitude if you switch to the linear scale.", False,
   r"A swept analyzer's envelope detector throws away phase. Linear vs log only changes how amplitude is scaled. To measure phase (for your interferometer), capture the waveform on the Rigol or demodulate I and Q.",
   "What does an envelope detector keep?")
MC('sh-5', r"Why can a weak tone 20 kHz away from a strong beat disappear when RBW is 10 kHz, even though 20 kHz > RBW?",
   r"The RBW filter skirt is several times wider than its 3 dB width",
   r"The VBW filter averages the weak tone into the strong beat",
   r"The input attenuator compresses tones closer than twice RBW",
   r"The display detector merges tones closer than two buckets",
   r"RBW is the 3 dB width. The 60 dB width can be up to 15× larger, so the strong tone's filter response is still high 20 kHz away. The analyzer's own LO phase noise adds skirts too. Narrow the RBW (or use a digital RBW) to see close-in weak tones.",
   "Shape factor: 60 dB width vs 3 dB width.")
MC('sh-6', r"With GPS 10 MHz connected to the 8563E rear 10 MHz REF IN, what improves?",
   r"The frequency axis becomes GPS-accurate, though span and RBW terms still limit readout",
   r"The amplitude accuracy improves, since the reference also calibrates the IF gain",
   r"The noise floor drops, since the GPS reference has lower phase noise than the oven",
   r"The sweep becomes faster, since the LO no longer needs to settle between points",
   r"The reference sets the frequency of the LO chain, so frequency readings inherit GPS accuracy. The readout spec still includes span and RBW terms, so use narrow spans or the marker counter for exact frequencies. Amplitude and DANL don't change.",
   "The 10 MHz reference sets what?")
TF('sh-7', r"For RBW ≤ 100 Hz the 8563E switches to digital IF filters, which have a sharper shape factor (under 5:1) than the analog filters.", True,
   r"Analog RBWs (≥300 Hz) have shape factors up to 15:1; the digital ones (1–100 Hz) are under 5:1. They let you see very close-in structure, but sweeps get long, so keep spans small.",
   "Look at the shape-factor numbers in the lesson.")

DG('sa-path')
DQ('sad', 'sa-path', [
 ('Input attenuator', 'The first block your signal meets; it protects the next one.',
  r"It sets the level at the mixer in 10 dB steps. Too little attenuation compresses the mixer and creates false harmonics; too much raises the displayed noise floor."),
 ('Mixer', 'Where your input meets the swept oscillator.',
  r"The mixer multiplies the input by the LO, so the difference frequency lands in the fixed IF. It is the part an overload damages."),
 ('Swept LO', 'Its frequency decides which input frequency is being looked at right now.',
  r"The local oscillator sweeps across the span. Locked to the 10 MHz reference, it sets the accuracy of every frequency marker."),
 ('RBW filter (IF)', 'This filter decides how close two tones can be and still look separate.',
  r"The resolution-bandwidth filter. A narrower RBW separates closer tones and lowers the noise floor by $10\log_{10}$ of the RBW ratio, but sweep time grows as span/RBW²."),
 ('Log amplifier', 'This block is why the screen reads in dB.',
  r"It compresses the IF amplitude logarithmically, so the screen can show 80+ dB of range."),
 ('Envelope detector', 'Turns the IF sine wave into a slowly varying voltage.',
  r"It rectifies the IF into its envelope, the video signal."),
 ('VBW filter', 'Smooths the trace but does not separate tones.',
  r"The video bandwidth averages the detected trace. Lower VBW makes noisy levels readable and slows the sweep; it does not improve resolution."),
 ('Display detector', 'Chooses one value from each frequency bucket: peak, sample or negative peak.',
  r"Each of the 601 trace points covers span/601. The detector picks one value from that bucket. Use sample for noise, peak for tones."),
])

# =====================================================================
U('sa-set', '8563E settings and their trade-offs', '🎛️',
  r"Span, RBW, VBW, sweep time, attenuation, reference level, scale, detectors, averaging and markers: what each costs you.")
L('sa-set-1', 'Every knob is a trade', 12, r"""
# The settings that matter
## Center frequency and span
Put the beat in the middle and choose a span that shows what you need: wide (100–200 MHz) to find the beat and see $f_\text{rep}$ and its alias $f_\text{rep}-f_b$; narrow (100 kHz–2 MHz) to study the locked line and servo bumps. **Span sets the bucket width** (span/600) and, through auto-coupling, the RBW.

## RBW: resolution and noise vs speed
| Narrower RBW gives | You pay with |
|---|---|
| Lower displayed noise floor (−10 dB per decade) | Longer sweep: $t_\text{sweep}\approx k\,\text{Span}/\text{RBW}^2$, $k\approx2$–3 |
| Better separation of close tones | Peaks that move faster than the sweep get smeared |
| Better view of close-in phase noise | Frequency drift during the sweep distorts shape |

A free-running or drifting beat moves during a slow sweep and looks wider or doubled. For hunting a moving beat, use a wide RBW (100 kHz–1 MHz) and fast sweeps; for a locked beat you can go narrow.

[[widget:rbw]]

## VBW: smoothing
VBW averages the detected noise. A common start is **VBW = RBW/10** for noise-like readings and **VBW = RBW** (or 3×) for watching CW signals move. VBW < RBW slows the sweep further: $t\propto\text{Span}/(\text{RBW}\cdot\text{VBW})$. VBW does **not** improve true SNR; it just makes the mean readable.

## Sweep time
Leave it coupled (AUTO) unless you know why. If you force it faster than the filters can settle, the analyzer flags "MEAS UNCAL": amplitudes read low and peaks shift. Zero span (span = 0) turns the analyzer into a tuned receiver showing power vs **time** at one frequency, useful for watching a lock's amplitude or a cycle slip.

## Attenuation and reference level
Mixer level = input level − attenuation. The first mixer compresses by 1 dB at about $-5\ \text{dBm}$ mixer level (10 MHz–2.9 GHz).
- **Too little attenuation:** big signals compress and make harmonics and intermod products that aren't really there.
- **Too much attenuation:** every 10 dB raises the displayed noise floor by 10 dB.

For a single beat of a few tens of dBm below 0, 10 dB attenuation is usually right. The test: **raise attenuation 10 dB. Real signals stay put (the analyzer compensates); internally made distortion drops.** If the noise floor matters most, use the least attenuation that keeps the mixer below about −30 dBm for clean readings.

Reference level is the top line of the screen. Set it just above your biggest signal. On this analyzer the reference level is coupled to attenuation, so turning it down too far lowers attenuation.

## Scale
- **Log (10, 5, 2, 1 dB/div):** default. 10 dB/div gives 100 dB of view for SNR and spurs; 1 dB/div for watching small amplitude changes, like optimizing paddles.
- **Linear (volts):** each division is 10% of the reference level. Useful for envelope shapes in zero span, or seeing modulation depth.

## Detectors
| Detector | Plots in each bucket | Use it for |
|---|---|---|
| Normal (default) | Alternates peak/neg-peak smartly | General viewing |
| Positive peak | Highest value | Never missing a narrow CW peak |
| Sample | One value at the bucket center | Noise measurements (with averaging) |
| Negative peak | Lowest value | Finding CW under noise, checking for noise-like content |

**Peak detection overstates noise** (it picks the top of the noise). For noise and phase-noise readings use sample detection with video averaging, or the noise marker.

## Averaging and max hold
- **Video averaging** averages successive sweeps (on the log scale, so noise reads about 2.5 dB low; the noise marker corrects for it).
- **Max hold** keeps the highest value at each point. Perfect for catching a drifting beat while you adjust paddles or for seeing how far a free-running beat wanders.

## Markers
- **Marker + peak search:** frequency and level of the biggest signal.
- **Delta marker:** difference in frequency and dB between two points; read SNR or spur levels in dBc.
- **Noise marker:** reads noise density normalized to 1 Hz with corrections for the log amp and noise bandwidth. Use it for $\mathcal L(f)$ in dBc/Hz (subtract carrier) and for the floor in dBm/Hz.
- **Marker counter:** gives a precise frequency for a CW marker, much better than the trace-point resolution.
- **Signal track:** keeps a drifting signal centered.

> **Order of operations when hunting a beat:** wide span (200 MHz), RBW 300 kHz–1 MHz, auto sweep, 10 dB atten, max hold → find it → center → shrink span → narrow RBW → clear max hold → markers.
""")
NQ('ss-1', r"Sweep time scales roughly as $k\,\text{Span}/\text{RBW}^2$. If a 10 MHz span at 30 kHz RBW sweeps in 25 ms, about how long does the same span take at 3 kHz RBW? Give seconds.",
   0.025*(30/3)**2, 's',
   r"RBW goes down 10×, so time goes up $10^2=100\times$: $25\ \text{ms}\times100=2.5\ \text{s}$. That's why you narrow the span when you narrow RBW.",
   "Square the RBW ratio.")
NQ('ss-2', r"The floor reads $-88\ \text{dBm}$ at 300 kHz RBW. Estimate the floor at 3 kHz RBW, in dBm.", -88+10*log10(3e3/300e3), 'dBm',
   r"Noise power ∝ RBW, so a 100× narrower RBW lowers it by $10\log_{10}100=20$ dB: about $-108\ \text{dBm}$.",
   "10·log10 of the RBW ratio.", tol=0.005)
MC('ss-3', r"You suspect a spur at 2× your beat frequency is made inside the analyzer. What's the quickest test?",
   r"Add 10 dB of input attenuation and see if the spur drops relative to the beat",
   r"Narrow the VBW by 10× and see if the spur shrinks more than the beat does",
   r"Switch from log to linear scale and see if the spur stays at the same ratio",
   r"Switch to the sample detector and see if the spur moves to a different bucket",
   r"The analyzer corrects the display for attenuation, so real signals don't move. Distortion made in the first mixer depends on mixer level: a second harmonic made internally drops by 20 dB in absolute terms (10 dB relative to the beat) per 10 dB of extra attenuation. If the spur doesn't move relative to the beat, it's real.",
   "What changes the mixer level but not the displayed level of real signals?")
MC('ss-4', r"For reading a noise floor or phase noise in dBc/Hz, which setup is best?",
   r"Sample detector with video averaging, or the noise marker",
   r"Positive-peak detector with max hold for several sweeps",
   r"Negative-peak detector with the VBW set wider than RBW",
   r"Normal detector with the sweep time forced much faster",
   r"Peak detection picks the top of the noise and overstates it; negative peak understates it. The sample detector takes a fair sample, and averaging gives a stable mean (≈2.5 dB low on the log scale, which the noise marker corrects).",
   "Which detector doesn't bias noise up or down?")
MC('ss-5', r"While adjusting polarization paddles with the lock off, which analyzer settings make the job easiest?",
   r"Moderate span around the beat, fixed RBW, max hold cleared between positions",
   r"Zero span at the beat frequency, narrow RBW, video averaging of 100 sweeps",
   r"Full 26.5 GHz span, widest RBW, normal detector, and auto sweep time",
   r"Narrow 1 kHz span, 1 Hz RBW, sample detector, and slow manual sweeps",
   r"An unlocked beat drifts, so a span of ~10–20 MHz with a fixed RBW (~100 kHz) and max hold shows the peak height at each paddle setting despite drift. Keep RBW fixed so the floor doesn't move between readings, and clear max hold between positions. A 1 kHz span would lose the drifting beat; 100-sweep averaging would be painfully slow.",
   "The beat moves while unlocked.")
TF('ss-6', r"Making VBW narrower than RBW improves the true signal-to-noise ratio of the measurement.", False,
   r"VBW only averages the detected noise, making the mean easier to read. The SNR within the RBW is unchanged. Narrow VBW also slows the sweep.",
   "Is VBW before or after detection?")
NQ('ss-7', r"The input is a $-12\ \text{dBm}$ beat with 10 dB attenuation. What is the mixer level, in dBm?", -12-10, 'dBm',
   r"Mixer level = input − attenuation = $-12-10=-22\ \text{dBm}$. That's comfortably below the −5 dBm 1 dB-compression point, so no compression; harmonics made in the mixer will be low.",
   "Subtract the attenuation.", tol=0.001)
MC('ss-8', r"The screen shows 'MEAS UNCAL'. What is the analyzer telling you?",
   r"Sweep is too fast for the RBW/VBW, so amplitudes and frequencies aren't trustworthy",
   r"Reference level is too low, so the largest signal is above the top of the screen",
   r"Calibration has expired, so the amplitude accuracy no longer meets specification",
   r"Input attenuation is too low, so the first mixer is in compression right now",
   r"MEAS UNCAL appears when you force a sweep time shorter than the filters need. Peaks read low and shift. Return sweep time to AUTO or widen RBW/VBW.",
   "It's about sweep time vs filter settling.")
MC('ss-9', r"Which marker gives you $\mathcal L(f)$ directly once you subtract the carrier level?",
   r"Noise marker, which normalizes to 1 Hz and corrects for detector and filter",
   r"Delta marker, which reports the level difference between two trace points",
   r"Peak marker, which finds the highest point and reports its absolute level",
   r"Counter marker, which reports the exact frequency of the marked CW signal",
   r"The noise marker reports noise density (dBm/Hz) with corrections. Subtract the carrier power (dBm) to get dBc/Hz at that offset. A delta marker in a noise region would still be in the RBW, not per Hz, and uncorrected.",
   "You need 'per Hz' and corrections.")
NQ('ss-10', r"At 10 kHz offset the noise marker reads $-118\ \text{dBm/Hz}$ and the carrier is $-15\ \text{dBm}$. What is $\mathcal L(10\ \text{kHz})$ in dBc/Hz?",
   -118-(-15), 'dBc/Hz',
   r"$\mathcal L=-118-(-15)=-103\ \text{dBc/Hz}$. The 8563E's own LO noise at 10 kHz offset is ≤ −113 dBc/Hz, so this measurement is about 10 dB above the instrument floor and trustworthy.",
   "Noise density minus carrier power.", tol=0.001)
TF('ss-11', r"Max hold is a good way to see how far a free-running beat wanders over a minute.", True,
   r"Max hold keeps the highest value at each frequency point across sweeps, so the trace paints the whole range the beat visited. Clear it before starting.",
   "Max hold remembers every place the signal has been.")
OR('ss-12', r"Walk me through how you'd set up the 8563E to find an unknown, drifting beat between your laser and the comb, then examine it once locked.",
   r"""Start wide: span ~0–200 MHz (to see $f_b$, $f_\text{rep}-f_b$ and $f_\text{rep}$ at 100 MHz), RBW 300 kHz–1 MHz so sweeps are fast, VBW = RBW, auto sweep, 10 dB attenuation, ref level a little above the biggest expected signal, positive-peak or normal detector and max hold to catch the drifting line. Identify the beat (it moves when the laser moves; $f_\text{rep}$ doesn't). Center it, cut span to a few MHz, narrow RBW. After locking: span 2–5 MHz to see servo bumps, RBW 1–10 kHz, clear max hold, use delta markers for bump frequency/height and the noise marker for floors in dBm/Hz and dBc/Hz. Check attenuation by adding 10 dB: real signals don't move.""",
   ['Wide span first, ~200 MHz, to see beat, alias and f_rep', 'Wide RBW and fast sweep while drifting', 'Max hold to catch a moving line', 'Identify beat by moving the laser', 'Narrow span and RBW once centered/locked', 'Servo bumps and noise marker after lock', 'Attenuation test for internal distortion'])

# =====================================================================
U('sa-lim', '8563E limits and reading the screen', '🔍',
  r"DANL, the analyzer's own phase noise, compression, dynamic range, accuracy, and how to read beats, locks, servo bumps and linewidths.")
L('sa-lim-1', 'What the analyzer can and can\'t see', 11, r"""
# The limits, with numbers
| Limit | 8563E spec (10 MHz–2.9 GHz) | Why it matters to you |
|---|---|---|
| DANL | ≤ −151 dBm at 1 Hz RBW, 0 dB atten | Sets the weakest signal you can see |
| Own phase noise | ≤ −97 dBc/Hz @1 kHz, ≤ −113 @10 kHz, ≤ −117 @100 kHz | Sets the cleanest lock you can verify |
| 1 dB compression | −5 dBm at the mixer | Above this, levels and harmonics lie |
| TOI | about +11 dBm | Intermod between strong tones |
| Amplitude accuracy | ~±1–2 dB absolute (flatness + IF gain + attenuator) | Don't trust 0.3 dB differences between setups |
| Max safe input | +30 dBm (1 W), and only ±0.2 V DC when DC-coupled | An AOM driver straight in will damage it |
| Residual FM | < 1 Hz p-p in 20 ms | Fine for your beats |

## The noise floor you actually see
$$\text{Floor}_\text{displayed}\approx \text{DANL}_{1\,\text{Hz}} + 10\log_{10}(\text{RBW}) + \text{attenuation above 0 dB}.$$
At 100 kHz RBW and 10 dB attenuation: $-151+50+10=-91\ \text{dBm}$. If your **photodetector's** noise is above that, you're seeing the detector (good: the analyzer isn't limiting). If the floor doesn't change when you block the light or disconnect the detector, you're looking at the analyzer.

## The analyzer's own phase noise
Every strong tone appears with skirts from the analyzer's LO. A beat whose skirts look exactly like the analyzer's spec curve may be cleaner than you can measure. Below about −113 dBc/Hz at 10 kHz offset, the 8563E can't tell you more; a phase-noise measurement with the scope (or a cross-correlation method) is needed.

## Reading a beat note
- **Height:** beat power. Scales as $P_\text{laser}P_\text{tooth}\cos^2\theta$ (polarization overlap θ). Use it to optimize paddles and alignment.
- **SNR:** peak minus floor, quoted **with RBW**. Locking electronics like the SLICE-OPL want about **30 dB in 100 kHz** or better; below about 20 dB the phase detector starts cycle-slipping.
- **Width:** for a free-running beat, the drift during the sweep and the lasers' combined linewidth. For a locked beat, the center collapses to a narrow spike (limited by RBW), sitting on a pedestal.
- **Images:** with a 100 MHz comb, every beat at $f_b$ also appears at $f_\text{rep}-f_b$ (the next tooth). Lock to one, and filter the other out (your 50 MHz low-pass before the OPL).

## Reading a lock
A good phase lock shows:
1. A narrow **carrier spike** at exactly the DDS target, not moving.
2. A **pedestal** of residual phase noise around it.
3. **Servo bumps**: two symmetric humps at about ± the loop bandwidth, where the loop gain runs out and feedback starts adding noise. Their offset tells you the loop bandwidth; their height tells you phase margin. Taller bumps → gain too high or phase margin low.

A frequency lock without phase lock, or a loop with too little gain, shows a wider line that wanders. Oscillation (limit cycle) shows sidebands that are periodic, or a beat smeared across tens of MHz, as you saw before enabling LFGL.

## How much power is in the carrier?
The fraction of beat power in the coherent spike vs in the pedestal tells you the residual phase noise:
$$\frac{P_\text{carrier}}{P_\text{total}}\approx e^{-\sigma_\varphi^2}.$$
A carrier spike 10 dB above the integrated pedestal means $\sigma_\varphi^2\approx0.1\ \text{rad}^2$.

## Dynamic range in one sentence
The span between the biggest signal you can apply without distortion and the smallest you can see. Optimize it by choosing attenuation so the mixer sits roughly 30–40 dB below compression for intermod-limited jobs, or with the least attenuation that avoids compression for noise-limited jobs.

> **Safety:** the AOM drivers put out 1–3 W (+30 to +35 dBm). Always monitor them through a directional coupler or a properly rated attenuator (≥20 dB, rated for the full power), never directly.
""")
NQ('sl-1', r"DANL is −151 dBm at 1 Hz RBW and 0 dB attenuation. Estimate the displayed floor at 30 kHz RBW with 10 dB attenuation, in dBm.",
   -151+10*log10(30e3)+10, 'dBm',
   r"$-151+10\log_{10}(3\times10^4)+10=-151+44.8+10=-96.2\ \text{dBm}$.",
   "Add 10·log10(RBW) and the attenuation.", tol=0.005)
MC('sl-2', r"You block the light to your photodetector and the 8563E floor drops 8 dB. What does that tell you?",
   r"With light on, laser or shot noise dominates over the analyzer and detector",
   r"With light on, the analyzer was compressing and adding broadband distortion",
   r"With light off, the analyzer's DANL rises because no signal reaches its mixer",
   r"With light off, the detector's amplifier oscillates and fills the floor with noise",
   r"If removing light lowers the floor, the light was carrying noise above the electronics (shot noise, laser intensity noise, or ASE beat noise). Next test: disconnect the detector. If the floor drops again, the detector's electronic noise sat above the analyzer's DANL.",
   "Floor goes down when light goes away. Which noise needs light?")
MC('sl-3', r"On a locked beat at 2 MHz span you see two symmetric humps at about ±180 kHz. What are they?",
   r"Servo bumps near the loop bandwidth, where feedback stops suppressing noise",
   r"Comb teeth from neighboring modes leaking through the ITU filter edges",
   r"Images of the beat from the analyzer's mixer, caused by low attenuation",
   r"Laser relaxation oscillation sidebands, set by the cavity photon lifetime",
   r"Near the unity-gain frequency the loop's phase shift approaches 180°, so it stops suppressing (and slightly amplifies) noise there. That gives humps at ± the loop bandwidth. Their height shows phase margin; their offset estimates loop bandwidth. Comb neighbors would be 100 MHz away, not 180 kHz.",
   "What happens near unity gain in a feedback loop?")
NQ('sl-4', r"A locked beat's coherent carrier holds 90% of the beat power; the rest is in the pedestal. Using $P_c/P_\text{tot}\approx e^{-\sigma_\varphi^2}$, what is the rms residual phase $\sigma_\varphi$ in radians?",
   sqrt(-log(0.9)), 'rad',
   r"$\sigma_\varphi^2=-\ln0.9=0.105\ \text{rad}^2$, so $\sigma_\varphi=0.325\ \text{rad}$. A tight lock aims for $\sigma_\varphi\ll1$ rad; at about 1 rad the carrier disappears into the pedestal.",
   "Solve e^(−σ²) = 0.9 for σ.", tol=0.01)
MC('sl-5', r"Why do you see your beat at both $f_b$ and $f_\text{rep}-f_b$ on the analyzer?",
   r"The laser beats with the tooth below it and with the tooth above it",
   r"The analyzer's mixer makes an image of every signal reflected about its IF",
   r"The photodiode's square law produces a second harmonic folded at f_rep",
   r"The AOM diffracts into both first orders, giving two shifted copies of light",
   r"A laser sits between two comb teeth 100 MHz apart. If it's $f_b$ above tooth $n$, it's $f_\text{rep}-f_b$ below tooth $n+1$, and both beats land in the photodetector band. That's why you need an RF low-pass (or bandpass) before the OPL and must know which one you're locking to.",
   "How many comb teeth are within 100 MHz of the laser?")
TF('sl-6', r"Connecting an AOM driver output (about 2.8 W) directly to the 8563E input is safe as long as the input attenuation is at 70 dB.", False,
   r"Maximum safe continuous input is +30 dBm (1 W), even with attenuation. 2.8 W is +34.5 dBm. Use a directional coupler or an attenuator rated for the full power (e.g., 20 dB, 10 W rated) in front.",
   "Compare 2.8 W with the maximum safe input.")
NQ('sl-7', r"An AOM driver delivers 2.8 W. How many dBm is that?", 10*log10(2.8e3), 'dBm',
   r"$10\log_{10}(2800\ \text{mW})=34.5\ \text{dBm}$. A 20 dB attenuator brings it to +14.5 dBm, safely below the +30 dBm limit; set at least 10 dB of internal attenuation too, since the mixer compresses at −5 dBm.",
   "dBm = 10·log10(P in mW).", tol=0.005)
MC('sl-8', r"Your beat's close-in skirts look identical to the 8563E's published phase-noise curve. The best conclusion is:",
   r"The beat may be cleaner than the analyzer can show; you're at its limit",
   r"The beat's phase noise equals the curve, since the analyzer adds no noise",
   r"The lock has failed, since a locked beat would show no skirts at all",
   r"The RBW is too wide, since the skirts scale with the RBW chosen",
   r"Every displayed tone carries the analyzer's own LO phase noise. If your trace matches that floor, your signal's noise is at or below it and can't be measured this way. Use a time-domain capture and phase extraction (the Rigol), or a reference with lower noise.",
   "Whose phase noise is on every displayed signal?")
MC('sl-9', r"What's the minimum beat SNR you should aim for before closing the SLICE-OPL loop?",
   r"About 30 dB in a 100 kHz RBW", r"About 10 dB in a 1 MHz RBW", r"About 30 dB in a 1 Hz RBW", r"About 60 dB in a 3 MHz RBW",
   r"Phase detectors need enough SNR in their bandwidth to avoid cycle slips. 30 dB in 100 kHz is the usual rule of thumb (the Vescent guidance is similar). 30 dB in 1 Hz would be a very weak signal; 10 dB in 1 MHz would slip constantly.",
   "SNR must be quoted with a bandwidth.")

# =====================================================================
U('samp', 'Sampling, aliasing and resolution', '🎚️',
  r"Nyquist, aliasing, bandwidth vs sample rate, quantization and bits, record length and frequency resolution: what you gain and lose.")
L('samp-1', 'What a digital scope really records', 12, r"""
# Sampling turns a waveform into numbers
The Rigol measures the voltage at evenly spaced instants, $f_s$ times per second, and rounds each to one of $2^{12}=4096$ levels. Three numbers describe a capture:
- **Sample rate $f_s$** (up to 4 GSa/s with one or two channels per pair, 2 GSa/s with all four channels on).
- **Record length $N$** (memory depth, up to 500 Mpts, 250 Mpts with all channels).
- **Duration** $T=N/f_s$.

## Nyquist and aliasing
To represent a signal, sample faster than twice its highest frequency: $f_s>2f_\text{max}$. Above the **Nyquist frequency** $f_s/2$, signals don't vanish; they **fold** back and pretend to be lower frequencies:
$$f_\text{alias}=\bigl|f-k f_s\bigr|,$$
using the integer $k$ that puts the result between $0$ and $f_s/2$.
A 25 MHz beat sampled at 30 MSa/s shows up at 5 MHz. Nothing on the screen warns you.

[[widget:alias]]

**Why it matters for you:** when you lower the sample rate to record for longer, Nyquist drops too. The scope's analog bandwidth (1 GHz) stays the same, so noise and signals above $f_s/2$ fold into your band. Use the bandwidth limit (20 or 250 MHz) or an external low-pass to stop it, but keep the filter above your signal.

## Bandwidth vs sample rate
- **Analog bandwidth** (1 GHz at 50 Ω, 500 MHz at 1 MΩ, 800 MHz with all 4 channels): how fast a signal the front end passes before the −3 dB point. A sine at the bandwidth reads 30% low.
- **Sample rate:** how often it's measured. A rule of thumb for seeing waveform shape in the time domain is $f_s\geq 2.5$–5× bandwidth; for spectral/phase analysis, $f_s>2f$ is enough if you've filtered above $f_s/2$.

## Record length and frequency resolution
An FFT of $N$ samples has bins $\Delta f=f_s/N=1/T$ apart. **Frequency resolution is set by duration, not by sample rate.** To see phase noise at 1 Hz offset you need at least a 1 s record (and in practice several, to average).

| You want | You need |
|---|---|
| Resolve 25 MHz beat | $f_s>50$ MSa/s (more is comfortable) |
| Phase noise down to 10 Hz offset | $T\geq0.1$ s, better 1 s |
| Both at once | $N=f_sT\geq 50\ \text{MSa/s}\times1\ \text{s}=50$ Mpts per channel |

## Quantization: bits and noise
Rounding to $2^n$ levels adds noise. For a full-scale sine, the ideal SNR is
$$\text{SNR}_\text{q}=6.02\,n+1.76\ \text{dB}.$$
12 bits gives 74 dB; 8 bits gives 50 dB. Real scopes reach fewer **effective** bits (ENOB) because of front-end noise. Two consequences:
- **Fill the screen.** A signal using a tenth of the vertical range throws away about 3.3 bits (20 dB). Set V/div so the signal spans most of the screen without clipping.
- **High-resolution mode** averages neighboring samples, trading bandwidth for bits (up to 14–16 bits).

## Processing gain
Quantization and white noise spread over $0$ to $f_s/2$. An FFT bin, or a digital filter of bandwidth $B$, keeps only a fraction $2B/f_s$ of it, so the SNR in that band improves by $10\log_{10}\bigl(f_s/2B\bigr)$. Oversampling plus filtering is how you beat the bit count.

## Windows for FFTs
A record rarely holds an exact number of cycles, so the FFT leaks energy into neighboring bins. Windows taper the ends:
- **Hanning (default):** good general choice, moderate leakage.
- **Flattop:** best amplitude accuracy for a tone, wide peak.
- **Blackman-Harris:** lowest leakage, for seeing weak tones near strong ones.
- **Rectangular:** best resolution, worst leakage; only for exactly periodic records.

> **The trade in one line:** sample rate buys bandwidth, record length buys resolution and low-offset frequencies, bits buy dynamic range, and memory is the budget that all three share.
""")
NQ('sa-1', r"A 25 MHz beat is sampled at 30 MSa/s. At what frequency does it appear, in MHz?", abs(25-30), 'MHz',
   r"Nyquist is 15 MHz, so 25 MHz folds: $|25-1\times30|=5\ \text{MHz}$. Without a filter, the scope shows a clean-looking 5 MHz signal.",
   "f_alias = |f − k·fs|, choose k to land in 0…fs/2.", tol=0.001)
NQ('sa-2', r"You want a 2 s record at 100 MSa/s on one channel. How many megapoints of memory does that take?", 2*100, 'Mpts',
   r"$N=f_sT=10^8\times2=2\times10^8=200\ \text{Mpts}$. The MHO5104 allows 500 Mpts in single/half-channel mode and 250 Mpts with all four channels on.",
   "N = fs × T.")
NQ('sa-3', r"What FFT bin spacing do you get from a 0.5 s record, in Hz?", 1/0.5, 'Hz',
   r"$\Delta f=1/T=2\ \text{Hz}$, regardless of sample rate. Sample rate sets the highest frequency; duration sets the resolution.",
   "Bin spacing = fs/N = 1/T.", tol=0.001)
NQ('sa-4', r"What's the ideal quantization SNR of a full-scale sine with a 12-bit ADC, in dB?", 6.02*12+1.76, 'dB',
   r"$6.02\times12+1.76=74.0\ \text{dB}$. Front-end noise lowers the real figure (fewer effective bits), and a signal using only part of the screen loses more.",
   "6.02·n + 1.76.", tol=0.005)
MC('sa-5', r"You lower the Rigol's sample rate from 2 GSa/s to 20 MSa/s to record for longer, with bandwidth limit off. What new risk appears?",
   r"Signals and noise above 10 MHz fold into your band as aliases",
   r"The analog bandwidth drops to 10 MHz and attenuates the beat",
   r"The 12-bit ADC drops to 8 bits at sample rates below 100 MSa/s",
   r"The record now has coarser frequency resolution in its FFT",
   r"Nyquist becomes 10 MHz, but the front end still passes up to 1 GHz, so everything above 10 MHz aliases down. Turn on a bandwidth limit or add a low-pass below 10 MHz, and make sure your signal is below it. Frequency resolution actually gets **better** because the record gets longer.",
   "Bandwidth stays at 1 GHz; Nyquist doesn't.")
NQ('sa-5b', r"Your signal uses only 1/8 of the scope's vertical range. About how many effective bits do you lose compared with filling the range?", log10(8)/log10(2), 'bits',
   r"Each halving of the used range loses one bit: $\log_2 8=3$ bits, or about 18 dB of dynamic range. Increase sensitivity (smaller V/div) until the signal nearly fills the screen without clipping.",
   "log2 of the unused factor.", tol=0.01)
MC('sa-6', r"Which FFT window gives the most accurate amplitude for a single tone that doesn't fit an integer number of cycles in the record?",
   r"Flattop", r"Rectangular", r"Triangle", r"Hamming",
   r"Flattop windows have an almost flat main lobe, so a tone reads the same amplitude wherever it falls between bins (at the cost of a wide peak). Rectangular gives the sharpest peak but the largest scalloping error and leakage.",
   "Which window is designed to flatten the top of its main lobe?")
NQ('sa-7', r"A 100 MSa/s capture is filtered digitally to a 10 kHz bandwidth around the beat. How much does that improve SNR against white noise, in dB?", 10*log10(100e6/(2*10e3)), 'dB',
   r"White noise spreads over $0$ to $f_s/2=50$ MHz. Keeping 10 kHz keeps a fraction $10^4/5\times10^7$, a gain of $10\log_{10}(5000)=37.0\ \text{dB}$.",
   "Gain = 10·log10((fs/2)/B).", tol=0.005)
TF('sa-8', r"To see phase noise down to 1 Hz offset in an FFT, you need a record of at least about 1 s, no matter how high the sample rate is.", True,
   r"Bin spacing is $1/T$. A higher sample rate adds bandwidth, not resolution. For averaging (Welch), you need several such segments, so several seconds of data.",
   "Resolution comes from duration.")
MC('sa-9', r"A tone at exactly the scope's −3 dB bandwidth reads how far low?",
   r"About 30% low in voltage", r"About 3% low in voltage", r"About 50% low in voltage", r"About 10% low in voltage",
   r"−3 dB is half power, which is $1/\sqrt2=0.707$ in voltage, so about 29% low. Keep your signals well below the bandwidth (your 25–80 MHz beats are far below 1 GHz).",
   "−3 dB in power is what factor in voltage?")

# =====================================================================
U('scope', 'Rigol MHO5104 settings that matter', '📈',
  r"Input impedance, bandwidth limit, V/div and offset, acquisition modes, timebase and memory, triggering, 10 MHz reference, FFT, and getting data out.")
L('scope-1', 'Setting up the scope as your ADC', 12, r"""
# The MHO5104 in numbers
| Spec | Value |
|---|---|
| Channels | 4 analog (+16 digital) |
| Bandwidth | 1 GHz @50 Ω (800 MHz all 4 ch), 500 MHz @1 MΩ |
| Bandwidth limits | 20 MHz, 250 MHz, full |
| Sample rate | 4 GSa/s (1–2 ch), 2 GSa/s (4 ch) |
| Memory | 500 Mpts (1–2 ch), 250 Mpts (4 ch) |
| ADC | 12 bit (14/16 bit in high-res mode) |
| Sensitivity | 100 µV/div to 1 V/div @50 Ω (10 V/div @1 MΩ) |
| Max input | 5 V rms at 50 Ω |
| Noise floor | ~350 µV rms at 1 mV/div, 50 Ω, full BW |
| Timebase | ±1.5 ppm, ±1 ppm/yr; 10 MHz ref in and out |

## Input impedance: 50 Ω for RF
Your detectors, mixers and the OPL monitor are 50 Ω sources. Set the channel to **50 Ω** so levels match what the 8563E reports and reflections don't distort fast edges. 1 MΩ is for high-impedance circuits and probes, and it halves the bandwidth. Respect the **5 V rms** limit at 50 Ω.

## Bandwidth limit: remove noise you don't need
At full bandwidth the scope integrates noise up to 1 GHz. For a 25 MHz beat, a **250 MHz** limit cuts the noise bandwidth 4× (−6 dB of noise) with no effect on the signal. The 20 MHz limit would attenuate a 25 MHz beat, so only use it for slower signals (like baseband I/Q). Note the scope auto-limits at the most sensitive V/div settings.

## Vertical scale and offset
Fill most of the screen to use all 12 bits. Use offset to center a signal riding on DC (a detector's DC level). For a beat with a large DC component, AC coupling (1 MΩ only) or a DC block is simpler.

## Acquisition modes
| Mode | What it does | Use for | Cost |
|---|---|---|---|
| Normal | Raw samples | Data for phase analysis | — |
| High resolution | Averages adjacent samples | Lower-noise slow signals | Lowers bandwidth |
| Average | Averages repeated triggered captures | Stable repetitive waveforms | Destroys random phase info |
| Peak detect | Keeps min/max per interval | Catching glitches at slow timebases | Not true samples |

**For phase-noise and interferometer data, use Normal.** Averaging across triggers erases exactly the phase fluctuations you want to measure.

## Timebase, sample rate and memory
The scope picks a sample rate from the timebase and memory-depth setting. **Set memory depth manually** for data captures, then check the displayed sample rate. With four channels on you drop to 2 GSa/s and 250 Mpts. Turning off unused channels doubles both.

## The 10 MHz reference: use it
The scope's clock is ±1.5 ppm. At 25 MHz that's ±37 Hz of frequency error and a slowly wandering timebase that looks like phase drift in long records. Feed **GPS 10 MHz into the scope's 10 MHz REF IN** so its sample clock shares your reference. Then frequencies and phases from the scope are referenced to the same clock as the comb and the OPL DDS.

## Triggering
For data captures, a simple edge trigger or a single-shot capture is enough; the absolute start time rarely matters for phase analysis. For watching a lock, trigger on the beat and use persistence to see jitter.

## FFT on the scope
The built-in FFT handles up to 1 Mpts with Hanning, Flattop, Blackman-Harris and other windows. It's a quick look, not the measurement: for real phase noise, export the raw samples and process them in Python (Hilbert transform → phase → PSD).

## Getting data out
Save waveforms as **binary** for big records (CSV is huge and slow) and read them in Python. Over LAN, SCPI commands let you set up and pull data automatically. Record the sample rate, V/div and offset with every file.

> **Capture recipe for a 25 MHz beat, phase-noise analysis:** 50 Ω, 250 MHz BW limit, V/div so the beat spans ~80% of screen, Normal mode, sample rate 100–250 MSa/s, memory 100–250 Mpts (1–2.5 s), GPS 10 MHz on REF IN, single capture, save binary.
""")
MC('sc-1', r"Why should the Rigol's 10 MHz REF IN be fed from your GPS reference for phase-noise captures?",
   r"The sample clock then shares your reference, so phase and frequency aren't off by ppm",
   r"The trigger system then locks to GPS time, so captures start on the GPS second",
   r"The front end then uses the reference to calibrate gain, so amplitudes improve",
   r"The ADC then gains two effective bits, since its clock jitter drops by 10 dB",
   r"Phase from a capture is measured against the scope's own clock. At ±1.5 ppm, a 25 MHz beat reads up to ±37 Hz off and the timebase wanders. Locking the scope to GPS puts it on the same reference as the comb and OPL DDS.",
   "What clock is phase measured against?")
NQ('sc-2', r"The scope timebase error is 1.5 ppm. What frequency error is that on a 25 MHz beat, in Hz?", 25e6*1.5e-6, 'Hz',
   r"$25\times10^6\times1.5\times10^{-6}=37.5\ \text{Hz}$. Over a 1 s record that's 37.5 cycles of accumulated phase error, which is why the external reference matters.",
   "Multiply frequency by the fractional error.", tol=0.005)
MC('sc-3', r"For a 25 MHz beat, which bandwidth-limit setting lowers noise without hurting the signal?",
   r"250 MHz limit", r"20 MHz limit", r"Full bandwidth", r"1 MΩ input with full bandwidth",
   r"The 250 MHz limit is 10× above the beat, so the beat passes untouched while the noise bandwidth drops from 1 GHz to 250 MHz (about 6 dB less noise). The 20 MHz limit would attenuate the 25 MHz beat. Switching to 1 MΩ changes impedance, not just bandwidth, and mismatches your 50 Ω source.",
   "The filter must be well above the signal.")
MC('sc-4', r"Which acquisition mode would ruin a capture meant for phase-noise analysis?",
   r"Average mode, since it averages successive triggers together",
   r"Normal mode, since it stores every raw sample unchanged",
   r"Single capture, since it records one triggered record",
   r"50 Ω input, since it terminates the detector's output",
   r"Averaging repeated triggered waveforms removes everything not synchronized to the trigger, including the random phase fluctuations you're trying to measure. Use Normal mode and a single long capture.",
   "Which mode combines several captures?")
NQ('sc-5', r"With all 4 channels on, the MHO5104 offers 250 Mpts. At 125 MSa/s, how long a record can you take, in seconds?", 250e6/125e6, 's',
   r"$T=N/f_s=2.5\times10^8/1.25\times10^8=2\ \text{s}$. Nyquist is 62.5 MHz, enough for a 25 MHz beat, and 2 s gives 0.5 Hz bins.",
   "T = N / fs.")
TF('sc-6', r"Switching off two unused channels on the MHO5104 can double the available sample rate and memory per channel.", True,
   r"Full-channel mode (all 4) runs at 2 GSa/s and 250 Mpts; single/half-channel modes allow 4 GSa/s and 500 Mpts. Turn off what you don't need.",
   "Memory and ADCs are shared between channels.")
MC('sc-7', r"Why save large captures as binary instead of CSV?",
   r"Binary is compact and fast to read; CSV of 100 Mpts is huge and slow",
   r"Binary keeps 16-bit samples; CSV truncates them to the 8-bit display",
   r"Binary stores the GPS timestamp; CSV drops the trigger time",
   r"Binary includes the FFT; CSV holds the time-domain samples",
   r"A text line per sample makes a 100 Mpts CSV several GB and very slow to write and parse. Binary stores raw integer samples plus scale factors; read them with NumPy and apply V/div and offset.",
   "Think file size: bytes per sample.")
NQ('sc-8', r"The scope noise is about 350 µV rms at full 1 GHz bandwidth. If that noise is white, what is it with the 250 MHz limit on, in µV rms?", 350*sqrt(250/1000), 'µV',
   r"Noise voltage scales as $\sqrt{B}$: $350\times\sqrt{0.25}=175\ \mu\text{V rms}$, 6 dB lower.",
   "Voltage noise ∝ √bandwidth.", tol=0.01)
MC('sc-9', r"You'll look at baseband I and Q (a few kHz wide) from your IQ chain. Which setup fits?",
   r"50 Ω, 20 MHz BW limit, high-res or normal mode, low sample rate, long record",
   r"1 MΩ, full bandwidth, average mode, 4 GSa/s, shortest record possible",
   r"50 Ω, full bandwidth, peak detect mode, 4 GSa/s, and a 1 µs record",
   r"1 MΩ, 250 MHz BW limit, average mode, 2 GSa/s, and FFT view",
   r"Baseband signals are slow: a 20 MHz limit and low sample rate cut noise and aliasing, high-res mode adds bits, and a long record captures slow phase drift. Average and peak-detect modes distort what you want to measure.",
   "Slow signal → limit bandwidth, add bits, record long.")
OR('sc-10', r"How would you set up the Rigol to capture your 25 MHz beat for a phase-noise analysis in Python, and why each setting?",
   r"""50 Ω input to match the source; 250 MHz bandwidth limit to cut noise without touching 25 MHz; V/div so the beat fills ~80% of the range (use all 12 bits, no clipping); Normal acquisition (not average, which removes phase noise); turn off unused channels; sample rate 100–250 MSa/s (well above 50 MSa/s Nyquist for 25 MHz, and an anti-alias margin); memory 100–250 Mpts for ~1–2.5 s (sets the lowest offset frequency ~1 Hz and allows averaging); GPS 10 MHz on REF IN so the sample clock is on the same reference; single capture; save binary with scale factors; then Hilbert transform → unwrap → remove carrier ramp → Welch PSD → $\mathcal L(f)$ and Allan deviation.""",
   ['50 Ω input', '250 MHz bandwidth limit', 'Fill the vertical range', 'Normal mode, not average', 'Sample rate well above 2× beat', 'Record length sets lowest offset', 'GPS 10 MHz on REF IN', 'Binary export and Hilbert processing'])

# =====================================================================
U('both', 'Using both instruments on your bench', '🧪',
  r"Which instrument answers which question, measuring beat SNR and lock quality, capturing for phase noise, and a checklist for every session.")
L('both-1', 'The right tool for each question', 10, r"""
# Two instruments, different jobs
| Question | Use | Why |
|---|---|---|
| Is there a beat, where, how strong? | 8563E | Wide span, high dynamic range, log scale |
| Is the SNR enough to lock? | 8563E | SNR in a known RBW |
| Is the lock good? Loop bandwidth? | 8563E | Servo bumps, carrier vs pedestal |
| What's the phase vs time? | Rigol | Keeps phase; the analyzer doesn't |
| Phase noise below the analyzer's floor, or at < 100 Hz offsets | Rigol + Python | Long records, GPS clock |
| Interferometer phase (I/Q) vs temperature | Rigol (+IQ chain) | Time-domain, multi-channel |
| Spurs, harmonics, driver purity | 8563E | 100 dB view, attenuation test |

## Beat note workflow
1. **Find it** on the 8563E: wide span, max hold.
2. **Maximize it**: paddles for peak height at fixed RBW; check the floor is not the analyzer (block light).
3. **Check SNR**: ≥ 30 dB in 100 kHz RBW before closing the OPL loop.
4. **Lock**, then **verify** on the 8563E: carrier at the DDS target, servo bumps at a sensible offset, no limit-cycle sidebands.
5. **Capture** on the Rigol for quantitative phase noise and long-term behavior.

## Phase from a scope record, briefly
For a beat $v(t)=A\cos(2\pi f_bt+\varphi(t))$:
1. Remove DC; band-pass around $f_b$.
2. Hilbert transform → analytic signal $z(t)=v+i\mathcal H[v]$.
3. $\varphi_\text{total}=\text{unwrap}(\arg z)$; subtract the fitted $2\pi f_bt$ ramp.
4. Welch PSD of $\varphi$ → $S_\varphi(f)$; then $\mathcal L(f)\approx S_\varphi(f)/2$ (in dBc/Hz: $10\log_{10}S_\varphi-3$).
5. Allan deviation from the instantaneous frequency.

Requirements: $f_s>2f_b$ with anti-alias margin, a long enough record, and a GPS-locked scope clock. Phase noise on the scope's own clock appears in your result unless the clock shares your reference.

## Cross-checking the two
The total beat power from the scope ($V_\text{rms}^2/50$) should match the 8563E's peak reading within about 1–2 dB, if both are at 50 Ω. A 6 dB mismatch usually means the scope was at 1 MΩ.

## Session checklist
- Detector and RF levels within limits (scope ≤ 5 V rms at 50 Ω; analyzer ≤ +30 dBm, ≤ ±0.2 V DC if DC-coupled).
- Both instruments on GPS 10 MHz.
- Scope at 50 Ω, BW limit set, unused channels off.
- Analyzer attenuation checked (+10 dB test).
- Write down RBW with every SNR, sample rate and record length with every capture.
""")
MC('bo-1', r"You need the interferometer phase vs time during a 77 K cooldown. Which instrument records it?",
   r"The Rigol, since it captures the waveform and keeps phase",
   r"The 8563E, since its zero-span mode records power vs time",
   r"The 8563E, since its noise marker reports phase in dBc/Hz",
   r"The Rigol, through its built-in FFT magnitude display",
   r"Only a time-domain capture (or I/Q) keeps phase. Zero span on the analyzer gives power vs time, not phase; the noise marker gives noise density; an FFT magnitude display discards phase.",
   "Which instrument keeps phase?")
NQ('bo-2', r"From a Welch PSD you get $S_\varphi=2\times10^{-9}\ \text{rad}^2/\text{Hz}$ at 1 kHz offset. What is $\mathcal L(1\ \text{kHz})$ in dBc/Hz?",
   10*log10(2e-9/2), 'dBc/Hz',
   r"$\mathcal L\approx S_\varphi/2=10^{-9}$, so $10\log_{10}(10^{-9})=-90\ \text{dBc/Hz}$.",
   "𝓛 ≈ S_φ/2, then 10·log10.", tol=0.003)
MC('bo-3', r"The scope says the beat is 5.6 mV rms at 50 Ω; the 8563E reads −32 dBm. Do they agree?",
   r"Yes, 5.6 mV rms in 50 Ω is about −32 dBm",
   r"No, 5.6 mV rms in 50 Ω is about −38 dBm",
   r"No, 5.6 mV rms in 50 Ω is about −26 dBm",
   r"Yes, provided the scope was set to 1 MΩ",
   r"$P=V_\text{rms}^2/50=(5.6\times10^{-3})^2/50=6.3\times10^{-7}\ \text{W}=6.3\times10^{-4}\ \text{mW}$, and $10\log_{10}(6.3\times10^{-4})=-32\ \text{dBm}$. They agree. If the scope had been at 1 MΩ it would have shown about twice the voltage, 6 dB high.",
   "P = V²/50, then dBm.")
TF('bo-4', r"The Hilbert-transform method needs the scope's sample rate above twice the beat frequency (with margin), and a record long enough for the lowest offset frequency you care about.", True,
   r"Sampling must represent the beat without aliasing, and the record length sets the lowest resolvable offset ($\approx1/T$). Locking the scope to GPS keeps its clock from adding phase drift.",
   "Nyquist for the beat; duration for low offsets.")
MC('bo-5', r"Before closing the OPL loop, which check uses the right instrument?",
   r"Beat SNR ≥ 30 dB in 100 kHz RBW on the 8563E",
   r"Beat phase noise at 1 Hz offset from a scope FFT",
   r"Beat amplitude in average mode on the scope",
   r"Beat frequency from the 8563E at 26.5 GHz span",
   r"SNR in a known RBW is exactly what the analyzer shows well. A 26.5 GHz span would put 44 MHz in each bucket and lose the beat; scope average mode removes phase information; 1 Hz-offset phase noise isn't needed to decide if the loop can lock.",
   "Which reading tells you the phase detector won't slip?")
