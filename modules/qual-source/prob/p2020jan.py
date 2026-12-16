EXAM=('2020-01','January 2020')
P=[
dict(n=1,title='Find the substrate from the reflected field; fields in a ¾-wave film',topic='6111',statement=r"""A TE plane wave ($\lambda_0=1$ µm) in air hits a film ($n_f=\sqrt3$, $d=0.5$ µm) on an unknown substrate at 60°. The total field in the input region is
$$\mathbf E_1=24\pi\left[5e^{-j(k_xx+k_{i,z}z)}-e^{-j(k_xx+k_{r,z}z)}\right]\hat y,\quad z\le0.$$

![Geometry](img:e20p1)

Determine: a) $\mathbf E$ and $\mathbf H$ in the film (6); b) $\mathbf E$ and $\mathbf H$ in the substrate (4).""",
solution=r"""**Setup.** $k_0=2\pi$ µm⁻¹, $k_x=\frac{\sqrt3}2k_0$, $k_{iz}=\frac12k_0$. Incident amplitude is $120\pi$, reflected $-24\pi$, so $r=-0.2$. In the film, $k_{fz}=k_0\sqrt{3-0.75}=1.5k_0$, and $k_{fz}d=1.5\pi$: a **three-quarter-wave** layer.

**The substrate (needed for b).** An odd-quarter-wave layer transforms the substrate admittance: $Y_\text{in}=k_{fz}^2/k_{sz}$. From $r=\frac{k_{iz}-Y_\text{in}}{k_{iz}+Y_\text{in}}=-0.2$: $Y_\text{in}=1.5k_{iz}=0.75k_0$, so $k_{sz}=2.25k_0/0.75=3k_0$ and $n_s^2=9+0.75$, giving $n_s=\sqrt{9.75}=3.12$.

**a)** $E_y=Ae^{-j1.5k_0z}+Be^{+j1.5k_0z}$ (times $e^{-jk_xx}$).
- Continuity of $E_y$: $A+B=120\pi-24\pi=96\pi$.
- Continuity of $H_x$: $k_{iz}(120\pi+24\pi)=k_{fz}(A-B)$, so $A-B=48\pi$.

Hence $A=72\pi$, $B=24\pi$:
$$\mathbf E_f=\hat y\left[72\pi e^{-j1.5k_0z}+24\pi e^{+j1.5k_0z}\right]e^{-j\frac{\sqrt3}2k_0x}.$$
With $\mathbf H=\frac1{120\pi}\frac{\mathbf k}{k_0}\times\mathbf E$:
$$\mathbf H_f=\left[(-0.9\hat x+0.3\sqrt3\hat z)e^{-j1.5k_0z}+(0.3\hat x+0.1\sqrt3\hat z)e^{+j1.5k_0z}\right]e^{-j\frac{\sqrt3}2k_0x}\ \text{A/m}.$$
Check at $z=0$: $H_x=-0.6$, $H_z=0.4\sqrt3$, matching incident + reflected ($-0.5-0.1$; $0.866-0.173$) ✓.

**b)** At $z=d$: $e^{-j1.5\pi}=j$, so $E=72\pi j-24\pi j=j48\pi$.
$$\mathbf E_s=j48\pi\,\hat y\,e^{-j[\frac{\sqrt3}2k_0x+3k_0(z-d)]},\qquad\mathbf H_s=(-1.2j\,\hat x+0.2\sqrt3j\,\hat z)\,e^{-j[\frac{\sqrt3}2k_0x+3k_0(z-d)]}.$$
Power check ($\propto|E|^2k_z$): $120^2(0.5)=7200=24^2(0.5)+48^2(3)=288+6912$ ✓.""",
answers=[r"$r=-0.2$; film is ¾-wave ($k_{fz}d=1.5\pi$) → $k_{sz}=k_{fz}^2/(1.5k_{iz})=3k_0$, $n_s=\sqrt{9.75}$",r"$E_f=72\pi e^{-j1.5k_0z}+24\pi e^{j1.5k_0z}$",r"$H_f=(-0.9\hat x+0.3\sqrt3\hat z)e^{-}+(0.3\hat x+0.1\sqrt3\hat z)e^{+}$",r"$E_s=j48\pi\hat y$, $H_s=-1.2j\hat x+0.2\sqrt3j\hat z$ (×phase)"]),
dict(n=2,title='Fraunhofer pattern of a cosine amplitude grating',topic='6115',statement=r"""A plane wave is normally incident on an infinite 1-D grating with amplitude transmittance $t_A(x)=\frac12[1+\cos(2\pi x/\Lambda)]$, wavelength $\lambda$.

a) Far-field diffraction pattern. (4)
b) Far field if the grating is truncated by an aperture of width $w$. (3)
c) Far field if the wave is incident at a small angle α. (3)""",
solution=r"""Far field $U(\nu)\propto\mathcal F\{t\}$, with $\nu=\sin\theta/\lambda\approx x/\lambda z$.

**a)** $t=\frac12+\frac14e^{j2\pi x/\Lambda}+\frac14e^{-j2\pi x/\Lambda}$, so
$$U(\nu)=\tfrac12\delta(\nu)+\tfrac14\delta\!\left(\nu-\tfrac1\Lambda\right)+\tfrac14\delta\!\left(\nu+\tfrac1\Lambda\right).$$
**Only three orders**, at $\sin\theta=0,\pm\lambda/\Lambda$, with intensities $\frac14:\frac1{16}:\frac1{16}$ (4:1:1). A sinusoidal grating has no higher orders. Efficiency per ±1 order is 6.25%.

**b)** Multiply by $\text{rect}(x/w)$, i.e. convolve the spectrum with $w\,\text{sinc}(w\nu)$:
$$U(\nu)=\frac w2\text{sinc}(w\nu)+\frac w4\text{sinc}\!\left[w\!\left(\nu-\tfrac1\Lambda\right)\right]+\frac w4\text{sinc}\!\left[w\!\left(\nu+\tfrac1\Lambda\right)\right],$$
$$I(\theta)\approx\frac{w^2}{4}\text{sinc}^2\frac{w\sin\theta}{\lambda}+\frac{w^2}{16}\text{sinc}^2\!\left[\frac w\lambda\left(\sin\theta\mp\frac\lambda\Lambda\right)\right]$$
(cross terms negligible for $w\gg\Lambda$). Each order now has an angular width $\lambda/w$ (first zero), and the peaks are $\propto w^2$.

**c)** Tilted illumination multiplies by $e^{j2\pi x\sin\alpha/\lambda}$, which shifts the whole spectrum:
$$\sin\theta_m=\sin\alpha+m\frac\lambda\Lambda,\quad m=0,\pm1,$$
same relative intensities. The pattern just rotates by α in angle (in $\nu$ it's a pure shift by $\sin\alpha/\lambda$).""",
answers=[r"Three orders: $\sin\theta=0,\pm\lambda/\Lambda$; intensities 4:1:1",r"Truncated: each order → $\text{sinc}^2(w(\nu-m/\Lambda))$, width $\lambda/w$",r"Tilt: $\sin\theta_m=\sin\alpha+m\lambda/\Lambda$"]),
dict(n=3,title='4f system: isolate one modulated component',topic='6211',statement=r"""A plane wave illuminates a 4f system with input amplitude transparency
$$O(x,y)=K+A(x,y)\cos(xp_0)+B(x,y)\cos(yq_0).$$

![4f system](img:e20p3)

a) Draw the linear system. (3)
b) The field $F(p,q)$ in the Fourier plane. (3)
c) Design a filter $T(p,q)$ so the output is $R(x',y')=A(x,y)$. (4)""",
solution=r"""**a)** $O\to$ [lens 1: FT] $\to F(p,q)$ $\to$ [multiply by $T(p,q)$] $\to$ [lens 2: FT] $\to R(x',y')$. Overall $R(x',y')=(O\ast h)(-x',-y')$ with $h=\mathcal F^{-1}\{T\}$ (unit magnification, inverted).

**b)** With $\nu_x=p/\lambda f$, $\nu_y=q/\lambda f$, and $\cos(xp_0)$ giving shifts $\pm p_0/2\pi$ in $\nu_x$:
$$F(p,q)=\frac{1}{j\lambda f}\Big[K\delta\!\left(\tfrac p{\lambda f},\tfrac q{\lambda f}\right)+\tfrac12\tilde A\!\left(\tfrac p{\lambda f}\mp\tfrac{p_0}{2\pi},\tfrac q{\lambda f}\right)+\tfrac12\tilde B\!\left(\tfrac p{\lambda f},\tfrac q{\lambda f}\mp\tfrac{q_0}{2\pi}\right)\Big].$$
That's a DC spot at the origin, copies of $\tilde A$ at $p=\pm\lambda fp_0/2\pi$ on the $p$ axis, and copies of $\tilde B$ at $q=\pm\lambda fq_0/2\pi$ on the $q$ axis.

**c)** $T(p,q)$ = an opaque mask with **one** open window centered at $(p,q)=(\lambda fp_0/2\pi,0)$, sized to pass the bandwidth of $\tilde A$. It blocks the DC, the other $A$ sideband and both $B$ sidebands. Then
$$R(x',y')=\tfrac12A(-x',-y')\,e^{-jp_0x'},$$
which is $A$ (inverted, scaled by ½) on a tilted carrier. The linear phase is invisible in intensity ($|R|^2\propto|A|^2$) and can be removed by a wedge or by tilting the detector plane. (Passing **both** $A$ sidebands instead gives $A\cos(p_0x')$.)

Requirements: $A$ and $B$ must be **band-limited** so the lobes don't overlap. The bandwidth of $A$ must be $<p_0/2\pi$ (so its copy stays clear of the DC), and the lobes must not reach the $q$ axis copies of $B$ ($q_0$ large enough relative to the bandwidth of $B$).""",
answers=[r"4f: FT → filter → FT; output inverted",r"$F$: DC + $\tilde A$ at $(\pm\lambda fp_0/2\pi,0)$ + $\tilde B$ at $(0,\pm\lambda fq_0/2\pi)$",r"Filter: one window on an $A$ sideband → $R=\tfrac12A(-x',-y')e^{-jp_0x'}$",r"Needs band-limited A, B (no lobe overlap)"]),
dict(n=4,ref=('2019-01',8)),
dict(n=5,title='Isotropic → uniaxial (c normal): Brewster for e, critical for o',topic='6111',statement=r"""A plane wave goes from isotropic $n=2$ into a uniaxial crystal ($n_E=1.82384$, $n_O=1.6$) with its c-axis normal to the interface ($\hat c\parallel\hat y$). The plane of incidence is $y$–$z$:
$$\mathbf H_i=\frac1{120\pi}(3\hat x-8\hat y+6\hat z)e^{-j\mathbf k_i\cdot\mathbf r}.$$

![Geometry](img:e20p5)

Determine the transmitted a) $\mathbf E$ (4), b) $\mathbf H$ (4), c) time-average Poynting vector (2).""",
solution=r"""**Incident.** $\mathbf k\perp\mathbf H$ in the $y$–$z$ plane gives $-8k_y+6k_z=0$; with $|\mathbf k|=2k_0$: $\mathbf k_i=k_0(0,1.2,1.6)$, $\theta_i=53.1°$. Split into:
- TM part: $\mathbf H=\frac{3}{120\pi}\hat x$, giving $\mathbf E=(0,-1.2,0.9)$ V/m. This becomes the **extraordinary** wave ($\mathbf E$ has a component along $\hat c$).
- TE part: $\mathbf H=\frac{1}{120\pi}(-8\hat y+6\hat z)$, giving $\mathbf E=-5\hat x$ V/m. This becomes the **ordinary** wave.

(Using $\mathbf E=-\frac{120\pi}{k_0n^2}\mathbf k\times\mathbf H$.)

**Ordinary.** $k_{y}=k_0\sqrt{n_O^2-1.6^2}=0$: exactly at the **critical angle**. $r_O=\frac{1.2-0}{1.2+0}=1$ (total reflection), $t=1+r=2$. The transmitted ordinary field is a **grazing wave along $z$**, uniform in $y$:
$$\mathbf E_o=-10\,\hat x\,e^{-j1.6k_0z},\qquad\mathbf H_o=\frac{1}{120\pi}\frac{\mathbf k}{k_0}\times\mathbf E=-\frac{16}{120\pi}\hat y\,e^{-j1.6k_0z}.$$
**Extraordinary** ($\hat c=\hat y$): $\frac{k_z^2}{n_E^2}+\frac{k_y^2}{n_O^2}=k_0^2$, so $k_y=n_O\sqrt{1-\frac{2.56}{3.3264}}k_0=0.768k_0$.
$$r_E=\frac{k_{iy}/n^2-k_{ty}/n_O^2}{k_{iy}/n^2+k_{ty}/n_O^2}=\frac{0.3-0.3}{0.6}=0,$$
a **Brewster condition**, so the TM part is fully transmitted and $\mathbf H_e=\frac{3}{120\pi}\hat x$. From $\mathbf k\times\mathbf H=-\omega\varepsilon_0[\varepsilon]\mathbf E$ with $\varepsilon_{yy}=n_E^2$, $\varepsilon_{zz}=n_O^2$:
$$\mathbf E_e=-3\left(0,\tfrac{1.6}{3.3264},-\tfrac{0.768}{2.56}\right)=(0,-1.443,0.900)\ \text{V/m}.$$
**a, b) Transmitted fields:**
$$\mathbf E_t=-10\hat x\,e^{-j1.6k_0z}+(-1.443\hat y+0.9\hat z)e^{-jk_0(0.768y+1.6z)}$$
$$\mathbf H_t=-\frac{16}{120\pi}\hat y\,e^{-j1.6k_0z}+\frac{3}{120\pi}\hat x\,e^{-jk_0(0.768y+1.6z)}$$
**c)** Each wave separately (cross terms oscillate):
- $\langle\mathbf S_e\rangle=\frac12\text{Re}(\mathbf E_e\times\mathbf H_e^*)=(0,\,3.58,\,5.74)\times10^{-3}$ W/m². Its $y$-flux equals the incident TM flux ✓.
- $\langle\mathbf S_o\rangle=\frac{160}{2(120\pi)}\hat z=0.212\,\hat z$ W/m². This flows **along** the interface and carries no power into the crystal; all the TE power is reflected.""",
answers=[r"$\mathbf k_i=k_0(0,1.2,1.6)$; TE part → o-wave at critical angle ($k_y=0$)",r"TM part → e-wave at Brewster ($r=0$): $k_y=0.768k_0$",r"$\mathbf E_t=-10\hat xe^{-j1.6k_0z}+(-1.443\hat y+0.9\hat z)e^{-jk_0(0.768y+1.6z)}$",r"$\mathbf H_t=-\frac{16}{120\pi}\hat y(\ldots)+\frac{3}{120\pi}\hat x(\ldots)$",r"$\langle\mathbf S_e\rangle=(0,3.58,5.74)$ mW/m²; o-wave flux only along z"]),
dict(n=6,title="Newton's rings: radius, oil, index change, gap",topic='6115',statement=r"""Newton's rings are viewed (in reflection) with a plano-convex lens on an optical flat, both $n=1.4$. Two adjacent bright rings have radii $r_1=2.121$ mm and $r_2=2.345$ mm; $\lambda=500$ nm.

a) The lens radius of curvature $R$. (3)
b) With oil ($n=1.5$) in the gap, the radius of the 10th bright fringe; and if the lens index is raised to 1.55. (2+2)
c) An air gap is introduced between the lens and the flat. As it grows, do fringes move in or out? Prove it. (1+2)""",
solution=r"""Gap $t(r)=\frac{r^2}{2R}$.

**a)** Glass → air (no shift), air → glass ($\pi$): the center is dark, and bright rings satisfy $2t=(m-\tfrac12)\lambda$, i.e. $r_m^2=(m-\tfrac12)\lambda R$. For adjacent rings:
$$R=\frac{r_2^2-r_1^2}{\lambda}=\frac{5.499-4.499}{5\times10^{-4}}\ \text{mm}=2.0\ \text{m}.$$
(They are the 5th and 6th bright rings: $r^2/\lambda R=4.5,\ 5.5$.)

**b)** **Oil** (1.4 | 1.5 | 1.4): a $\pi$ shift at the first reflection only, so the center is still dark and $r_m^2=(m-\frac12)\frac{\lambda R}{n}$:
$$r_{10}=\sqrt{\frac{9.5(5\times10^{-4})(2000)}{1.5}}=2.52\ \text{mm}.$$
**Lens 1.55** (1.55 | 1.5 | 1.4): no $\pi$ at either reflection, so the **center is bright** and $2nt=m\lambda$, $r_m^2=\frac{m\lambda R}{n}$. Counting the center spot as the 1st bright, the 10th is $m=9$: $r=2.45$ mm ($m=10$ gives 2.58 mm if the central spot isn't counted). Same $R$, since it's the same surface.

**c)** With a uniform gap $\Delta$: $2\left(\Delta+\frac{r^2}{2R}\right)=(m-\tfrac12)\lambda$, so
$$r_m^2=R\left[(m-\tfrac12)\lambda-2\Delta\right].$$
For fixed order $m$, $r_m$ **decreases** as $\Delta$ grows: rings move **inward** and collapse into the center, one ring per $\lambda/2$ of added gap. (Each ring is a contour of constant thickness; the thickness it needs is now reached at smaller $r$.)""",
answers=[r"$r_m^2=(m-\frac12)\lambda R$ → $R=(r_2^2-r_1^2)/\lambda=2.0$ m",r"Oil (1.4|1.5|1.4): center dark, $r_{10}=\sqrt{9.5\lambda R/n}=2.52$ mm",r"Lens 1.55 (no π): center bright, 10th bright ≈ 2.45 mm",r"Gap Δ: $r_m^2=R[(m-\frac12)\lambda-2\Delta]$ → rings move inward"]),
dict(n=7,title='Microlens array vs a single lens with a Gaussian input',topic='6211',statement=r"""A microlens array: $N\times N$ lenslets ($N$ odd) of focal length $f$ and diameter $d$ on a square grid of pitch $X>d$, opaque between lenslets, with one lenslet on the origin.

![Array](img:e20p7)

a) Write the transmission $t(x,y)$. (3)
b) A Gaussian $E=E_0e^{-(x^2+y^2)/w^2}$ with $NX\gg w\gg X$ is incident. Find the field a distance $f$ behind the array. (4)
c) Compare with a single thin lens of focal length $f$ and diameter $D=NX$. (3)""",
solution=r"""**a)** Single lenslet pupil: $P(x,y)=\text{circ}\!\left(\frac{\sqrt{x^2+y^2}}{d/2}\right)e^{-j\frac{\pi}{\lambda f}(x^2+y^2)}$.
$$t(x,y)=\sum_{m,n=-\frac{N-1}2}^{\frac{N-1}2}P(x-mX,\,y-nX)=\left[P\ast\tfrac1{X^2}\text{comb}\tfrac xX\text{comb}\tfrac yX\right]\text{rect}\frac{x}{NX}\text{rect}\frac{y}{NX}.$$
**b)** Since $w\gg X$ (and $\gg d$), each lenslet sees an essentially uniform plane wave of amplitude $E_{mn}=E_0e^{-(m^2+n^2)X^2/w^2}$. At distance $f$ each lenslet forms its own Airy spot at its own focus. Assuming the spots don't overlap ($\lambda f/d\ll X$):
$$U(x,y)\approx\frac{e^{jkf}}{j\lambda f}\frac{\pi d^2}{4}\sum_{m,n}E_{mn}\,e^{j\frac{\pi}{\lambda f}\rho_{mn}^2}\left[\frac{2J_1(\pi d\rho_{mn}/\lambda f)}{\pi d\rho_{mn}/\lambda f}\right],$$
with $\rho_{mn}^2=(x-mX)^2+(y-nX)^2$. The result is a **grid of Airy spots at $(mX,nX)$**, radius $1.22\lambda f/d$ each, weighted by the Gaussian envelope. About $\pi w^2/X^2$ spots are lit. That's the Shack–Hartmann principle: a tilt over a lenslet moves its spot.

**c)** A single lens (aperture $NX\gg w$, so no truncation) Fourier-transforms the whole Gaussian into **one spot**:
$$U=\frac{E_0\pi w^2}{j\lambda f}e^{jkf}e^{j\frac{\pi r^2}{\lambda f}}e^{-r^2/w_f^2},\qquad w_f=\frac{\lambda f}{\pi w}.$$
That spot is far smaller than a lenslet spot ($\lambda f/w\ll\lambda f/d$) and far brighter: peak amplitude $\propto\pi w^2$ vs $\pi d^2/4$ per lenslet. The array samples the wavefront locally (many low-NA foci, with some light lost in the opaque fill-factor region); the lens integrates it coherently (one diffraction-limited focus of the full beam).""",
answers=[r"$t=\sum_{mn}\text{circ}(\cdot)e^{-j\pi\rho^2/\lambda f}$ at $(mX,nX)$",r"Array: grid of Airy spots (radius $1.22\lambda f/d$) with Gaussian envelope weights",r"Single lens: one spot $w_f=\lambda f/\pi w$, much smaller and brighter"]),
dict(n=8,title='Ni²⁺:ZnF₂ absorption: α, cross-section, dichroism, KK',topic='5312',statement=r"""Ni²⁺:ZnF₂ ($n=1.49$) has an absorption band peaked at 410 nm (Fig. 1, 20 K, π and σ polarizations).

![Fig. 1](img:e20p8a)

a) With $10^{19}$ Ni²⁺/cm³, one electron per ion, and oscillator strength $f=9\times10^{-5}$, find the peak α in cm⁻¹. (3)
b) Why do the spectra differ for orthogonal polarizations? (1)
c) The absorption cross-section at 400 nm. (1)
d) Sketch the absorption and the expected emission spectrum together. (1)
e) Effect of temperature on the absorption of a doped crystal (energy diagram). (2)
f) Sketch the room-temperature spectrum vs 20 K. (0.5)
g) There's another band in the NIR (Fig. 2). Using Kramers–Kronig, sketch $n(\omega)$. (0.5)
h) If KK is applied using data only up to 700 nm (visible), how would the result compare with the true $n$? (1)

![Fig. 2](img:e20p8b)""",
solution=r"""**a)** The integrated cross-section of a classical oscillator in a medium of index $n$:
$$\int\sigma\,d\nu=\frac{e^2f}{4\varepsilon_0m_ecn}=\frac{(2.65\times10^{-6})(9\times10^{-5})}{1.49}=1.6\times10^{-10}\ \text{m}^2\,\text{Hz}.$$
From Fig. 1 the π band has FWHM ≈ 2000 cm⁻¹ ($\Delta\nu=6\times10^{13}$ Hz). For a roughly Gaussian band, $\sigma_0\approx0.94\int\sigma d\nu/\Delta\nu=2.5\times10^{-24}$ m² $=2.5\times10^{-20}$ cm², so
$$\alpha_0=N\sigma_0=(10^{19})(2.5\times10^{-20})\approx0.25\ \text{cm}^{-1}.$$
(Local-field corrections $\left[\frac{n^2+2}{3}\right]^2$ would raise this by about 1.9×.)

**b)** ZnF₂ is rutile-structured (tetragonal); Ni²⁺ sits in a distorted octahedron (D₂ₕ site). The d–d transitions are parity-forbidden (hence $f\sim10^{-5}$) and become allowed through odd-parity vibrations and the low-symmetry crystal field. Their **selection rules depend on $\mathbf E$ relative to the c axis** (π: $\mathbf E\parallel c$, σ: $\mathbf E\perp c$), and the split components of the excited state have different strengths. That's **dichroism**.

**c)** At 400 nm (25,000 cm⁻¹) the π curve is about 80–90% of its peak, so $\sigma\approx2\times10^{-20}$ cm² (with a similar value for σ polarization, which is a bit lower here).

**d)** Emission is a **Stokes-shifted, roughly mirror-image band** at longer wavelength (lattice relaxation in the excited state). Note: for Ni²⁺ the excited ion relaxes non-radiatively to the lowest excited state, so most real emission appears in the NIR from ³T₂ (Kasha-like), not near 410 nm.

**e)** Configuration-coordinate picture: at higher T, more vibrational levels of the ground state are populated. Transitions start from displaced vibrational states, so the bands **broaden** (homogeneous width $\propto\sqrt{\coth(\hbar\omega/2kT)}$). Vibronic fine structure washes out, **hot bands** appear on the low-energy side, and the peak usually **red-shifts slightly** (lattice expansion). For vibronically induced transitions, the integrated strength **increases** with T (more phonons to break the parity).

**f)** At room temperature: broader, smoother, lower peak, a bit red-shifted, possibly larger in area; the σ/π shoulders merge.

**g)** $n(\omega)$: a background of about 1.49, slowly rising toward the UV (normal dispersion from the band gap), with a **dispersive S-shaped wiggle at each band**. $n$ is raised just below each absorption peak (lower frequency) and lowered just above it, at both the NIR band (about 12,500 cm⁻¹) and the 410 nm band. The wiggles are tiny ($\Delta n\sim\alpha\lambda/4\pi\sim10^{-6}$).

**h)** Badly wrong in absolute terms. Most of $n-1\approx0.49$ comes from strong **UV electronic absorption** (band gap) *above* the measured window; leaving it out makes the KK result **far too low** (≈1 plus small wiggles). Missing the NIR band (below 700 nm in frequency) removes its small negative contribution in the visible. KK only works with the full spectrum, or with anchoring to a measured $n$ (subtractive KK).""",
answers=[r"$\int\sigma d\nu=e^2f/(4\varepsilon_0mcn)$; FWHM ≈ 2000 cm⁻¹ → $\sigma_0\approx2.5\times10^{-20}$ cm², $\alpha\approx0.25$ cm⁻¹",r"Dichroism: low-symmetry site, polarization-dependent (vibronic) selection rules",r"$\sigma(400\,\text{nm})\approx2\times10^{-20}$ cm²",r"Emission: Stokes-shifted mirror image (real Ni²⁺ emits from the lowest level in the NIR)",r"Higher T: broader, hot bands, red shift, more vibronic strength",r"KK: dispersive wiggles at each band on a rising background",r"Truncated KK misses UV absorption → n far too low"]),
]
