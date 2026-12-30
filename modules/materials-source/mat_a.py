begin('index-materials', 'Index & Optical Materials', '💎', '#7c5cff', '1.0.3',
      "Refractive index and optical materials for candidacy: the complex index, Lorentz and Drude models, local fields, Kramers–Kronig, "
      "dispersion formulas, absorption edges, phonons, semiconductors, anisotropy and stress, nonlinear index, glass science and fictive "
      "temperature, dn/dT, index measurement methods, and absolute index and thickness metrology at 1550 nm. Includes every index/materials "
      "question from the CREOL qual module (tagged 'qual').")

# =====================================================================
U('cplx', 'The complex index & optical constants', '🔢', "ñ = n + iκ, ε₁ and ε₂, absorption coefficient, reflectance, phase and group index.")
L('cplx-1', 'Optical constants and how they connect', 7, r"""
# One complex number per frequency
For a plane wave $E\propto e^{i(kz-\omega t)}$ in a linear, isotropic, nonmagnetic medium, the medium is fully described at each frequency by a **complex relative permittivity**
$$\tilde\varepsilon_r(\omega)=\varepsilon_1+i\varepsilon_2=1+\chi(\omega)$$
or, equivalently, a **complex index** $\tilde n=n+i\kappa$ with $\tilde n^2=\tilde\varepsilon_r$:
$$\varepsilon_1=n^2-\kappa^2,\qquad \varepsilon_2=2n\kappa .$$
(With the $e^{+i\omega t}$ convention some texts write $n-i\kappa$; the physics is the same: absorption makes the wave decay.)

## What each part does
- $n$ sets the **phase velocity** $v_p=c/n$ and the wavelength inside, $\lambda_0/n$.
- $\kappa$ (extinction coefficient) sets decay: $E\propto e^{-\kappa\omega z/c}$, so intensity falls as $e^{-\alpha z}$ with
$$\alpha=\frac{2\kappa\omega}{c}=\frac{4\pi\kappa}{\lambda_0}.$$
- In a transparent window $\kappa\ll n$, so $\varepsilon_1\approx n^2$ and $\varepsilon_2\approx 2n\kappa$ is tiny but not zero.

## Scale check at 1550 nm
Telecom fiber loss of 0.2 dB/km means $\alpha\approx4.6\times10^{-5}\ \text{m}^{-1}$, so $\kappa=\alpha\lambda/4\pi\approx6\times10^{-12}$. Index $n\approx1.444$. So for **index metrology in fused silica, κ is irrelevant**; what matters is how well you know $n$ itself.

## Reflectance at normal incidence
$$R=\frac{(n-1)^2+\kappa^2}{(n+1)^2+\kappa^2}.$$
Fused silica: $R\approx3.3\%$ per uncoated face. Silicon ($n\approx3.48$): about 31%. Metals ($\kappa\gg n$): $R\to1$.

## Phase index vs group index
A single frequency's phase advances with $n$. A pulse envelope, or the **rate of change of phase with frequency**, travels with the **group index**
$$n_g=n+\omega\frac{dn}{d\omega}=n-\lambda\frac{dn}{d\lambda}.$$
For fused silica at 1550 nm: $n=1.44402$, $n_g=1.46260$. The difference (about 0.0186) is far larger than any accuracy you care about, so **always know which index an experiment returns.** A fixed-frequency phase measurement gives $n$; time of flight, white-light fringes, Fabry–Pérot fringe spacing or $d\varphi/d\nu$ give $n_g$.
""")
L('cplx-2', 'Interfaces: Fresnel, Brewster, TIR', 8, r"""
# The setup
Light hits a flat boundary between two materials.
- Material 1 (where the light comes from) has index $n_1$.
- Material 2 (where it goes) has index $n_2$.
- $\theta_i$ is the **angle of incidence**: the angle between the incoming ray and the **normal** (the line perpendicular to the surface).
- $\theta_t$ is the **angle of transmission**: the same kind of angle for the ray that goes into material 2.

**Snell's law** links the two angles:
$$n_1\sin\theta_i=n_2\sin\theta_t$$
Going into a higher index bends the ray toward the normal.

# Two polarizations
The reflection depends on which way the electric field points.
- **s-polarization:** the field is perpendicular to the plane of incidence (the plane containing the ray and the normal). Think "s = senkrecht = perpendicular".
- **p-polarization:** the field lies in the plane of incidence ("p = parallel").

# How much reflects: the Fresnel equations
These come from requiring the parts of the electric and magnetic fields along the surface to match on both sides.

$r_s$ and $r_p$ are **amplitude** reflection coefficients: reflected field ÷ incoming field.
$$r_s=\frac{n_1\cos\theta_i-n_2\cos\theta_t}{n_1\cos\theta_i+n_2\cos\theta_t}$$
$$r_p=\frac{n_2\cos\theta_i-n_1\cos\theta_t}{n_2\cos\theta_i+n_1\cos\theta_t}$$

The **reflectance** (fraction of power reflected) is the square: $R_s=|r_s|^2$, $R_p=|r_p|^2$.

:::tip Normal incidence (straight on, $\theta_i=0$)
Both polarizations give the same answer:
$$R=\left(\frac{n_1-n_2}{n_1+n_2}\right)^2$$
Glass in air ($n=1.5$): 4%. Fused silica at 1550 nm ($n=1.444$): 3.3%. Silicon ($n=3.48$): 31%.
:::

(Books disagree on the sign of $r_p$ because they draw the p field direction differently. The size $|r_p|$ is the same in every book.)

# Brewster angle: p-light doesn't reflect
At one angle, $r_p=0$: all p-polarized light goes through.
$$\tan\theta_B=\frac{n_2}{n_1}$$
- Air to glass ($n_2=1.5$): $\theta_B=56.3°$.
- Uses: Brewster windows on lasers (no reflection loss for p light), making polarized light by reflection.

# Critical angle: total internal reflection (TIR)
Only when going from **high to low** index ($n_1>n_2$). Past the critical angle $\theta_c$, nothing is transmitted:
$$\sin\theta_c=\frac{n_2}{n_1}$$
- Glass to air: $\theta_c=41.8°$.
- Uses: optical fiber, prisms, and the Abbe refractometer (it measures index by finding this edge).

# Power vs field
$t$ is the **amplitude** transmission coefficient (transmitted field ÷ incoming field). $T$ is the **transmittance** (fraction of power transmitted):
$$T=\frac{n_2\cos\theta_t}{n_1\cos\theta_i}\,|t|^2$$
The extra factor appears because power depends on the index and on how wide the beam is after bending. So $|t|$ can be bigger than 1, but power is always conserved: $R+T=1$.

# Why this matters for your sample
Your sample is a flat, uncoated slab, so each face reflects about 3.3%.
- Some light bounces twice inside (back face, then front face) and leaves along with the main beam.
- That weak extra beam interferes with the main one. The slab acts like a weak **Fabry–Pérot etalon** (two parallel reflectors).
- Result: the measured phase wobbles by up to about $R\approx0.033$ radians as the laser frequency changes. That's a few nanometers of optical path, an error you'll meet again in the metrology units.
""", key="When light hits a boundary, the Fresnel equations tell you how much reflects. Straight on, R = ((n₁ − n₂)/(n₁ + n₂))², about 3.3% per face for your silica sample. Two special angles: Brewster (p-light doesn't reflect) and critical (total internal reflection).")
NQ('cp-1', r"Silicon at 1550 nm has $n=3.48$ and negligible $\kappa$. What is its normal-incidence reflectance, in percent?", 100*((3.48-1)/(3.48+1))**2, '%',
   r"$R=\left(\frac{2.48}{4.48}\right)^2=0.306$, about 31% per face.", "R = ((n−1)/(n+1))².", tol=0.01)
NQ('cp-2', r"Fused silica at 1550 nm has $n=1.444$. What is the reflectance of one uncoated face, in percent?", 100*((1.444-1)/(1.444+1))**2, '%',
   r"$(0.444/2.444)^2=0.0330$, so 3.3%.", "Same formula, smaller n.", tol=0.01)
NQ('cp-3', r"Fiber loss of 0.2 dB/km at 1550 nm corresponds to what extinction coefficient $\kappa$? (Use $\alpha=$ dB/km ÷ 4.343 per km, and $\kappa=\alpha\lambda/4\pi$.) Give $\kappa$ in units of $10^{-12}$.",
   (0.2/4.343/1000)*1.55e-6/(4*pi)/1e-12, '×10⁻¹²',
   r"$\alpha=0.2/4.343=0.0461\ \text{km}^{-1}=4.61\times10^{-5}\ \text{m}^{-1}$. $\kappa=4.61\times10^{-5}\times1.55\times10^{-6}/(4\pi)=5.7\times10^{-12}$.",
   "Convert to m⁻¹ first.", tol=0.02)
NQ('cp-4', r"A material has $n=2.0$ and $\kappa=0.1$ at some wavelength. What is $\varepsilon_2$?", 2*2.0*0.1, '',
   r"$\varepsilon_2=2n\kappa=0.40$ (and $\varepsilon_1=n^2-\kappa^2=3.99$).", "ε₂ = 2nκ.", tol=0.01)
NQ('cp-5', r"What absorption coefficient, in cm⁻¹, does $\kappa=10^{-4}$ give at $\lambda=1.55\ \mu$m?", 4*pi*1e-4/1.55e-4, 'cm⁻¹',
   r"$\alpha=4\pi\kappa/\lambda=4\pi(10^{-4})/(1.55\times10^{-4}\ \text{cm})=8.1\ \text{cm}^{-1}$. Even $\kappa=10^{-4}$ is strongly absorbing over a centimeter.",
   "Keep λ in cm.", tol=0.01)
MC('cp-6', r"Your interferometer measures the phase of a fixed-frequency, locked laser through the sample. Which index does that phase depend on?",
   r"The phase index $n$ at that frequency, through $\varphi=2\pi\nu nL/c$",
   r"The group index $n_g$, through the envelope delay $\tau=n_gL/c$ of the light",
   r"The average of $n$ and $n_g$, weighted by the laser linewidth",
   r"The extinction coefficient, because absorption sets the phase",
   r"A single frequency only accumulates phase $kL=2\pi\nu nL/c$. The group index appears when you ask how phase **changes** with frequency, $d\varphi/d\nu=2\pi n_gL/c$, which is what scanning, time-of-flight and fringe-spacing measurements see.",
   "Phase vs. derivative of phase.", d=2)
NQ('cp-7', r"For fused silica at 1550 nm, $n=1.44402$ and $dn/d\lambda=-0.01198\ \mu\text{m}^{-1}$. What is the group index?", 1.44402+1.55*0.01198, '',
   r"$n_g=n-\lambda\,dn/d\lambda=1.44402+1.55(0.01198)=1.46259$.", "n_g = n − λ dn/dλ.", tol=0.0002)
MC('cp-8', r"Why can the amplitude transmission coefficient $t$ exceed 1 at a glass-to-air interface without violating energy conservation?",
   r"Power transmission also scales with $n_2\cos\theta_t/(n_1\cos\theta_i)$, which is below 1 here",
   r"The evanescent wave adds energy to the transmitted beam near the surface",
   r"Energy is conserved only on average over many optical cycles, not at each instant at the surface",
   r"The reflected wave has negative energy because its phase flips by $\pi$",
   r"Intensity is $\tfrac12 n\varepsilon_0c|E|^2$ and the beam cross-section changes with angle, so $T=\frac{n_2\cos\theta_t}{n_1\cos\theta_i}|t|^2$. With $R+T=1$ satisfied, $|t|>1$ is fine.",
   "Field amplitude is not power.")
MC('cp-9', r"A parallel, uncoated fused-silica slab sits in your interferometer at 1550 nm. Roughly how large is the cyclic phase error from the doubly reflected (etalon) beam?",
   r"Up to about $R\approx0.033$ rad, a few nm of optical path",
   r"Up to about $R^2\approx0.001$ rad, a few pm of optical path",
   r"Up to about $\sqrt R\approx0.18$ rad, tens of nm of optical path",
   r"Zero, because the ghost beam is incoherent with the main beam",
   r"The transmitted field is $t^2e^{i\varphi}(1+Re^{2i\varphi}+\dots)$, so the phase error is $\approx R\sin2\varphi$. With $R=0.033$: 0.033 rad, or $0.033\lambda/2\pi\approx8$ nm at 1550 nm. It averages out over one free spectral range of frequency scanning, or is removed with wedge or AR coatings.",
   "Amplitude of the ghost relative to the main beam is r·r.", d=3)
NQ('cp-10', r"An etalon ghost in an uncoated fused-silica slab ($R=0.033$ per face) causes a peak phase ripple of about 0.033 rad. What peak optical-path error (nm) is that at 1550 nm?", 0.033*1550/(2*pi), 'nm',
   r"$\delta\text{OPD}=\delta\varphi\,\lambda/2\pi=0.033\times1550/6.283=8.1$ nm. For a 10 mm sample that alone is an index error of $8\times10^{-7}$ if uncorrected.",
   "OPD = φλ/2π.", tol=0.02)
QI('q6111-117', 'q6111-118', 'q6111-124', 'q6111-131', 'q6111-138', 'q6111-144', 'q6111-166', 'q6115-13',
   'q6111-36', 'q6111-37', 'q6111-38', 'q6111-39', 'q6111-40', 'q6111-46', 'q6111-110', 'n6111-1-2', 'n6111-4-1', 'n6111-4-2', 'q6115-27', 'n6115-2-3')

# =====================================================================
U('lor', 'Lorentz oscillator & the dielectric function', '〰️', "Bound-electron and ionic oscillators, normal and anomalous dispersion, the four spectral regions.")
L('lor-1', 'The Lorentz model', 8, r"""
# A damped spring for every resonance
Treat a bound charge $q$ (mass $m$) as a damped oscillator driven by the local field:
$$m\ddot x+m\gamma\dot x+m\omega_0^2x=qE\,e^{-i\omega t}.$$
The dipole per unit volume $P=Nqx$ gives
$$\tilde\varepsilon_r(\omega)=1+\frac{\omega_p^2}{\omega_0^2-\omega^2-i\gamma\omega},\qquad \omega_p^2=\frac{Nq^2}{\varepsilon_0m}.$$
With several resonances (electronic in the UV, ionic in the IR), add terms with **oscillator strengths** $f_j$.

[[widget:lorentz]]

## The four regions (Simmons & Potter, Fig. 3.5)
1. **Below** $\omega_0$: $n$ large and rising with frequency (**normal dispersion**), $\kappa$ small → transparent.
2. **At** $\omega_0$: $\kappa$ peaks (width $\gamma$); $n$ falls with frequency (**anomalous dispersion**) → absorbing.
3. **Just above** $\omega_0$, up to $\omega_L=\sqrt{\omega_0^2+\omega_p^2}$: $\varepsilon_1<0$, $n$ small, $\kappa$ large → **strongly reflecting** (for ionic resonances this is the Reststrahlen band).
4. **Far above**: $\varepsilon_1\to1$ from below, $n<1$ slightly, transparent again (X-rays).

## Reading glass dispersion with it
Glasses have electronic resonances near 8–12 eV (UV) and ionic (Si–O stretch) resonances near 9 µm (IR). 1550 nm sits between, in region 1 for the UV oscillators and **above** the IR oscillators, so $n$ is slowly falling with wavelength and the IR terms pull it down slightly. This is exactly the structure of the three-term Sellmeier fit for fused silica (poles at 68 nm, 116 nm and 9.9 µm).

## Static limit
At $\omega\to0$ every oscillator contributes: $\varepsilon(0)=1+\sum\omega_{pj}^2/\omega_{0j}^2$. That's why $\varepsilon(0)$ of an ionic crystal exceeds $n^2$ in the visible; the difference is the ionic polarizability.
""")
NQ('lo-1', r"A Lorentz medium has $\omega_p=\omega_0$. What is the static dielectric constant $\varepsilon(0)$?", 2.0, '',
   r"$\varepsilon(0)=1+\omega_p^2/\omega_0^2=2$.", "Set ω = 0.", tol=0.001, d=1)
NQ('lo-2', r"A Lorentz medium has plasma frequency equal to its resonance frequency, $\omega_p=\omega_0$, and small damping. Where does its reflecting band end? Give $\omega_L/\omega_0$, with $\omega_L=\sqrt{\omega_0^2+\omega_p^2}$.", sqrt(2), '',
   r"$\varepsilon_1=0$ at $\omega_L=\sqrt{\omega_0^2+\omega_p^2}=\sqrt2\,\omega_0=1.414\omega_0$ (for small damping).", "Where does ε₁ cross zero again?", tol=0.005)
MC('lo-3', r"In a transparent glass at 1550 nm, why does the index **decrease** with increasing wavelength?",
   r"The strong UV electronic resonances dominate, and their contribution shrinks farther from resonance",
   r"The IR phonon resonances dominate, and their contribution keeps growing as you move farther from them",
   r"Free carriers in the glass add a negative term that grows with wavelength",
   r"The glass absorbs more at longer wavelength, which lowers $n$ through $\kappa$",
   r"Below a resonance the Lorentz term $\omega_p^2/(\omega_0^2-\omega^2)$ falls as $\omega$ moves away from $\omega_0$. The UV terms give most of $n^2-1$; the IR term adds a further decrease as you approach 9 µm.",
   "Which side of which resonance are you on?")
MC('lo-4', r"The damping $\gamma$ of a Lorentz oscillator mainly sets…",
   r"the width of the absorption peak and the size of the anomalous-dispersion swing",
   r"the frequency of the absorption peak and the static dielectric constant",
   r"the total area under $\omega\varepsilon_2(\omega)$, which equals $\pi\omega_p^2/2$",
   r"the high-frequency limit of $\varepsilon_1$, which approaches $1-\gamma$",
   r"$\gamma$ is the full width of $\varepsilon_2$ near resonance; a larger $\gamma$ gives a broader, lower peak and a gentler $n$ swing. The area under $\omega\varepsilon_2$ (the f-sum) depends only on $\omega_p$, and $\omega_0$ sets position.",
   "Linewidth.")
TF('lo-5', r"In the Lorentz model, $n$ can be less than 1 above resonance, but that does not let a signal travel faster than $c$.", True,
   r"The **phase** velocity exceeds $c$; information travels at the signal (front) velocity, which never exceeds $c$. Kramers–Kronig (causality) guarantees this.",
   "Phase velocity vs signal velocity.")
QU('u5312-1')

# =====================================================================
U('local', 'Local field, polarizability & Lorentz–Lorenz', '🧲', "Clausius–Mossotti, molar refraction, why anions set the index, and the density link to n.")
L('local-1', 'From atoms to n: the local field', 8, r"""
# The field an atom actually feels
In a dense medium each dipole sees the applied field **plus** the field of its neighbors. For a cubic or isotropic arrangement the Lorentz cavity argument gives
$$E_\text{loc}=E+\frac{P}{3\varepsilon_0}.$$
With $P=N\alpha E_\text{loc}$ (α = polarizability per atom or ion) this yields the **Clausius–Mossotti** relation, or **Lorentz–Lorenz** at optical frequencies:
$$\frac{n^2-1}{n^2+2}=\frac{N\alpha}{3\varepsilon_0}=\frac{1}{3\varepsilon_0}\sum_jN_j\alpha_j .$$
Without the local field you'd get $n^2-1=N\alpha/\varepsilon_0$, which is fine for gases but wrong for solids.

## Molar refraction
Multiply by the molar volume $M/\rho$:
$$R_m=\frac{M}{\rho}\,\frac{n^2-1}{n^2+2}=\frac{N_A\alpha}{3\varepsilon_0}.$$
$R_m$ depends only on the polarizability, so it is roughly **additive** over the ions in a glass (Appendix 3B of Simmons & Potter). This is how glass makers predict index from composition.

## Who sets the index
Pauling polarizabilities (units of $10^{-30}\ \text{m}^3$, sodium D): O²⁻ 3.88, F⁻ 1.04, S²⁻ 10.2, Si⁴⁺ 0.016, Na⁺ 0.18, Ba²⁺ 1.55, La³⁺ 1.04, Cs⁺ 2.42. **Anions dominate**:
- Oxides are higher index than fluorides (CaF₂ 1.43, MgF₂ 1.38).
- Chalcogenides (S, Se, Te) are high index (2.2–2.8).
- Among cations, heavy, polarizable ones (Pb, La, Ba, Ti, Nb) raise index and dispersion.
- **Non-bridging oxygens** (created by modifiers like Na₂O) are more polarizable than bridging ones, so modifiers raise $n$.

## Density and index
At fixed polarizability, $L\equiv(n^2-1)/(n^2+2)\propto\rho$. Differentiating,
$$\delta n=\frac{(n^2-1)(n^2+2)}{6n}\,\frac{\delta\rho}{\rho}.$$
For $n=1.5$ the prefactor is 0.59: a 1% density change moves the index by about 0.006. This is the link used to explain the **index drop after fast cooling** (glass unit) and half of the **thermo-optic coefficient** (dn/dT unit).
""")
NQ('lc-1', r"Using $\delta n=\frac{(n^2-1)(n^2+2)}{6n}\frac{\delta\rho}{\rho}$ at constant polarizability, what index change does a +1% density change give for $n=1.5$?",
   (1.5**2-1)*(1.5**2+2)/(6*1.5)*0.01, '',
   r"$(1.25)(4.25)/9=0.590$; times 0.01 gives $\delta n=+0.0059$.", "Evaluate the prefactor first.", tol=0.01)
NQ('lc-2', r"In the Lorentz–Lorenz density relation $\delta n=\frac{(n^2-1)(n^2+2)}{6n}\frac{\delta\rho}{\rho}$, what is the prefactor $\frac{(n^2-1)(n^2+2)}{6n}$ for fused silica ($n=1.444$)?", (1.444**2-1)*(1.444**2+2)/(6*1.444), '',
   r"$n^2=2.085$: $(1.085)(4.085)/8.664=0.512$.", "n² first.", tol=0.005)
NQ('lc-3', r"A gas-phase estimate ignores the local field: $n^2-1=N\alpha/\varepsilon_0$. For a solid with true $n=1.5$, what would that formula give for $n$ if you use the $N\alpha/\varepsilon_0$ implied by Lorentz–Lorenz? (Lorentz–Lorenz: $N\alpha/3\varepsilon_0=(n^2-1)/(n^2+2)$.)",
   sqrt(1+3*(1.5**2-1)/(1.5**2+2)), '',
   r"$N\alpha/\varepsilon_0=3(1.25/4.25)=0.882$, so the no-local-field estimate is $n=\sqrt{1.882}=1.372$, far below 1.5. The local field enhances the response in dense media.",
   "Compute Nα/ε₀ from L–L, then plug into the gas formula.", tol=0.003, d=3)
MC('lc-4', r"Why are fluoride glasses and crystals (e.g., CaF₂) lower in index than comparable oxides?",
   r"F⁻ is much less polarizable than O²⁻, and anions supply most of the polarizability",
   r"Fluorides are less dense than oxides, and that lowers $n$ below 1.45 by itself",
   r"Fluorides have their UV edge at longer wavelength, which lowers $n$ in the visible",
   r"Fluoride bonds are covalent, and covalent bonds are barely polarized by light",
   r"Pauling: F⁻ ≈ 1.04 vs O²⁻ ≈ 3.88 (×10⁻³⁰ m³). Lower polarizability gives lower $(n^2-1)/(n^2+2)$ and a UV edge pushed to **shorter** wavelength, also giving low dispersion (high Abbe number).",
   "Compare anion polarizabilities.")
MC('lc-5', r"Adding Na₂O to silica glass raises its refractive index mainly because…",
   r"it creates non-bridging oxygens, which are more polarizable than bridging oxygens",
   r"Na⁺ is the most polarizable ion in the glass and dominates the sum",
   r"it raises the fictive temperature, and a higher $T_f$ raises the index of silicate glasses",
   r"it lowers the density, and lower density raises $n$ through Lorentz–Lorenz",
   r"Modifiers break Si–O–Si bridges. The resulting non-bridging oxygens hold their electrons more loosely, so the oxygen polarizability (and density) rises. Na⁺ itself contributes little (0.18).",
   "What happens to the oxygen network?")
MC('lc-6', r"Molar refraction $R_m=\frac{M}{\rho}\frac{n^2-1}{n^2+2}$ is useful for glass design because…",
   r"it depends only on polarizability, so it is roughly additive over the constituent ions",
   r"it depends only on density, so it lets you predict a glass's thermal expansion from its index",
   r"it equals the Abbe number divided by the molar mass for any oxide glass",
   r"it barely depends on composition, so silicate glasses share nearly one value",
   r"Because $R_m=N_A\alpha/3\varepsilon_0$, you can sum ionic contributions weighted by mole fraction to estimate $n$ for a new composition.",
   "What does R_m depend on?")
TF('lc-7', r"Lorentz–Lorenz predicts that compressing a material at fixed polarizability always raises its index.", True,
   r"$(n^2-1)/(n^2+2)\propto N\alpha$; raising $N$ at fixed $\alpha$ raises $n$. In real materials $\alpha$ can also change under strain (the photoelastic effect), which is why $dn/dT$ isn't only a density effect.",
   "Hold α fixed.")
OR('lc-8', r"Derive the Clausius–Mossotti (Lorentz–Lorenz) relation and say when the simple form fails.",
   r"""Each dipole sees $E_\text{loc}=E+P/3\varepsilon_0$ (Lorentz sphere; contributions of nearby dipoles cancel for cubic or random arrangements). $P=N\alpha E_\text{loc}$, and $P=\varepsilon_0\chi E$. Solving: $\chi=\frac{N\alpha/\varepsilon_0}{1-N\alpha/3\varepsilon_0}$, so $\frac{\varepsilon-1}{\varepsilon+2}=\frac{N\alpha}{3\varepsilon_0}$; at optical frequencies $\varepsilon=n^2$. It fails or needs correction for low-symmetry (non-cubic) sites, strongly overlapping/covalent electrons, metals (free electrons), anisotropic crystals, and near resonances where $\alpha$ is complex. It also assumes a single local-field factor for all species.""",
   ['Local field E + P/3ε₀ from the Lorentz sphere', 'P = NαE_loc', 'Solve for χ', '(n²−1)/(n²+2) = Nα/3ε₀', 'Limits: low symmetry, covalent/metallic, anisotropic, near resonance'], d=3)

# =====================================================================
U('kk', 'Kramers–Kronig, causality & sum rules', '🔁', "Why n and κ are linked, what that means for measuring index, and scattering.")
L('kk-1', 'Causality ties n to absorption', 7, r"""
# The relations
Because the response $\chi(t)$ is real and **causal** ($\chi(t<0)=0$), $\chi(\omega)$ is analytic in the upper half plane. Cauchy's theorem then gives
$$n(\omega)-1=\frac{2}{\pi}\,\mathcal P\!\int_0^\infty\frac{\omega'\kappa(\omega')}{\omega'^2-\omega^2}\,d\omega',$$
and a matching relation for $\kappa$ from $n$ (or for $\varepsilon_1,\varepsilon_2$).

## What it tells you physically
- The index at a transparent frequency is **set by absorption elsewhere**, weighted by $1/(\omega'^2-\omega^2)$: absorption at higher frequency raises $n$; absorption at lower frequency lowers it. The **nearest strong absorption dominates**. For glass in the visible/NIR that's the UV edge.
- So the index can change for two reasons (Fotheringham et al. 2008): **more absorbers per volume** (density), or **the absorption moving** (chemistry, band-gap shift). In their molding study the UV edge did not move, so the index drop was a pure density (fictive temperature) effect.
- Temperature: the UV edge shifts red as $T$ rises, raising $n$; that's the electronic part of $dn/dT$.

## Sum rules
$$\int_0^\infty\omega\,\varepsilon_2(\omega)\,d\omega=\frac{\pi}{2}\omega_p^2,$$
fixed by the total electron density: absorption can move around in frequency but its weighted total cannot change.

## Practical uses
- Reflectance-only data → phase via KK → $n,\kappa$ (needs extrapolation of $R$ beyond the measured range).
- Checking a Sellmeier fit: poles must sit where the material actually absorbs.
""")
MC('kk-2', r"Your fused silica sample has a weak impurity absorption band at 2.7 µm (OH). By Kramers–Kronig, how does it affect $n$ at 1550 nm?",
   r"It lowers $n$ slightly, because the absorption lies at lower frequency than 1550 nm",
   r"It raises $n$ slightly, because added absorption raises $n$ at other frequencies",
   r"It has no effect, because Kramers–Kronig only links $n$ and $\kappa$ at the same frequency",
   r"It raises $n$ strongly, because 2.7 µm is the closest absorption to 1550 nm",
   r"In $\int\omega'\kappa(\omega')/(\omega'^2-\omega^2)\,d\omega'$, a band with $\omega'<\omega$ gives a negative contribution. The effect is small because the band is weak and narrow compared with the UV edge.",
   "Sign of ω′² − ω² for ω′ < ω.", d=3)
MC('kk-3', r"Fotheringham et al. (2008) argue the index drop after precision molding is a density effect. What observation supports that through Kramers–Kronig?",
   r"The UV absorption edge did not shift with cooling rate",
   r"The IR multiphonon edge moved to longer wavelength with cooling rate",
   r"The glass became birefringent after fast cooling",
   r"The Abbe number stayed fixed while the density was unchanged",
   r"$n$ in the visible is dominated by the UV edge. If its position is unchanged, the only way to change $n$ is to change the number of absorbers per volume, i.e., density, which tracks fictive temperature.",
   "Two ways to change n: number of absorbers or their position.", d=2)
TF('kk-4', r"Kramers–Kronig relations require the material to be linear and causal, but not necessarily lossless.", True,
   r"Linearity and causality are the assumptions. In fact a material with dispersion **must** absorb somewhere; a lossless, dispersive medium at all frequencies is impossible.",
   "What are the assumptions?")
MC('kk-5', r"Why is a dispersive material that is lossless at **all** frequencies impossible?",
   r"Kramers–Kronig ties any variation of $n$ with frequency to absorption at some frequency",
   r"Energy conservation requires every material to have at least one resonance at each frequency",
   r"Maxwell's equations forbid $n>1$ unless $\kappa>0$ at the same frequency",
   r"Thermal noise adds some absorption to a material at each frequency",
   r"If $\kappa=0$ everywhere, the KK integral gives $n=1$ everywhere: no dispersion. Dispersion in a transparent window is the far tail of absorption elsewhere.",
   "Set κ = 0 in the KK integral.")
QU('u5312-3')

# =====================================================================
U('disp', 'Dispersion formulas, Abbe number & group index', '🌈', "Sellmeier, Cauchy, Schott/Herzberger forms, the glass map, GVD and why it matters for index metrology.")
L('disp-1', 'Fitting n(λ)', 8, r"""
# Sellmeier: Lorentz terms in disguise
Far from resonance each Lorentz term is real, giving
$$n^2(\lambda)=1+\sum_j\frac{B_j\lambda^2}{\lambda^2-C_j^2}.$$
Fused silica (Malitson 1965, 0.21–3.71 µm):

| $B_j$ | $C_j$ (µm) |
|---|---|
| 0.6961663 | 0.0684043 |
| 0.4079426 | 0.1162414 |
| 0.8974794 | 9.896161 |

This gives $n=1.458462$ (587.6 nm), $1.444024$ (1550 nm). (Watch for typos: the course notes print 0.8774794 for $B_3$; the published value is 0.8974794.)

## Other forms
- **Cauchy:** $n=A+B/\lambda^2+C/\lambda^4$; fine for a narrow visible range, poor near the IR.
- **Schott (power series):** $n^2=a_0+a_1\lambda^2+a_2\lambda^{-2}+\dots$ (older catalogs); now Schott publishes Sellmeier.
- **Herzberger:** $n=A+BL+CL^2+D\lambda^2+E\lambda^4$, $L=1/(\lambda^2-0.028)$; used for IR crystals.
- **Temperature-dependent Sellmeier** (Leviton & Frey, NASA CHARMS): $B_j(T)$, $C_j(T)$ as polynomials in $T$ for cryogenic use.

**Accuracy reality check:** a catalog Sellmeier describes the **melt average** at a standard annealing rate, typically to a few $10^{-6}$ residual for the fit itself, but your piece can differ by $10^{-5}$–$10^{-4}$ because of melt and thermal history. For $10^{-6}$-level work you measure your sample; a published fit only gives the shape.

## Abbe number and the glass map
$$\nu_d=\frac{n_d-1}{n_F-n_C},\quad d=587.6,\ F=486.1,\ C=656.3\ \text{nm}.$$
High $\nu_d$ = low dispersion. Crowns: $\nu_d\gtrsim50$–55; flints below. Fused silica 67.8, BK7 64.2, CaF₂ 94.9, SF glasses ~20–30. A six-digit glass code $abcdef$ means $n_d=1.abc$, $\nu_d=de.f$ (BK7 = 517642). Partial dispersion ratios $P_{g,F}$ matter for apochromats.

## GVD
$\beta_2=\frac{\lambda^3}{2\pi c^2}\frac{d^2n}{d\lambda^2}$; fiber people use $D=-\frac{\lambda}{c}\frac{d^2n}{d\lambda^2}$. Bulk silica: zero at 1.27 µm, $D\approx+22$ ps/(nm·km) at 1550 nm.

## Why dispersion matters for your measurement
Scanning methods return group quantities; converting to phase index uses $n=n_g+\lambda\,dn/d\lambda$, so **an error in the assumed slope $dn/d\lambda$ becomes an error in $n$** at the level of $\lambda\,\delta(dn/d\lambda)$.
""")
NQ('ds-1', r"BK7: $n_d=1.51680$, $n_F=1.52238$, $n_C=1.51432$. What is its Abbe number?", (1.51680-1)/(1.52238-1.51432), '',
   r"$\nu_d=0.51680/0.00806=64.1$.", "(n_d − 1)/(n_F − n_C).", tol=0.005, d=1)
NQ('ds-2', r"Fused silica: $n_d=1.458462$, $n_F=1.463128$, $n_C=1.456366$. Abbe number?", (1.458462-1)/(1.463128-1.456366), '',
   r"$0.458462/0.006762=67.8$. Low dispersion, a crown-like glass.", "Same formula.", tol=0.005, d=1)
NQ('ds-3', r"Evaluate the fused-silica Sellmeier at $\lambda=1.31\ \mu$m. Use $n^2=1+\sum B_j\lambda^2/(\lambda^2-C_j^2)$ with the table in the lesson.",
   sqrt(1+0.6961663*1.31**2/(1.31**2-0.0684043**2)+0.4079426*1.31**2/(1.31**2-0.1162414**2)+0.8974794*1.31**2/(1.31**2-9.896161**2)), '',
   r"Terms: 0.69811, 0.41023, −0.01585 → $n^2=2.09249$, $n=1.44680$.", "Square λ and each C first.", tol=0.00005, d=3)
NQ('ds-4', r"A glass is listed as 'glass code 620364'. What is its $n_d$?", 1.620, '',
   r"First three digits: $n_d=1.620$; last three: $\nu_d=36.4$ (a flint, e.g. F2).", "1.abc.", tol=0.0001, d=1)
MC('ds-5', r"You fit a catalog Sellmeier to your own fused-silica sample's index at 1550 nm and find an offset of $3\times10^{-5}$. What's the most reasonable explanation?",
   r"Your piece's melt, OH content and thermal history differ from the catalog melt",
   r"The Sellmeier equation becomes unreliable beyond about 1 µm for glasses",
   r"Your measurement must be wrong, since catalog Sellmeier values are good to $10^{-7}$ for any piece",
   r"Fused silica is birefringent at the $10^{-5}$ level by nature",
   r"Catalog fits describe a melt average after a standard anneal. Grade (Type I–IV), OH, chlorine, fictive temperature and stress all shift $n$ at the $10^{-6}$–$10^{-4}$ level. That's why absolute index of **your** piece needs measuring.",
   "Catalog vs your specific piece.", d=2)
MC('ds-6', r"A wavelength-scanning interferometer measures the sample's group delay. To get the phase index you use $n=n_g+\lambda\,dn/d\lambda$. What does an error of $1\times10^{-5}\ \mu\text{m}^{-1}$ in the assumed $dn/d\lambda$ do at 1.55 µm?",
   r"Shifts the derived $n$ by about $1.6\times10^{-5}$",
   r"Shifts the derived $n$ by about $1.6\times10^{-8}$",
   r"Changes nothing, since $n_g$ already contains the slope",
   r"Shifts the derived $n$ by about $1\times10^{-5}/1.55^2=4\times10^{-6}$",
   r"$\delta n=\lambda\,\delta(dn/d\lambda)=1.55\times10^{-5}$. Model dispersion error maps directly into $n$, so a scanning method either needs the slope from data (multiple wavelengths) or an absolute phase measurement.",
   "δn = λ·δ(dn/dλ).", d=3)
NQ('ds-7', r"Using $D=-\frac{\lambda}{c}\frac{d^2n}{d\lambda^2}$ with $d^2n/d\lambda^2=-0.004238\ \mu\text{m}^{-2}$ at 1.55 µm, find $D$ for bulk silica in ps/(nm·km).",
   -1.55e-6/299792458*(-0.004238e12)*1e6, 'ps/(nm·km)',
   r"$D=-(1.55\times10^{-6}/3\times10^8)(-4.238\times10^9\ \text{m}^{-2})=2.19\times10^{-5}$ s/m² = 21.9 ps/(nm·km).",
   "Convert µm⁻² to m⁻² (×10¹²), then s/m² → ps/(nm·km) is ×10⁶.", tol=0.02, d=3)
MC('ds-8', r"Why does the Cauchy formula $n=A+B/\lambda^2$ fit visible data well but fail toward 2 µm in silica?",
   r"It ignores the IR resonance near 9 µm, which pulls $n$ down at long wavelength",
   r"It ignores the UV resonance, which dominates only at long wavelength",
   r"It predicts $n$ rising with wavelength, the opposite of what the data show in the visible",
   r"It applies only to crystals, and fused silica is amorphous",
   r"Cauchy is a short expansion of the UV terms. As you approach an IR pole the $-\lambda^2$-like term matters; Sellmeier includes it as the third pole.",
   "What resonance is missing?")
QI('q6111-19', 'q6111-20', 'q6111-21', 'q6111-22', 'q6111-170', 'q6111-171', 'q6115-4')
QU('u6115-6')
