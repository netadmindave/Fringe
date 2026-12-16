EXAM=('2021-01','January 2021')
P=[
dict(n=1,title='Four-hole aperture; polarizers kill one set of fringes',topic='6115',statement=r"""An unpolarized, collimated laser beam is used to observe far-field diffraction.

A) Four circular holes of diameter $a$, with edge-to-edge gaps of $a$ (a 2×2 square). Find the irradiance on a distant screen. (6)

![Aperture](img:g21p1a)

B) The left column is covered by a horizontal polarizer and the right column by a vertical one. Find the irradiance. (4)

![With polarizers](img:g21p1b)""",
solution=r"""Centers are $2a$ apart, at $(\pm a,\pm a)$. Far field at $\nu_x=x/\lambda z$, $\nu_y=y/\lambda z$, $\rho=\sqrt{\nu_x^2+\nu_y^2}$.

**A)** Aperture = (one hole) ∗ (four deltas), so the FT is the product:
$$U\propto\frac{\pi a^2}{4}\left[\frac{2J_1(\pi a\rho)}{\pi a\rho}\right]\cdot4\cos(2\pi a\nu_x)\cos(2\pi a\nu_y),$$
$$I=I_0\left[\frac{2J_1(\pi a\rho)}{\pi a\rho}\right]^2\cos^2\!\left(\frac{2\pi ax}{\lambda z}\right)\cos^2\!\left(\frac{2\pi ay}{\lambda z}\right).$$
That's an Airy envelope (first dark ring at $1.22\lambda z/a$) times a square grid of fringes with period $\lambda z/2a$ in x and y. Unpolarized light is fine: each polarization component gives the same pattern, and they add.

**B)** The left holes pass only $x$-polarized light and the right holes only $y$; orthogonal polarizations **don't interfere**. Each column is a vertical pair, giving $\cos^2(2\pi a\nu_y)$ fringes. Each carries half the unpolarized power:
$$I_B=\frac{I_0}{4}\left[\frac{2J_1(\pi a\rho)}{\pi a\rho}\right]^2\cos^2\!\left(\frac{2\pi ay}{\lambda z}\right).$$
The **x-fringes vanish**; only horizontal fringes (varying along y) remain. The peak is ¼ of case A (half the light, and no left–right constructive interference).""",
answers=[r"A: $I=I_0[2J_1(\pi a\rho)/\pi a\rho]^2\cos^2(2\pi a\nu_x)\cos^2(2\pi a\nu_y)$",r"Fringe period $\lambda z/2a$ under an Airy envelope",r"B: orthogonal polarizations don't interfere → x-fringes vanish, peak ¼"]),
dict(n=2,title='Lorentz resonance: n–α link, slow and fast light',topic='5312',statement=r"""A medium has
$$\varepsilon_r(\omega)=\bar\varepsilon_r+\frac{\omega_p^2}{\omega^2-\omega_0^2-i\gamma\omega}\quad(1)$$
(⚠️ sign — see the solution), with resonance $\omega_0$ and FWHM γ.

a) Define $\omega_p$; how does it depend on the medium? (0.5)
b) Justify that a dilute medium has $\omega_p^2\ll\gamma\omega$, and show that near resonance
$$\eta=\bar n+\frac{1}{4\bar n\omega}\frac{\omega_p^2(\omega_0-\omega)}{(\omega_0-\omega)^2+\gamma^2/4}+\frac{i}{8\bar n\omega}\frac{\omega_p^2\gamma}{(\omega_0-\omega)^2+\gamma^2/4}.\quad(2)$$ (2)
c) Derive α(ω). (2)
d) Show $n=\bar n+\frac c\gamma\alpha(\omega)\frac{\omega_0-\omega}{\omega}$. (1)
e) What general relation is this? (0.5)
f) Show the slow-down factor $S=\frac{c}{\bar nv_g}\approx1+\frac{c\alpha}{\bar n\gamma}\frac{(\omega_0-\omega)^2-\gamma^2/4}{(\omega_0-\omega)^2+\gamma^2/4}$. (2)
g) Complete the dispersion diagram and identify the slow-light, fast-light and negative-group-velocity regions. (2)

![Dispersion diagram](img:g21p2)""",
solution=r"""**Correction:** with $e^{-i\omega t}$ the Lorentz oscillator is $\varepsilon=\bar\varepsilon+\frac{\omega_p^2}{\omega_0^2-\omega^2-i\gamma\omega}$. Eq. (1) as printed has the real part's sign flipped (it would give $n<\bar n$ below resonance, contradicting Eq. 2). Use the standard form.

**a)** $\omega_p^2=\frac{Nfe^2}{\varepsilon_0m}$: proportional to the **density** of oscillators $N$ (and their oscillator strength $f$, charge and mass). It sets the resonance strength, not its position.

**b)** The peak susceptibility is $|\chi|_{\max}\approx\frac{\omega_p^2}{\gamma\omega}$. 'Dilute' means $|\chi|\ll\bar\varepsilon$, i.e. $\omega_p^2\ll\gamma\omega$. Near resonance, $\omega_0^2-\omega^2\approx2\omega(\omega_0-\omega)$:
$$\chi\approx\frac{\omega_p^2}{2\omega}\frac{(\omega_0-\omega)+i\gamma/2}{(\omega_0-\omega)^2+\gamma^2/4}.$$
Since $\chi$ is small, $\eta=\sqrt{\bar n^2+\chi}\approx\bar n+\frac{\chi}{2\bar n}$, which gives Eq. (2).

**c)** $\alpha=2\frac\omega c\kappa$:
$$\alpha(\omega)=\frac{\omega_p^2\gamma}{4\bar nc}\frac{1}{(\omega_0-\omega)^2+\gamma^2/4},$$
a Lorentzian with FWHM γ and peak $\alpha_0=\frac{\omega_p^2}{\bar nc\gamma}$.

**d)** Divide the real part by α: $\frac{n-\bar n}{\alpha}=\frac{c}{\gamma}\frac{\omega_0-\omega}{\omega}$ ✓.

**e)** A local (single-Lorentzian) form of the **Kramers–Kronig relations**: causality ties dispersion to absorption, so knowing α(ω) everywhere fixes $n(\omega)$.

**f)** $n_g=n+\omega\frac{dn}{d\omega}$, so $S=\frac{n_g}{\bar n}=\frac{n}{\bar n}+\frac{\omega}{\bar n}\frac{dn}{d\omega}$. With $n\approx\bar n$ in the first term and $A=\omega_p^2/4\bar n$:
$$\omega\frac{dn}{d\omega}\approx A\frac{d}{d\omega}\frac{\omega_0-\omega}{D}=A\frac{(\omega_0-\omega)^2-\gamma^2/4}{D^2},\quad D=(\omega_0-\omega)^2+\tfrac{\gamma^2}4.$$
Since $\frac{c\alpha}{\bar n\gamma}=\frac{A}{\bar n}\frac1D$, this is exactly Eq. (4) ✓.

**g)** $\omega(k)$ is the straight light line (slope $c/\bar n$) with an S-shaped kink at $\omega_0$; the kink bends back in the anomalous region.
- $|\omega-\omega_0|>\gamma/2$ (normal dispersion): $S>1$, **slow light**. Strongest just outside $\pm\gamma/2$, falling to 1 far away.
- $|\omega-\omega_0|<\gamma/2$ (anomalous dispersion): $S<1$, **fast light**.
- At line center $S(\omega_0)=1-\frac{c\alpha_0}{\bar n\gamma}$. If $\alpha_0>\bar n\gamma/c$, a band around $\omega_0$ has $S<0$: **negative group velocity**. Causality is safe because that's where absorption is strongest; the pulse is heavily attenuated and reshaped.""",
answers=[r"Correct sign: $\varepsilon=\bar\varepsilon+\omega_p^2/(\omega_0^2-\omega^2-i\gamma\omega)$; $\omega_p^2=Nfe^2/\varepsilon_0m$ ∝ density",r"Dilute: $|\chi|_{\max}\approx\omega_p^2/\gamma\omega\ll1$ → $\eta\approx\bar n+\chi/2\bar n$",r"$\alpha=\frac{\omega_p^2\gamma}{4\bar nc}\frac1{(\omega_0-\omega)^2+\gamma^2/4}$",r"$n-\bar n=\frac c\gamma\alpha\frac{\omega_0-\omega}{\omega}$: local Kramers–Kronig",r"$S>1$ outside ±γ/2 (slow), $S<1$ inside (fast), $S<0$ at center if $\alpha_0>\bar n\gamma/c$"]),
dict(n=3,title='Isotropic → uniaxial (c ∥ z, in plane): transmitted fields',topic='6111',statement=r"""A plane wave ($\lambda_0=0.2\pi$ µm) in a lossless isotropic medium hits a uniaxial medium ($n_O=1.5$, $n_E=2.0$) across $y=0$; the plane of incidence is $y$–$z$ and the optic axis is $\hat z$:
$$\mathbf E_i=20\pi(18\hat x-3\hat y+5\hat z)\exp[-j10^7(1.5y+0.9z)],\quad y<0.$$
Find the transmitted $\mathbf E$ and $\mathbf H$. Leave π alone; two decimals.""",
solution=r"""This is **the same problem as June 2017 #8**, with $\mathbf E_i$ given instead of $\mathbf H_i$. Check: $\mathbf H_i=\frac{1}{120\pi}\frac{\mathbf k}{k_0}\times\mathbf E_i=(1.7,2.7,-4.5)$ A/m. Also $n_1=\sqrt{1.5^2+0.9^2}=1.749$ and $\mathbf k\cdot\mathbf E=0$ ✓.

**Split.** TE part $\mathbf E=360\pi\hat x$ ($\perp\hat c$) → **ordinary**. TM part $20\pi(-3\hat y+5\hat z)$ → **extraordinary**.

**Ordinary:** $k_y=\sqrt{1.5^2-0.9^2}=1.2$ (×10⁷).
$r_O=\frac{1.5-1.2}{2.7}=\frac19$, so $E=360\pi\cdot\frac{10}9=400\pi$:
$$\mathbf E_o=400\pi\,\hat x\,e^{-j10^7(1.2y+0.9z)},\qquad\mathbf H_o=(3.00\hat y-4.00\hat z)\,e^{-j10^7(1.2y+0.9z)}.$$
**Extraordinary** ($\hat c=\hat z$): $\frac{k_y^2}{n_E^2}+\frac{k_z^2}{n_O^2}=1$, so $k_y=2\sqrt{1-0.36}=1.6$.
The tangential permittivity is $\varepsilon_{zz}=n_E^2=4$: $r_H=\frac{1.5/3.06-1.6/4}{1.5/3.06+1.6/4}=0.101$, so $H_x=1.7(1.101)=1.87$:
$$\mathbf H_e=1.87\,\hat x\,e^{-j10^7(1.6y+0.9z)},\qquad\mathbf E_e=89.87\pi(-\hat y+\hat z)\,e^{-j10^7(1.6y+0.9z)}.$$
($E_y=-\frac{120\pi k_z}{n_O^2}H_x$, $E_z=\frac{120\pi k_y}{n_E^2}H_x$, using $\varepsilon=\text{diag}(n_O^2,n_O^2,n_E^2)$.) The e-ray's power flows at 45° in the $y$–$z$ plane: walk-off from $\mathbf k_e$.""",
answers=[r"Same as June 2017 #8: $\mathbf H_i=(1.7,2.7,-4.5)$, $n_1=1.749$",r"o: $k_y=1.2$, $\mathbf E_o=400\pi\hat x$, $\mathbf H_o=3\hat y-4\hat z$",r"e: $k_y=1.6$, $\mathbf H_e=1.87\hat x$, $\mathbf E_e=89.87\pi(-\hat y+\hat z)$"]),
dict(n=4,title='Linearity, PSF, seeing a phase object',topic='6211',statement=r"""A) True or false, with explanation (5): an **incoherent** imaging system is linear in (a) amplitude, (b) intensity, (c) both; a **coherent** imaging system is linear in (a) amplitude, (b) intensity, (c) both.
B) Define the point spread function. (2)
C) Describe a way to observe a phase-only object $O=e^{i\varphi(x,y)}$ with a coherent source, an intensity detector and passive elements. (3)""",
solution=r"""**A)** Incoherent: **(b) intensity**. Light from different points doesn't interfere (random relative phase), so intensities add: $I_\text{img}=|h|^2\ast I_\text{obj}$.
Coherent: **(a) amplitude**. Fields add: $U_\text{img}=h\ast U_\text{obj}$, and $I=|h\ast U|^2$ is *not* linear in object intensity (cross terms). Neither system is linear in both.

**B)** The PSF is the system's image of a point source (impulse response). Coherent: the amplitude PSF $h(x,y)$, the scaled Fourier transform of the pupil $P(\lambda f\nu)$. Incoherent: the intensity PSF $|h|^2$, whose FT is the OTF (autocorrelation of the pupil). For a circular pupil it's the Airy pattern. For a shift-invariant system, image = object convolved with the PSF.

**C)** A plain image gives $|e^{i\varphi}|^2=1$ (invisible). Options:
- **Zernike phase contrast** in a 4f system: a small $\lambda/4$ (π/2) phase dot on the undiffracted DC in the Fourier plane gives $I\approx1\pm2\varphi$ (linear in φ). An absorbing dot ($a<1$) raises the contrast to $2\varphi/a$.
- **Dark field**: block the DC, $I\approx|\varphi-\bar\varphi|^2$.
- **Schlieren / knife edge**: block half the spectrum, $I\propto$ phase gradient.
- **Interferometry**: Mach–Zehnder with a plane reference, $I=2+2\cos\varphi$.
- Slight **defocus** (transport-of-intensity).""",
answers=[r"Incoherent: linear in intensity; coherent: linear in amplitude",r"PSF = image of a point; coherent h = FT of pupil, incoherent |h|²",r"Phase object: Zernike π/2 dot ($I\approx1\pm2\varphi$), dark field, Schlieren, interferometer"]),
dict(n=5,title='Three tilted plane waves with phase plates',topic='6115',statement=r"""Three x-polarized plane waves of equal amplitude in the $y$–$z$ plane (initially in phase): wave 2 along $z$, waves 1 and 3 at ±θ (small). Each passes a phase plate $\varphi_i=k\delta_i(x,y)$, then they overlap on the screen $z=0$.

![Geometry](img:g21p5)

(2 each) a) Irradiance when all $\varphi_i=k\Delta$. b) $\varphi_{1,3}=0$, $\varphi_2=\pi$. c) Along y with $\varphi_2=k\Delta=2m\pi$, $\varphi_{1,3}=0$. d) The same with $k\Delta=(2m+1)\pi$. e) For (d), the ratio of intensities at $y=0$ and the first adjacent maximum; how does it depend on Δ?""",
solution=r"""At $z=0$, with $u=k\theta y$: $E=E_0\left[e^{i\varphi_1}e^{-iu}+e^{i\varphi_2}+e^{i\varphi_3}e^{iu}\right]$, $I_0=|E_0|^2$.

**a)** A common phase drops out:
$$I=I_0(1+2\cos k\theta y)^2.$$
Peaks of $9I_0$ every $\lambda/\theta$, with weak secondary maxima ($I_0$) halfway, and zeros where $\cos=-\tfrac12$.

**b)** $I=I_0(2\cos k\theta y-1)^2$: $I_0$ at $y=0$, $9I_0$ at $k\theta y=\pi$. The pattern is shifted by half a period and contrast-swapped.

**c)** $k\Delta=2m\pi$ is the same as (a): $I(y)=I_0(1+2\cos k\theta y)^2$, max $9I_0$ at $y=0$.

**d)** $k\Delta=(2m+1)\pi$ is the same as (b): $I(y)=I_0(1-2\cos k\theta y)^2$, with a small local maximum $I_0$ at $y=0$ and the main maxima $9I_0$ at $y=\pm\frac{\lambda}{2\theta}$.

**e)** Ratio $I(0)/I_{\max,\text{adj}}=1/9$. In general $I=|2\cos u+e^{ik\Delta}|^2=1+4\cos^2u+4\cos u\cos k\Delta$, so
$$\frac{I(u=0)}{I(u=\pi)}=\frac{5+4\cos k\Delta}{5-4\cos k\Delta}.$$
This oscillates between 1/9 and 9 with period λ in Δ: the central wave's phase steers energy between the two fringe sets. (If Δ exceeds the coherence length, wave 2 adds incoherently and the ratio goes to 1.)""",
answers=[r"a/c: $I=I_0(1+2\cos k\theta y)^2$, max $9I_0$",r"b/d: $I=I_0(1-2\cos k\theta y)^2$",r"General: $I(0)/I(\pi)=(5+4\cos k\Delta)/(5-4\cos k\Delta)$; = 1/9 for odd π"]),
dict(n=6,title='Infinite quantum well: states, ⟨p⟩, size for 1.5 µm, selection rule',topic='5312',statement=r"""An electron (effective mass $m^*$) in an infinite well of width $L$.

a) $\Psi_1$, $\Psi_2$ and $E_1$, $E_2$. (2)
b) $\langle p\rangle$ for each state; comment. (2)
c) $L$ so that $1\to2$ absorbs at λ = 1.5 µm, with $m^*=0.5m_e$. (2)
d) $N_2/N_1$ at 298 K. (2)
e) The cross-section $\sigma_{12}=\frac{4\pi\omega}{nc\varepsilon_0}|\boldsymbol\mu_{12}|^2g_J(\hbar\omega)$; and what is $\sigma_{13}$? (2)""",
solution=r"""**a)** $\Psi_n=\sqrt{\frac2L}\sin\frac{n\pi x}{L}$ for $0<x<L$, $E_n=\frac{n^2\pi^2\hbar^2}{2m^*L^2}$, so $E_2=4E_1$.

**b)** $\langle p\rangle=-i\hbar\int\Psi_n\Psi_n'dx=-\frac{i\hbar}{2}[\Psi_n^2]_0^L=0$ for both. Bound stationary states are real standing waves, equal superpositions of $\pm\hbar k_n$, so no net current. ($\langle p^2\rangle=(\hbar n\pi/L)^2\ne0$.)

**c)** $E_2-E_1=\frac{3\pi^2\hbar^2}{2m^*L^2}=\frac{hc}{\lambda}$:
$$L=\sqrt{\frac{3h\lambda}{8m^*c}}=\sqrt{\frac{3(6.626\times10^{-34})(1.5\times10^{-6})}{8(4.55\times10^{-31})(3\times10^8)}}=1.65\ \text{nm}.$$
**d)** $\Delta E=0.827$ eV, $kT=0.0257$ eV: $\frac{N_2}{N_1}=e^{-32.2}\approx1.0\times10^{-14}$ (non-degenerate). The upper state is empty.

**e)** $\mu_{12}=e\langle1|x|2\rangle=-\frac{16eL}{9\pi^2}$, so $|\mu_{12}|=4.8\times10^{-29}$ C·m ≈ 14 D. With $\omega=1.26\times10^{15}$ s⁻¹, $g_J$ the lineshape (J⁻¹) and $n$ the host index:
$$\sigma_{12}=\frac{4\pi\omega|\mu_{12}|^2}{nc\varepsilon_0}g_J.$$
Example: Lorentzian FWHM 10 meV ($g_\text{peak}=2/\pi\Gamma$) and $n=3.3$ give $\sigma_{12}\approx1.6\times10^{-18}$ m² (large: intersubband transitions are strong).
**$\sigma_{13}=0$**: $\Psi_1$ and $\Psi_3$ have the same parity about the well center, so $\langle1|x|3\rangle=0$ (dipole-forbidden). Only $\Delta n$ odd is allowed.""",
answers=[r"$\Psi_n=\sqrt{2/L}\sin(n\pi x/L)$, $E_n=n^2\pi^2\hbar^2/2m^*L^2$",r"$\langle p\rangle=0$ (standing waves)",r"$L=\sqrt{3h\lambda/8m^*c}=1.65$ nm",r"$N_2/N_1=e^{-\Delta E/kT}\approx10^{-14}$",r"$|\mu_{12}|=16eL/9\pi^2=4.8\times10^{-29}$ C·m; $\sigma_{13}=0$ (parity)"]),
dict(n=7,title='Lossless circular-polarizer plate; mode ID from n_eff',topic='6111',statement=r"""**Part I.** $\mathbf E=\hat x\sqrt2e^{-jk_0z}$ ($\lambda_0=1$ µm) hits an anisotropic plate with $\varepsilon_a=4$, $\varepsilon_b=4.02$, $\varepsilon_c=4-j0.2$.

![Plate](img:g21p7a)

a) Orient a, b, c for RH circular output with no absorption (2). b) The field inside (no reflections) (1.5). c) The minimum thickness in units of λ (1.5).

**Part II.** A TE mode has index 3.48 at 1000 nm; cover 1.0, film 3.5, substrate 3.4; the film is 3.7–3.8 µm thick. a) Mode number and thickness (3). b) The normalized field in the film, with the axes defined (2).

![Guide](img:g21p7b)""",
solution=r"""**I a)** No absorption requires no field along c, so **$\hat c\parallel\hat z$**. Put a and b at ±45° to $\hat x$: **$\hat a=(\hat x-\hat y)/\sqrt2$, $\hat b=(\hat x+\hat y)/\sqrt2$** (so $\hat a\times\hat b=\hat z$). Then each component has amplitude 1.

**I b)** $n_a=2$, $n_b=\sqrt{4.02}=2.00499$:
$$\mathbf E=\hat a\,e^{-j2k_0z}+\hat b\,e^{-j2.00499k_0z}.$$
**I c)** Retardance $\Gamma=k_0(n_b-n_a)d=\pi/2$ gives an output $\propto\hat a-j\hat b$, rotating $\hat a\to\hat b$: right-handed about $+z$ (same convention as Jan 2019 #1).
$$d=\frac{\lambda}{4\Delta n}=\frac{\lambda}{4(0.004994)}=50.06\lambda\ (\approx50\ \mu\text{m}).$$
(With a and b swapped: $3\lambda/4\Delta n=150.2\lambda$.)

**II a)** $k_0=2\pi$ µm⁻¹.
- $\kappa=k_0\sqrt{3.5^2-3.48^2}=2.348$ µm⁻¹
- $\gamma_c=k_0\sqrt{3.48^2-1}=20.94$ µm⁻¹
- $\gamma_s=k_0\sqrt{3.48^2-3.4^2}=4.661$ µm⁻¹
- $\phi_c=\tan^{-1}(\gamma_c/\kappa)=1.459$, $\phi_s=\tan^{-1}(\gamma_s/\kappa)=1.104$

$d_m=\frac{m\pi+\phi_c+\phi_s}{\kappa}$ = 1.09, 2.43, **3.768**, 5.11 µm for $m=0$–3. Only $m=2$ falls in range: **TE₂, $d=3.77$ µm.**

**II b)** Origin at the film center, $x$ toward the cover (cover at $x=+d/2$):
$$E_y(x)=\cos\left[\kappa x+\frac{\phi_c-\phi_s}2\right]=\cos(2.348x+0.177),\quad|x|\le1.884\ \mu\text{m}$$
(normalized to max 1, at $x=-0.076$ µm and $\pm1.338$ µm from there). Edge values: −0.11 at the cover and −0.45 at the substrate, decaying as $e^{-20.9(x-d/2)}$ and $e^{4.66(x+d/2)}$.""",
answers=[r"$\hat c\parallel\hat z$; a, b at ∓45° to x",r"$\mathbf E=\hat ae^{-j2k_0z}+\hat be^{-j2.005k_0z}$",r"$d=\lambda/4\Delta n=50.06\lambda$",r"TE₂: $d=(2\pi+\phi_c+\phi_s)/\kappa=3.77$ µm",r"$E=\cos(2.348x+0.177)$, origin at film center"]),
dict(n=8,title='Thick biconvex rod ABCD; lens–f–lens Fourier transformer',topic='6211',statement=r"""A) A glass rod ($n_1=1.5$) with identical curved faces, $R=10$ cm, $L=20$ cm. Find its ABCD matrix (paraxial). (6)

![Rod](img:g21p8a)

B) It's replaced by two thin lenses ($f=20$ cm) a distance $f$ apart. Draw the linear system and find $b(x)$ (right after lens 2) for input $a(x)$ against lens 1. (4)

![Two lenses](img:g21p8b)""",
solution=r"""**A)** Surface powers $P=\frac{n-1}{R}=0.05$ cm⁻¹ each. Using the thick-lens result (May 2019 #3):
$$M=\begin{bmatrix}1-\frac{LP}{n}&\frac Ln\\-\left(2P-\frac{LP^2}{n}\right)&1-\frac{LP}{n}\end{bmatrix}=\begin{bmatrix}\frac13&\frac{40}{3}\ \text{cm}\\-\frac1{15}\ \text{cm}^{-1}&\frac13\end{bmatrix},\quad\det=1.$$
Effective focal length 15 cm. (Same rod as June 2017 #3.)

**B)** Lens–$f$–lens is an **exact Fourier transformer** (see Jan 2019 #3). Its ray matrix is $\begin{bmatrix}0&f\\-1/f&0\end{bmatrix}$. The second lens cancels the quadratic phase left by the first lens plus propagation:
$$b(x)=\frac{e^{jkf}}{\sqrt{j\lambda f}}\int a(x')e^{-j\frac{2\pi}{\lambda f}xx'}dx'=\frac{e^{jkf}}{\sqrt{j\lambda f}}A\!\left(\frac{x}{\lambda f}\right).$$""",
answers=[r"$M=\begin{bmatrix}1/3&40/3\\-1/15&1/3\end{bmatrix}$ (cm), f_eff = 15 cm",r"Lens–f–lens: $M=\begin{bmatrix}0&f\\-1/f&0\end{bmatrix}$, $b(x)\propto A(x/\lambda f)$ exact FT"]),
]
