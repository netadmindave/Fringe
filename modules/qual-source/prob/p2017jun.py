EXAM=('2017-06','June 2017')
P=[
dict(n=1,title='Debye relaxation in water',topic='5312',statement=r"""The figure shows the low-frequency real and imaginary parts of the relative dielectric function of pure liquid water and of a 2 M NaCl solution at 25 °C.

![Dielectric response of water and 2 M NaCl](img:j17p1)

a) Explain how you would calculate the refractive index and absorption spectrum of these liquids from this data, and sketch the spectra. (3 pts)

In this band the polarization of a polar liquid follows the Debye equation
$$\mathbf P+\tau\frac{\partial\mathbf P}{\partial t}=\frac{Np_0^2}{3k_BT}\mathbf E\qquad(1)$$
with relaxation time $\tau$, concentration $N$ and molecular dipole moment $p_0$.

b) Justify that at low frequency the second term on the left can be neglected. (2 pts)

c) From (b), neglecting local-field corrections, deduce $p_0$ for pure water from the figure. Water: $\rho=997$ kg/m³, $M=18.015$ g/mol. (2 pts)

d) From the figure and Eq. (1), find $\tau$ for pure and salty water. Which liquid is "more viscous"? Explain the difference. (3 pts)""",
solution=r"""**a) Index and absorption.** With $\tilde\varepsilon=\varepsilon'+i\varepsilon''$ and $\tilde n=n+i\kappa=\sqrt{\tilde\varepsilon}$:
$$n=\sqrt{\frac{|\tilde\varepsilon|+\varepsilon'}{2}},\qquad\kappa=\sqrt{\frac{|\tilde\varepsilon|-\varepsilon'}{2}},\qquad\alpha=\frac{2\omega\kappa}{c}=\frac{4\pi\kappa}{\lambda}.$$
Sketch: $n$ starts near $\sqrt{78}\approx8.8$ (water) or $\sqrt{50}\approx7$ (NaCl) at the lowest frequencies and falls through the relaxation region (10–100 GHz) toward about 2–2.5 near 1 THz. $\kappa$ peaks near the relaxation frequency. Because $\alpha\propto\omega\kappa$, the absorption coefficient keeps **rising** with frequency, steeply through the relaxation, then more slowly toward the THz (where it reaches hundreds of cm⁻¹).

**b) Low-frequency limit.** For $\mathbf P\propto e^{-i\omega t}$, $\tau\,\partial_t\mathbf P=-i\omega\tau\mathbf P$. The second term is smaller than the first by $\omega\tau$. For $\omega\tau\ll1$ (well below the loss peak, $f\ll1/2\pi\tau\approx20$ GHz) it's negligible. Physically, the dipoles have time to follow the field.

**c) Dipole moment.** Then $P=\varepsilon_0\chi_sE$ with
$$\chi_s=\varepsilon_s-1=\frac{Np_0^2}{3\varepsilon_0k_BT}\;\Rightarrow\;p_0=\sqrt{\frac{3\varepsilon_0k_BT(\varepsilon_s-1)}{N}}.$$
$N=\rho N_A/M=\frac{997\times6.022\times10^{23}}{0.018015}=3.33\times10^{28}$ m⁻³. From the figure, $\varepsilon_s\approx78$ (real part at the lowest frequency), and $k_BT=4.11\times10^{-21}$ J:
$$p_0=\sqrt{\frac{3(8.854\times10^{-12})(4.11\times10^{-21})(77)}{3.33\times10^{28}}}\approx1.6\times10^{-29}\ \text{C·m}\approx4.8\ \text{D}.$$
(The gas-phase value is 1.85 D; the overestimate reflects the neglected local field and correlations between water dipoles. Using $\varepsilon_s-\varepsilon_\infty\approx73$ gives 4.6 D.)

**d) Relaxation times.** Solving (1) for harmonic fields gives
$$\chi(\omega)=\frac{\chi_s}{1-i\omega\tau},\qquad\chi''=\chi_s\frac{\omega\tau}{1+\omega^2\tau^2},$$
which peaks at $\omega\tau=1$ with $\chi''_{\max}=\chi_s/2$ (where the $\varepsilon'$ and $\varepsilon''$ curves nearly cross). From the figure, the loss peak of pure water is at about 0.02 THz, so
$$\tau_\text{water}\approx\frac{1}{2\pi(2\times10^{10})}\approx8\ \text{ps}.$$
For 2 M NaCl it's at about 0.03 THz, so $\tau_\text{salt}\approx5$–$6$ ps. (Check: $\varepsilon''_{\max}\approx37\approx\varepsilon_s/2$ for water; $\approx24$ with $\varepsilon_s\approx50$ for salt.)

In the Debye–Stokes picture $\tau=4\pi\eta a^3/k_BT$, so shorter $\tau$ means **lower rotational friction**: by this model the salt solution behaves as less viscous for reorientation. Explanation: Na⁺ and Cl⁻ bind water in hydration shells (removing those dipoles from the relaxation, so $\varepsilon_s$ drops from about 78 to about 50) and disrupt the hydrogen-bond network, so the remaining free water reorients faster. Note: macroscopic shear viscosity of 2 M NaCl is actually slightly **higher** than pure water, so the dielectric 'viscosity' is the local rotational one, not the bulk one. Saying this distinction earns credit.""",
answers=[r"$\tilde n=\sqrt{\varepsilon'+i\varepsilon''}$; $\alpha=4\pi\kappa/\lambda$ rises with frequency",r"$\omega\tau\ll1$ so $\tau\dot P$ term is negligible",r"$p_0\approx1.6\times10^{-29}$ C·m ($\approx4.8$ D) from $\varepsilon_s\approx78$",r"$\tau_\text{water}\approx8$ ps, $\tau_\text{NaCl}\approx5$–6 ps (loss peak at $\omega\tau=1$)",r"Salt: faster reorientation (broken H-bond network, bound hydration water)"]),
dict(n=2,title='Fabry–Pérot with and without loss',topic='6115',statement=r"""A symmetric Fabry–Pérot: two mirrors of power reflectivity $R=0.9$ (ignore reflection phases) around a dielectric layer of thickness $d=0.5$ µm and index $n=1.5$, at normal incidence.

a) Derive the power reflection and transmission of the cavity. (1)
b) What are they on resonance? (1)
c) Plot transmission and reflection from 400 to 800 nm. (1)
d) Finesse and quality factor of the resonances in (c)? (2)

Now the layer is lossy: one pass through 0.5 µm transmits 80% of the power.

e) Derive the on-resonance reflection and transmission. (2)
f) New resonance wavelengths between 400 and 800 nm? (1)
g) Transmission and reflection at those resonances? (1)
h) Absorption at those resonances? (1)""",
solution=r"""**a)** Sum the multiple beams. With round-trip phase $\delta=\frac{4\pi nd}{\lambda}$ (normal incidence):
$$T=\frac{(1-R)^2}{(1-R)^2+4R\sin^2(\delta/2)}=\frac{1}{1+F\sin^2(\delta/2)},\quad F=\frac{4R}{(1-R)^2}=360,$$
$$R_\text{FP}=1-T=\frac{F\sin^2(\delta/2)}{1+F\sin^2(\delta/2)}.$$
**b)** On resonance ($\delta=2\pi m$): $T=1$, $R_\text{FP}=0$.

**c)** Resonances at $2nd=m\lambda$, so $\lambda_m=\frac{1.5\ \mu\text{m}}{m}$: **750 nm** ($m=2$) and **500 nm** ($m=3$) in range. The plot is two sharp transmission peaks (100%) on a background of $T_\text{min}=1/(1+F)\approx0.3\%$, with $R_\text{FP}$ the complement (dips to 0 at 500 and 750 nm). Peaks are narrower in wavelength at 500 nm.

**d)** Finesse:
$$\mathcal F=\frac{\pi\sqrt R}{1-R}=\frac{\pi(0.949)}{0.1}=29.8.$$
$Q=\nu/\Delta\nu=m\mathcal F$ (since $\nu_m=m\,\text{FSR}$): $Q_{750}=2(29.8)\approx60$, $Q_{500}=3(29.8)\approx89$. Linewidths: $\Delta\lambda=\lambda/Q\approx12.6$ nm at 750 nm and 5.6 nm at 500 nm.

**e) With loss.** Single-pass power transmission $A=0.8$ (field $\sqrt A$). Summing beams gives
$$T=\frac{(1-R)^2A}{(1-RA)^2+4RA\sin^2(\delta/2)},\qquad R_\text{FP}=\frac{R(1-A)^2+4RA\sin^2(\delta/2)}{(1-RA)^2+4RA\sin^2(\delta/2)}.$$
On resonance:
$$T=\frac{(1-R)^2A}{(1-RA)^2},\qquad R_\text{FP}=\frac{R(1-A)^2}{(1-RA)^2}.$$
**f)** Loss doesn't change the round-trip phase (index unchanged), so the resonances stay at **500 and 750 nm**.

**g)** With $RA=0.72$, $1-RA=0.28$:
$$T=\frac{(0.01)(0.8)}{0.0784}=0.102,\qquad R_\text{FP}=\frac{0.9(0.04)}{0.0784}=0.459.$$
**h)** $A_\text{abs}=1-T-R_\text{FP}=0.439$, so 44% is absorbed. The cavity strongly enhances the absorption of the layer (a single pass absorbs 20%). Critical coupling ($R_\text{FP}=0$) would need $R=A$.""",
answers=[r"$T=1/[1+F\sin^2(\delta/2)]$, $F=4R/(1-R)^2=360$, $\delta=4\pi nd/\lambda$",r"On resonance $T=1$, $R=0$ (lossless)",r"Resonances at 750 nm ($m=2$) and 500 nm ($m=3$)",r"$\mathcal F\approx29.8$; $Q\approx60$ (750 nm), $\approx89$ (500 nm)",r"Lossy, on resonance: $T=(1-R)^2A/(1-RA)^2=0.10$, $R=R(1-A)^2/(1-RA)^2=0.46$, absorbed 0.44; same wavelengths"]),
dict(n=3,title='Thick lens ABCD and a two-lens Fourier transformer',topic='6211',statement=r"""**Part 1 (5 pts).** Light passes through a thick lens: a glass rod ($n_1=1.5$, in air) with identical convex end faces, $R=10$ cm, length $L=20$ cm.

![Thick lens rod](img:j17p3a)

In the paraxial approximation $\begin{pmatrix}x\\\theta\end{pmatrix}_\text{out}=\begin{pmatrix}A&B\\C&D\end{pmatrix}\begin{pmatrix}x\\\theta\end{pmatrix}_\text{in}$. **Determine** the ABCD matrix.

**Part 2 (5 pts).** The rod is replaced by two identical thin lenses, $f=20$ cm, separated by $f$.

![Two thin lenses](img:j17p3b)

**Draw** the equivalent linear system and find the output field $b(x)$ for any input $a(x)$ placed against the first lens.""",
solution=r"""**Part 1.** With ray angles (not reduced angles), refraction at a spherical surface from $n_i$ to $n_t$ with radius $R$ (positive when the center is to the right) is
$$\begin{pmatrix}1&0\\-\frac{n_t-n_i}{n_tR}&\frac{n_i}{n_t}\end{pmatrix}.$$
- Surface 1 (air → glass, $R_1=+10$): $\begin{pmatrix}1&0\\-\frac{1}{30}&\frac23\end{pmatrix}$ (cm⁻¹)
- Propagation $L=20$: $\begin{pmatrix}1&20\\0&1\end{pmatrix}$
- Surface 2 (glass → air, $R_2=-10$): $\begin{pmatrix}1&0\\-\frac{1}{20}&\frac32\end{pmatrix}$

Multiply in order $M=M_2\,T\,M_1$:
$$T M_1=\begin{pmatrix}\tfrac13&\tfrac{40}{3}\\-\tfrac1{30}&\tfrac23\end{pmatrix},\qquad M=\begin{pmatrix}\tfrac13&\tfrac{40}{3}\ \text{cm}\\-\tfrac1{15}\ \text{cm}^{-1}&\tfrac13\end{pmatrix}.$$
Check: $\det M=\tfrac19+\tfrac{40}{45}=1$ ✓ (same index in and out). Effective focal length $f=-1/C=15$ cm, matching the thick-lens lensmaker formula $\frac1f=(n-1)\left[\frac1{R_1}-\frac1{R_2}+\frac{(n-1)L}{nR_1R_2}\right]=0.5[0.2-0.0667]$ ✓.

**Part 2.** Linear-system chain: multiply by the lens phase, propagate (convolve with the Fresnel kernel), multiply by the lens phase.
$$a(x)\;\xrightarrow{\times e^{-i\pi x^2/\lambda f}}\;\xrightarrow{\ast\,h_f(x)=\frac{e^{ikf}}{\sqrt{i\lambda f}}e^{i\pi x^2/\lambda f}}\;\xrightarrow{\times e^{-i\pi x^2/\lambda f}}\;b(x)$$
After the first lens and propagation:
$$U(x)=\frac{e^{ikf}}{\sqrt{i\lambda f}}\int a(x')e^{-i\pi x'^2/\lambda f}e^{i\pi(x-x')^2/\lambda f}dx'=\frac{e^{ikf}}{\sqrt{i\lambda f}}e^{i\pi x^2/\lambda f}\int a(x')e^{-i2\pi xx'/\lambda f}dx'.$$
The second lens cancels the remaining quadratic phase:
$$\boxed{b(x)=\frac{e^{ikf}}{\sqrt{i\lambda f}}\,\mathcal A\!\left(\frac{x}{\lambda f}\right)},\qquad\mathcal A(\nu)=\int a(x')e^{-i2\pi\nu x'}dx',$$
an **exact scaled Fourier transform** (no residual phase), with $\lambda f=\lambda\times20$ cm. Ray check: $M=\begin{pmatrix}1&0\\-1/f&1\end{pmatrix}\begin{pmatrix}1&f\\0&1\end{pmatrix}\begin{pmatrix}1&0\\-1/f&1\end{pmatrix}=\begin{pmatrix}0&f\\-1/f&0\end{pmatrix}$. $A=0$ means output position depends only on input angle, which is the Fourier-transform condition.""",
answers=[r"$M=\begin{pmatrix}1/3&40/3\text{ cm}\\-1/15\text{ cm}^{-1}&1/3\end{pmatrix}$, EFL 15 cm",r"Chain: lens × free-space $f$ × lens; ABCD $=\begin{pmatrix}0&f\\-1/f&0\end{pmatrix}$",r"$b(x)=\frac{e^{ikf}}{\sqrt{i\lambda f}}\mathcal A(x/\lambda f)$, exact Fourier transform"]),
dict(n=4,title='Field at a critical-angle interface; modes of an asymmetric slab',topic='6111',statement=r"""**Part I (5 pts).** Two charge-free, lossless, non-magnetic regions meet at the plane $x=0$, with region I in $x<0$. In region I
$$\mathbf H_\text{I}=\left[(3\hat x-4\hat y-3\hat z)e^{-j1.2\times10^7x}+(3\hat x+4\hat y-3\hat z)e^{+j1.2\times10^7x}\right]e^{-j0.9\times10^7y}e^{+j1.5\times10^{15}t},\quad x<0.$$
**Determine** the magnetic field in region II ($x>0$) and the refractive index of that region.

**Part II (5 pts).** A planar dielectric waveguide ($n_c=1.0$, $n_f=2.23$, $n_s=2.21$) carries TE light at 1550 nm. **Determine** how many modes are supported if the film is 7000 nm thick, and **sketch** the normalized field (cover, film, substrate) of the highest-order mode.""",
solution=r"""**Part I.** Convention $e^{j(\omega t-\mathbf k\cdot\mathbf r)}$: the first term is the incident wave, $\mathbf k_i=(1.2,0.9,0)\times10^7$, and the second is the reflected wave, $\mathbf k_r=(-1.2,0.9,0)\times10^7$ m⁻¹. Transversality checks: $(3,-4,-3)\cdot(1.2,0.9,0)=0$ ✓ and $(3,4,-3)\cdot(-1.2,0.9,0)=0$ ✓.

Region I index: $k_0=\omega/c=\frac{1.5\times10^{15}}{3\times10^8}=5\times10^6$ m⁻¹ and $|\mathbf k_i|=1.5\times10^7$, so $n_1=3$. Angle of incidence: $\sin\theta_i=k_y/k=0.6$ ($\theta_i=36.9°$).

Decompose: $H_z$ is the TM part (E in the plane of incidence) and $(H_x,H_y)$ the TE part. Both reflected amplitudes have the **same magnitude** as the incident ones ($|r|=1$) **with zero phase** ($H_z$: $-3\to-3$; the in-plane part keeps magnitude 5). Total reflection with real, unit coefficients occurs exactly at the **critical angle**, where the transmitted $k_x=0$. So
$$n_2k_0=k_y\;\Rightarrow\;n_2=\frac{0.9\times10^7}{5\times10^6}=1.8\qquad(\sin\theta_c=1.8/3=0.6\ ✓).$$
Region II field: tangential $H_y,H_z$ are continuous, and $\mu_1=\mu_2$ makes $H_x$ continuous ($B_x$ continuous). At $x=0$ region I gives $(3+3,\,-4+4,\,-3-3)=(6,0,-6)$:
$$\boxed{\mathbf H_\text{II}=(6\hat x-6\hat z)\,e^{-j0.9\times10^7y}\,e^{j1.5\times10^{15}t},\quad x>0}$$
This is a grazing wave along $\hat y$ with $|\mathbf k|=n_2k_0$ ✓ and $\mathbf k\cdot\mathbf H=0$ ✓.

**Part II.**
$$V=k_0d\sqrt{n_f^2-n_s^2}=\frac{2\pi}{1.55}(7)\sqrt{4.9729-4.8841}=8.46.$$
TE asymmetry parameter $a=\frac{n_s^2-n_c^2}{n_f^2-n_s^2}=43.7$. TE$_m$ cutoff: $V_m=m\pi+\tan^{-1}\sqrt a=m\pi+1.42$. Number of modes:
$$M=\left\lfloor\frac{V-\tan^{-1}\sqrt a}{\pi}\right\rfloor+1=\lfloor2.24\rfloor+1=3\quad(\text{TE}_0,\text{TE}_1,\text{TE}_2).$$
Numerically, $n_\text{eff}=2.2279,\ 2.2216,\ 2.2120$ (TE₂ just above $n_s=2.21$).

Sketch of TE₂: a cosine-like standing wave in the film with **two nodes** (three lobes, alternating sign). In the cover ($n_c=1$) the decay is very fast ($\gamma_c=k_0\sqrt{n_\text{eff}^2-1}\approx8$ µm⁻¹), so the field is nearly zero at the film–cover boundary. In the substrate the mode is near cutoff ($\gamma_s=k_0\sqrt{n_\text{eff}^2-n_s^2}\approx0.36$ µm⁻¹), so a **long exponential tail** (about 3 µm) extends into the substrate. $E_y$ and $dE_y/dx$ are continuous at both interfaces.""",
answers=[r"$n_1=3$, $\theta_i=36.9°$; $|r|=1$ with real coefficients means the critical angle, so $n_2=1.8$",r"$\mathbf H_\text{II}=(6\hat x-6\hat z)e^{-j0.9\times10^7y}e^{j1.5\times10^{15}t}$ (grazing along $y$)",r"$V\approx8.46$, $a\approx43.7$ → 3 TE modes",r"TE₂: two nodes in the film, abrupt decay into the cover, long tail into the substrate"]),
dict(n=5,title='Infinite quantum well: states, transitions, cross-section',topic='5312',statement=r"""An electron of effective mass $m^*$ is confined in an infinite quantum well of width $L$.

a) Write $\Psi_1,\Psi_2,\Psi_3$ and $E_1,E_2,E_3$. (2)
b) Find $\langle p\rangle$ for each state and comment. (2)
c) Find $L$ so that the dipole transition $|\Psi_1\rangle\to|\Psi_2\rangle$ needs a photon of $\lambda=1.5$ µm, with $m^*=0.5m_e$. (2)
d) Population ratio $N_2/N_1$ at equilibrium at $T=298$ K. (2)
e) Calculate the absorption cross-section
$$\sigma_{12}=\frac{4\pi\omega}{nc\varepsilon_0}|\boldsymbol\mu_{12}|^2g_J(\hbar\omega).$$
f) Given the $1\to2$ cross-section, what is it for the dipole transition $1\to3$? (2)""",
solution=r"""**a)** For $0<x<L$:
$$\Psi_n(x)=\sqrt{\frac2L}\sin\frac{n\pi x}{L},\qquad E_n=\frac{n^2\pi^2\hbar^2}{2m^*L^2}=n^2E_1.$$
**b)** $\langle p\rangle=-i\hbar\int\Psi_n\Psi_n'\,dx=-\frac{i\hbar}{2}[\Psi_n^2]_0^L=0$ for every $n$. Bound stationary states are real standing waves, equal superpositions of $\pm\hbar k_n$, so there's no net momentum (though $\langle p^2\rangle=2m^*E_n\ne0$).

**c)** $E_2-E_1=3E_1=\dfrac{3\pi^2\hbar^2}{2m^*L^2}=\dfrac{hc}{\lambda}$, so
$$L=\sqrt{\frac{3h\lambda}{8m^*c}}=\sqrt{\frac{3(6.626\times10^{-34})(1.5\times10^{-6})}{8(4.55\times10^{-31})(3\times10^8)}}=1.65\ \text{nm}.$$
**d)** $\Delta E=hc/\lambda=0.827$ eV and $k_BT=25.7$ meV, so
$$\frac{N_2}{N_1}=e^{-\Delta E/k_BT}=e^{-32.2}\approx1\times10^{-14}$$
(equal degeneracies). Essentially everything is in the ground state.

**e)** Dipole matrix element:
$$\langle1|x|2\rangle=\frac2L\int_0^Lx\sin\frac{\pi x}{L}\sin\frac{2\pi x}{L}dx=-\frac{16L}{9\pi^2}\;\Rightarrow\;|\mu_{12}|=e\frac{16L}{9\pi^2}=e(0.180L).$$
With $L=1.65$ nm, $|\mu_{12}|=4.77\times10^{-29}$ C·m (about 14 D), and $\omega=2\pi c/\lambda=1.26\times10^{15}$ s⁻¹:
$$\sigma_{12}=\frac{4\pi\omega|\mu_{12}|^2}{nc\varepsilon_0}g_J=\frac{1.35\times10^{-38}\ \text{J·m}^2}{n}\,g_J(\hbar\omega).$$
The lineshape $g_J$ (J⁻¹) isn't given. For a Lorentzian of FWHM $\Gamma=10$ meV at line center, $g=2/(\pi\Gamma)=3.97\times10^{20}$ J⁻¹, so $\sigma\approx5.4\times10^{-18}/n$ m² (about $1.6\times10^{-14}$ cm² for $n\approx3.3$). This is the very large cross-section typical of intersubband transitions (polarized along the growth direction $x$ only).

**f)** $\Psi_1$ and $\Psi_3$ are both **even** about the well center and $x-L/2$ is odd, so $\langle1|x|3\rangle=0$. The transition is **parity-forbidden**: $\sigma_{13}=0$ in the dipole approximation. Only $\Delta n$ odd is allowed.""",
answers=[r"$\Psi_n=\sqrt{2/L}\sin(n\pi x/L)$, $E_n=n^2\pi^2\hbar^2/2m^*L^2$",r"$\langle p\rangle=0$ (standing waves)",r"$L=\sqrt{3h\lambda/8m^*c}\approx1.65$ nm",r"$N_2/N_1=e^{-0.827\text{ eV}/k_BT}\approx10^{-14}$",r"$|\mu_{12}|=16eL/9\pi^2\approx4.8\times10^{-29}$ C·m; $\sigma$ needs a linewidth",r"$\sigma_{13}=0$ (parity-forbidden)"]),
dict(n=6,title='Cosine grating spectrum; three slits with waveplates',topic='6115',statement=r"""**Part I (5 pts).** A plane wave with a broad spectrum from 500 to 600 nm hits a grating $t(x,y)=\cos(2\pi x/\Lambda)$ at normal incidence, $\Lambda=1$ µm. A lens in 2f configuration follows (ignore its aperture).
a) Intensity distribution in the focal plane? (2.5)
b) How does it change if the grating is 1×1 cm²? (2.5)

**Part II (5 pts).** Three slits of width $a$, centers separated by $b=10a$ (one central slit and two at $\pm b$), are lit at normal incidence by horizontally polarized light of wavelength $\lambda$. Observe at distance $d$ in the Fraunhofer zone.

![Three slits](img:j17p6)

a) Far-field pattern. (1)
b) A half-wave plate (fast axis 22.5° from horizontal) covers only the central slit. Far-field intensity? Then with a linear polarizer at the observation plane at horizontal, 45° and vertical. (2)
c) Repeat (b) with a quarter-wave plate (fast axis 45°) on the central slit. (2)""",
solution=r"""**Part I. a)** $t=\tfrac12(e^{i2\pi x/\Lambda}+e^{-i2\pi x/\Lambda})$ has only ±1 orders and **no zero order**. Each wavelength gives two spots at $\sin\theta=\pm\lambda/\Lambda$, i.e. $x_f=\pm f\tan\theta$ (paraxially $\pm\lambda f/\Lambda$), each with $\tfrac14$ of the field amplitude squared:
$$I(x_f,y_f)\propto\tfrac14\left[S(\lambda)\big|_{x_f=+f\tan\theta}+S(\lambda)\big|_{x_f=-f\tan\theta}\right]\delta(y_f).$$
The broadband input becomes two **spectral lines (rainbows)** on the $x$ axis, symmetric about a dark center: $\sin\theta$ from 0.5 to 0.6 ($\theta$ from 30° to 36.9°), so $|x_f|$ runs from $0.577f$ to $0.75f$ (paraxial estimate $0.5f$ to $0.6f$). Blue (500 nm) is closer to the axis.

**b)** A finite $W=1$ cm square aperture multiplies $t$ by $\text{rect}(x/W)\text{rect}(y/W)$, so each delta becomes a $\text{sinc}^2$ of width $\sim\lambda f/W$. Each wavelength's spot has finite width (and the line has finite height in $y$). Resolving power is $mN=W/\Lambda=10^4$, so $\delta\lambda\approx\lambda/10^4\approx0.05$–0.06 nm.

**Part II. a)** Writing $u=\frac{x}{\lambda d}$:
$$U(x)\propto a\,\text{sinc}(au)\left[1+2\cos(2\pi bu)\right],\qquad I=I_0\,\text{sinc}^2(au)\left[1+2\cos(2\pi bu)\right]^2.$$
Three-slit fringes (period $\lambda d/b$, with secondary maxima) under a single-slit envelope (first zero at $\lambda d/a$, holding about 10 fringes).

**b) HWP at 22.5°.** It rotates horizontal polarization by $2(22.5°)=45°$ (ignoring the plate's common phase delay). With $\phi=2\pi bu$, outer slits give $2\cos\phi\,\hat x$ and the center gives $(\hat x+\hat y)/\sqrt2$:
$$\mathbf E\propto\text{sinc}(au)\left[(2\cos\phi+\tfrac{1}{\sqrt2})\hat x+\tfrac{1}{\sqrt2}\hat y\right].$$
- No polarizer: $I\propto\text{sinc}^2[4\cos^2\phi+2\sqrt2\cos\phi+1]$
- Horizontal: $\text{sinc}^2(2\cos\phi+1/\sqrt2)^2$
- 45°: $\text{sinc}^2(\sqrt2\cos\phi+1)^2$
- Vertical: $\tfrac12\text{sinc}^2$, a single-slit pattern only (no fringes)

Fringe visibility drops because the orthogonal $\hat y$ part from the center doesn't interfere with the outer slits.

**c) QWP at 45°.** Horizontal becomes circular: $\tfrac{1}{\sqrt2}(e^{i\pi/4}\hat x+e^{-i\pi/4}\hat y)=\tfrac12[(1+i)\hat x+(1-i)\hat y]$.
$$\mathbf E\propto\text{sinc}(au)\left[(2\cos\phi+\tfrac{1+i}{2})\hat x+\tfrac{1-i}{2}\hat y\right]$$
- No polarizer: $\text{sinc}^2[4\cos^2\phi+2\cos\phi+1]$
- Horizontal: $\text{sinc}^2[(2\cos\phi+\tfrac12)^2+\tfrac14]$
- 45°: $\tfrac12\text{sinc}^2(2\cos\phi+1)^2$
- Vertical: $\tfrac12\text{sinc}^2$ (single slit)""",
answers=[r"Cosine grating: ±1 orders only, no zero order; two rainbow lines at $\sin\theta=\lambda/\Lambda$ (30°–36.9°)",r"Finite 1 cm grating: sinc² spots, $R=N=10^4$",r"$I\propto\text{sinc}^2(ax/\lambda d)[1+2\cos(2\pi bx/\lambda d)]^2$",r"HWP: center rotated to 45°; vertical analyzer shows a single-slit pattern",r"QWP: center circular; 45° analyzer gives $\tfrac12(2\cos\phi+1)^2\text{sinc}^2$"]),
dict(n=7,title='Zernike phase contrast in a 4f system',topic='6211',statement=r"""A 4f filtering system lit by a plane wave images the phase-only object $A(x,y)=e^{i\varphi(x,y)}$. In the back focal plane of the first lens, a small stop with transmittance $ae^{i\alpha}$ ($0<a<1$) filters the undiffracted light.

![4f phase-contrast system](img:j17p7)

a) For small phase ($\sin\varphi\approx\varphi$), find the image intensity in $(x',y')$ in terms of $\varphi$. (4)
b) Which $a$ and $\alpha$ make the intensity linear in $\varphi$? (4)
c) How can the contrast be improved? (2)""",
solution=r"""**a)** Small phase: $e^{i\varphi}\approx1+i\varphi$. In the Fourier plane, the '1' becomes a delta at the origin (undiffracted light) and $i\varphi$ becomes the diffracted spectrum $i\Phi(\xi,\eta)$, spread out. The small stop multiplies **only the DC term** by $ae^{i\alpha}$. The second lens transforms back, giving an inverted image ($x'=-x$, $y'=-y$):
$$U(x',y')=ae^{i\alpha}+i\varphi(-x',-y').$$
$$I=|ae^{i\alpha}+i\varphi|^2=a^2\cos^2\alpha+(a\sin\alpha+\varphi)^2=\boxed{a^2+2a\varphi\sin\alpha+\varphi^2}.$$
(Without a filter, $a=1$, $\alpha=0$: $I=1+\varphi^2\approx1$, invisible to first order.)

**b)** For a linear response we need the cross term to be maximal and dominant: $\sin\alpha=\pm1$, so **$\alpha=\pm\pi/2$**, a quarter-wave shift of the undiffracted light, giving positive or negative phase contrast. Then $I\approx a^2\pm2a\varphi$ (with $\varphi^2$ negligible, which requires $|\varphi|\ll a$). Any $0<a<1$ works; $a$ sets the contrast.

**c)** Contrast $=\Delta I/I_0=\pm2\varphi/a$, so **attenuating the zero order** (smaller $a$) raises contrast. Keep $a\gg|\varphi|$ so the response stays linear and $\varphi^2$ doesn't matter. Using $\alpha=\pm\pi/2$ exactly also maximizes it. In practice: an absorbing phase ring (e.g. 70–90% attenuation) in the condenser-conjugate plane.""",
answers=[r"$U=ae^{i\alpha}+i\varphi$, $I=a^2+2a\varphi\sin\alpha+\varphi^2$ (image inverted)",r"$\alpha=\pm\pi/2$, $0<a<1$ with $|\varphi|\ll a$: $I\approx a^2\pm2a\varphi$",r"Contrast $2\varphi/a$: attenuate the zero order (smaller $a$)"]),
dict(n=8,title='Transmission into a uniaxial crystal (optic axis in the interface)',topic='6111',statement=r"""A linearly polarized plane wave ($\lambda_0=0.2\pi$ µm) in a lossless isotropic non-magnetic region is incident on a semi-infinite lossless uniaxial non-magnetic region ($n_O=1.5$, $n_E=2.0$). The incident magnetic field is
$$\mathbf H_i=(1.7\hat x+2.7\hat y-4.5\hat z)\exp[-j10^{7}(1.5y+0.9z)],\qquad y<0.$$
The regions meet at $y=0$; the $y$–$z$ plane is the plane of incidence; the optic axis is along $z$. **Determine** the transmitted electric and magnetic fields in the anisotropic medium. (Leave $\pi$ alone; two decimals.)""",
solution=r"""**Incident wave.** $k_0=2\pi/\lambda_0=10^7$ m⁻¹ and $\mathbf k_i=10^7(0,1.5,0.9)$, so $n_1=\sqrt{1.5^2+0.9^2}=1.749$ ($\varepsilon_1=3.06$). Check $\mathbf k\cdot\mathbf H=2.7(1.5)-4.5(0.9)=0$ ✓. $\omega=ck_0=3\times10^{15}$ s⁻¹, and with $\varepsilon_0=10^{-9}/36\pi$, $\omega\varepsilon_0=8.33\times10^4/\pi$.

Split into two independent problems:
- **TE (E ∥ $\hat x$)**: from $\mathbf H_\text{TE}=(0,2.7,-4.5)$, $\mathbf E=-\frac{\mathbf k\times\mathbf H}{\omega\varepsilon_0\varepsilon_1}$ gives $E_x=360\pi$ V/m.
- **TM (H ∥ $\hat x$)**: $H_x=1.7$, with $\mathbf E_\text{TM}=(0,-60\pi,100\pi)$ V/m.

**Medium 2 waves** ($k_z=0.9\times10^7$ conserved, optic axis $\hat z$):
- E along $x$ is perpendicular to the optic axis, so it's **ordinary**: $k_y^o=k_0\sqrt{n_O^2-0.81}=1.2\times10^7$.
- H along $x$ means E in the $y$–$z$ plane, so it's **extraordinary**: $\frac{k_y^2}{n_E^2}+\frac{k_z^2}{n_O^2}=k_0^2$ gives $k_y^e=2\sqrt{1-0.36}\,k_0=1.6\times10^7$.

**Ordinary (TE).** $E_x$ and $H_z$ continuous give $t=\frac{2k_{1y}}{k_{1y}+k_{2y}}=\frac{3}{2.7}=\frac{10}{9}$:
$$\mathbf E_o=400\pi\,\hat x\,e^{-j10^7(1.2y+0.9z)}\ \text{V/m},\qquad\mathbf H_o=\frac{\mathbf k_o\times\mathbf E_o}{\omega\mu_0}=(3.00\hat y-4.00\hat z)\,e^{-j10^7(1.2y+0.9z)}\ \text{A/m}.$$
**Extraordinary (TM).** In each medium $\mathbf D=-\mathbf k\times\mathbf H/\omega$, so $E_z=\frac{k_yH_x}{\omega\varepsilon_0\varepsilon_{zz}}$ and $E_y=-\frac{k_zH_x}{\omega\varepsilon_0\varepsilon_{yy}}$ (with $\varepsilon_{yy}=n_O^2=2.25$, $\varepsilon_{zz}=n_E^2=4$). Continuity of $H_x$ and $E_z$ gives
$$H_t=\frac{2(k_{1y}/\varepsilon_1)}{k_{1y}/\varepsilon_1+k^e_{y}/n_E^2}H_i=\frac{2(0.490)}{0.490+0.400}(1.7)=1.87\ \text{A/m}.$$
$$\mathbf H_e=1.87\,\hat x\,e^{-j10^7(1.6y+0.9z)}\ \text{A/m},\qquad\mathbf E_e=89.87\pi(-\hat y+\hat z)\,e^{-j10^7(1.6y+0.9z)}\ \text{V/m}.$$
Note $\mathbf E_e$ is **not** perpendicular to $\mathbf k_e$ (only $\mathbf D_e$ is), so the Poynting vector walks off from $\mathbf k_e$. The transmitted field is the sum of the o and e waves, which travel in **different directions** (double refraction): $\theta_o=\tan^{-1}(0.9/1.2)=36.9°$ and $\theta_e=\tan^{-1}(0.9/1.6)=29.4°$ from the normal.""",
answers=[r"$n_1=1.749$; split into TE ($E_x=360\pi$) and TM ($H_x=1.7$)",r"o-wave: $k=10^7(0,1.2,0.9)$; e-wave: $k=10^7(0,1.6,0.9)$",r"$\mathbf E_o=400\pi\hat x$, $\mathbf H_o=3\hat y-4\hat z$",r"$\mathbf H_e=1.87\hat x$, $\mathbf E_e=89.87\pi(-\hat y+\hat z)$, $\mathbf E_e\not\perp\mathbf k_e$"]),
]
