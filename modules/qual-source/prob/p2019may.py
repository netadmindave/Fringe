EXAM=('2019-05','May 2019')
P=[
dict(n=1,title='Oblique-incidence antireflection film (TE): fields everywhere',topic='6111',statement=r"""A plane wave ($\lambda_0=1$ µm) in air hits a thin film on a thick substrate ($n_s=\sqrt{4.75}$), with
$$\mathbf E_i=480\pi\,e^{-j0.5k_0(\sqrt3x+z)}\,\hat y.$$
The interface is the $x$–$y$ plane and the plane of incidence is $x$–$z$.

![Geometry](img:d19p1)

For **total transmission**, find: a) the film index and minimum thickness (3); b) $\mathbf E$ and $\mathbf H$ in the film (4); c) $\mathbf E$ and $\mathbf H$ in the substrate (3).""",
solution=r"""**Incident.** $\mathbf k_i=k_0(\tfrac{\sqrt3}2,0,\tfrac12)$, so $\theta=60°$, TE. $k_x=\frac{\sqrt3}2k_0$. In the substrate, $k_{sz}=k_0\sqrt{4.75-0.75}=2k_0$.

**a)** TE reflection vanishes for a quarter-wave layer whose normal wavenumber is the geometric mean, $k_{fz}=\sqrt{k_{iz}k_{sz}}=\sqrt{0.5\cdot2}\,k_0=k_0$. Then
$$n_f^2=\left(\tfrac{k_{fz}}{k_0}\right)^2+\sin^260°=1+0.75\;\Rightarrow\;n_f=\sqrt{1.75}=1.323,$$
$$k_{fz}d=\frac\pi2\;\Rightarrow\;d_{\min}=\frac{\pi}{2k_0}=\frac{\lambda_0}{4}=0.25\ \mu\text{m}.$$
**b)** $E_y=Ae^{-jk_0z}+Be^{+jk_0z}$ (times $e^{-j\frac{\sqrt3}2k_0x}$). With $r=0$: $A+B=480\pi$, and $H_x$ continuity gives $k_{iz}\cdot480\pi=k_{fz}(A-B)$, so $A-B=240\pi$. Hence $A=360\pi$, $B=120\pi$:
$$\mathbf E_f=\hat y\left[360\pi\,e^{-jk_0z}+120\pi\,e^{+jk_0z}\right]e^{-j\frac{\sqrt3}2k_0x}.$$
Using $\mathbf H=\frac{1}{120\pi}\frac{\mathbf k}{k_0}\times\mathbf E$:
$$\mathbf H_f=\left[\left(-3\hat x+\tfrac{3\sqrt3}{2}\hat z\right)e^{-jk_0z}+\left(\hat x+\tfrac{\sqrt3}{2}\hat z\right)e^{+jk_0z}\right]e^{-j\frac{\sqrt3}2k_0x}\ \text{A/m}.$$
At $z=0$: $H_x=-2$ and $H_z=2\sqrt3$, matching the incident $\mathbf H_i=-2\hat x+2\sqrt3\hat z$ ✓.

**c)** At $z=d$: $E_y=360\pi e^{-j\pi/2}+120\pi e^{j\pi/2}=-j240\pi$.
$$\mathbf E_s=-j240\pi\,\hat y\,e^{-j[\frac{\sqrt3}2k_0x+2k_0(z-d)]},\qquad\mathbf H_s=\left(4j\hat x-j\sqrt3\hat z\right)e^{-j[\frac{\sqrt3}2k_0x+2k_0(z-d)]}.$$
Power check ($S_z\propto|E|^2k_z$): $480^2(0.5)=240^2(2)$ ✓, so all power is transmitted.""",
answers=[r"$\theta=60°$ TE; $k_{fz}=\sqrt{k_{iz}k_{sz}}=k_0$ → $n_f=\sqrt{1.75}$, $d=\lambda_0/4=0.25$ µm",r"$E_f=360\pi e^{-jk_0z}+120\pi e^{jk_0z}$",r"$H_f=(-3\hat x+\frac{3\sqrt3}2\hat z)e^{-jk_0z}+(\hat x+\frac{\sqrt3}2\hat z)e^{jk_0z}$",r"$E_s=-j240\pi\hat y$, $H_s=4j\hat x-j\sqrt3\hat z$ (×phase); $T=1$"]),
dict(n=2,title='Stellar scintillation as a moving phase grating',topic='6211',statement=r"""Star twinkling (astronomical scintillation) comes from refractive-index fluctuations in the atmosphere.

1) Light from a star arriving at the atmosphere is usually assumed spatially coherent. Using coherence concepts, when is this justified? (2)

Assume all the index change is in a layer at $h=3.5$ km, with $\lambda=0.5$ µm. At one moment it is a sinusoidal phase grating of period $\Delta=30$ m and depth $a=10$ m between $n_1=1.001$ (above) and $n_2=1.002$ (below).

![Figure A](img:d19p2)

a) The transmittance of the phase-grating layer (3). b) The intensity distribution on the ground (3). c) Wind moves the grating parallel to the ground; if the star twinkles once every 0.5 s, find the wind speed (2).

Useful: $e^{i\alpha\sin\theta}=\sum_qJ_q(\alpha)e^{iq\theta}$.""",
solution=r"""**1)** Van Cittert–Zernike: a star of angular diameter $\theta_s$ produces a transverse coherence width $\rho_c\approx1.22\lambda/\theta_s$ at Earth. The plane-wave assumption holds if $\rho_c\gg$ the scale of the index structure, $\Delta$, i.e. $\theta_s\ll\lambda/\Delta=0.5\ \mu\text{m}/30\ \text{m}\approx1.7\times10^{-8}$ rad (3 mas). Most stars subtend ≲ 1 mas, so they are effectively coherent point sources. Planets ($\theta\sim10''$) are not, which is why **planets don't twinkle**. (Temporal coherence is irrelevant here because the path differences are tiny.)

**a)** Path in the layer: a fraction $t(x)$ of the thickness is $n_2$ instead of $n_1$. With the boundary $z=\frac a2\sin(2\pi x/\Delta)$:
$$\phi(x)=k_0(n_2-n_1)\tfrac a2\sin\tfrac{2\pi x}{\Delta}+\text{const},\qquad T(x)=e^{jm\sin(2\pi x/\Delta)},$$
$$m=\frac{\pi(n_2-n_1)a}{\lambda}=\frac{\pi(10^{-3})(10)}{0.5\times10^{-6}}=6.3\times10^4\ \text{rad}$$
(taking $a$ as peak-to-peak). Expanding, $T=\sum_qJ_q(m)e^{j2\pi qx/\Delta}$: diffraction orders at angles $q\lambda/\Delta$.

**b)** Each order propagates with its Fresnel phase $e^{-j\pi\lambda hq^2/\Delta^2}$:
$$I(x)=\left|\sum_qJ_q(m)\,e^{j2\pi qx/\Delta}e^{-j\pi\lambda hq^2/\Delta^2}\right|^2,$$
which is **periodic in $x$ with period $\Delta=30$ m**. With $m$ huge, geometric optics is easier. Each crest is a weak lens, $\phi''_{\max}=m(2\pi/\Delta)^2$, so $f=\frac{\Delta^2}{2\pi\lambda m}\approx4.6$ km. The ray mapping gives
$$I(x)\approx\frac{I_0}{\left|1-\frac hf\sin(2\pi x/\Delta)\right|},\qquad\frac hf=0.77,$$
so the ground sees bright/dark bands every 30 m with intensity from about $0.57I_0$ to $4.3I_0$: strong scintillation. Caustics would form at about 4.6 km. (A sign flip just shifts the pattern by half a period.)

**c)** For a distant star the ground pattern moves rigidly with the grating. One twinkle means one period passes:
$$v=\frac{\Delta}{\tau}=\frac{30\ \text{m}}{0.5\ \text{s}}=60\ \text{m/s}.$$""",
answers=[r"Coherent if $\rho_c\approx\lambda/\theta_s\gg\Delta$ → $\theta_s\ll1.7\times10^{-8}$ rad (planets don't twinkle)",r"$T=e^{jm\sin(2\pi x/\Delta)}$, $m=\pi\Delta n\,a/\lambda\approx6.3\times10^4$",r"$I=|\sum J_q(m)e^{j2\pi qx/\Delta}e^{-j\pi\lambda hq^2/\Delta^2}|^2$, period Δ; lens-like focusing (f ≈ 4.6 km)",r"$v=\Delta/\tau=60$ m/s"]),
dict(n=3,title='Thick glass rod vs two thin lenses; afocal condition',topic='6211',statement=r"""a) Light goes through a glass rod (index $n_1$, length $L$) with curved end faces of radii $R_1$, $R_2$ (both convex outward). Find its ABCD matrix (left → right). (4)

![Rod](img:d19p3a)

b) Two thin plano-convex lenses (same radii, same glass, separated by $L$ in air) replace it. Find the ABCD matrix. (4)

![Two lenses](img:d19p3b)

c) When do these systems act as telescopes? (2)""",
solution=r"""Ray vector $(x,\theta)$ in air, reduced-angle convention inside the glass (or equivalently the standard refraction matrices). Define surface powers $P_1=\frac{n_1-1}{R_1}$, $P_2=\frac{n_1-1}{R_2}$ (both positive for convex faces).

**a)** Refraction in, propagation, refraction out:
$$M=\begin{bmatrix}1&0\\-P_2&n_1\end{bmatrix}\begin{bmatrix}1&L\\0&1\end{bmatrix}\begin{bmatrix}1&0\\-\frac{P_1}{n_1}&\frac1{n_1}\end{bmatrix}=\begin{bmatrix}1-\frac{LP_1}{n_1}&\frac{L}{n_1}\\-\left(P_1+P_2-\frac{LP_1P_2}{n_1}\right)&1-\frac{LP_2}{n_1}\end{bmatrix}$$
with $\det M=1$ (same medium on both ends). $-C$ is the thick-lens power (Gullstrand).

**b)** Thin lenses $1/f_1=P_1$, $1/f_2=P_2$, separated by $L$:
$$M=\begin{bmatrix}1&0\\-P_2&1\end{bmatrix}\begin{bmatrix}1&L\\0&1\end{bmatrix}\begin{bmatrix}1&0\\-P_1&1\end{bmatrix}=\begin{bmatrix}1-LP_1&L\\-(P_1+P_2-LP_1P_2)&1-LP_2\end{bmatrix}.$$
This is identical to (a) with $L\to L/n_1$: the rod behaves like two thin lenses separated by the **reduced thickness** $L/n_1$.

**c)** Telescope = afocal: $C=0$ (parallel in → parallel out).
- Rod: $\frac{L}{n_1}=\frac1{P_1}+\frac1{P_2}=f_1+f_2$.
- Lenses: $L=f_1+f_2$.

Then $D=-f_1/f_2$ is the angular magnification (Keplerian, inverted) and $A=-f_2/f_1$ is the beam magnification. The back focal point of the first lens coincides with the front focal point of the second.""",
answers=[r"Rod: $A=1-LP_1/n_1$, $B=L/n_1$, $C=-(P_1+P_2-LP_1P_2/n_1)$, $D=1-LP_2/n_1$",r"Thin lenses: same with $L$ in place of $L/n_1$",r"Afocal $C=0$: $L/n_1=f_1+f_2$ (rod), $L=f_1+f_2$ (lenses); $M_\theta=-f_1/f_2$"]),
dict(n=4,title='LiF phonons, band gap, and molecule density from n, κ',topic='5312',statement=r"""Figure 1: phonon dispersion of LiF (frequency in $10^{12}$ Hz).

![LiF phonons](img:d19p4a)

a) Why two low-energy branches A and B? (1)
b) Sound waves are longitudinal at 10–20 kHz. With $k_{\max}=1.56\times10^{10}$ m⁻¹, estimate the speed of sound in LiF. (1)
c) From the zone-boundary splitting (● or ▲ curves) and the diatomic-chain result, estimate $m_\text{Li}/m_\text{F}$. Compare with 6.94/19. Is a linear chain quantitative? (2)
d) From Fig. 2 ($n$, $\kappa$): semiconductor or insulator? Estimate $E_g$. (1)
e) From Fig. 2 and the ion masses, find the number of LiF 'molecules' per unit volume. (2)
f) Origin of the sharp absorption at 32 µm. (1)
g) Sketch the total transmission of a 1 mm LiF slab (both air interfaces). Which dominates the loss, absorption or reflection? (2)

![LiF n and κ](img:d19p4b)""",
solution=r"""**a)** Acoustic branches of different polarization: **A = transverse acoustic** (TA, two degenerate shear polarizations along this direction) and **B = longitudinal acoustic** (LA). Shear restoring forces are weaker, so TA lies lower. (C and D are TO and LO.)

**b)** Audio frequencies sit at $k\to0$, where $\omega=v_sk$, so $v_s$ is the initial slope of branch B. From the plot, B reaches about 3.5–4 THz at $k\approx0.2k_{\max}=3.1\times10^9$ m⁻¹:
$$v_s\approx\frac{2\pi(3.5\times10^{12})}{3.1\times10^9}\approx7\times10^3\ \text{m/s}$$
(measured LA ≈ 6.6–7 km/s).

**c)** Diatomic chain at the zone edge: $\omega_\text{ac}=\sqrt{2C/m_\text{F}}$, $\omega_\text{opt}=\sqrt{2C/m_\text{Li}}$, so $\frac{m_\text{Li}}{m_\text{F}}=\left(\frac{\omega_\text{ac}}{\omega_\text{opt}}\right)^2$.
- ● (transverse): $(7.7/10.3)^2\approx0.56$.
- ▲ (longitudinal): $(10.4/13.7)^2\approx0.58$.

The true ratio is 0.365. **No:** the 1-D nearest-neighbor chain is only qualitative. It misses long-range Coulomb forces (which also split LO from TO at $k=0$), next-neighbor couplings and the 3-D geometry.

**d)** **Insulator.** It's transparent ($\kappa<10^{-2}$, below the plot) from about 0.1 µm to about 7 µm. Electronic absorption turns on sharply near 0.1 µm, so $E_g\approx1.24/0.1\approx12$ eV (the accepted value is about 13.6–14 eV).

**e)** Lorentz oscillator: $\varepsilon_{st}-\varepsilon_\infty=\frac{Ne^{*2}}{\varepsilon_0\mu\omega_\text{TO}^2}$ (take $e^*=e$).
- From Fig. 2: $n_\infty\approx1.39$ (visible plateau) gives $\varepsilon_\infty\approx1.93$; $n(\lambda\to\text{mm})\approx2.8$ gives $\varepsilon_{st}\approx7.8$; the $\kappa$ peak at 32 µm gives $\omega_\text{TO}=5.9\times10^{13}$ s⁻¹.
- $\mu=\frac{6.94(19)}{25.94}$ amu $=8.44\times10^{-27}$ kg.

$$N=\frac{\varepsilon_0\mu\omega_\text{TO}^2(\varepsilon_{st}-\varepsilon_\infty)}{e^2}\approx6.0\times10^{28}\ \text{m}^{-3}$$
That agrees closely with the crystallographic value $4/a^3=6.1\times10^{28}$ m⁻³ ($a=4.03$ Å).

**f)** The **TO phonon resonance** at $k\approx0$: the IR field drives Li⁺ and F⁻ in antiphase (a dipole-active optical mode). This is the resonant absorption peak of $\kappa$, and it bounds the Reststrahlen band on the long-wavelength side (LO at about 15 µm on the other).

**g)** $T=\frac{(1-R)^2e^{-\alpha d}}{1-R^2e^{-2\alpha d}}$, $d=1$ mm, $\alpha=4\pi\kappa/\lambda$:
- $\lambda<0.1$ µm: $T=0$ (electronic absorption; $\kappa\sim0.1$–1 means absorption lengths of nm).
- 0.1 to about 6 µm: transparent. $R=\left(\frac{0.39}{2.39}\right)^2=2.7\%$ per surface, so $T\approx\frac{1-R}{1+R}\approx0.95$.
- About 7–9 µm: the multiphonon edge. $\kappa$ climbs through $10^{-4}$–$10^{-3}$, which is enough to kill $T$ in 1 mm (**absorption-limited**).
- About 9 to 300 µm: $T\approx0$. Inside the Reststrahlen band (15–32 µm) the single-surface $R$ rises to 0.8–0.9, so **reflection** dominates there. On the flanks (9–15 and 32–300 µm) it's **absorption**. Near 12 µm, $n\approx1$ gives $R\approx0$ yet it's still opaque.
- $\gtrsim300$–1000 µm: transparent again with $n\approx2.8$, $R=22\%$, $T\approx\frac{1-R}{1+R}\approx0.64$ (with étalon fringes if coherent).""",
answers=[r"A = TA, B = LA (polarizations)",r"$v_s$ = initial slope of LA ≈ 7 km/s",r"$m_\text{Li}/m_\text{F}=(\omega_A/\omega_O)^2_\text{edge}\approx0.57$ vs 0.365: linear chain only qualitative",r"Insulator, $E_g\approx12$ eV (edge ≈ 0.1 µm)",r"$N=\varepsilon_0\mu\omega_T^2(\varepsilon_s-\varepsilon_\infty)/e^2\approx6\times10^{28}$ m⁻³",r"32 µm = TO phonon resonance",r"1 mm slab: T ≈ 0.95 (0.1–6 µm), 0 from ~8 to ~300 µm (R dominates 15–32 µm), ~0.64 in far-IR"]),
dict(n=5,title='Air → uniaxial (c ⊥ interface): k from the ray direction',topic='6111',statement=r"""A plane wave ($\lambda_0=0.2\pi$ µm) in air hits a uniaxial crystal ($n_O=1.8$, $n_E=1.6$) with $\hat c\parallel\hat z$ (normal to the $x$–$y$ interface); the plane of incidence is $x$–$z$:
$$\mathbf H_i=e^{-j(k_{xi}x+k_{zi}z)}\,\hat y.$$
The transmitted power flows along $\langle\mathbf P\rangle\propto(0.65\hat x+\hat z)$.

![Geometry](img:d19p5)

a) The propagation vectors of the incident and transmitted waves (6). b) The transmitted $\mathbf H$ and $\mathbf E$ (4).""",
solution=r"""$k_0=10$ µm⁻¹. $\mathbf H\parallel\hat y$ means TM: $\mathbf E$ has a component along $\hat c$, so the transmitted wave is **extraordinary**.

**a)** With $\hat c=\hat z$: $\frac{k_x^2}{n_E^2}+\frac{k_z^2}{n_O^2}=k_0^2$. The ray direction is normal to this surface:
$$\mathbf s\propto\left(\frac{k_x}{n_E^2},\frac{k_z}{n_O^2}\right)\propto(0.65,1)\;\Rightarrow\;k_x=0.65\frac{n_E^2}{n_O^2}k_z=0.514k_z.$$
Substituting: $k_z=1.559k_0$, $k_x=0.800k_0$. (The numbers were chosen so $k_x=0.8k_0$ exactly: then $k_z=n_O\sqrt{1-0.64/2.56}\,k_0=\sqrt{2.43}\,k_0$.)
$$\mathbf k_i=(8,0,6)\ \mu\text{m}^{-1}\ (\theta_i=53.1°),\qquad\mathbf k_t=(8,0,15.59)\ \mu\text{m}^{-1},\qquad\mathbf k_r=(8,0,-6).$$
**b)** TM with $\varepsilon_{xx}=n_O^2$ tangential:
$$r_H=\frac{k_{iz}/1-k_{tz}/n_O^2}{k_{iz}/1+k_{tz}/n_O^2}=\frac{0.6-0.481}{0.6+0.481}=0.110,\qquad t_H=1+r_H=1.110.$$
$$\mathbf H_t=1.110\,\hat y\,e^{-j(8x+15.59z)}\ \text{A/m}\quad(x,z\text{ in µm}).$$
From $\mathbf k\times\mathbf H=-\omega\varepsilon_0[\varepsilon]\mathbf E$: $E_x=\frac{120\pi k_z}{k_0n_O^2}H$, $E_z=-\frac{120\pi k_x}{k_0n_E^2}H$:
$$\mathbf E_t=(64.1\pi\,\hat x-41.6\pi\,\hat z)\,e^{-j(8x+15.59z)}\ \text{V/m}.$$
Check: $\mathbf E\times\mathbf H^*\propto(41.6,0,64.1)\propto(0.65,0,1)$ ✓. Power: $0.6=0.6(0.110)^2+(1.110)^2(0.481)$ ✓.""",
answers=[r"Extraordinary: $\mathbf s\propto(k_x/n_E^2,k_z/n_O^2)$ → $k_x=0.8k_0$, $k_z=1.559k_0$",r"$\mathbf k_i=(8,0,6)$ µm⁻¹ (53.1°), $\mathbf k_t=(8,0,15.59)$",r"$r_H=0.110$, $\mathbf H_t=1.110\hat y$",r"$\mathbf E_t=64.1\pi\hat x-41.6\pi\hat z$ V/m"]),
dict(n=6,title='Oil-filled Fizeau wedge; changing a plate; a crater',topic='6115',statement=r"""A Fizeau interferometer: two plates ($n_1=n_3=1.4$) touch at one end and are separated by $h=100$ µm at the other, $L=10$ mm away. The gap holds oil ($n_2=1.5$). Fringes from the two inner surfaces are viewed in reflection at $\lambda=550$ nm.

![Figure A and B](img:d19p6a)

a) Position $x_{10}$ of the 10th bright fringe from the contact. (6)
b) Glass 2 is replaced by $n_3'=1.6$. How does the fringe at $x_{10}$ change, and why? (2)
c) Glass 2 has a small crater (depth $D<\lambda$, width $L\gg\lambda$). Which way do the fringes move, and why? (2)

![Figure B](img:d19p6b)""",
solution=r"""Wedge angle $\alpha=100\ \mu\text{m}/10\ \text{mm}=0.01$. Gap $t=\alpha x$.

**a)** Reflection 1 (glass 1.4 → oil 1.5) has a $\pi$ phase shift. Reflection 2 (oil 1.5 → glass 1.4) has none. The relative $\pi$ makes the **contact dark**. Bright when $2n_2t=(m-\tfrac12)\lambda$; the 10th bright is $m=10$:
$$t_{10}=\frac{9.5\lambda}{2n_2}=\frac{9.5(0.55)}{3}=1.742\ \mu\text{m},\qquad x_{10}=\frac{t_{10}}{\alpha}=0.174\ \text{mm}.$$
Fringe spacing is $\frac{\lambda}{2n_2\alpha}=18.3$ µm.

**b)** With $n_3'=1.6$, reflection 2 (1.5 → 1.6) also has $\pi$, so there's no relative shift and the **contact becomes bright**. At $x_{10}$, $2n_2t=9.5\lambda$ is now a **dark** fringe. The whole pattern shifts by half a fringe (9.2 µm) with the same spacing, since $n_2$ and $\alpha$ are unchanged. The 10th bright fringe (counting the contact) moves to $x=9\lambda/(2n_2\alpha)=0.165$ mm. The reflected contrast also changes ($r_2$ goes from $-0.034$ to $+0.032$).

**c)** Fizeau fringes are **contours of constant gap**. Over the crater the gap is larger by up to $D$, so a given gap value is reached closer to the apex. The fringes **bulge toward the contact point** across the crater, by $\Delta x=D/\alpha$ ($\le\lambda/\alpha=55$ µm), i.e. by $2n_2D/\lambda$ of a fringe. A bump would bend them the other way, away from the contact. That's how you tell a pit from a bump.""",
answers=[r"π at 1.4→1.5 only → contact dark; $2n_2t=(m-\frac12)\lambda$",r"$x_{10}=9.5\lambda/(2n_2\alpha)=0.174$ mm",r"$n_3=1.6$: both π → contact bright; $x_{10}$ becomes dark (half-fringe shift)",r"Crater = thicker gap → fringes bend toward the contact by $D/\alpha$"]),
dict(n=7,title='Point source, 2f Fourier plane, and multiplexed gratings',topic='6211',statement=r"""A point source S at the front focal point of lens L1 illuminates the system. P1 is the front focal plane of the second lens, and P2 its back focal plane.

![System](img:d19p7)

a) Draw the equivalent linear system for propagation to P2. (3)
b) The plane wave on L1 has amplitude $A$ and the lens diameter is $D$. Find the ratio of on-axis irradiance at P2 to the irradiance at the second lens's aperture. (2)
c) A mask $T_1=K+A(x,y)\cos(xp_0)+B(x,y)\cos(yq_0)$ is placed at P1. Find $F(p,q)$ at P2. (3)
d) Repeat for $T_1=K+[A(x,y)\cos(xp_0)][B(x,y)\cos(yq_0)]$ and discuss the difference. (2)""",
solution=r"""**a)** Point source → L1 (collimator: spherical wave to plane wave, truncated by the aperture $D$) → free space to P1 → [P1 → $f$ → L2 → $f$ → P2], which is an exact **Fourier transform** with $\nu_x=p/\lambda f$, $\nu_y=q/\lambda f$:
$$F(p,q)=\frac{1}{j\lambda f}\iint U_1(x,y)e^{-j\frac{2\pi}{\lambda f}(xp+yq)}dx\,dy.$$
**b)** With no mask, $U_1=A\,\text{circ}(2r/D)$ (diffraction between L1 and P1 neglected). On axis:
$$F(0,0)=\frac{A}{\lambda f}\cdot\frac{\pi D^2}{4}\;\Rightarrow\;\frac{I(0)}{|A|^2}=\left(\frac{\pi D^2}{4\lambda f}\right)^2,$$
the Fresnel-number-squared gain of a focused beam (the Airy peak). E.g. $D=25$ mm, $f=100$ mm, $\lambda=0.5$ µm gives about $10^8$.

**c)** Using $\cos(xp_0)\leftrightarrow$ shifts by $\pm p_0/2\pi$ in $\nu_x$, i.e. $p=\pm\lambda fp_0/2\pi$:
$$F(p,q)=\frac{A_0}{j\lambda f}\Big[K\,\delta\!\left(\tfrac{p}{\lambda f},\tfrac{q}{\lambda f}\right)+\tfrac12\tilde A\!\left(\tfrac{p\mp\lambda fp_0/2\pi}{\lambda f},\tfrac{q}{\lambda f}\right)+\tfrac12\tilde B\!\left(\tfrac{p}{\lambda f},\tfrac{q\mp\lambda fq_0/2\pi}{\lambda f}\right)\Big]$$
($\mp$ means the sum of both shifts; $A_0$ is the illumination amplitude; convolved with the Airy pattern of the aperture). The result is a DC spot plus copies of $\tilde A$ **on the $p$ axis** and of $\tilde B$ **on the $q$ axis**: spatially separated, so either can be filtered out independently (frequency multiplexing).

**d)** $\cos(xp_0)\cos(yq_0)=\frac12[\cos(xp_0+yq_0)+\cos(xp_0-yq_0)]$, so
$$F(p,q)=\frac{A_0}{j\lambda f}\Big[K\delta+\tfrac14\widetilde{AB}\!\left(\tfrac{p\mp\lambda fp_0/2\pi}{\lambda f},\tfrac{q\mp\lambda fq_0/2\pi}{\lambda f}\right)\Big],$$
with $\widetilde{AB}=\tilde A\ast\tilde B$: **four copies at the diagonal positions** $(\pm,\pm)$, each the spectrum of the **product** $AB$. A and B can no longer be separated, and the copies are 4× weaker in amplitude. It's a multiplicative (AND-like) combination on a crossed carrier, not an additive multiplex.""",
answers=[r"P1 → f → lens → f → P2 = Fourier transform",r"$I(0)/|A|^2=(\pi D^2/4\lambda f)^2$",r"(c): DC + $\tilde A$ copies on p axis, $\tilde B$ copies on q axis (separable)",r"(d): DC + four diagonal copies of $\tilde A\ast\tilde B$ (product, not separable)"]),
dict(n=8,title='Sodium vapor cell: resonant absorption and dispersion; Faraday filter',topic='5312',statement=r"""A sealed cell (71.8 mm long, 25 mm diameter, 1.6 mm windows) contains sodium vapor at $5\times10^{17}$ atoms/m³. The 589.0 nm line has FWHM 100 MHz.

![Sodium cell](img:d19p8)

a) Express $n$ and $\kappa$ of a weakly absorbing medium in terms of $\varepsilon'$, $\varepsilon''$. (1)
b) Peak absorption coefficient. (1)
c) The frequency at which the resonant contribution to $n$ is maximum. (1)
d) That peak value. (2)
e) How does the absorption spectrum change if the cell is heated? Why? (1)
f) Any vibrational or rotational IR contributions? (1)
g) Draw the visible transmission spectrum of the cell; glass has $\eta=1.54+1.2\times10^{-6}i$. (1)
h) The cell sits between crossed polarizers in an adjustable axial magnetic field. Sketch $n$ for LCP and RCP vs wavelength and propose an application. (2)""",
solution=r"""**a)** $\tilde n^2=\varepsilon'+i\varepsilon''$, so $n=\sqrt{\frac{|\varepsilon|+\varepsilon'}{2}}$ and $\kappa=\sqrt{\frac{|\varepsilon|-\varepsilon'}{2}}$. For a dilute medium ($\varepsilon'\approx1$, $\varepsilon''\ll1$): $n\approx1+\frac{\chi'}{2}$, $\kappa\approx\frac{\varepsilon''}{2}=\frac{\chi''}{2}$.

**b)** Lorentz oscillator (oscillator strength $f\approx1$), $\Gamma=2\pi\times100$ MHz, $\omega_0=3.20\times10^{15}$ s⁻¹:
$$\chi''_{\max}=\frac{Ne^2}{m\varepsilon_0\omega_0\Gamma}=7.9\times10^{-4},\qquad\alpha_0=k_0\chi''=8.4\times10^3\ \text{m}^{-1}=84\ \text{cm}^{-1}.$$
(Equivalently $\sigma_0=\frac{e^2f}{4\varepsilon_0mc}\cdot\frac{2}{\pi\Delta\nu}=1.7\times10^{-14}$ m². With $f_{D2}=0.64$: about 54 cm⁻¹.) Over 71.8 mm, $\alpha L\approx600$: completely opaque at line center.

**c)** For a Lorentzian, $\chi'$ peaks half a linewidth from resonance: maximum $n$ at $\nu=\nu_0-\Delta\nu/2=\nu_0-50$ MHz ($\nu_0=5.090\times10^{14}$ Hz), on the red side. Minimum at $\nu_0+50$ MHz.

**d)** $\chi'_{\max}=\chi''_{\max}/2$, so $\Delta n_{\max}=\frac{\chi'_{\max}}{2}=\frac{\chi''_{\max}}{4}\approx2\times10^{-4}$.

**e)** Heating raises the vapor pressure, so $N$ grows steeply and absorption is stronger. The line also broadens: Doppler width $\propto\sqrt{T}$ (at about 400 K, Doppler FWHM ≈ 1.4 GHz, much more than 100 MHz) and collisional broadening rises with density. The line becomes a wider Voigt profile with lower peak α per atom, and the opaque region widens (more 'bottomed-out').

**f)** **No.** A monatomic gas has no bonds, so no vibrational or rotational modes. IR lines could come only from transitions between *excited* atomic levels (unpopulated at these temperatures) or trace Na₂ dimers.

**g)** Windows: 4 surfaces with $R=\left(\frac{0.54}{2.54}\right)^2=4.5\%$, giving $\left(\frac{1-R}{1+R}\right)^2=0.83$. Glass absorption: $\alpha=\frac{4\pi\kappa}{\lambda}\approx26$ m⁻¹ at 589 nm over 3.2 mm gives 0.92 (slightly lower in the blue, since $\alpha\propto1/\lambda$). So $T\approx0.75$–0.78, flat across the visible, with a **black notch at 589.0 nm** ($\alpha_0L\approx600$). Because $T=e^{-\alpha L}$ saturates, the notch is far wider than 100 MHz: $T<1/e$ out to $\pm\frac{\Delta\nu}{2}\sqrt{\alpha_0L}\approx\pm1.2$ GHz, about 0.003 nm. (A real cell also shows D1 at 589.6 nm.)

**h)** The Zeeman effect splits the σ⁺/σ⁻ components by $\pm\mu_BgB/h$. $n_\text{RCP}(\lambda)$ and $n_\text{LCP}(\lambda)$ are the same dispersive curve shifted in opposite directions; their difference peaks near and between the shifted lines. This circular birefringence gives Faraday rotation $\theta=\frac{\pi L}{\lambda}(n_L-n_R)$. Between crossed polarizers, light is transmitted **only in narrow windows near resonance** where the rotation is about 90° and absorption is not total. Applications: the **Faraday anomalous dispersion optical filter (FADOF)**, an ultra-narrowband (GHz) tunable filter for lidar or solar/daylight free-space communication; also DAVLL laser frequency locking, and magnetometry.""",
answers=[r"Dilute: $n\approx1+\chi'/2$, $\kappa\approx\chi''/2$",r"$\chi''=Ne^2/(m\varepsilon_0\omega_0\Gamma)\approx7.9\times10^{-4}$ → $\alpha\approx84$ cm⁻¹ ($\alpha L\approx600$)",r"$n$ max at $\nu_0-\Delta\nu/2$; $\Delta n_{\max}=\chi''/4\approx2\times10^{-4}$",r"Heating: more atoms, Doppler/collisional broadening",r"Monatomic: no vib/rot lines",r"T ≈ 0.76 flat (windows) with an opaque ~GHz notch at 589 nm",r"Zeeman-shifted $n_\pm$ → Faraday rotation → FADOF narrowband filter"]),
]
