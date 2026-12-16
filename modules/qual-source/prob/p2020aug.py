EXAM=('2020-08','August 2020')
P=[
dict(n=1,title='Three-path beam-splitter lattice with a broadband source',topic='6115',statement=r"""A linearly polarized source (scalar problem) feeds the four-beamsplitter interferometer shown. $L_1=L_2=500\lambda$, $L_3=1000\lambda$, mirrors M1 and M2 are perfect, and the identical beamsplitters have amplitude ratio $t/r=2/3$. Three delays $\varphi_1,\varphi_2,\varphi_3$ are inserted.

![Interferometer](img:f20p1)

a) Bandwidth 3 nm at $\lambda=1000$ nm; transverse coherence is large. Find the detected intensity as a function of Δ for $\varphi_1=\varphi_2=9\pi$, $\varphi_3=k\Delta$, with $\Delta=500\lambda$. (6)
b) The same with a 30 nm bandwidth. (4)""",
solution=r"""**Paths to the detector** (the right-going output of BS4). Each '\' element reflects right-moving light downward and down-moving light to the right.
- A: BS1 reflect → $\varphi_1$ → M2 → BS3 transmit → BS4 transmit: amplitude $rt^2e^{i\varphi_1}$.
- B: BS1 transmit → BS2 reflect → $\varphi_2$ → BS3 reflect → BS4 transmit: $r^2t^2e^{i\varphi_2}$.
- C: BS1 t → BS2 t → M1 → $\varphi_3$ → BS4 reflect: $rt^2e^{i\varphi_3}$.

All three have the **same geometric length** ($L_1+L_2+L_3$), so only the delays matter. Lossless with real coefficients assumed: $r=3/\sqrt{13}=0.832$, $t=2/\sqrt{13}$, $t^2=4/13$.

**a)** With $\varphi_1=\varphi_2=9\pi$ ($e^{i9\pi}=-1$), A and B are mutually coherent (both delayed by $4.5\lambda$):
$$E=E_0t^2\left[-(r+r^2)+re^{ik\Delta}\right].$$
Averaging over the spectrum, the A+B vs C cross term carries the degree of coherence $\gamma(\Delta)$ (the $4.5\lambda$ offset is negligible):
$$I(\Delta)=I_0t^4\left[(r+r^2)^2+r^2-2r^2(1+r)\,|\gamma(\Delta)|\cos k_0\Delta\right]=I_0\left[0.286-0.240\,\gamma(\Delta)\cos k_0\Delta\right].$$
Coherence length $l_c=\lambda^2/\delta\lambda=(1000)^2/3$ nm $=333$ µm $=333\lambda$. For a flat (rectangular) spectrum, $\gamma=\text{sinc}(\Delta/l_c)=\frac{\sin(\pi\Delta/l_c)}{\pi\Delta/l_c}$. At $\Delta=500\lambda$: $\Delta/l_c=1.5$, $\gamma=-0.212$, and $\cos k_0\Delta=\cos(1000\pi)=1$, so
$$I=I_0(0.286+0.051)=0.34\,I_0.$$
Fringes of period λ in Δ, with visibility about $0.24|\gamma|/0.29$ ≈ 18% here.

**b)** 30 nm gives $l_c=33\lambda$, so $\Delta/l_c=15$ and $\gamma=\text{sinc}(15)=0$ (and ≈ 0 for any smooth spectrum). Path C adds incoherently:
$$I=I_0t^4\left[(r+r^2)^2+r^2\right]=0.29\,I_0,$$
with no interference. A and B still interfere, because their mutual delay is only the common 9π.""",
answers=[r"All three paths have equal geometric length; A, B ∝ $-rt^2,-r^2t^2$; C ∝ $rt^2e^{ik\Delta}$",r"$I=I_0[0.286-0.240\,\gamma(\Delta)\cos k_0\Delta]$",r"3 nm: $l_c=333\lambda$, $\gamma(500\lambda)=\text{sinc}(1.5)=-0.21$ → $I\approx0.34I_0$",r"30 nm: $l_c=33\lambda$, γ ≈ 0 → $I\approx0.29I_0$ (no fringes)"]),
dict(n=2,title='Magnetized cold plasma: gyrotropic ε and Faraday rotation',topic='5312',statement=r"""A cold, charge-neutral electron plasma in a static field $\mathbf B_0=B_0\hat z$:
$$m_e\dot{\mathbf v}=-e[\mathbf E+\mathbf v\times\mathbf B_0]-\frac{m_e}{\tau}\mathbf v.$$
a) Derive the equation for $\mathbf P(\omega)=-en_e\mathbf r(\omega)$. (2)
b) Show $M\mathbf P=\varepsilon_0\mathbf E$ for a 3×3 matrix $M$, using $\omega_p^2=\frac{n_ee^2}{\varepsilon_0m_e}$, $\omega_c=\frac{eB}{m_e}$, $X=\frac{\omega_p^2}{\omega^2}$, $Y=\frac{\omega_c}\omega$, $Z=\frac1{\omega\tau}$, $U=1+iZ$. (2)
c) Derive $\varepsilon_r=\begin{pmatrix}S&-iD&0\\iD&S&0\\0&0&P\end{pmatrix}$ with $S=1-\frac{UX}{U^2-Y^2}$, $D=-\frac{XY}{U^2-Y^2}$, $P=1-\frac XU$. (1)
d) Show that a wave along $z$ splits into LCP/RCP with $\eta_\pm=\sqrt{S\pm D}$. (2)
e) For $\tau\to\infty$, $\omega\gg\omega_p,\omega_c$, find the rotary power Δ (rotation per unit length). (2)
f) What happens for propagation normal to $\mathbf B_0$? (1)""",
solution=r"""Use $e^{-i\omega t}$: $\mathbf v=-i\omega\mathbf r$, $\dot{\mathbf v}=-\omega^2\mathbf r$, and $\mathbf r=-\mathbf P/n_ee$.

**a)** $-m\omega^2\mathbf r=-e\mathbf E+i\omega e\,\mathbf r\times\mathbf B_0+\frac{i\omega m}{\tau}\mathbf r$. Substituting $\mathbf r$ and multiplying by $\frac{n_ee}{m\omega^2}$:
$$(1+iZ)\mathbf P+iY\,\mathbf P\times\hat z=-\varepsilon_0X\mathbf E.$$
**b)** With $\mathbf P\times\hat z=(P_y,-P_x,0)$:
$$M=-\frac1X\begin{pmatrix}U&iY&0\\-iY&U&0\\0&0&U\end{pmatrix},\qquad M\mathbf P=\varepsilon_0\mathbf E.$$
**c)** $\mathbf P=\varepsilon_0M^{-1}\mathbf E$, i.e. $\chi=M^{-1}$. The formula-sheet inverse with $a=U$, $b=-Y$ gives
$$\chi=-\frac{X}{U^2-Y^2}\begin{pmatrix}U&-iY&0\\iY&U&0\\0&0&\frac{U^2-Y^2}{U}\end{pmatrix}.$$
Then $\varepsilon=1+\chi$ gives $S=1-\frac{UX}{U^2-Y^2}$, $\varepsilon_{xy}=\frac{iXY}{U^2-Y^2}\equiv-iD$ with $D=-\frac{XY}{U^2-Y^2}$, and $P=1-\frac XU$ ✓.

**d)** For $\mathbf k\parallel\hat z$, $\mathbf E$ is transverse: $\begin{pmatrix}S&-iD\\iD&S\end{pmatrix}\begin{pmatrix}1\\\pm i\end{pmatrix}=(S\pm D)\begin{pmatrix}1\\\pm i\end{pmatrix}$. The eigenpolarizations are circular, $\hat x\pm i\hat y$, with $\eta_\pm^2=S\pm D$ (the + one rotates $x\to y$: LCP in the optics convention). A linear input = equal LCP + RCP.

**e)** With $Z=0$, $U=1$: $\eta_\pm^2=1-\frac{X}{1\mp Y}$. For $X,Y\ll1$: $\eta_\pm\approx1-\frac X2(1\pm Y)$, so $\eta_+-\eta_-=-XY$. The plane of polarization rotates by half the circular phase difference:
$$\Delta=\frac{\omega}{2c}|n_+-n_-|=\frac{\omega}{2c}XY=\frac{\omega_p^2\,\omega_c}{2c\,\omega^2}\ \text{rad/m}$$
(**Faraday rotation**, $\propto n_eB_0\lambda^2$). The sense is fixed by $\mathbf B_0$, not by the propagation direction (non-reciprocal: a round trip doubles it).

**f)** For $\mathbf k\perp\mathbf B_0$ the modes are **linear**: an 'ordinary' mode with $\mathbf E\parallel\mathbf B_0$ and $n^2=P=1-X$ (unaffected by B), and an 'extraordinary' mode with $\mathbf E\perp\mathbf B_0$ and $n^2=\frac{S^2-D^2}{S}$. That's magnetically induced **linear birefringence**: the Cotton–Mouton (Voigt) effect, $\propto B_0^2$.""",
answers=[r"$U\mathbf P+iY\,\mathbf P\times\hat z=-\varepsilon_0X\mathbf E$",r"$M=-\frac1X\begin{pmatrix}U&iY&0\\-iY&U&0\\0&0&U\end{pmatrix}$",r"$\varepsilon=1+M^{-1}$ → S, D, P as given",r"Circular eigenmodes $\hat x\pm i\hat y$, $\eta_\pm^2=S\pm D$",r"Faraday: $\Delta=\omega_p^2\omega_c/(2c\omega^2)$",r"$\mathbf k\perp\mathbf B$: linear birefringence (Cotton–Mouton/Voigt)"]),
dict(n=3,title='Reverse-engineer a slab mode from its intensity minima',topic='6111',statement=r"""A slab waveguide: 4 µm film, $n_f=1.5$, unknown substrate, air cover. A TE beam ($\lambda_0=500$ nm) excites one guided mode; its intensity profile is shown.

![Mode profile](img:f20p3)

The first minimum is 0.6426 µm from the film center toward the air; the second is 0.78627 µm from the center toward the substrate. Find:
a) the mode number (1); b) the wave vectors in cover, film and substrate (5); c) the normalized field in film, cover and substrate (4).""",
solution=r"""**a)** Three lobes, two nulls: **TE₂** ($m=2$).

**b)** In the film, $E_y\propto\cos\left[\kappa x+\frac{\phi_c-\phi_s}{2}\right]$, with $x$ from the center and the cover at $x=+d/2$. Adjacent zeros are $\pi/\kappa$ apart:
$$\kappa=\frac{\pi}{0.6426+0.78627}=2.1987\ \mu\text{m}^{-1},\qquad\delta=\frac{\phi_c-\phi_s}2=\frac\pi2-\kappa(0.6426)=0.1579.$$
Mode condition: $\kappa d-\phi_c-\phi_s=2\pi$, so $\phi_c+\phi_s=8.7946-6.2832=2.5114$. With $\phi_c-\phi_s=0.3159$: $\phi_c=1.4137$, $\phi_s=1.0978$.
$$\gamma_c=\kappa\tan\phi_c=13.88\ \mu\text{m}^{-1},\qquad\gamma_s=\kappa\tan\phi_s=4.296\ \mu\text{m}^{-1}.$$
$k_0=12.566$ µm⁻¹, so $\beta=\sqrt{(k_0n_f)^2-\kappa^2}=18.721$ µm⁻¹ ($n_\text{mode}=1.4898$).
Checks: $\sqrt{\beta^2-\gamma_c^2}/k_0=1.0000$ (air ✓), and the substrate is $n_s=\sqrt{\beta^2-\gamma_s^2}/k_0=1.450$ (fused silica).

Wave vectors ($\hat x$ transverse, $\hat z$ along the guide):
- Film: $\pm2.199\hat x+18.72\hat z$ µm⁻¹ (bouncing at $\cos^{-1}(\beta/k_0n_f)=6.7°$ from the axis).
- Cover: $-j13.88\hat x+18.72\hat z$ (evanescent).
- Substrate: $+j4.296\hat x+18.72\hat z$ (evanescent).

**c)** Normalized to the peak (lobes all equal 1, at $x=-0.072$ and $-0.072\pm1.429$ µm):
$$E_y=\begin{cases}-0.156\,e^{-13.88(x-2)}&x\ge2\ \mu\text{m (air)}\\\cos(2.199x+0.158)&|x|\le2\\-0.456\,e^{+4.296(x+2)}&x\le-2\ \mu\text{m (substrate)}\end{cases}$$
(times $e^{-j18.72z}$). Continuity of $E_y$ and $dE_y/dx$ holds at both boundaries. The air tail is very short (72 nm); the substrate tail is longer (233 nm).""",
answers=[r"TE₂ (two nulls)",r"$\kappa=\pi/(x_1-x_2)=2.199$ µm⁻¹, $\delta=0.158$",r"$\phi_c=1.414$, $\phi_s=1.098$ → $\gamma_c=13.88$, $\gamma_s=4.30$ µm⁻¹",r"$\beta=18.72$ µm⁻¹ ($n_\text{mode}=1.490$), $n_s=1.450$",r"$E=\cos(2.199x+0.158)$; tails $-0.156e^{-13.88(x-2)}$, $-0.456e^{4.30(x+2)}$"]),
dict(n=4,title='Camera lens to resolve a fence at 1 km (MTF ≥ 0.5)',topic='6211',statement=r"""A fence has alternating white and dark boards of equal width, 10 pairs per meter. With a diffraction-limited system, incoherent illumination at $\lambda_0=500$ nm, and the camera 1 km away, specify the lens parameters needed to resolve the fence's fundamental frequency with no more than 50% loss of contrast. State assumptions. (Any aperture shape; daytime, enough light, sensitive detector.)""",
solution=r"""**Object frequency.** Period 0.1 m at 1 km subtends $10^{-4}$ rad, so the fundamental is $\xi=10^4$ cycles/rad.

**Incoherent MTF.** The cutoff (in angle) is $\xi_c=D/\lambda$. Require $\text{MTF}(\xi/\xi_c)\ge0.5$.
- **Square aperture** (side $D$): $\text{MTF}=1-s$ with $s=\xi/\xi_c$. $1-s=0.5$ gives $s=0.5$, so $D=\frac{\xi\lambda}{0.5}=\frac{10^4(5\times10^{-7})}{0.5}=1.0$ cm.
- **Circular aperture**: $\text{MTF}=\frac2\pi[\cos^{-1}s-s\sqrt{1-s^2}]=0.5$ gives $s=0.404$, so $D=\frac{10^4(5\times10^{-7})}{0.404}=1.24$ cm.

So the **entrance pupil must be at least about 1.0 cm (square) or 1.25 cm (circular).**

**Focal length / detector.** The image period is $f\times10^{-4}$. To sample the fundamental without aliasing (and with little pixel-MTF loss), use at least 2 (better 3–4) pixels per period: $f\ge\frac{2p}{10^{-4}}$. For $p=5$ µm, $f\ge10$ cm (about F/8 with the 1.25 cm pupil). Pixel MTF $\text{sinc}(p\nu)$ at 2 px/period is 0.64, which would eat into the 50% budget, so with $p=5$ µm choose $f\approx20$–30 cm (or enlarge D to compensate).

**Assumptions:** aberration-free; the 'contrast' refers to the fundamental sinusoid (the square-wave's fundamental has amplitude $4/\pi$ of the bar contrast); no atmospheric turbulence or motion blur (at 1 km in daylight, seeing could dominate for D of a few cm: $r_0\sim$ 5–10 cm, so it's marginal); λ = 500 nm is representative of the band.""",
answers=[r"Fundamental: 0.1 m at 1 km → $10^4$ cycles/rad",r"Incoherent cutoff $D/\lambda$; MTF = 0.5 at s = 0.5 (square), 0.404 (circle)",r"$D\ge1.0$ cm (square) or 1.24 cm (circular)",r"Focal length from sampling: $f\ge2p/10^{-4}$ (e.g. ≥10 cm for 5 µm pixels)"]),
dict(n=5,title="Lloyd's mirror with a point source; channeled spectrum",topic='6115',statement=r"""A monochromatic point source is a distance $d$ above a perfect mirror in the $(y,z)$ plane. An observer measures irradiance in the $(x,y)$ plane a distance $L\gg d$ away.

![Lloyd's mirror](img:f20p5)

a) Describe an equivalent interferometric system. (3)
b) Irradiance along $x$ for $d=1$ mm, $L=10$ cm. (3)
c) The source is replaced by a partially coherent point source with flat spectral density $S(\lambda)$ over 635–665 nm. What is the spectral density at $x=5$ mm? (4)""",
solution=r"""**a)** The mirror creates an image source at $-d$: two coherent point sources $2d$ apart with a **π phase difference** (perfect mirror, $r=-1$). That's **Young's double pinhole** (Lloyd's mirror) with half the field ($x<0$) blocked.

**b)** Path difference $\text{OPD}\approx\frac{2dx}{L}$:
$$I(x)=2I_1\left[1-\cos\frac{2\pi\,2dx}{\lambda L}\right]=4I_1\sin^2\!\left(\frac{2\pi dx}{\lambda L}\right),\quad x>0.$$
It's **dark at $x=0$** (the mirror plane), with period $\frac{\lambda L}{2d}=50\lambda$ (32.5 µm at 650 nm). The slow $1/r^2$ variation is negligible near the axis.

**c)** Each wavelength makes its own pattern, so the output spectrum is **channeled**: at $x=5$ mm, $\text{OPD}=\frac{2(1)(5)}{100}$ mm $=100$ µm.
$$S_\text{out}(\lambda)=4S(\lambda)\sin^2\!\left(\frac{\pi\cdot100\ \mu\text{m}}{\lambda}\right),\quad635<\lambda<665\ \text{nm}.$$
- Zeros at $\lambda=100\,\mu\text{m}/m$ for integer $m=151$–157: 662.3, 657.9, 653.6, 649.4, 645.2, 641.0, 636.9 nm.
- Maxima at $\lambda=100\,\mu\text{m}/(m+\tfrac12)$.
- Fringe spacing $\approx\lambda^2/\text{OPD}\approx4.2$ nm, so about 7 fringes across the band.

The broadband irradiance there is about $2\int S\,d\lambda$ (the fringes wash out since OPD ≫ $l_c=\lambda^2/30\,\text{nm}\approx14$ µm), but a spectrometer still sees full-contrast spectral fringes.""",
answers=[r"Image source at −d with π phase: Young's double source (half-field)",r"$I=4I_1\sin^2(2\pi dx/\lambda L)$, dark at x = 0, period $\lambda L/2d=50\lambda$",r"OPD = 2dx/L = 100 µm → $S_\text{out}=4S\sin^2(\pi\cdot100\mu\text{m}/\lambda)$",r"Channeled spectrum: zeros at 100 µm/m (m = 151…157), spacing ≈ 4.2 nm"]),
dict(n=6,title='AlSb Reststrahlen: εs, ωT, ωL, spring constant, density, polaritons',topic='5312',statement=r"""The graph shows $n$ and κ of AlSb in the IR. Treat the resonance as vibrations of fully ionic Al⁺Sb⁻ (atomic weights 26.982 and 121.76).

![AlSb n, κ](img:f20p6a)

Estimate: a) the static dielectric constant (1); b) the TO frequency at low k, and which feature you used (1); c) the LO frequency, and which feature (1); d) the effective spring constant K of the k = 0 TO mode in N/Å (1); e) the density of AlSb 'molecules' (m⁻³) (1); f) from the atomic weights, the TA–TO splitting at $k=\pi/a$ (1); g) using the $n(\nu)$ plot, draw the dispersion of light in AlSb in panel (b) (1); h) the maximum k of light in the regime shown (1); i) diatomic-chain TA and TO branches in panel (c) (1); j) with a two-atom unit cell and $a\approx2.8$ Å, the maximum phonon k (1).

![Panels](img:f20p6b)""",
solution=r"""Readings from the plot: $n(20\,\mu\text{m})\approx3.0$, $n(38\,\mu\text{m})\approx3.75$; κ and $n$ peak at $\lambda_T\approx31.5$ µm; $n=\kappa$ (ε′ = 0) at about 29.6 µm.

**a)** Single oscillator: $\varepsilon(\lambda)=\varepsilon_\infty+\frac{\Delta\varepsilon}{1-(\lambda_T/\lambda)^2}$.
- At 20 µm: $9.0=\varepsilon_\infty-0.675\Delta\varepsilon$.
- At 38 µm: $14.1=\varepsilon_\infty+3.20\Delta\varepsilon$.

So $\Delta\varepsilon\approx1.3$, $\varepsilon_\infty\approx9.9$, and **$\varepsilon_{st}\approx11.2$** (literature 12.0).

**b)** TO = the peak of κ (and of $n$), i.e. maximum absorption: $\lambda_T=31.5$ µm, **$\nu_T=9.5$ THz** (317 cm⁻¹).

**c)** LO = where $\varepsilon'=0$, i.e. $n=\kappa$ (just above the $n$ minimum, the short-wavelength edge of the Reststrahlen band): $\lambda_L\approx29.6$ µm, **$\nu_L\approx10.1$ THz**. LST check: $(31.5/29.6)^2=1.13=\varepsilon_{st}/\varepsilon_\infty$ ✓.

**d)** $\mu=\frac{26.98(121.76)}{148.74}$ amu $=3.67\times10^{-26}$ kg, so
$$K=\mu\omega_T^2=(3.67\times10^{-26})(2\pi\cdot9.5\times10^{12})^2\approx131\ \text{N/m}=1.3\times10^{-8}\ \text{N/Å}.$$
**e)** $\Delta\varepsilon=\frac{Ne^2}{\varepsilon_0\mu\omega_T^2}$, so $N=\frac{\varepsilon_0K\Delta\varepsilon}{e^2}\approx\frac{(8.85\times10^{-12})(131)(1.3)}{(1.6\times10^{-19})^2}\approx6\times10^{28}$ m⁻³. The real zincblende density is $4/a^3=1.7\times10^{28}$ ($a=6.14$ Å), so 'fully ionic' overstates the charge: $e^*\approx0.5e$ (AlSb is largely covalent).

**f)** Diatomic chain: $\omega_T(0)=\sqrt{2C/\mu}$; at the zone edge $\omega_\text{TO}=\omega_T\sqrt{\mu/M_\text{Al}}=0.905\omega_T=8.6$ THz and $\omega_\text{TA}=\omega_T\sqrt{\mu/M_\text{Sb}}=0.426\omega_T=4.05$ THz. **Splitting ≈ 4.5 THz.**

**g)** Light: $k=n(\omega)\omega/c$. The lower polariton branch rises from the origin with slope $c/\sqrt{\varepsilon_{st}}$ and bends over, with $k$ growing large as $\nu\to9.5$ THz. A **gap** (no propagating light, $\varepsilon<0$) spans 9.5–10.1 THz. The upper branch starts at $k\approx0$ at $\nu_L$ and approaches slope $c/\sqrt{\varepsilon_\infty}$.

**h)** The largest $k$ is near $\nu_T$, where $n\approx12$: $k_{\max}\approx\frac{12(2\pi)(9.5\times10^{12})}{3\times10^8}\approx2.4\times10^6$ m⁻¹ (finite because of damping). Elsewhere $k\lesssim10^6$ m⁻¹.

**i)** Over $0\le k\le\pi/a$: TA rises linearly from 0 (sound speed slope) to about 4.0 THz at the zone edge. TO starts at 9.5 THz at $k=0$ and droops to about 8.6 THz. A gap lies between (4.0–8.6 THz). On this scale, all of panel (b)'s photon $k$ values sit at $k\approx0$.

**j)** $k_{\max}=\pi/a=\pi/2.8\,\text{Å}=1.1\times10^{10}$ m⁻¹, about $5\times10^3$ times the photon k: light couples only to $k\approx0$ phonons.""",
answers=[r"$\varepsilon_\infty\approx9.9$, $\varepsilon_{st}\approx11.2$ (single-oscillator fit)",r"TO: κ/n peak, 31.5 µm → 9.5 THz",r"LO: ε′ = 0 (n = κ), 29.6 µm → 10.1 THz; LST ✓",r"$K=\mu\omega_T^2\approx131$ N/m = 1.3×10⁻⁸ N/Å",r"$N=\varepsilon_0K\Delta\varepsilon/e^2\approx6\times10^{28}$ m⁻³ (real 1.7×10²⁸ → e* ≈ 0.5e)",r"Zone edge: TO 8.6 THz, TA 4.05 THz → split ≈ 4.5 THz",r"Polariton gap 9.5–10.1 THz; light $k_{\max}\sim2.4\times10^6$ m⁻¹",r"Phonon $k_{\max}=\pi/a=1.1\times10^{10}$ m⁻¹"]),
dict(n=7,title=r'Uniaxial (c ∥ interface, in plane): indices and incident fields from $\mathbf H_t$',topic='6111',statement=r"""A plane wave in air ($\lambda_0=0.2\pi$ µm) is incident on a uniaxial medium. The transmitted magnetic field is
$$\mathbf H_t=\left[1.25\hat z\,e^{-j2.5k_0x}+(1.6\hat x-4.8\hat y)e^{-j2.4k_0x}\right]e^{-j0.8k_0y}.$$
The plane of incidence is $x$–$y$ with $x$ normal to the interface, and $\hat c\parallel\hat y$ (in the plane of incidence, parallel to the interface).

![Geometry](img:f20p7)

Determine: a) $n_O$ and $n_E$ (3); b) the transmitted $\mathbf E$ (3); c) the incident $\mathbf E$ and $\mathbf H$ (4). Leave π alone!""",
solution=r"""$k_0=10$ µm⁻¹, $k_y=0.8k_0$ everywhere.

**a)** Wave 2 has $\mathbf H$ in plane, so $\mathbf E\parallel\hat z\perp\hat c$: **ordinary**. $|\mathbf k|=k_0\sqrt{2.4^2+0.8^2}$, so **$n_O=\sqrt{6.4}=2.53$**. (Check: $\mathbf k\cdot\mathbf H=3.84-3.84=0$ ✓.)
Wave 1 has $\mathbf H\parallel\hat z$, so $\mathbf E$ is in the $x$–$y$ plane with a component along $\hat c$: **extraordinary**. With $\hat c=\hat y$: $\frac{k_x^2}{n_E^2}+\frac{k_y^2}{n_O^2}=k_0^2$, i.e. $\frac{6.25}{n_E^2}=1-\frac{0.64}{6.4}=0.9$, so **$n_E=\sqrt{6.944}=2.635$**.

**b)** $\mathbf E=-\frac{120\pi}{k_0}[\varepsilon]^{-1}(\mathbf k\times\mathbf H)$ with $\varepsilon=\text{diag}(n_O^2,n_E^2,n_O^2)$.
- Ordinary: $\frac{\mathbf k}{k_0}\times\mathbf H=(0,0,-12.8)$, so $\mathbf E_o=240\pi\,\hat z$.
- Extraordinary: $\frac{\mathbf k}{k_0}\times(1.25\hat z)=(1.0,-3.125,0)$, so $\mathbf E_e=-120\pi\left(\frac{1}{6.4},\frac{-3.125}{6.944},0\right)=(-18.75\pi,\,54\pi,\,0)$.
$$\mathbf E_t=240\pi\,\hat z\,e^{-jk_0(2.4x+0.8y)}+(-18.75\pi\hat x+54\pi\hat y)\,e^{-jk_0(2.5x+0.8y)}\ \text{V/m}.$$
**c)** Air: $k_{ix}=\sqrt{1-0.64}\,k_0=0.6k_0$, so $\theta_i=53.1°$.
- TE (ordinary): $r=\frac{0.6-2.4}{0.6+2.4}=-0.6$, $t=0.4$, so $E_{i,z}=240\pi/0.4=600\pi$.
- TM (extraordinary, tangential $\varepsilon_{yy}=n_E^2$): $r_H=\frac{0.6-2.5/6.944}{0.6+2.5/6.944}=\frac{0.6-0.36}{0.96}=0.25$, $t_H=1.25$, so $H_{i,z}=1$.

Then
$$\mathbf H_i=(4\hat x-3\hat y+\hat z)\,e^{-jk_0(0.6x+0.8y)}\ \text{A/m},\qquad\mathbf E_i=(-96\pi\hat x+72\pi\hat y+600\pi\hat z)\,e^{-jk_0(0.6x+0.8y)}\ \text{V/m}.$$
Check $H_y$: incident −3 + reflected TE $(-1.8)$ = −4.8 ✓ = transmitted.""",
answers=[r"Ordinary (E ∥ z): $n_O=\sqrt{6.4}=2.53$",r"Extraordinary: $6.25/n_E^2+0.64/6.4=1$ → $n_E=2.635$",r"$\mathbf E_t=240\pi\hat z(\ldots)+(-18.75\pi\hat x+54\pi\hat y)(\ldots)$",r"$r_{TE}=-0.6$, $r_{TM}=0.25$; $\mathbf H_i=4\hat x-3\hat y+\hat z$, $\mathbf E_i=-96\pi\hat x+72\pi\hat y+600\pi\hat z$"]),
dict(n=8,title='Dithered microbolometer camera: MTF budget',topic='6211',statement=r"""A microbolometer camera with a 3×3 'dither' of the focal plane, so the effective sample spacing is smaller than the detector:
- diffraction-limited lens, $D=5$ cm, $f=5$ cm;
- waveband 8–12 µm;
- detector size $d=24$ µm, effective pitch $p=8$ µm;
- 640×480 format.

a) Analyze it in the frequency domain and find its spatial resolution. (5)
b) What limits the resolution, and how could it be improved? (5)""",
solution=r"""Image-plane spatial frequency ν (cycles/mm). F/# $=f/D=1$.

**a) Components.**
- **Optics** (incoherent, circular): cutoff $\nu_c=\frac{1}{\lambda F}$ = 125 (8 µm), 100 (10 µm) and 83 (12 µm) cycles/mm.
- **Detector footprint:** $\text{MTF}_d=|\text{sinc}(d\nu)|$, first zero at $1/d=41.7$ cycles/mm.
- **Sampling:** the native pitch is 24 µm (Nyquist 20.8 cycles/mm). The 3×3 dither gives an 8 µm effective pitch, so **Nyquist = 62.5 cycles/mm**, above the detector zero: essentially no aliasing of what the pixel passes.

System MTF $=\text{MTF}_\text{opt}\cdot\text{sinc}(d\nu)$. At λ = 10 µm: $\nu=10$ gives 0.87 × 0.91 ≈ 0.79; $\nu=20$ gives 0.75 × 0.66 ≈ 0.49; $\nu=30$ gives 0.62 × 0.34 ≈ 0.21; $\nu=41.7$ gives 0.
**Resolution is set by the detector:** about one cycle per 24–48 µm in the image, i.e. an IFOV $=d/f=0.48$ mrad (about 0.5 m at 1 km). The diffraction spot ($2.44\lambda F=24$ µm at 10 µm) is about the same size, so optics and detector are comparably matched.
Field of view $=640(24\ \mu\text{m})/50\ \text{mm}=0.31$ rad (17.6° × 13.2°), sampled as 1920×1440 after dithering.

**b) Limits:** the detector aperture (sinc zero at $1/d$) plus diffraction at λ ≈ 10 µm. Dithering fixes **sampling/aliasing** but **cannot** raise the pixel MTF.

**Improvements:**
1. Smaller detectors (12 or 8 µm pixels: the sinc zero moves to 83–125 cycles/mm), at a cost in sensitivity (NETD) unless the optics stay fast.
2. Longer focal length at the same F/# (bigger D): finer IFOV and angular resolution, but a narrower FOV and bigger, costlier germanium optics.
3. Deconvolution or super-resolution processing of the dithered data (boost the MTF where SNR allows).
4. Shorter band (8–10 µm) for a higher optical cutoff.
5. A masked/apodized pixel aperture with microscanning (smaller effective d, with a light penalty).""",
answers=[r"Optics cutoff $1/\lambda F$ ≈ 83–125 cy/mm (F/1)",r"Detector MTF sinc(dν), zero at 1/d = 41.7 cy/mm",r"Dither → 8 µm pitch, Nyquist 62.5 cy/mm > 41.7 (no aliasing)",r"Resolution detector-limited: IFOV = d/f = 0.48 mrad",r"Improve: smaller pixels, longer f (bigger D), deconvolution; dither alone can't fix pixel MTF"]),
]
