S = {
# ================= phase noise =================
'p1':r"""**Formula:** in the small-angle approximation, $\mathcal L(f)=\tfrac12S_\varphi(f)$, so $S_\varphi=2\mathcal L$.

**In dB:** $10\log_{10}2=3.01$:
$$S_\varphi=-100+3=-97\ \text{dB rad}^2/\text{Hz}$$""",
'p2':r"""**Formula:** ideal multiplication by $N$ adds $20\log_{10}N$:
$$N=\frac{100\ \text{MHz}}{10\ \text{MHz}}=10,\qquad 20\log_{10}10=20\ \text{dB}$$
**Result:**
$$\mathcal L(1\ \text{kHz})=-140+20=-120\ \text{dBc/Hz}$$""",
'p3':r"""**Formula:** $\delta\nu=\frac{1}{2\pi}\dot\varphi$, so in the Fourier domain
$$S_\nu(f)=f^2S_\varphi(f)$$
**Substitute:**
$$S_\nu=(10^{3})^2\times10^{-6}=1\ \text{Hz}^2/\text{Hz}$$""",
'p4':r"""**Reasoning.** White frequency noise means each averaging interval's mean frequency is independent, so averaging $\tau$ seconds reduces the scatter like $1/\sqrt\tau$:
$$\sigma_y(\tau)\propto\tau^{-1/2}$$
White PM gives $\tau^{-1}$, flicker FM gives $\tau^0$, and random-walk FM gives $\tau^{+1/2}$.""",
'p5':r"""**Reasoning.** For flicker FM and random-walk FM, the ordinary variance of frequency keeps growing as you record longer, because the mean itself wanders. It has no stable value. The Allan variance uses differences of adjacent averages, $\tfrac12\langle(\bar y_{k+1}-\bar y_k)^2\rangle$, which cancels slow wander so it converges. The slope of $\sigma_y(\tau)$ then identifies the noise type.""",
'p6':r"""**Formula:** for one-sided white frequency noise $S_\nu=h_0$, the line is Lorentzian with
$$\Delta\nu_\text{FWHM}=\pi h_0$$
**Substitute:**
$$\Delta\nu=\pi\times1000=3142\ \text{Hz}$$""",
'p7':r"""**Formula:**
$$t_\text{rms}=\frac{\sigma_\varphi}{2\pi\nu_0}$$
**Substitute:**
$$t_\text{rms}=\frac{0.01}{2\pi\times10^{8}}=\frac{0.01}{6.283\times10^{8}}=1.59\times10^{-11}\ \text{s}$$
**Result:** $\approx15.9\ \text{ps}$.""",
'p8':r"""**Reasoning.** A real signal $x(t)=A\cos\theta(t)$ doesn't tell you $\theta$ directly. The Hilbert transform makes the quadrature partner $A\sin\theta$, so the analytic signal is $z=x+i\mathcal H\{x\}=Ae^{i\theta}$. Then $\theta=\arg z$ is the instantaneous phase and $|z|$ the amplitude. It isn't a filter, and it doesn't remove the carrier or compute a PSD.""",
'p9':r"""**Reasoning.** $\arg z$ wraps into $(-\pi,\pi]$ and contains $2\pi f_ct$, a ramp that grows forever.
1. **Unwrap** to remove the $2\pi$ jumps.
2. **Fit and subtract** $2\pi f_ct+\varphi_0$. The fit also gives the exact carrier frequency.

Leaving the ramp in would dominate the PSD with huge leakage.""",
'p10':r"""**Answer: false.** An analyzer measures power vs frequency. AM sidebands and PM sidebands land at the same offsets, so the trace shows their sum. At small offsets PM usually dominates for lasers, but you can't be sure without a phase-sensitive method (a phase detector, IQ demodulation, or a Hilbert analysis that normalizes the amplitude).""",
'p11':r"""**Reasoning.** The beat's phase is $\varphi_1-\varphi_2$. For independent sources the frequency-noise PSDs add. For white FM, $\Delta\nu=\pi h_0$ is linear in $h_0$, so the widths add:
$$\Delta\nu_\text{beat}=10+10=20\ \text{kHz}$$
(For Gaussian lineshapes they would add in quadrature instead.)""",
'p12':r"""**Formula:** frequency resolution (bin spacing) $=f_s/N_\text{seg}$:
$$\Delta f=\frac{10^{6}}{65{,}536}=15.26\ \text{Hz}$$
The lowest usable offset is a few bins, about 50 Hz. Longer segments give finer resolution but fewer averages.""",
'p13':r"""**Formula:**
$$y=\frac{\delta\nu}{\nu_0}=\frac{10^{3}}{1.934\times10^{14}}=5.17\times10^{-12}$$""",
'p14':r"""**Reasoning.** A flat $\sigma_y(\tau)\propto\tau^0$ means averaging longer no longer improves the frequency estimate. That's the signature of **flicker FM** (the flicker floor). Drift would make it rise as $\tau^{+1}$, and white PM or white FM would keep falling.""",
# ================= iq =================
'i1':r"""**Reasoning.** $\arctan(Q/I)$ only sees the ratio, so $(I,Q)=(1,1)$ and $(-1,-1)$ give the same $45^\circ$. Its range is only $(-\pi/2,\pi/2)$. atan2 uses the signs of both $I$ and $Q$ to return the correct angle in $(-\pi,\pi]$, which is essential before unwrapping.""",
'i2':r"""**Given:** $I=0.3$, $Q=-0.3$.

**Quadrant:** $I>0$, $Q<0$ is the 4th quadrant.
$$\varphi=\text{atan2}(-0.3,\,0.3)=-\frac{\pi}{4}=-0.7854\ \text{rad}$$
Plain $\arctan(-1)$ happens to agree here; it would fail for $I<0$.""",
'i3':r"""**Reasoning.** An offset shifts the circle's center by $(p,q)$. As $\varphi$ goes once around, the vector from the origin to the point is too long on one side and too short on the other, so the angle error has the form $\approx(p/a)\sin\varphi$: **once per fringe**, period $2\pi$.""",
'i4':r"""**Reasoning.** Gain mismatch stretches the circle into an ellipse along one axis, and quadrature error shears it. An ellipse looks the same after rotating by $\pi$, so the angle error repeats twice per revolution:
$$\delta\varphi\approx\tfrac{g-1}{2}\sin2\varphi\quad\text{or}\quad\tfrac{\delta}{2}\cos2\varphi$$
That's period $\pi$, twice per fringe.""",
'i5':r"""**Formula:** single-pass MZI, $\delta\text{OPL}=\dfrac{\lambda\,\delta\varphi}{2\pi}$.

**Substitute:**
$$\delta\text{OPL}=\frac{1.55\times10^{-6}\times10^{-3}}{2\pi}=2.47\times10^{-10}\ \text{m}$$
**Result:** $0.247\ \text{nm}$. (A double-pass Michelson would be half that.)""",
'i6':r"""**Answer: true.** atan2 returns values in $(-\pi,\pi]$. Unwrapping assumes the true change between samples is the smallest one, so any jump bigger than $\pi$ gets "corrected" the wrong way by $2\pi$. That means $|\Delta\varphi|<\pi$ per sample, which is a Nyquist condition on the phase.""",
'i7':r"""**Condition:** $|\Delta\varphi|<\pi$ per sample, so $\dot\varphi/f_s<\pi$:
$$f_s>\frac{\dot\varphi}{\pi}=\frac{1000}{\pi}\approx318\ \text{Sa/s}$$
In practice, sample several times faster for margin against noise.""",
'i8':r"""**Reasoning.** The 80 MHz beat carries $\varphi_\text{opt}+\phi_\text{RF}(t)$, the AOM driver's phase. If the LO is the same source, it carries $\phi_\text{RF}(t)$ too, and demodulation forms the difference:
$$\varphi_\text{meas}=\varphi_\text{opt}+\phi_\text{RF}-\phi_\text{RF}=\varphi_\text{opt}$$
The driver's phase noise is common mode and cancels (apart from a small decorrelation due to cable delay).""",
'i9':r"""**Reasoning.** An ellipse has five parameters (two centers, two axes, one tilt). A least-squares conic fit needs data around the whole curve; a short arc constrains them poorly. So the phase must sweep at least $2\pi$ during the fit, for example during cooldown or with a small laser frequency scan.""",
'i10':r"""**Model:** $I=\cos\varphi$, $Q=\sin(\varphi+\delta)\approx\sin\varphi+\delta\cos\varphi$.

**Error:** $\partial\,\text{atan2}/\partial Q=\cos\varphi$, so
$$\delta\varphi_\text{err}\approx\delta\cos^2\varphi=\frac{\delta}{2}+\frac{\delta}{2}\cos2\varphi$$
The constant $\delta/2$ is a harmless offset. The periodic part has amplitude $\delta/2$:
$$\frac{\delta}{2}=0.5^\circ=0.5\times\frac{\pi}{180}=8.73\ \text{mrad}$$""",
'i11':r"""**Model:** $I=\cos\varphi$, $Q=g\sin\varphi$ with $g=1.02$.

**Error:** for small $g-1$,
$$\delta\varphi_\text{err}\approx\frac{g-1}{2}\sin2\varphi$$
**Amplitude:**
$$\frac{0.02}{2}=0.01\ \text{rad}=10\ \text{mrad}$$
That's about 2.5 nm of path at 1550 nm, so it's worth correcting.""",
'i12':r"""**Reasoning.** In homodyne the interference sits at DC, where:
- electronic offsets, drift and 1/f noise live,
- laser intensity changes look the same as phase changes,
- sensitivity vanishes at fringe peaks, and the sign of the phase change is ambiguous.

Putting it on an 80 MHz carrier moves the signal away from all of that and makes the direction unambiguous. It doesn't change detector efficiency, and you still need the lock and the IQ demodulation.""",
}
