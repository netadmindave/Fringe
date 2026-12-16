EXAM=('2018-01','January 2018')
P=[
dict(n=1,title='TE wave on a half-wave film: fields everywhere',topic='6111',statement=r"""A TE plane wave ($\lambda_0=1.5$ µm) in **air** is incident on a lossless film ($n_f=\sqrt3$, $d_f=0.5$ µm) on a thick substrate. The incident magnetic field is
$$\mathbf H_i=3(-\hat x+\sqrt3\hat z)e^{-j(k_xx+k_zz)}.$$
The plane of incidence is $x$–$z$, with $z$ normal to the boundary. The reflected power is 36% and the reflected $\mathbf E$ is 180° out of phase with the incident $\mathbf E$.

![Geometry](img:a18p1)

**Determine:** a) the reflected electric field vector (3); b) the electric field in the film (4); c) the electric field in the substrate (3).""",
solution=r"""**Incident wave.** $\mathbf k\cdot\mathbf H=0$ gives $-k_x+\sqrt3k_z=0$, so $k_x=\sqrt3k_z$: $\theta_i=60°$. With $k_0=2\pi/\lambda_0=4.19\times10^6$ m⁻¹: $k_x=k_0\frac{\sqrt3}{2}=3.63\times10^6$, $k_{0z}=k_0/2=2.09\times10^6$ m⁻¹. $|\mathbf H_i|=6$ A/m, so
$$\mathbf E_i=\eta_0\,\mathbf H_i\times\hat k=720\pi\,\hat y\ \text{V/m}\quad(\eta_0=120\pi).$$
**a) Reflected.** $|r|=\sqrt{0.36}=0.6$ with phase $\pi$, so $r=-0.6$:
$$\mathbf E_r=-432\pi\,\hat y\,e^{-j(k_xx-k_0z/2)}\ \text{V/m}.$$
**Film phase.** Snell: $\sin\theta_f=\sin60°/\sqrt3=\tfrac12$, so $\theta_f=30°$ and $k_{fz}=k_0n_f\cos\theta_f=1.5k_0=2\pi\times10^6$ m⁻¹. Phase thickness $k_{fz}d=\pi$: a **half-wave layer**, optically 'absent'. So $r$ equals the bare air–substrate reflection:
$$r=\frac{k_{0z}-k_{sz}}{k_{0z}+k_{sz}}=-0.6\;\Rightarrow\;k_{sz}=4k_{0z}=2k_0\;\Rightarrow\;n_s^2=4+\sin^260°=4.75,\ n_s=2.18.$$
**b) Film field.** Write $E_y=Ae^{-jk_{fz}z}+Be^{+jk_{fz}z}$. At $z=0$, continuity of $E_y$ gives $A+B=E_i(1+r)=288\pi$. Continuity of $H_x$ (i.e. $k_z\times$(forward − backward)) gives $k_{0z}(E_i-E_r)=k_{fz}(A-B)$, so $A-B=\tfrac13(1152\pi)=384\pi$. Therefore $A=336\pi$, $B=-48\pi$:
$$\mathbf E_f=\hat y\left[336\pi\,e^{-j1.5k_0z}-48\pi\,e^{+j1.5k_0z}\right]e^{-jk_xx}\ \text{V/m},\quad0<z<d.$$
**c) Substrate.** At $z=d$: $E=-(A+B)=-288\pi$:
$$\mathbf E_s=-288\pi\,\hat y\,e^{-j[k_xx+2k_0(z-d)]}\ \text{V/m}.$$
Check: $T=\frac{k_{sz}}{k_{0z}}\left|\frac{288}{720}\right|^2=4(0.16)=0.64=1-R$ ✓. $H_x$ also matches at $z=d$ ✓.""",
answers=[r"$\theta=60°$, $\mathbf E_i=720\pi\hat y$; $\mathbf E_r=-432\pi\hat y$",r"$k_{fz}d=\pi$: half-wave film, so $n_s=\sqrt{4.75}=2.18$",r"$\mathbf E_f=\hat y[336\pi e^{-j1.5k_0z}-48\pi e^{j1.5k_0z}]e^{-jk_xx}$",r"$\mathbf E_s=-288\pi\hat y e^{-j[k_xx+2k_0(z-d)]}$; $R+T=1$"]),
dict(n=2,title="Lloyd's mirror",topic='6115',statement=r"""A filter in front of a mercury lamp passes green light (532 nm), which goes through a narrow horizontal slit 1 mm above a flat horizontal mirror. A screen is 1 m away.

![Lloyd's mirror](img:a18p2)

a) Show that consecutive irradiance maxima are equally spaced on the $y$ axis near the origin. State your assumptions and how you used them. (3)
b) Irradiance on the $y$ axis for a perfectly reflecting mirror. (4)
c) Irradiance at the origin if the irradiance at the slit is 1 kW/cm² and the mirror reflectivity is 75%. (3)""",
solution=r"""**Setup.** The mirror creates a virtual source 1 mm below the mirror: two coherent line sources separated by $2h=2$ mm, at distance $L=1$ m. Reflection off a denser medium adds a **$\pi$ phase**.

**a) Fringe spacing.** Assume $L\gg h,y$ (small angles, paraxial), a narrow slit (spatially coherent), quasi-monochromatic light (coherence length much longer than the path difference), and equal amplitudes. Path difference $\Delta=\sqrt{L^2+(y+h)^2}-\sqrt{L^2+(y-h)^2}\approx\frac{2hy}{L}$, which is linear in $y$. Maxima where $\Delta+\lambda/2=m\lambda$, so
$$\Delta y=\frac{\lambda L}{2h}=\frac{532\times10^{-9}(1)}{2\times10^{-3}}=0.266\ \text{mm},$$
the same for all consecutive pairs.

**b) Perfect mirror.**
$$I(y)=2I_1\left[1-\cos\frac{4\pi hy}{\lambda L}\right]=4I_1\sin^2\frac{2\pi hy}{\lambda L},$$
so there's a **dark fringe at the mirror plane** ($y=0$) because of the $\pi$ shift. Only $y>0$ is illuminated (half-field).

**c) Partially reflecting mirror.** Amplitudes $E_1$ and $\sqrt R\,E_1$:
$$I(y)=I_1\left[1+R-2\sqrt R\cos\frac{4\pi hy}{\lambda L}\right],\qquad I(0)=I_1(1-\sqrt R)^2.$$
With $R=0.75$: $(1-0.866)^2=0.018$. Taking $I_1=1$ kW/cm² (the irradiance arriving from the slit, as the problem intends; spreading from the slit is ignored), $I(0)\approx18$ W/cm². The minimum isn't zero any more, so visibility is $2\sqrt R/(1+R)=0.99$.""",
answers=[r"Virtual source → two coherent sources $2h=2$ mm apart; $\Delta y=\lambda L/2h=0.266$ mm",r"$I=4I_1\sin^2(2\pi hy/\lambda L)$, dark at $y=0$ ($\pi$ reflection phase)",r"$I(0)=I_1(1-\sqrt R)^2=0.018I_1\approx18$ W/cm²"]),
dict(n=3,title='PSF of a laser-scanning (confocal) fluorescence microscope',topic='6211',statement=r"""In a laser-scanning fluorescence microscope, the laser is focused to a point on a planar object, and the emitted fluorescence is collected by a lens onto a point detector while the object is scanned.

![Scanning fluorescence microscope](img:a18p3)

a) The detection lens has numerical aperture NA in air. Write NA in terms of lens diameter $D$ and focal length $f$. Write the detection PSF $h_d(x,y)$ and its width $W_d$ in terms of NA and $\lambda$. Compute $W_d$ for $\lambda=500$ nm, NA $=0.25$. (Circular aperture, no aberration, perfect focus; fluorescence is incoherent.) (3)
b) The illumination is Gaussian, $I_i=\exp[-(x^2+y^2)/W_i^2]$, and the detector is a point. Write the overall PSF $h(x,y)$. Sketch $I_i(x,0)$, $h_d(x,0)$, $h(x,0)$. If $W_i\approx W_d$, estimate the width $W$ of $h$. (4)
c) If the detector is a circle of diameter $D\approx W_i\approx W_d$, how does the PSF change, and what's a reasonable width $W_f$? (3)""",
solution=r"""**a)** $\text{NA}=n\sin\theta_{\max}\approx\frac{D}{2f}$ (paraxial, air). For an incoherent emitter imaged through a circular pupil, the intensity PSF is the Airy pattern:
$$h_d(r)=\left[\frac{2J_1(v)}{v}\right]^2,\qquad v=\frac{2\pi\,\text{NA}\,r}{\lambda}.$$
Width (radius to first zero, $v=3.83$):
$$W_d=0.61\frac{\lambda}{\text{NA}}=0.61\frac{0.5\ \mu\text{m}}{0.25}=1.22\ \mu\text{m}.$$
**b)** A point object at $(x,0)$ is excited with strength $I_i(x)$ and its fluorescence reaches the on-axis point detector with weight $h_d(x)$. So the system PSF is the **product**:
$$h(x,y)=I_i(x,y)\,h_d(x,y)=e^{-r^2/W_i^2}\left[\frac{2J_1(v)}{v}\right]^2.$$
Sketch: two similar bell curves and their product, which is narrower. Approximating both as Gaussians of width $W$: $e^{-r^2/W^2}e^{-r^2/W^2}=e^{-2r^2/W^2}$, so
$$W_h\approx\frac{W}{\sqrt2}\approx0.71W,$$
the confocal resolution gain. Sidelobes are also suppressed.

**c)** A detector of finite diameter $D$ integrates the detection PSF over its area: $h_d\to h_d\ast\text{circ}(r/D)$, which broadens it. Widths of convolved bells add roughly in quadrature: $W_d'\approx\sqrt{W_d^2+(D/2)^2\cdot\text{(order 1)}}\approx\sqrt2W$ for $D\approx W$. Then $h=I_i\times(h_d\ast\text{circ})$:
$$\frac{1}{W_f^2}\approx\frac{1}{W^2}+\frac{1}{2W^2}\;\Rightarrow\;W_f\approx\sqrt{\tfrac23}W\approx0.8W.$$
Resolution sits between confocal ($0.71W$) and widefield ($W$). As $D\to\infty$, $h\to I_i$ (a conventional scanning microscope, illumination-limited, width $W$, with no sectioning). That's the pinhole-size trade-off between resolution and signal.""",
answers=[r"$\text{NA}\approx D/2f$; $h_d=[2J_1(v)/v]^2$, $v=2\pi\text{NA}r/\lambda$; $W_d=0.61\lambda/\text{NA}=1.22$ µm",r"$h=I_i\cdot h_d$ (product); width $\approx W/\sqrt2$",r"Finite pinhole: $h=I_i\cdot(h_d\ast\text{circ})$, $W_f\approx0.8W$ (between confocal and widefield)"]),
dict(n=4,title='Good conductors: Hagen–Rubens reflectivity of silver',topic='5312',statement=r"""For long-wavelength EM waves in conductors, assume the current is in phase with the field, $j=\sigma_0E$.

a) Deduce that $\varepsilon_r=1+i\dfrac{\sigma_0}{\omega\varepsilon_0}$. (2)
b) Show that for good conductors $n\approx\kappa\approx\sqrt{\dfrac{\sigma_0}{2\omega\varepsilon_0}}$. (2)
c) Deduce that the normal-incidence reflectance is $R\approx1-2\sqrt{\dfrac{2\omega\varepsilon_0}{\sigma_0}}$. (3)
d) A thick silver film is illuminated at normal incidence by light of wavenumber 500 cm⁻¹. Calculate the absorbed fraction, with $\omega_p=1.5\times10^{16}$ rad/s and $\tau=50$ fs. (3)""",
solution=r"""**a)** With $e^{-i\omega t}$: $\nabla\times\mathbf H=\mathbf J+\partial_t\mathbf D=(\sigma_0-i\omega\varepsilon_0)\mathbf E=-i\omega\varepsilon_0\left(1+\frac{i\sigma_0}{\omega\varepsilon_0}\right)\mathbf E$, so $\varepsilon_r=1+i\frac{\sigma_0}{\omega\varepsilon_0}$.

**b)** Good conductor: $\sigma_0\gg\omega\varepsilon_0$, so $\tilde n^2\approx i\frac{\sigma_0}{\omega\varepsilon_0}$ and $\tilde n=\sqrt{\frac{\sigma_0}{\omega\varepsilon_0}}e^{i\pi/4}$. Therefore $n=\kappa=\sqrt{\frac{\sigma_0}{2\omega\varepsilon_0}}$.

**c)**
$$R=\frac{(n-1)^2+\kappa^2}{(n+1)^2+\kappa^2}\overset{n=\kappa}{=}\frac{2n^2-2n+1}{2n^2+2n+1}\approx1-\frac{2}{n}=1-2\sqrt{\frac{2\omega\varepsilon_0}{\sigma_0}}$$
(Hagen–Rubens).

**d)** $\tilde\nu=500$ cm⁻¹ ($\lambda=20$ µm), $\omega=2\pi c\tilde\nu=9.42\times10^{13}$ rad/s. Drude DC conductivity:
$$\sigma_0=\varepsilon_0\omega_p^2\tau=(8.85\times10^{-12})(2.25\times10^{32})(5\times10^{-14})=1.0\times10^{8}\ \text{S/m}.$$
Hagen–Rubens:
$$A=1-R=2\sqrt{\frac{2\omega\varepsilon_0}{\sigma_0}}=2\sqrt{1.67\times10^{-5}}\approx8.2\times10^{-3},$$
so about **0.8% absorbed**.

**Caveat (worth stating):** $\omega\tau=4.7>1$, so the in-phase current assumption ($\omega\tau\ll1$) is violated at 20 µm. The full Drude $\varepsilon=1-\omega_p^2/(\omega^2+i\omega/\tau)$ gives the relaxation-regime result $A\approx2/(\omega_p\tau)=0.27\%$. The Hagen–Rubens estimate overstates the loss by about 3×.""",
answers=[r"$\varepsilon_r=1+i\sigma_0/\omega\varepsilon_0$ from $\nabla\times H=(\sigma_0-i\omega\varepsilon_0)E$",r"$n=\kappa=\sqrt{\sigma_0/2\omega\varepsilon_0}$",r"$R\approx1-2/n$ (Hagen–Rubens)",r"$\sigma_0=\varepsilon_0\omega_p^2\tau=10^8$ S/m, $A\approx0.8\%$ (exact Drude: 0.27%, since $\omega\tau\approx4.7$)"]),
dict(n=5,title='Uniaxial interface: fields and power flow',topic='6111',statement=r"""(Same setup as the June 2017 uniaxial problem.) A plane wave with $\lambda_0=0.2\pi$ µm in a lossless isotropic region is incident on a uniaxial medium ($n_O=1.5$, $n_E=2.0$, optic axis $\hat z$) across the plane $y=0$; the $y$–$z$ plane is the plane of incidence:
$$\mathbf H_i=(1.7\hat x+2.7\hat y-4.5\hat z)\exp[-j10^7(1.5y+0.9z)],\quad y<0.$$
a) Transmitted $\mathbf E$ and $\mathbf H$ in the anisotropic medium. (7)
b) Time-average power flow density in the anisotropic medium. (3)""",
solution=r"""**a)** As in June 2017 (problem 8): $n_1=1.749$, $\omega=3\times10^{15}$ s⁻¹; o-wave $\mathbf k_o=10^7(0,1.2,0.9)$; e-wave $\mathbf k_e=10^7(0,1.6,0.9)$.
$$\mathbf E_o=400\pi\,\hat x\,e^{-j10^7(1.2y+0.9z)},\qquad\mathbf H_o=(3.00\hat y-4.00\hat z)\,e^{-j10^7(1.2y+0.9z)}$$
$$\mathbf E_e=89.87\pi(-\hat y+\hat z)\,e^{-j10^7(1.6y+0.9z)},\qquad\mathbf H_e=1.87\,\hat x\,e^{-j10^7(1.6y+0.9z)}$$
**b)** $\langle\mathbf S\rangle=\tfrac12\text{Re}(\mathbf E\times\mathbf H^*)$ for each wave (cross terms between the o and e waves oscillate in space and average to zero over a region):
$$\langle\mathbf S_o\rangle=\tfrac12(400\pi)(0,4,3)=(0,\,800\pi,\,600\pi)\approx(0,\,2513,\,1885)\ \text{W/m}^2,$$
parallel to $\mathbf k_o$ (ordinary: no walk-off).
$$\langle\mathbf S_e\rangle=\tfrac12(89.87\pi)(1.87)(0,1,1)\approx(0,\,264.3,\,264.3)\ \text{W/m}^2,$$
at **45°** in the $y$–$z$ plane, while $\mathbf k_e$ is at $29.4°$ from $\hat y$. That's the walk-off of the extraordinary ray.

Energy check (normal $y$-flux): incident TE 2545 → reflected 31.4 + transmitted 2513 ✓; incident TM 267 → reflected 2.7 + transmitted 264 ✓ (per unit area, W/m²).""",
answers=[r"$\mathbf E_o=400\pi\hat x$, $\mathbf H_o=3\hat y-4\hat z$; $\mathbf E_e=89.87\pi(-\hat y+\hat z)$, $\mathbf H_e=1.87\hat x$",r"$\langle\mathbf S_o\rangle=(0,800\pi,600\pi)$ W/m², along $\mathbf k_o$",r"$\langle\mathbf S_e\rangle\approx(0,264,264)$ W/m², at 45°: walk-off from $\mathbf k_e$ (29.4°)",r"Normal power balances: $R+T=1$ for each polarization"]),
dict(n=6,title='Three-slit interference',topic='6115',statement=r"""A collimated monochromatic beam is incident normally on three identical slits (width $S$, spacing $d$). Consider points under the central Fraunhofer diffraction envelope; A is the on-axis point.

![Three slits](img:a18p6)

a) If the irradiance is zero at a point, what are the possible phase differences between waves from consecutive slits? (4)
b) If that phase difference is $\pi$, find the irradiance there relative to point A. (3)
c) At the second principal maximum, find the irradiance relative to A. (3)""",
solution=r"""With phase difference $\delta=\frac{2\pi d\sin\theta}{\lambda}$ between consecutive slits and single-slit factor $\text{sinc}^2\beta$ ($\beta=\pi S\sin\theta/\lambda$):
$$E\propto1+e^{i\delta}+e^{2i\delta},\qquad I(\theta)=I_A\,\text{sinc}^2\beta\,\frac{\sin^2(3\delta/2)}{9\sin^2(\delta/2)}.$$
**a)** Zeros (within the envelope) need $\sin(3\delta/2)=0$ with $\sin(\delta/2)\ne0$: $\delta=\frac{2\pi}{3},\frac{4\pi}{3}$ (mod $2\pi$), i.e. $\delta=\frac{2\pi m}{3}$ with $m$ not a multiple of 3. The three phasors form a closed triangle.

**b)** $\delta=\pi$: $1-1+1=1$, so $I=I_A\,\text{sinc}^2\beta/9$. This is the secondary maximum between the two zeros: $\approx\frac19$ of A (times the slowly varying envelope, about 1 near the center).

**c)** Principal maxima at $\delta=2\pi m$, where all three add: $I=I_A\,\text{sinc}^2\beta$. The 'second' principal maximum (the first beside the central one, $\sin\theta=\lambda/d$) has $\beta=\pi S/d$, so
$$\frac{I}{I_A}=\left[\frac{\sin(\pi S/d)}{\pi S/d}\right]^2.$$
(Counting A as the first; the next one out gives $\text{sinc}^2(2S/d)$.)""",
answers=[r"$I\propto\sin^2(3\delta/2)/\sin^2(\delta/2)$; zeros at $\delta=2\pi/3,4\pi/3$ (mod $2\pi$)",r"$\delta=\pi$: $I/I_A=1/9$ (times envelope)",r"Next principal max: $I/I_A=\text{sinc}^2(S/d)=[\sin(\pi S/d)/(\pi S/d)]^2$"]),
dict(n=7,title='f–lens–f self-reproducing Gaussian; resonator modes',topic='6211',statement=r"""A single lens of focal length $f$ (infinite aperture) with input and output planes a distance $f$ on either side.

![2f system](img:a18p7)

a) Input: coherent Gaussian $U_0=\exp[-(x^2+y^2)/W_0^2]$. Using thin-lens and Fresnel approximations, write $U_1(x,y)$ at the output and its width $W_1$ in terms of $\lambda$, $f$, $W_0$. (3)
b) Find $W_0$ such that the output distribution equals the input. (2)
c) The beam width $W$ at the lens, with (b) satisfied. (2)
d) The system is placed between two planar mirrors to form a resonator. Write the resonant frequencies, with (b) satisfied. (3)""",
solution=r"""**a)** Front focal plane to back focal plane is an exact Fourier transform:
$$U_1(x,y)=\frac{1}{i\lambda f}\iint U_0(x',y')e^{-i\frac{2\pi}{\lambda f}(xx'+yy')}dx'dy'=\frac{\pi W_0^2}{i\lambda f}\exp\!\left[-\frac{x^2+y^2}{W_1^2}\right],\quad W_1=\frac{\lambda f}{\pi W_0}.$$
(Same propagation phase $e^{i2kf}$ omitted.)

**b)** $W_1=W_0$ gives $W_0=\sqrt{\lambda f/\pi}$. The amplitude prefactor is then $\pi W_0^2/\lambda f=1$, so the field reproduces exactly up to the phase $1/i$.

**c)** The input plane is a waist (flat phase). The Rayleigh range $z_0=\pi W_0^2/\lambda=f$, so at the lens ($z=f$):
$$W=W_0\sqrt{1+(f/z_0)^2}=\sqrt2\,W_0=\sqrt{\frac{2\lambda f}{\pi}}.$$
**d)** Plane mirrors at the two focal planes give a round trip of 2 passes (cavity length $2f$, optical round trip $4f$). Each pass is an FT with Gouy phase $(m+n+1)\frac{\pi}{2}$ for Hermite–Gaussian $\text{TEM}_{mn}$ (the fundamental gets the $1/i=e^{-i\pi/2}$ above). Resonance: $2k(2f)-2(m+n+1)\frac{\pi}{2}=2\pi q$ (mirror phases add a constant), so
$$\nu_{qmn}=\frac{c}{4f}\left[q+\frac{m+n+1}{2}\right].$$
FSR $=c/4f$; transverse modes are spaced by half the FSR, so the mode spectrum is degenerate like a confocal resonator (which this is equivalent to).""",
answers=[r"$U_1=\frac{\pi W_0^2}{i\lambda f}e^{-r^2/W_1^2}$, $W_1=\lambda f/\pi W_0$ (Fourier transform)",r"Self-reproducing: $W_0=\sqrt{\lambda f/\pi}$",r"At the lens: $z_0=f$, $W=\sqrt2W_0=\sqrt{2\lambda f/\pi}$",r"$\nu=\frac{c}{4f}[q+(m+n+1)/2]$ (confocal-like)"]),
dict(n=8,title='Reststrahlen band of AlSb',topic='5312',statement=r"""Figure 1 is the measured infrared reflectivity of AlSb. Use it to estimate:

![AlSb IR reflectivity](img:a18p8)

a) Wavelengths of the TO and LO phonons near zone center. (1)
b) $\varepsilon_{st}$ and $\varepsilon_\infty$. State assumptions. (2)
c) Are (a) and (b) consistent with the Lyddane–Sachs–Teller relation? (1)
d) The TO phonon lifetime is 1.1 ps. Is that consistent with the data? (Introduce a damping $\gamma$.) (2)
e) Absorption coefficient at 31 µm. (2)
f) Sketch the transmission of a 5-bounce AlSb mirror (near normal incidence) from 16 to 40 µm. (2)

![Multi-bounce mirror](img:a18p8b)""",
solution=r"""**a)** The Reststrahlen band (high $R$) lies between $\omega_\text{TO}$ and $\omega_\text{LO}$, where $\varepsilon<0$. The long-wavelength edge (R drops past about 31.3 µm) gives $\lambda_\text{TO}\approx31.3$ µm (319 cm⁻¹). The sharp short-wavelength edge gives $\lambda_\text{LO}\approx29.4$ µm (340 cm⁻¹). The reflectivity minimum at about 29.1 µm sits just beyond LO, where $\varepsilon\approx1$.

**b)** Assume a single lossless Lorentz oscillator, $\varepsilon(\omega)=\varepsilon_\infty+(\varepsilon_{st}-\varepsilon_\infty)\frac{\omega_\text{TO}^2}{\omega_\text{TO}^2-\omega^2}$, and $R=\left(\frac{n-1}{n+1}\right)^2$.
- Short-wavelength plateau ($R\approx25.5\%$ at 16 µm): $n=\frac{1+\sqrt R}{1-\sqrt R}=3.04$, so $\varepsilon_\infty\approx9.2$.
- Long wavelength ($R\approx33\%$ at 40 µm): $\varepsilon(40\,\mu\text{m})\approx13.7$. Correcting for the oscillator (at 40 µm, $\omega_\text{TO}^2/(\omega_\text{TO}^2-\omega^2)=2.58$) gives $\varepsilon_{st}\approx9.2+(13.7-9.2)/2.58\approx11.0$.

(Literature: $\varepsilon_\infty\approx10.2$, $\varepsilon_{st}\approx12$. The 16 µm point is still pulled down by the oscillator.)

**c)** LST: $\frac{\varepsilon_{st}}{\varepsilon_\infty}=\left(\frac{\omega_\text{LO}}{\omega_\text{TO}}\right)^2=\left(\frac{31.3}{29.4}\right)^2=1.13$. From (b), $11.0/9.2=1.19$, consistent within the reading accuracy (about 5%).

**d)** With damping, $\varepsilon=\varepsilon_\infty+\frac{(\varepsilon_{st}-\varepsilon_\infty)\omega_\text{TO}^2}{\omega_\text{TO}^2-\omega^2-i\gamma\omega}$, and the band's peak $R$ falls below 100%. Modeling gives $R_{\max}$: 98% for $\gamma=0.5$ cm⁻¹, 91% for 2 cm⁻¹, 80% for 4.8 cm⁻¹. The observed about 92% needs $\gamma\approx2$ cm⁻¹. A 1.1 ps lifetime gives $\gamma=1/(2\pi c\tau)\approx4.8$ cm⁻¹ if $\tau$ is the energy (amplitude-squared) decay, or about 2.4 cm⁻¹ if the damping is the amplitude rate $1/2\tau$ (which predicts about 90%). So it's consistent to within this factor-of-2 convention and sample-surface effects: the right order of magnitude, ps-scale phonon lifetime.

**e)** At 31 µm (inside the band, close to TO), with $\gamma\approx2.4$ cm⁻¹: $\varepsilon\approx-46+21i$, so $\tilde n\approx1.5+6.9i$ and
$$\alpha=\frac{4\pi\kappa}{\lambda}\approx2.8\times10^4\ \text{cm}^{-1}$$
(2.5×10⁴ with $\gamma=4.8$). Penetration depth about 0.4 µm: the light barely enters, which is why it reflects.

**f)** $T_5(\lambda)=R(\lambda)^5$: a band-pass about 29.4–31.3 µm with peak $0.92^5\approx66\%$, sharper edges than $R$. Elsewhere it's tiny: $0.25^5\approx0.1\%$ at 16–28 µm, and at most $0.33^5\approx0.4\%$ at 40 µm. Near zero at the 29.1 µm reflectance minimum. This is a classic far-IR Reststrahlen filter.""",
answers=[r"$\lambda_\text{TO}\approx31.3$ µm, $\lambda_\text{LO}\approx29.4$ µm (band edges)",r"$\varepsilon_\infty\approx9.2$ (from R≈25% at 16 µm), $\varepsilon_{st}\approx11$",r"LST: $(\omega_L/\omega_T)^2=1.13$ vs 1.19: consistent",r"$R_{\max}\approx92\%$ ↔ $\gamma\approx2$ cm⁻¹; same order as the 1.1 ps lifetime",r"$\alpha(31\,\mu\text{m})\sim2.5$–$2.8\times10^4$ cm⁻¹",r"5 bounces: $R^5$, band-pass 29.4–31.3 µm, peak about 66%"]),
]
