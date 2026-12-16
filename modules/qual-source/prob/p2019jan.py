EXAM=('2019-01','January 2019')
P=[
dict(n=1,title='Biaxial plate with a lossy axis: waveplate vs polarizer',topic='6111',statement=r"""A linearly polarized wave ($\lambda_0=1$ µm), $\mathbf E=(\hat x+\sqrt3\hat y)e^{-jk_0z}$, is normally incident on a non-magnetic anisotropic plate (normal $\hat z$). The principal permittivities are $\varepsilon_a=4$, $\varepsilon_b=4.08$, $\varepsilon_c=3.94-j0.2$ (axes a, b, c).

![Plate](img:c19p1)

**Part I.** a) Orient a, b, c relative to x, y, z so the transmitted wave is **lossless circular** (at the right thickness) (2). b) The field in the plate (2). c) The smallest thickness for right-hand circular (relative to $z$) (1).

**Part II.** a) Orient the axes so that, for any normally incident polarization, the output is *practically* linear (thick plate) (2). b) The field in the plate (2). c) The minimum thickness for a 1000:1 degree of polarization (1).""",
solution=r"""$n_a=2$, $n_b=\sqrt{4.08}=2.0199$, $\tilde n_c=\sqrt{3.94-j0.2}=1.9856-j0.0504$. $k_0=2\pi$ µm⁻¹. $|\mathbf E|=2$ along $60°$ from $\hat x$.

**I a)** Lossless means no field along c, so **$\hat c\parallel\hat z$** (propagation). Circular output from linear input needs equal projections on a and b: put a and b at **±45° to the input field**, e.g. $\hat a$ at 15° and $\hat b$ at 105° from $\hat x$ (so $\hat a\times\hat b=\hat z$).

**I b)**
$$\mathbf E=\sqrt2\left[\hat a\,e^{-jk_0n_az}+\hat b\,e^{-jk_0n_bz}\right],\quad\hat a=(\cos15°,\sin15°,0),\ \hat b=(-\sin15°,\cos15°,0).$$
At $z=0$, $\sqrt2(\hat a+\hat b)=\hat x+\sqrt3\hat y$ ✓.

**I c)** Retardance $\Gamma=k_0(n_b-n_a)d$. With $\Gamma=\pi/2$ the output is $\propto\hat a-j\hat b$, i.e. $\text{Re}[(\hat a-j\hat b)e^{j\omega t}]=\hat a\cos\omega t+\hat b\sin\omega t$. That rotates $\hat a\to\hat b$, right-handed about $+\hat z$:
$$d_{\min}=\frac{\lambda}{4(n_b-n_a)}=\frac{1\ \mu\text{m}}{4(0.0199)}=12.6\ \mu\text{m}.$$
(With a and b swapped you need $3\pi/2$: 37.7 µm. Handedness conventions differ between engineering and optics texts, so state yours.)

**II a)** Use the **dichroism**: put the lossy axis **c in the plate plane** (say $\hat c\parallel\hat x$), one lossless axis in-plane (say $\hat a\parallel\hat y$), and the other ($\hat b$) along $\hat z$. The c-component decays and the output is linear along $\hat a$ for any input. Any in-plane rotation of the (a, c) pair works; the output then lies along $\hat a$. (b and a are interchangeable in-plane.)

**II b)** With $\hat c=\hat x$, $\hat a=\hat y$:
$$\mathbf E=\hat x\,e^{-jk_0(1.9856-j0.0504)z}+\sqrt3\,\hat y\,e^{-j2k_0z}=\hat x\,e^{-0.316z}e^{-j12.48z}+\sqrt3\hat y\,e^{-j12.57z}\quad(z\text{ in µm}).$$
**II c)** The power ratio grows as $e^{2k_0\kappa_cd}$, with $2k_0\kappa_c=0.633$ µm⁻¹. For equal input components (worst-case generic input):
$$d=\frac{\ln1000}{2k_0\kappa_c}=10.9\ \mu\text{m}.$$
For this specific input, with $\hat c=\hat x$ (power 1 vs 3 already 3:1): 9.2 µm; with $\hat c=\hat y$: 12.7 µm.""",
answers=[r"Circular & lossless: $\hat c\parallel\hat z$; a, b at ±45° to E (15°, 105°)",r"$\mathbf E=\sqrt2[\hat ae^{-j2k_0z}+\hat be^{-j2.0199k_0z}]$",r"QWP: $d=\lambda/4\Delta n=12.6$ µm",r"Polarizer: c in plane (lossy, absorbed), output along a",r"$\kappa_c=0.0504$; 1000:1 → $d=\ln1000/(2k_0\kappa_c)\approx10.9$ µm"]),
dict(n=2,title='Interference lithography and standing-wave ripples',topic='6115',statement=r"""Interference lithography: two beams at angle θ expose a photoresist layer on a substrate; the high-intensity regions are removed on development.

![Process](img:c19p2a)

a) $n_p=1.3$, $n_s=1.4$, $\lambda_0=400$ nm. Find θ for a pitch $d=1$ µm. (2)
b) With a resist of $n_p=1.35$, find the pitch. (2)
c) Explain the interference that makes the vertical-wall 'ripples'. (2)
d) Find the ripple period $L$ ($n_p=1.3$). (2)
e) At the resist–substrate interface the structure has either a narrow base (Case I) or a wide base (Case II). Which is possible, and why? (2)

![Base cases](img:c19p2c)""",
solution=r"""**a)** The fringe period is set by the tangential wavevector difference $2k_0\sin\theta_0$, which is conserved across interfaces:
$$d=\frac{\lambda_0}{2\sin\theta_0}\;\Rightarrow\;\sin\theta_0=\frac{0.4}{2(1)}=0.2,\ \theta_0=11.5°$$
from the normal in air (78.5° from the surface as drawn). The beams are 23.1° apart.

**b)** Pitch is **unchanged, 1 µm.** Inside the resist $\lambda$ shrinks by $n_p$ but $\sin\theta$ shrinks by the same factor (Snell), so the tangential period is independent of $n_p$.

**c)** Part of each beam reflects at the resist–substrate interface (and at the resist–air surface). The downgoing and upgoing waves form a **standing wave along $z$**, giving intensity maxima and minima stacked vertically. Those modulate the development depth, so the walls are rippled.

**d)** In the resist, $\sin\theta_p=0.2/1.3$, $\cos\theta_p=0.988$:
$$L=\frac{\lambda_0}{2n_p\cos\theta_p}=\frac{400}{2(1.3)(0.988)}=156\ \text{nm}.$$
**e)** **Case II (wide base).** At the resist ($n=1.3$) → substrate ($n=1.4$) interface the reflection is from low to high index ($r=-0.037$, a $\pi$ phase), so the standing wave has a **node (intensity minimum) at the interface**. Less exposure there means less resist is removed, so the remaining lines flare out at the bottom. The effect is weak ($|r|^2\approx0.14\%$), but the sign makes Case II the consistent one.""",
answers=[r"$d=\lambda_0/2\sin\theta_0$ → $\theta_0=11.5°$ (beams 23° apart)",r"Pitch independent of $n_p$: still 1 µm",r"Ripples: vertical standing wave from interface reflections",r"$L=\lambda_0/(2n_p\cos\theta_p)\approx156$ nm",r"Case II: π-shift (1.3→1.4) gives a node at the base → wide foot"]),
dict(n=3,title='Lens–f–lens: an exact Fourier transformer',topic='6211',statement=r"""Two identical thin lenses ($f=20$ cm) are spaced $f$ apart; P1 is at lens 1, P2 at lens 2, P3 a distance $f$ beyond.

![Setup](img:c19p3)

a) For plane-wave illumination, draw the equivalent linear system and find the output field $b(x)$ at P2 for input $a(x)$ against the first lens. (5)
b) For $a(x)=\frac12[1+\cos(2\pi\omega x)]$ against the first lens, find the field and intensity at P2 and P3. Using paraxial rays, find the transfer matrix P1→P2. (5)""",
solution=r"""**a)** Lens 1 → free space $f$ → lens 2. Free-space propagation $f$ after lens 1 gives a scaled FT times the quadratic phase $e^{j\pi x^2/\lambda f}$, and lens 2 cancels exactly that phase. So the system is an **exact Fourier transformer**:
$$b(x)=\frac{e^{jkf}}{\sqrt{j\lambda f}}\,A\!\left(\frac{x}{\lambda f}\right),\qquad A(\nu)=\int a(x')e^{-j2\pi\nu x'}dx'$$
(1-D; in 2-D the prefactor is $1/j\lambda f$).

**b)** Taking $a$ as the amplitude transmittance (the exam calls it an 'intensity transparency', but it's written as an amplitude):
$$A(\nu)=\tfrac12\delta(\nu)+\tfrac14\delta(\nu-\omega)+\tfrac14\delta(\nu+\omega).$$
At **P2** there are three bright points, at $x=0$ and $x=\pm\lambda f\omega$, with amplitudes $\frac12:\frac14:\frac14$, i.e. **intensities 4:1:1**.

Ray matrix P1→P2:
$$M=\begin{bmatrix}1&0\\-\frac1f&1\end{bmatrix}\begin{bmatrix}1&f\\0&1\end{bmatrix}\begin{bmatrix}1&0\\-\frac1f&1\end{bmatrix}=\begin{bmatrix}0&f\\-\frac1f&0\end{bmatrix}$$
($A=D=0$ is the signature of an FT system). P1→P3: $\begin{bmatrix}1&f\\0&1\end{bmatrix}M=\begin{bmatrix}-1&f\\-\frac1f&0\end{bmatrix}$. By the Collins integral this is Fresnel propagation over $-f$ (with inversion). Each harmonic picks up a Talbot phase $\phi=\pi\lambda f\omega^2$:
$$U_3(x)=e^{j\pi x^2/\lambda f}\left[\tfrac12+\tfrac12e^{j\phi}\cos(2\pi\omega x)\right],$$
$$I_3(x)=\tfrac14\left[1+2\cos\phi\cos(2\pi\omega x)+\cos^2(2\pi\omega x)\right].$$
The grating image reappears with full contrast when $\phi=2\pi m$ (Talbot), is contrast-reversed for $\phi=\pi(2m+1)$, and shows only the frequency-doubled term when $\phi=\pi/2$.""",
answers=[r"Lens–f–lens = exact FT: $b(x)\propto A(x/\lambda f)$",r"P2: three spots at $0,\pm\lambda f\omega$, intensity 4:1:1",r"$M_{12}=\begin{bmatrix}0&f\\-1/f&0\end{bmatrix}$",r"P3: Fresnel by −f; $I_3=\frac14[1+2\cos(\pi\lambda f\omega^2)\cos2\pi\omega x+\cos^22\pi\omega x]$"]),
dict(n=4,title='Reading a band structure (direct gap, excitons, free carriers)',topic='5312',statement=r"""Figure 1 is the band structure of a real semiconductor ($E_V=0$).

![Band structure](img:c19p4)

a) Direct or indirect gap? (1)
b) Sketch two different allowed valence→conduction transitions that don't involve a phonon. (1)
c) An example of phonon-assisted free-electron absorption. (1)
d) Sketch the absorption spectrum from 2 to 4 eV (parabolic bands). (2)
e) With exciton binding energy 16 meV, what exciton feature do you expect at low T? (1)
f) There's a Reststrahlen band at 7–9 µm. Deduce and sketch the photocurrent spectrum there. (1)
g) With acceptor doping (free holes), indicate on Fig. 1 a 0.5 eV hole free-carrier absorption. (1)
h) Do free carriers increase or decrease $n$ at this photon energy? Why? (2)""",
solution=r"""**a) Direct.** The VB maximum and the CB minimum (about 3.4 eV) are both at $k=0$. (It looks like wurtzite GaN.)

**b)** Vertical ($\Delta k\approx0$) transitions: (1) top VB → lowest CB at $k=0$ (about 3.4 eV); (2) a lower VB (split-off/crystal-field band, about −1.5 eV at Γ) → CB at Γ (about 4.9 eV), or top VB → second CB at Γ (about 3.75 eV). Any vertical arrow between bands at the same $k$ works.

**c)** Intraband (free-carrier) absorption: an electron near the CB minimum absorbs a photon and moves to a higher-energy state at a **different $k$ in the same band**. A phonon (absorbed or emitted) supplies the momentum. Also an indirect interband transition from Γ to the side CB valley (about 3.9 eV at the zone boundary) plus a phonon.

**d)** $\alpha\approx0$ for $E<E_g\approx3.4$ eV (transparent from 2 to 3.4 eV). Above $E_g$, a direct allowed edge $\alpha\propto\sqrt{E-E_g}$ (3-D parabolic JDOS), then a second $\sqrt{\ }$ onset at about 3.75 eV (second band at Γ). Weak indirect tails add near 3.9 eV. With excitons the edge is enhanced (Sommerfeld factor), so it rises more step-like.

**e)** At low T ($kT\ll16$ meV, i.e. $T\lesssim100$ K), a **sharp exciton absorption peak about 16 meV below $E_g$** (plus weaker $n=2,3,\ldots$ lines merging into the continuum). At room temperature ($kT=26$ meV) it's broadened and thermally dissociated.

**f)** 7–9 µm is 0.14–0.18 eV, far below $E_g$. Phonon (Reststrahlen) absorption creates **no free carriers**, so the interband photocurrent is **zero** throughout. Any small extrinsic or free-carrier response shows a **dip** in 7–9 µm, since the light is reflected or absorbed by the lattice and only heats it.

**g)** **Intervalence-band absorption:** at small $k$ near Γ, where the light-hole or split-off band lies 0.5 eV below the (hole-occupied) heavy-hole band, draw a vertical arrow from the lower VB up into an **empty state of the top VB**. The electron fills the hole and the hole moves down to the deeper band. It's direct, so no phonon is needed.

**h)** **Decrease** (the usual answer). The free-carrier plasma (Drude) term adds $\Delta\varepsilon=-\frac{Ne^2}{\varepsilon_0m^*\omega^2}<0$ for $\omega\gg\omega_p$, so $\Delta n\approx-\frac{Ne^2}{2n\varepsilon_0m^*\omega^2}$. Band filling also bleaches the interband edge, which by Kramers–Kronig lowers $n$ below the gap. (Caveat: right at a strong intervalence resonance, KK gives a dispersive $\Delta n$ — positive below the peak, negative above.)""",
answers=[r"Direct gap ≈ 3.4 eV at Γ",r"Vertical interband arrows at the same k (no phonon)",r"Intraband free-carrier absorption needs a phonon for Δk",r"α = 0 below Eg; $\sqrt{E-E_g}$ edges at ≈3.4 and ≈3.75 eV",r"Sharp exciton peak 16 meV below Eg at low T",r"7–9 µm ≪ Eg: no photocurrent (dip at most)",r"Intervalence-band (lh/so → hh) vertical transition",r"Free carriers lower n (Drude $-\omega_p^2/\omega^2$)"]),
dict(n=5,title='Symmetric slab: reconstruct the mode from the cladding field',topic='6111',statement=r"""A film ($n_f=2.6$, $d=0.25$ µm) sits between two identical lossless semi-infinite dielectrics. In the upper region ($x\ge d/2$):
$$\mathbf E_1=\sqrt2\,e^{\pi/4}e^{-k_0x}e^{-j2.4k_0z}\,\hat y,\qquad\lambda_0=1\ \mu\text{m}.$$

![Structure](img:c19p5)

a) The field in the film (5). b) The field in the lower region (4). c) Sketch $E(x)$ (1).""",
solution=r"""**Mode parameters.** $\beta=2.4k_0$, $\gamma=k_0$, so the cladding index is $n^2=2.4^2-1=4.76$, $n=2.18$. In the film, $\kappa=k_0\sqrt{2.6^2-2.4^2}=k_0$. With $k_0=2\pi$ µm⁻¹: $\kappa d/2=\pi/4$.

**Which mode?** Even TE: $\tan(\kappa d/2)=\gamma/\kappa$ gives $\tan(\pi/4)=1$ ✓. So it's the **fundamental even TE₀** mode.

**a)** $E_y=A\cos(\kappa x)e^{-j2.4k_0z}$. At $x=d/2$: $A\cos\frac\pi4=\sqrt2e^{\pi/4}e^{-k_0d/2}=\sqrt2e^{\pi/4}e^{-\pi/4}=\sqrt2$, so $A=2$:
$$\mathbf E_f=2\cos(k_0x)\,e^{-j2.4k_0z}\,\hat y,\quad|x|\le d/2.$$
Slope check: $-2k_0\sin\frac\pi4=-\sqrt2k_0$, which equals $\frac{d}{dx}(\sqrt2e^{\pi/4}e^{-k_0x})\big|_{d/2}=-\sqrt2k_0$ ✓. (The odd-looking $e^{\pi/4}$ prefactor just cancels $e^{-k_0d/2}$.)

**b)** By symmetry (even mode):
$$\mathbf E_3=\sqrt2\,e^{\pi/4}e^{+k_0x}e^{-j2.4k_0z}\,\hat y,\quad x\le-d/2.$$
**c)** A cosine arch, peak 2 at $x=0$, value $\sqrt2$ at $\pm d/2$, continuous with continuous slope, then exponential tails with $1/e$ length $1/k_0=0.16$ µm on both sides.""",
answers=[r"$\beta=2.4k_0$, $\gamma=\kappa=k_0$; cladding $n=2.18$; even TE₀",r"Film: $E_y=2\cos(k_0x)e^{-j2.4k_0z}$",r"Lower: $E_y=\sqrt2e^{\pi/4}e^{k_0x}e^{-j2.4k_0z}$",r"Sketch: cosine arch (2 → √2 at edges), exp tails (0.16 µm)"]),
dict(n=6,title='Gaussian at a lens; tilt; partially coherent field',topic='6211',statement=r"""A Gaussian beam $U_0=A\exp[-(x_0^2+y_0^2)/w_0^2]$ is incident on a thin lens (focal length $f$, infinite aperture); $(x_1,y_1)$ is the focal plane.

a) Derive $U_1(x_1,y_1)$. (3)
b) The relation between $w_0$ and $w_1$. (2)
c) The beam is tilted by a small angle α toward $-x_0$. Derive $U_1$. (3)
d) A partially coherent field has mutual intensity $G(x_1,x_2)=I_0\exp\left(-\frac{x_1^2+x_2^2}{w_0^2}\right)\exp\left[-\frac{(x_1-x_2)^2}{\rho_c^2}\right]$. Prove its intensity along $x$ has the same shape as $U_0$. (2)""",
solution=r"""**a)** Lens phase $e^{-j\pi r_0^2/\lambda f}$, then Fresnel propagation over $f$. The input quadratic phase cancels, leaving an FT with a residual output phase:
$$U_1=\frac{e^{jkf}}{j\lambda f}e^{j\pi(x_1^2+y_1^2)/\lambda f}\,\mathcal F\{U_0\}\Big|_{\nu=r_1/\lambda f}.$$
With $\mathcal F\{e^{-\pi(x/b)^2}\}=be^{-\pi b^2\nu^2}$ and $b=\sqrt\pi w_0$:
$$U_1=\frac{A\pi w_0^2}{j\lambda f}e^{jkf}e^{j\pi(x_1^2+y_1^2)/\lambda f}\exp\!\left[-\frac{x_1^2+y_1^2}{w_1^2}\right].$$
**b)** $w_1=\frac{\lambda f}{\pi w_0}$, i.e. $w_0w_1=\lambda f/\pi$. A bigger input gives a smaller focus.

**c)** The tilt adds a linear phase $e^{-jk\alpha x_0}$ (direction cosine $-\alpha$ in the $e^{jkz}$ convention). The FT shift theorem then moves the spot to $x_1=-f\alpha$:
$$U_1=\frac{A\pi w_0^2}{j\lambda f}e^{jkf}e^{j\pi(x_1^2+y_1^2)/\lambda f}\exp\!\left[-\frac{(x_1+f\alpha)^2+y_1^2}{w_1^2}\right].$$
Same size and same residual phase; it's just translated (the lens maps angle to position).

**d)** Intensity is the mutual intensity on the diagonal: $I(x)=G(x,x)=I_0e^{-2x^2/w_0^2}$, since the coherence factor is 1 at $x_1=x_2$. And $|U_0|^2=A^2e^{-2x^2/w_0^2}$: same shape ✓. (The coherence length $\rho_c$ changes how the beam *propagates* and focuses — partially coherent beams focus to a larger spot — but not its intensity profile in this plane.)""",
answers=[r"$U_1\propto e^{j\pi r_1^2/\lambda f}e^{-r_1^2/w_1^2}$ (FT with residual phase)",r"$w_1=\lambda f/\pi w_0$",r"Tilt → spot shifted to $x_1=-f\alpha$",r"$I(x)=G(x,x)=I_0e^{-2x^2/w_0^2}$, same as $|U_0|^2$"]),
dict(n=7,title='Phase-contrast imaging with a partially transmitting phase dot',topic='6211',statement=r"""A 4f system images a phase-only object $A=e^{i\varphi(x,y)}$. At the Fourier plane a small stop with transmittance $ae^{i\alpha}$ ($0<a<1$) filters the undiffracted light.

![4f with phase stop](img:c19p7)

a) For small phase ($e^{i\varphi}\approx1+i\varphi$), find the image intensity in $(x',y')$ in terms of $\varphi$. (4)
b) What $a$ and $\alpha$ make the intensity linear in $\varphi$? (4)
c) How can the contrast be improved? (2)""",
solution=r"""**a)** Take $\varphi$ relative to its mean (zero-mean), so the DC (undiffracted) part is the '1' and the diffracted light is $i\varphi$. The dot multiplies only the DC term:
$$U'(x',y')=ae^{i\alpha}+i\varphi(-x',-y')$$
(4f imaging, magnification −1).
$$I=|ae^{i\alpha}+i\varphi|^2=a^2+2a\varphi\sin\alpha+\varphi^2.$$
**b)** For the largest linear term, $\sin\alpha=\pm1$: **$\alpha=\pm\pi/2$** (a quarter-wave phase dot, Zernike). Then
$$I\approx a^2\pm2a\varphi$$
(positive/negative phase contrast). Linearity also requires the quadratic term to be negligible: $\varphi^2\ll2a|\varphi|$, i.e. **$a\gg|\varphi|$**. (Without the phase shift, $\alpha=0$, the result is $a^2+\varphi^2$: quadratic and nearly invisible — the reason plain brightfield can't see phase objects.)

**c)** Contrast $\frac{\Delta I}{I}=\frac{2\varphi}{a}$, so **reduce $a$** (an absorbing phase dot attenuates the bright background) while keeping $a\gg|\varphi|$ for linearity. The trade-off is less light (lower SNR). Also make the dot just large enough to block only the DC, so the low frequencies of $\varphi$ aren't filtered (avoid halo artifacts).""",
answers=[r"$U'=ae^{i\alpha}+i\varphi$ → $I=a^2+2a\varphi\sin\alpha+\varphi^2$",r"Linear: $\alpha=\pm\pi/2$, with $a\gg|\varphi|$ → $I\approx a^2\pm2a\varphi$",r"Contrast $2\varphi/a$: lower a (absorbing dot), trade vs light"]),
dict(n=8,title='Metal mirror at 10 µm: reflectivity and heating',topic='5312',statement=r"""a) Show that at low frequency a non-magnetic conductor has $\tilde\varepsilon_r=\varepsilon_r+i\frac{\sigma_0}{\varepsilon_0\omega}$. (3)
b) Estimate the reflectivity of a metal mirror at 10 µm with $\sigma_0=3\times10^7$ S/m and $\tau=1$ fs. (The exam prints the units as Ω⁻¹m; they should be Ω⁻¹m⁻¹.) (2)
c) The dissipated power for a 50 µm thick mirror with 1 kW incident. (2)
d) How does the dissipation affect performance? (1)
e) Sketch the transmission spectrum. (2)""",
solution=r"""**a)** $\nabla\times\mathbf H=\mathbf J+\partial_t\mathbf D=\sigma_0\mathbf E-i\omega\varepsilon_0\varepsilon_r\mathbf E=-i\omega\varepsilon_0\left(\varepsilon_r+\frac{i\sigma_0}{\varepsilon_0\omega}\right)\mathbf E$ (with $e^{-i\omega t}$). This holds for $\omega\tau\ll1$, where the current follows the field in phase.

**b)** $\omega=1.88\times10^{14}$ s⁻¹, $\omega\tau=0.19$ (low-frequency OK). $\frac{\sigma_0}{\varepsilon_0\omega}=1.8\times10^4\gg\varepsilon_r$, so $n\approx\kappa\approx\sqrt{\frac{\sigma_0}{2\varepsilon_0\omega}}=95$ and
$$R\approx1-\frac2n=0.979\ (\approx98\%).$$
(The full Drude model gives 0.981.)

**c)** Skin depth $\delta=\frac{\lambda}{2\pi\kappa}=17$ nm $\ll50$ µm, so $T\approx e^{-50\mu\text{m}/8\text{nm}}\approx0$. Everything not reflected is absorbed: $P_\text{abs}=(1-R)\cdot1\ \text{kW}\approx21$ W, deposited in the top ~20 nm.

**d)** About 21 W of heating causes **thermal distortion** (bulging, i.e. thermal lensing of the reflected beam), possible coating or surface damage, and lower $\sigma$ at higher T, which lowers R further (runaway). High-power CO₂ optics need water cooling and high-conductivity substrates (Cu, Mo).

**e)** $T\approx0$ from DC up to the plasma frequency. $\omega_p=\sqrt{\sigma_0/\varepsilon_0\tau}=5.8\times10^{16}$ s⁻¹ ($\lambda_p\approx32$ nm). Above $\omega_p$ (Drude) the metal becomes transparent and $T$ rises toward 1 (real metals have interband absorption first). Sketch: flat zero across IR, visible and UV; a step up near $\lambda_p$ in the XUV.""",
answers=[r"$\nabla\times H=(\sigma_0-i\omega\varepsilon_0\varepsilon_r)E$ → $\tilde\varepsilon=\varepsilon_r+i\sigma_0/\varepsilon_0\omega$",r"$\sigma_0/\varepsilon_0\omega=1.8\times10^4$, $n\approx\kappa\approx95$, $R\approx0.98$",r"$\delta\approx17$ nm; absorbed ≈ 21 W (T ≈ 0)",r"Heating → distortion, damage, R drops; needs cooling",r"T ≈ 0 below $\omega_p$ (λp ≈ 32 nm), transparent above"]),
]
