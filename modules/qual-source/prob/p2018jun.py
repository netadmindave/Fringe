EXAM=('2018-06','June 2018')
P=[
dict(n=1,title='Isotropic → uniaxial (c ∥ interface): angle for a given power-flow direction',topic='6111',statement=r"""A plane wave in an isotropic medium ($n_1=2.5$) is incident on a uniaxial crystal ($n_O=1.8$, $n_E=1.5$). The interface is the $x$–$y$ plane, the plane of incidence is $x$–$z$, and the optic axis $\hat c\parallel\hat x$ (in the interface). $\lambda_0=0.2\pi$ µm.

![Geometry](img:b18p1)

For the transmitted time-average power flow to be along $\langle\mathbf P\rangle\propto(2\hat x+\hat z)$, find the angle of incidence and the fraction of power transmitted for
a) an incident TE wave (4); b) an incident TM wave (6).""",
solution=r"""**a) TE** ($\mathbf E\parallel\hat y\perp\hat c$): the transmitted wave is **ordinary**, so $\mathbf S\parallel\mathbf k$. Then $\mathbf k_t=k_0n_O\frac{(2,0,1)}{\sqrt5}$: $k_x=1.610k_0$, $k_{tz}=0.805k_0$.
Phase matching: $n_1\sin\theta_i=1.610$, so $\theta_i=40.1°$, and $k_{iz}=k_0\sqrt{n_1^2-1.610^2}=1.913k_0$.
$$r_O=\frac{k_{iz}-k_{tz}}{k_{iz}+k_{tz}}=0.408,\qquad T=1-r^2=0.834.$$
**b) TM** ($\mathbf H\parallel\hat y$; $\mathbf E$ in $x$–$z$ has a component along $\hat c$): the wave is **extraordinary**. With $\hat c=\hat x$: $\frac{k_x^2}{n_O^2}+\frac{k_z^2}{n_E^2}=k_0^2$, i.e. $\varepsilon=\text{diag}(n_E^2,n_O^2,n_O^2)$.
The ray is normal to the index surface: $\mathbf s\propto\nabla_k f\propto\left(\frac{k_x}{n_O^2},\frac{k_z}{n_E^2}\right)$. Setting this $\propto(2,1)$ gives $k_x=2\frac{n_O^2}{n_E^2}k_z=2.88k_z$. Substituting: $k_z=0.577k_0$, $k_x=1.662k_0$.
$$\sin\theta_i=\frac{1.662}{2.5}\;\Rightarrow\;\theta_i=41.7°,\qquad k_{iz}=1.868k_0.$$
TM reflection uses the tangential permittivity ($\varepsilon_{xx}=n_E^2$, since $E_x=k_zH_y/\omega\varepsilon_0\varepsilon_{xx}$):
$$r_E=\frac{k_{iz}/n_1^2-k_{tz}/n_E^2}{k_{iz}/n_1^2+k_{tz}/n_E^2}=\frac{0.299-0.256}{0.299+0.256}=0.076,\qquad T=0.994.$$
Check: $\mathbf E\propto-\mathbf k\times\mathbf H/\varepsilon$ and $\mathbf S=\mathbf E\times\mathbf H\propto(2,0,1)$ ✓. Note $\mathbf k_t$ is at $70.9°$ from $\hat z$ while the ray is at $63.4°$: that's walk-off.""",
answers=[r"TE → ordinary, $\mathbf S\parallel\mathbf k$: $\theta_i=40.1°$, $T=0.83$",r"TM → extraordinary: $k_x=2(n_O^2/n_E^2)k_z$; $k_z=0.577k_0$, $k_x=1.662k_0$",r"TM: $\theta_i=41.7°$, $r=0.076$, $T=0.994$"]),
dict(n=2,title='Fabry–Pérot etalon with an HR coating; Fizeau wedge',topic='6115',statement=r"""**Part I.** A Fabry–Pérot etalon is a slab with $n=2$, thickness 2 cm, light at 500 nm at normal incidence. Find: a) the surface reflectance $R$ (1); b) the minimal thickness of a single-layer HR coating ($n_f=2.5$) at both ends. Is there only one thickness that works? (2) c) the resolving power once the coated reflectance is 0.9 (2).

**Part II.** In a Fizeau interferometer, two flat plates touch at one end and are separated by a 50 µm spacer at the other, 10 mm away. The top plate has $n=1.4$ and the bottom $n=1.6$. Light at 500 nm comes in at normal incidence; fringes are seen in reflection. Find: a) the position of the 10th bright fringe from the contact (1); b) the position of the same fringe with the gap filled with oil, $n=1.5$ (2); c) what happens if (under (a)) the lower plate is moved by $\lambda/4$ along the light direction (2).""",
solution=r"""**I a)** $R=\left(\frac{2-1}{2+1}\right)^2=\frac19=0.111$.

**I b)** A quarter-wave layer of higher index raises $R$:
$$d=\frac{\lambda}{4n_f}=\frac{500}{10}=50\ \text{nm},\qquad R=\left(\frac{n_0n_s-n_f^2}{n_0n_s+n_f^2}\right)^2=\left(\frac{2-6.25}{8.25}\right)^2=0.265.$$
Not unique: any **odd multiple**, $(2m+1)\cdot50$ nm, gives the same $R$ at 500 nm (the round-trip phase in the layer is $\pi$ mod $2\pi$). The thinnest is preferred because it has the widest spectral and angular bandwidth.

**I c)** Order $m=\frac{2nd}{\lambda}=\frac{2(2)(0.02)}{500\times10^{-9}}=1.6\times10^5$; finesse $\mathcal F=\frac{\pi\sqrt R}{1-R}=29.8$.
$$\frac{\lambda}{\Delta\lambda}=m\mathcal F\approx4.8\times10^6\quad(\Delta\lambda\approx0.1\ \text{pm}).$$
(*Note:* a single 2.5-index layer only gives $R=0.27$; reaching 0.9 needs a multilayer stack. The problem simply posits 0.9.)

**II a)** Wedge angle $\alpha=50\ \mu\text{m}/10\ \text{mm}=5\times10^{-3}$. Reflections: top plate → air (no shift), air → bottom glass (π shift). The relative $\pi$ makes the **contact dark**. Bright: $2t=(m-\tfrac12)\lambda$. The 10th bright ($m=10$) has $t=2.375$ µm, so
$$x_{10}=\frac{t}{\alpha}=0.475\ \text{mm}\quad(\text{spacing }\lambda/2\alpha=0.10\ \text{mm}).$$
**II b)** With oil ($1.4<1.5<1.6$), **both** reflections get $\pi$, so there's no relative shift and the **contact is bright**. Bright: $2n_\text{oil}t=m\lambda$, spacing $\frac{\lambda}{2n\alpha}=0.067$ mm. Counting the contact fringe as the first bright, the 10th is $m=9$:
$$x=\frac{9\lambda}{2(1.5)\alpha}=0.30\ \text{mm}$$
($0.333$ mm if the contact fringe isn't counted). The fringes are compressed by $n$.

**II c)** Moving the bottom plate by $\lambda/4$ widens the gap uniformly by $\lambda/4$, so the round-trip path grows by $\lambda/2$: bright ↔ dark everywhere. The pattern **shifts by half a fringe** (0.05 mm) toward the apex, with the same spacing. The contact line is no longer a dark fringe.""",
answers=[r"$R=1/9$",r"HR: $\lambda/4n_f=50$ nm (any odd multiple); $R=0.265$",r"$m=1.6\times10^5$, $\mathcal F=29.8$, RP $\approx4.8\times10^6$",r"Air wedge: contact dark, 10th bright at 0.475 mm",r"Oil: no relative π, contact bright, 10th bright ≈ 0.30 mm",r"$\lambda/4$ shift → half-fringe shift (bright↔dark), same spacing"]),
dict(n=3,title='Gaussian beam with curvature through an f–f lens',topic='6211',statement=r"""A scanning system focuses a Gaussian beam with one lens ($f$). The field in the front focal plane is
$$U_i=\exp[-\alpha(x^2+y^2)],\qquad\alpha=\frac1{w^2}+j\frac{\pi}{\lambda R}.$$

![System](img:b18p3)

a) Using Fourier optics, find $U_o(x,y)$ in the back focal plane, its width $W_o$ and wavefront radius $R_o$. (4)
b) What $w$ and $R$ make $U_o\propto U_i$? (3)
c) The best $R$ to minimize $W_o$, the minimum width, and the best choice of $w$. (3)""",
solution=r"""**a)** Front-to-back focal plane is a Fourier transform with $\nu=x/\lambda f$:
$$U_o=\frac{1}{j\lambda f}\frac{\pi}{\alpha}\exp\!\left[-\alpha_o(x^2+y^2)\right],\qquad\alpha_o=\frac{\pi^2}{\lambda^2f^2\alpha}.$$
Write $\alpha_o=\frac1{W_o^2}+j\frac{\pi}{\lambda R_o}$, and use $\frac1\alpha=\frac{\alpha^*}{|\alpha|^2}$ with $|\alpha|^2=\frac1{w^4}+\frac{\pi^2}{\lambda^2R^2}$:
$$W_o=\frac{\lambda f}{\pi w}\sqrt{1+\left(\frac{\pi w^2}{\lambda R}\right)^2},\qquad R_o=-\frac{f^2}{R}\left[1+\left(\frac{\lambda R}{\pi w^2}\right)^2\right].$$
**b)** $\alpha_o=\alpha$ means $\alpha^2=\frac{\pi^2}{\lambda^2f^2}$, which is real and positive. So $R=\infty$ (flat wavefront: a waist at the front focal plane) and
$$w=\sqrt{\lambda f/\pi}$$
(Rayleigh range $=f$).

**c)** $W_o^2\propto|\alpha|^2\ge1/w^4$, so the minimum is at $R\to\infty$ (either sign of curvature only enlarges the spot):
$$W_{o,\min}=\frac{\lambda f}{\pi w}.$$
So make $w$ **as large as the lens allows** (fill the aperture, $w\approx D/2$ or a bit less to avoid clipping). Then $W_o\approx\frac{2\lambda f}{\pi D}=\frac{2\lambda}{\pi}F_\#$. The spot shrinks only as the input beam grows: the diffraction limit.""",
answers=[r"$\alpha_o=\pi^2/(\lambda f)^2\alpha$ (FT)",r"$W_o=\frac{\lambda f}{\pi w}\sqrt{1+(\pi w^2/\lambda R)^2}$, $R_o=-\frac{f^2}{R}[1+(\lambda R/\pi w^2)^2]$",r"Self-reproducing: $R=\infty$, $w=\sqrt{\lambda f/\pi}$",r"Min spot: $R=\infty$, $W_o=\lambda f/\pi w$; $w$ as large as the aperture allows"]),
dict(n=4,title='LiF: optical constants, dopant absorption, phonons',topic='5312',statement=r"""The figure shows $n$ (solid) and $\kappa$ (dashed) of LiF vs wavelength.

![LiF n, κ](img:b18p4a)

a) Phase velocity, absorption coefficient and reflectivity at 12 µm. (1.5)
b) LiF is doped with $10^{16}$ cm⁻³ atoms with a resonance at 2 µm and linewidth $\Gamma=8.5\times10^{13}$ rad/s. Treating them as Lorentz oscillators, find the dopant susceptibility $\chi'+i\chi''$ at resonance. (1)
c) Total absorption coefficient of the doped material at 2 µm. (1)
d) Absorption cross-section of the dopants at 2 µm. (1)
e) LO and TO phonon frequencies from the graph; which features? (1)
f) Semiconductor or insulator? (0.5)
g) A plausible reason for two low-energy phonon branches. (1)
h) With Li⁺–F⁻ distance 201.8 pm, find $k_{\max}$ at the zone edge and estimate the speed of sound. (2)
i) Estimate $M_\text{Li}/M_\text{F}$ and compare with 6.94/18.998. (1)

![Phonon dispersion of LiF](img:b18p4b)""",
solution=r"""**a)** Reading the log plot at 12 µm: $n\approx0.95$ (falling toward the Reststrahlen band), $\kappa\approx0.03$.
- $v_p=c/n\approx3.2\times10^8$ m/s (slightly above $c$ is allowed for phase velocity).
- $\alpha=\frac{4\pi\kappa}{\lambda}=\frac{4\pi(0.03)}{12\ \mu\text{m}}\approx3\times10^4$ m⁻¹ ≈ 300 cm⁻¹.
- $R=\frac{(n-1)^2+\kappa^2}{(n+1)^2+\kappa^2}\approx10^{-3}$: almost no reflection, since $n\approx1$. This is near the Christiansen-like point where $\varepsilon'\approx1$.

**b)** $\chi=\frac{Ne^2/m\varepsilon_0}{\omega_0^2-\omega^2-i\Gamma\omega}$. At $\omega=\omega_0=2\pi c/2\,\mu\text{m}=9.42\times10^{14}$ s⁻¹, $\chi'=0$ and
$$\chi''=\frac{Ne^2}{m\varepsilon_0\omega_0\Gamma}=\frac{(10^{22})(1.6\times10^{-19})^2}{(9.11\times10^{-31})(8.85\times10^{-12})(9.42\times10^{14})(8.5\times10^{13})}\approx4.0\times10^{-4}.$$
**c)** The host is transparent at 2 µm ($n\approx1.39$, $\kappa\approx0$). $\tilde n=\sqrt{n^2+i\chi''}\approx n+i\frac{\chi''}{2n}$, so
$$\alpha=2k_0\kappa=\frac{k_0\chi''}{n}=\frac{(3.14\times10^6)(4.0\times10^{-4})}{1.39}\approx9\times10^2\ \text{m}^{-1}=9\ \text{cm}^{-1}.$$
**d)** $\sigma=\alpha/N=\frac{9\ \text{cm}^{-1}}{10^{16}\ \text{cm}^{-3}}\approx9\times10^{-16}$ cm² $=9\times10^{-20}$ m².

**e)** TO: the peak of $\kappa$ (resonant absorption, maximum $\varepsilon''$) at $\lambda\approx32.6$ µm, i.e. $f_\text{TO}=c/\lambda\approx9.2$ THz. LO: where $\varepsilon'$ crosses 0, i.e. $n\approx\kappa$ both small: the sharp minimum of $n$ at about 15 µm, $f_\text{LO}\approx19.7$ THz. These match the $k=0$ dots of the dispersion plot (about 9 and 20 THz). The band between them is the Reststrahlen band (high $R$).

**f)** **Insulator.** It's transparent ($\kappa\approx0$) from about 0.1 µm to 10 µm, and electronic absorption begins only around 0.1 µm, i.e. $E_g\sim12$ eV or more (LiF ≈ 13.6 eV). A semiconductor would absorb from the visible/NIR.

**g)** The two low branches are **acoustic** modes of different polarization: longitudinal (LA, upper) and transverse (TA, two degenerate polarizations along a high-symmetry direction). Transverse restoring forces (shear) are weaker, so TA is lower.

**h)** Rock salt with nearest-neighbor $d=201.8$ pm; a 1-D diatomic chain has period $a=2d=403.6$ pm:
$$k_{\max}=\frac{\pi}{a}=\frac{\pi}{2d}=7.8\times10^9\ \text{m}^{-1}$$
(For the fcc lattice along [100], the X point is at $2\pi/a=1.56\times10^{10}$ m⁻¹.) Sound speed is the initial slope of the acoustic branch. Using a sine-like branch reaching $f\approx10.4$ THz at the edge, $v\approx\frac{2}{\pi}\frac{\omega_\text{edge}}{k_{\max}}\approx5\times10^3$ m/s. (Measured LiF: LA ≈ 6.6 km/s, TA ≈ 4–5 km/s, so the right order.)

**i)** 1-D diatomic chain at the zone edge: $\omega_A=\sqrt{2C/M_\text{F}}$ (heavy), $\omega_O=\sqrt{2C/M_\text{Li}}$ (light), so $\frac{M_\text{Li}}{M_\text{F}}=\left(\frac{\omega_A}{\omega_O}\right)^2_\text{edge}$.
- Longitudinal: $(10.4/13.7)^2\approx0.58$.
- Transverse: $(7.7/10.3)^2\approx0.56$.

Actual ratio: $6.94/19.0=0.365$. The simple nearest-neighbor 1-D model overestimates it: real LiF has long-range Coulomb and second-neighbor forces and 3-D zone geometry.""",
answers=[r"12 µm: $n\approx0.95$, $\kappa\approx0.03$ → $v_p\approx c$, $\alpha\approx3\times10^4$ m⁻¹, $R\approx0.1\%$",r"$\chi''=Ne^2/(m\varepsilon_0\omega_0\Gamma)\approx4\times10^{-4}$, $\chi'=0$",r"$\alpha=k_0\chi''/n\approx9$ cm⁻¹; $\sigma\approx9\times10^{-16}$ cm²",r"TO ≈ 32.6 µm (9.2 THz, κ peak); LO ≈ 15 µm (19.7 THz, ε′=0)",r"Insulator (gap > 10 eV)",r"Acoustic LA and TA (polarization)",r"$k_{\max}=\pi/2d=7.8\times10^9$ m⁻¹; $v\sim5$ km/s",r"$M_\text{Li}/M_\text{F}\approx(\omega_A/\omega_O)^2\approx0.57$ vs 0.365 actual"]),
dict(n=5,title='Asymmetric slab: single-mode range; lossy-medium penetration',topic='6111',statement=r"""**Part I.** An asymmetric slab waveguide ($n_c=1$, $n_f=2$, $n_s=1.8$ — the original exam lists the substrate as "$n_c=1.8$", a typo) at 1550 nm. Find:
a) the film thicknesses giving single-mode operation for TE and for TM (2.5);
b) a sketch of the power-flow distribution across the guide for the TE₀ and TM₀ modes (2);
c) the number of TE and TM modes for $d=2500$ nm (1.5).

**Part II.** A TE wave in air hits a lossy medium with $\varepsilon=0.75-j0.5\sqrt3$ at 30°, $\lambda_0=0.2\pi$ µm. Find: a) the depth where the field falls to half its value at the interface (2); b) the fraction of power absorbed (2).""",
solution=r"""**I a)** Cutoff of mode $m$ is at $\beta=k_0n_s$ ($\gamma_s=0$), where $\kappa d=m\pi+\phi_c$.
$k_0=4.054$ µm⁻¹, $\kappa=k_0\sqrt{n_f^2-n_s^2}=3.534$ µm⁻¹, $\gamma_c=k_0\sqrt{n_s^2-n_c^2}=6.067$ µm⁻¹.
- TE: $\phi_c=\tan^{-1}(\gamma_c/\kappa)=1.043$. Cutoffs $d_0=0.295$ µm, $d_1=1.184$ µm.
- TM: $\phi_c=\tan^{-1}\frac{\gamma_c/n_c^2}{\kappa/n_f^2}=1.426$. Cutoffs $d_0=0.404$ µm, $d_1=1.293$ µm.

So single-mode TE is $0.295<d<1.184$ µm and single-mode TM is $0.404<d<1.293$ µm. (Asymmetric guides have a nonzero cutoff even for the fundamental mode.) Both single-mode **and** guided: $0.404<d<1.184$ µm. Strictly single-polarization (TE₀ only): $0.295<d<0.404$ µm.

**I b)** TE₀: $S_z\propto|E_y|^2$ is a smooth cosine peak in the film, continuous with continuous slope. The peak is shifted toward the **substrate**, with a long tail into the substrate (small $\gamma_s$) and a short tail into the air cover.
TM₀: $S_z\propto|H_y|^2/n^2$, so it **jumps up** at each interface going into the lower index: ×4 into air ($n_f^2/n_c^2$) and ×1.23 into the substrate. The shape is otherwise similar, with relatively more power outside the film than TE.

**I c)** $d=2.5$ µm: $\kappa d=8.835$. Modes $=\lfloor(\kappa d-\phi_c)/\pi\rfloor+1$: TE gives $\lfloor2.48\rfloor+1=$ **3**, TM gives $\lfloor2.36\rfloor+1=$ **3**.

**II a)** $k_0=2\pi/0.2\pi=10$ µm⁻¹. $k_{tz}=k_0\sqrt{\varepsilon-\sin^230°}=k_0\sqrt{0.5-j0.866}=k_0\sqrt{e^{-j60°}}=k_0e^{-j30°}=k_0(0.866-j0.5)$.
Field $\propto e^{-0.5k_0z}=e^{-5z[\mu\text{m}]}$, so the half-amplitude depth is
$$z=\frac{\ln2}{5\ \mu\text{m}^{-1}}=0.139\ \mu\text{m}.$$
**II b)** $k_{iz}=k_0\cos30°=0.866k_0$:
$$r=\frac{k_{iz}-k_{tz}}{k_{iz}+k_{tz}}=\frac{j0.5}{1.732-j0.5},\qquad|r|^2=\frac{0.25}{3.25}=0.077.$$
The lossy half-space absorbs everything that isn't reflected: $A=1-|r|^2=0.923$.""",
answers=[r"TE single-mode: 0.295 < d < 1.184 µm; TM: 0.404 < d < 1.293 µm",r"TE: smooth, skewed to substrate; TM: $|H|^2/n^2$ jumps up into lower index",r"d = 2.5 µm: 3 TE, 3 TM",r"$k_{tz}=k_0e^{-j30°}$; half-field depth 0.139 µm",r"$|r|^2=1/13$; absorbed 92.3%"]),
dict(n=6,title='Two slits in a 2f system; modulation and spatial filtering; coherence',topic='6211',statement=r"""Two rectangular slits ($L$ in $x$, $W$ in $y$, centers $\pm D/2$ in $y$) sit at the front focal plane of a lens (focal length $f$), illuminated coherently with unit amplitude.

![Figure A](img:b18p6a)

a) $U_1(x_1,y_1)$ right behind the slits (1). b) $U_3(x_3,y_3)$ in the back focal plane (1). c) The first zero $x_0$ on the $x_3$ axis (1).

A cosine modulation is added: $U_1'=2U_1[1+\cos(2\pi\nu x_1)]$.

![Figure B](img:b18p6b)

d) Derive $U_3'$ (2). e) Design a spatial filter in the $x_3$–$y_3$ plane to recover $U_1$; what does $\nu$ need to be? (2)
f) The slits are illuminated incoherently and the lens is replaced by two pinholes along $x_2$ (Figure C, far field). Find the minimum pinhole separation at which the far-field fringes vanish. (3)

![Figure C](img:b18p6c)""",
solution=r"""**a)**
$$U_1=\text{rect}\!\left(\frac{x_1}{L}\right)\left[\text{rect}\!\left(\frac{y_1-D/2}{W}\right)+\text{rect}\!\left(\frac{y_1+D/2}{W}\right)\right].$$
**b)** 2f system → FT at $\nu_x=x_3/\lambda f$, $\nu_y=y_3/\lambda f$:
$$U_3=\frac{LW}{j\lambda f}\,\text{sinc}\!\left(\frac{Lx_3}{\lambda f}\right)\text{sinc}\!\left(\frac{Wy_3}{\lambda f}\right)2\cos\!\left(\frac{\pi Dy_3}{\lambda f}\right).$$
**c)** On the $x_3$ axis ($y_3=0$) only the $x$-sinc matters: $x_0=\lambda f/L$.

**d)** $U_1'=2U_1+U_1e^{j2\pi\nu x_1}+U_1e^{-j2\pi\nu x_1}$, and each exponential shifts the spectrum:
$$U_3'=2U_3(x_3,y_3)+U_3(x_3-\lambda f\nu,y_3)+U_3(x_3+\lambda f\nu,y_3).$$
**e) Filter.** Put a slit-shaped stop in the Fourier plane that passes $|x_3|<\lambda f\nu/2$ and blocks the two side orders at $x_3=\pm\lambda f\nu$. A second lens (4f) then returns $2U_1$ (inverted). For full recovery the replicas must not overlap: the $x$-spectrum of $U_1$ must fit inside $|\nu_x|<\nu/2$. Since sharp-edged slits aren't strictly band-limited, use $\nu\gg1/L$. To pass at least the main lobe and a few sidelobes cleanly, $\lambda f\nu\gtrsim2\cdot\frac{\lambda f}{L}\times$ (number of lobes kept), i.e. $\nu\ge$ several $\times\,2/L$. The lens aperture must also pass $\pm\lambda f\nu$ (or at least the zero order).

**f)** Van Cittert–Zernike: the degree of coherence at plane 2 is the normalized FT of the source **intensity**. For a separation $d$ along $x_2$, only the source's $x$-extent $L$ matters (the two slits are offset in $y$, which adds only a phase):
$$|\mu(d)|=\left|\text{sinc}\!\left(\frac{Ld}{\lambda z_1}\right)\right|.$$
The fringes disappear first at $d_{\min}=\frac{\lambda z_1}{L}$.""",
answers=[r"$U_1=\text{rect}(x/L)[\text{rect}((y-D/2)/W)+\text{rect}((y+D/2)/W)]$",r"$U_3\propto LW\,\text{sinc}(Lx_3/\lambda f)\text{sinc}(Wy_3/\lambda f)\cos(\pi Dy_3/\lambda f)$",r"$x_0=\lambda f/L$",r"$U_3'=2U_3+U_3(x_3\mp\lambda f\nu)$; block side orders",r"Need non-overlapping replicas: $\nu\gg1/L$",r"VCZ: $\mu=\text{sinc}(Ld/\lambda z_1)$ → $d_{\min}=\lambda z_1/L$"]),
dict(n=7,title='Beam splitter, Mach–Zehnder, and its polarization twin',topic='6115',statement=r"""A beam splitter maps inputs to outputs with $B=\frac1{\sqrt2}\begin{bmatrix}1&j\\j&1\end{bmatrix}$.

a) For input $\mathbf J_1=\frac1{\sqrt2}\begin{bmatrix}1\\e^{j\theta}\end{bmatrix}$, find $\mathbf J_2=[a,b]^T$. Which $\theta$ make $\mathbf J_1$ a mode? Find $|a|^2$ and explain how one detector measures the phase difference. (3)
b) Two such BS form a Mach–Zehnder with phase $\varphi$ in one arm. Write the system matrix and $|a|^2(\varphi)$ for input $[1,0]^T$. (3)

![MZI](img:b18p7)

c) A QWP with fast axis at 45° is $\mathbf T=e^{-j\pi/4}\frac1{\sqrt2}\begin{bmatrix}1&j\\j&1\end{bmatrix}$. Compare with $B$; find its normal modes. (2)
d) Design the polarization equivalent of the MZI using wave plates and one birefringent element with retardance $\varphi$. Sketch it. (2)""",
solution=r"""**a)**
$$\mathbf J_2=B\mathbf J_1=\frac12\begin{bmatrix}1+je^{j\theta}\\ j+e^{j\theta}\end{bmatrix}.$$
Eigenvectors of $B$: $[1,1]^T$ (eigenvalue $e^{j\pi/4}$) and $[1,-1]^T$ (eigenvalue $e^{-j\pi/4}$), so $\theta=0$ or $\pi$.
$$|a|^2=\tfrac14|1+je^{j\theta}|^2=\tfrac14(2-2\sin\theta)=\frac{1-\sin\theta}{2}.$$
The detector power varies sinusoidally with the phase difference $\theta$ between the two inputs: a phase-to-intensity converter. It's most sensitive near $\theta=0$ (quadrature), where the slope is largest. Using both ports ($|b|^2=(1+\sin\theta)/2$) gives a balanced measurement.

**b)** $M=B\,\text{diag}(e^{j\varphi},1)\,B$. For input $[1,0]$: after $B$, $\frac1{\sqrt2}[1,j]$; after the phase, $\frac1{\sqrt2}[e^{j\varphi},j]$; after $B$:
$$a=\tfrac12(e^{j\varphi}-1),\quad b=\tfrac j2(e^{j\varphi}+1)\;\Rightarrow\;|a|^2=\sin^2\frac\varphi2,\quad|b|^2=\cos^2\frac\varphi2.$$
Power is conserved. (With $\varphi$ in the other arm the ports swap.)

**c)** $\mathbf T=e^{-j\pi/4}B$: identical up to a global phase. The QWP mixes the $x$/$y$ polarizations exactly as the BS mixes two spatial paths. Normal modes are the same eigenvectors $\frac1{\sqrt2}[1,\pm1]$: **linear polarization at ±45°**, along the fast and slow axes, with relative retardance $\pi/2$.

**d)** Map the paths to polarizations $x$ and $y$: input $x$-polarized → **QWP at 45°** → **birefringent plate with axes along $x$/$y$ and retardance $\varphi$** (that's $\text{diag}(e^{j\varphi},1)$) → **QWP at 45°** → **polarizer along $x$** (port $a$) or a PBS for both ports. Transmission is $\sin^2(\varphi/2)$ through the $x$ polarizer and $\cos^2(\varphi/2)$ through $y$. The two QWPs at 45° act as a HWP-like 'beam splitter' pair, and the middle plate is the arm phase difference.""",
answers=[r"$\mathbf J_2=\frac12[1+je^{j\theta},\,j+e^{j\theta}]^T$; modes at $\theta=0,\pi$",r"$|a|^2=(1-\sin\theta)/2$: intensity encodes the phase",r"MZI: $M=B\,\text{diag}(e^{j\varphi},1)B$, $|a|^2=\sin^2(\varphi/2)$",r"QWP@45° = BS up to phase; modes: linear ±45°",r"QWP@45° → retarder φ (x/y axes) → QWP@45° → polarizer"]),
dict(n=8,title='Rotational spectroscopy of CO',topic='5312',statement=r"""a) The ¹²C¹⁶O transition J=1→0 is at $\nu_{10}=115.271208$ GHz. Find the bond length $r_e$ (masses 12.000 and 15.995). (2)
b) With a dipole moment of 0.11 D, what charge do C and O carry? (1)
c) Predict $\nu_{21}$ (J=2→1). The measurement is 230.538000 GHz. Why the discrepancy? (2)
e) In thermal equilibrium $f_J=g_Je^{-E_J/kT}/\sum g_Je^{-E_J/kT}$. (The exam writes $g_J=2J-1$; the correct degeneracy is $2J+1$.) Under what assumption can the sum be replaced by an integral? (1)
f) Which transition $J_{\max}\to J_{\max}-1$ is strongest at temperature $T$? (Set $df_J/dJ=0$.) (2)
g) Estimate the temperature of an interstellar cloud from its CO emission spectrum. (2)

![CO emission spectrum](img:b18p8)""",
solution=r"""**a)** Rigid rotor: $E_J=hBJ(J+1)$, so $\nu_{J\to J-1}=2BJ$. Then $B=\nu_{10}/2=57.636$ GHz and
$$I=\frac{h}{8\pi^2B}=1.456\times10^{-46}\ \text{kg m}^2.$$
Reduced mass $\mu=\frac{12(15.995)}{27.995}$ amu $=6.856$ amu $=1.1385\times10^{-26}$ kg, so
$$r_e=\sqrt{I/\mu}=1.131\ \text{Å}$$
(accepted 1.128 Å; the small difference is because $\nu_{10}$ includes centrifugal and vibrational averaging, giving $r_0$).

**b)** $q=p/r=\frac{0.11\times3.336\times10^{-30}}{1.131\times10^{-10}}=3.2\times10^{-21}$ C $\approx0.02e$: $\pm0.02e$ on the two atoms. (Fun fact: in CO the polarity is C⁻O⁺; the dipole is tiny because the covalent and ionic contributions nearly cancel.)

**c)** Rigid rotor: $\nu_{21}=4B=230.542$ GHz, 4.4 MHz **above** the measured value. This is **centrifugal distortion**: the bond stretches at higher J, so $I$ grows and the lines shift down. $\nu=2B(J+1)-4D(J+1)^3$; solving with both lines gives $D=\frac{2\nu_{10}-\nu_{21}}{24}=0.184$ MHz.

**e)** Replace the sum by an integral when **$kT\gg hB$** (here $hB/k=2.77$ K): many levels are populated and $E_J$ varies slowly on the scale of $kT$. With $x=J(J+1)$, $dx=(2J+1)dJ$:
$$\int_0^\infty(2J+1)e^{-hBJ(J+1)/kT}dJ=\frac{kT}{hB},\qquad f_J=\frac{hB}{kT}(2J+1)e^{-hBJ(J+1)/kT}.$$
**f)** $\frac{d}{dJ}\left[(2J+1)e^{-hBJ(J+1)/kT}\right]=0$ gives $2=(2J+1)^2\frac{hB}{kT}$:
$$J_{\max}=\sqrt{\frac{kT}{2hB}}-\frac12,\qquad T=\frac{(2J_{\max}+1)^2hB}{2k}.$$
**g)** Lines are spaced by $2B=3.845$ cm⁻¹ ($B=1.9225$ cm⁻¹). The strongest line is at about 15.4 cm⁻¹ $=2B\cdot4$, i.e. the **4→3** line, so $J_{\max}=4$:
$$T=\frac{81\,hcB}{2k}=\frac{81(1.9225\ \text{cm}^{-1})(1.4388\ \text{cm K})}{2}\approx112\ \text{K}.$$
The 5→4 line (19.2 cm⁻¹) is almost as strong, so the true peak is around $J\approx4.4$, giving $T\approx130$ K. Answer: **≈110–130 K**. (Emission line strengths also scale with $\nu^3$ and the matrix element, which would pull the estimate somewhat lower; the problem intends the population argument.)""",
answers=[r"$B=57.64$ GHz, $I=1.456\times10^{-46}$ kg m², $r_e=1.13$ Å",r"$q=p/r\approx3.2\times10^{-21}$ C ≈ 0.02e",r"$4B=230.542$ GHz; lower measured value → centrifugal distortion, $D\approx0.18$ MHz",r"Integral OK when $kT\gg hB$; $g_J=2J+1$ (not 2J−1)",r"$J_{\max}=\sqrt{kT/2hB}-\tfrac12$",r"Peak at 4→3 (15.4 cm⁻¹) → T ≈ 110–130 K"]),
]
