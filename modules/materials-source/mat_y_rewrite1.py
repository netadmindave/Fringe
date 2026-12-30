# Focus-friendly rewrites (every symbol defined, short sections), part 1.
BODY('cplx-1', r"""
# One number per color
A material's optical behavior at one frequency is described by a single **complex number**. There are two equivalent ways to write it.

**The complex index:**
$$\tilde n=n+i\kappa$$
- $n$ is the ordinary **refractive index**: light travels at speed $c/n$ in the material ($c$ = speed of light in vacuum).
- $\kappa$ (kappa) is the **extinction coefficient**: it describes absorption.
- $i=\sqrt{-1}$.

**The complex permittivity** (how strongly the material polarizes in an electric field):
$$\tilde\varepsilon_r=\varepsilon_1+i\varepsilon_2=\tilde n^2$$
Squaring $\tilde n$ gives the link:
- $\varepsilon_1=n^2-\kappa^2$ (real part)
- $\varepsilon_2=2n\kappa$ (imaginary part, absorption)

:::note Sign convention
With waves written as $e^{i(kz-\omega t)}$ the index is $n+i\kappa$. Books using $e^{+i\omega t}$ write $n-i\kappa$. Same physics.
:::

# What n does
- Sets the **phase velocity** $v_p=c/n$.
- Shortens the wavelength inside: $\lambda_0/n$ ($\lambda_0$ = vacuum wavelength).

# What κ does
Absorption makes the intensity fall exponentially with depth $z$:
$$I(z)=I_0\,e^{-\alpha z},\qquad \alpha=\frac{4\pi\kappa}{\lambda_0}$$
- $I_0$ = intensity entering the material.
- $\alpha$ = **absorption coefficient** (units of 1/length).

:::tip Scale check at 1550 nm
Telecom fiber loses 0.2 dB/km. That's $\alpha\approx4.6\times10^{-5}$ m⁻¹, so $\kappa\approx6\times10^{-12}$, while $n=1.444$. For index metrology in fused silica, **κ doesn't matter**. Only $n$ does.
:::

# How much a surface reflects
Straight on (normal incidence), from air into the material:
$$R=\frac{(n-1)^2+\kappa^2}{(n+1)^2+\kappa^2}$$
- $R$ = **reflectance**, the fraction of power reflected.
- Fused silica: 3.3% per face. Silicon ($n=3.48$): 31%. Metals ($\kappa\gg n$): close to 100%.

# Phase index vs group index
There are two "indices" and they are not the same.

- The **phase index** $n$ tells you how fast the phase of one pure frequency advances.
- The **group index** $n_g$ tells you how fast a pulse travels, and how fast the phase **changes when you change the frequency**:
$$n_g=n-\lambda\frac{dn}{d\lambda}$$
Here $dn/d\lambda$ is the slope of index vs wavelength (negative in glass).

For fused silica at 1550 nm: $n=1.44402$ and $n_g=1.46260$. The difference, about 0.019, is huge compared with the accuracy you want.

# Why this matters for you
Always know which index an experiment gives:
- A **locked laser at one frequency** measuring phase → phase index $n$.
- **Scanning the frequency**, timing a pulse, white-light fringes or the fringe spacing of an etalon → group index $n_g$.
""")

BODY('lor-1', r"""
# The idea: every resonance is a spring
Electrons (and ions) in a solid are bound to their atoms. Model each one as a mass on a spring with friction, pushed by the light's electric field:
$$m\ddot x+m\gamma\dot x+m\omega_0^2x=qE$$
- $x$ = how far the charge moves from its resting position; $\dot x$ and $\ddot x$ are its velocity and acceleration.
- $m$ = mass of the charge, $q$ = its charge.
- $\omega_0$ = the **resonance frequency** (the spring's natural frequency).
- $\gamma$ = **damping** (friction). It sets how wide the resonance is.
- $E$ = the light's electric field, oscillating at angular frequency $\omega$ (= $2\pi\times$ frequency).

# The result
Adding up all these little dipoles gives the permittivity:
$$\tilde\varepsilon_r(\omega)=1+\frac{\omega_p^2}{\omega_0^2-\omega^2-i\gamma\omega}$$
- $\omega_p$ = the **plasma frequency**, a measure of the resonance's strength: $\omega_p^2=Nq^2/(\varepsilon_0m)$.
- $N$ = number of oscillating charges per volume; $\varepsilon_0$ = vacuum permittivity.

Real materials have several resonances (electronic ones in the UV, ionic ones in the IR). Just add one term per resonance.

[[widget:lorentz]]

# The four regions
Move the sliders above and watch these:

1. **Below the resonance** ($\omega<\omega_0$): $n$ is large and **rises** with frequency. This is **normal dispersion**. Little absorption: transparent.
2. **At the resonance**: $\kappa$ peaks (width about $\gamma$) and $n$ **falls** with frequency. This is **anomalous dispersion**. The material absorbs.
3. **Just above**, up to $\omega_L=\sqrt{\omega_0^2+\omega_p^2}$: $\varepsilon_1<0$. The material **reflects strongly**. (For ionic resonances this is the Reststrahlen band.)
4. **Far above**: $n$ creeps back toward 1, slightly below it. Transparent again (X-rays).

# Reading glass with this picture
- Glass has strong **electronic** resonances in the UV (around 8–12 eV) and **ionic** (Si–O vibration) resonances near 9 µm in the IR.
- 1550 nm sits between them: below the UV resonances, above the IR ones.
- So $n$ falls slowly as wavelength increases, and the IR resonance pulls it down a bit more.
- That's exactly why fused silica's Sellmeier fit has poles at 68 nm, 116 nm (UV) and 9.9 µm (IR).

:::tip Static value
At zero frequency every resonance contributes, so $\varepsilon(0)=1+\sum\omega_p^2/\omega_0^2$ is bigger than $n^2$ in the visible. The extra part is the ionic contribution.
:::
""")

BODY('local-1', r"""
# The field an atom actually feels
In a gas, each atom feels only the light's field $E$. In a solid, neighbors are close, and their dipoles add their own fields.

For a cubic or random (glassy) arrangement, the **local field** is:
$$E_\text{loc}=E+\frac{P}{3\varepsilon_0}$$
- $P$ = **polarization**: total dipole moment per unit volume.
- $\varepsilon_0$ = vacuum permittivity.

# Lorentz–Lorenz (Clausius–Mossotti)
Each atom's dipole is $\alpha E_\text{loc}$, where $\alpha$ is its **polarizability** (how easily its electrons shift). Putting it together:
$$\frac{n^2-1}{n^2+2}=\frac{N\alpha}{3\varepsilon_0}$$
- $N$ = number of atoms per volume.
- With several kinds of atoms or ions, sum $N_j\alpha_j$ over each kind $j$.

:::note Why the "+2"?
Without the local-field correction you'd get $n^2-1=N\alpha/\varepsilon_0$. That works for gases but underestimates the index of solids. The "+2" is the neighbors' contribution.
:::

# Molar refraction: predicting index from composition
Multiply both sides by the molar volume $M/\rho$ ($M$ = molar mass, $\rho$ = density):
$$R_m=\frac{M}{\rho}\,\frac{n^2-1}{n^2+2}$$
$R_m$, the **molar refraction**, depends only on polarizabilities. So it's roughly **additive**: glass makers sum the contributions of each oxide to predict a new glass's index.

# Who sets the index
Polarizability values (units of $10^{-30}$ m³): O²⁻ 3.88, F⁻ 1.04, S²⁻ 10.2, Si⁴⁺ 0.016, Na⁺ 0.18, Ba²⁺ 1.55, La³⁺ 1.04.

- **Negative ions (anions) dominate.** Oxygen supplies most of a glass's index.
- **Fluorides** have low index (CaF₂ 1.43) because F⁻ is hard to polarize.
- **Sulfides and selenides** (chalcogenides) have high index (2.2–2.8).
- Heavy cations (Pb, La, Ba, Ti) raise index and dispersion.
- Adding Na₂O creates **non-bridging oxygens** (oxygen bonded to only one Si), which are more polarizable, so the index rises.

# Density moves the index
Keep $\alpha$ fixed and change the density $\rho$. Differentiating Lorentz–Lorenz gives:
$$\delta n=\frac{(n^2-1)(n^2+2)}{6n}\,\frac{\delta\rho}{\rho}$$
- $\delta n$ = index change; $\delta\rho/\rho$ = fractional density change.
- For $n=1.5$ the prefactor is 0.59: **1% denser → index up by about 0.006.**

:::tip Why this matters for you
This one formula explains two things you'll be asked about: the **index drop after fast cooling** (glass unit) and the **expansion part of dn/dT** (temperature unit).
:::
""")

BODY('kk-1', r"""
# The big idea
You can't have an index that varies with color without absorption **somewhere**. The two are linked by causality: a material can't respond before the light arrives.

# The Kramers–Kronig relation
$$n(\omega)-1=\frac{2}{\pi}\,\mathcal P\!\int_0^\infty\frac{\omega'\kappa(\omega')}{\omega'^2-\omega^2}\,d\omega'$$
- $n(\omega)$ = index at the frequency $\omega$ you care about.
- $\kappa(\omega')$ = absorption at every other frequency $\omega'$.
- $\mathcal P$ = "principal value": skip the point $\omega'=\omega$ symmetrically.

A matching formula gives $\kappa$ from $n$.

# How to read it
Look at the factor $\frac{1}{\omega'^2-\omega^2}$:
- Absorption at **higher** frequency ($\omega'>\omega$, e.g. the UV edge for visible light) **raises** $n$.
- Absorption at **lower** frequency (IR bands) **lowers** $n$.
- **Closer** absorption matters more. For glass at 1550 nm, the UV edge dominates.

# Only two ways to change the index
If $n$ changes, then either:
1. **More absorbers per volume** (density changed), or
2. **The absorption moved** (chemistry, temperature, band gap shifting).

:::tip Examples you'll meet
- **Fast-cooled glass** has lower index, but its UV edge didn't move. So the change is pure density (Fotheringham et al. 2008).
- **Warming glass** shifts the UV edge red (to lower frequency, closer to your light), which raises $n$: the electronic part of dn/dT.
:::

# The sum rule
$$\int_0^\infty\omega\,\varepsilon_2(\omega)\,d\omega=\frac{\pi}{2}\omega_p^2$$
- $\varepsilon_2$ = imaginary part of the permittivity (absorption).
- $\omega_p$ = plasma frequency, set by the total number of electrons.

Absorption can move around in frequency, but its weighted total is fixed.

# Practical uses
- Turn reflectance-only data into $n$ and $\kappa$.
- Sanity-check a dispersion fit: its poles must sit where the material really absorbs.
- Sanity-check a measured index change: what moved the density or the absorption?
""")

BODY('disp-1', r"""
# Sellmeier: the standard fit
Far from resonances, each Lorentz term becomes simple, giving the **Sellmeier equation**:
$$n^2(\lambda)=1+\sum_j\frac{B_j\lambda^2}{\lambda^2-C_j^2}$$
- $\lambda$ = vacuum wavelength (µm).
- $B_j$ = strength of resonance $j$ (no units).
- $C_j$ = wavelength of resonance $j$ (µm).

**Fused silica** (Malitson 1965):

| $B_j$ | $C_j$ (µm) |
|---|---|
| 0.6961663 | 0.0684043 |
| 0.4079426 | 0.1162414 |
| 0.8974794 | 9.896161 |

This gives $n=1.458462$ at 587.6 nm and $n=1.444024$ at 1550 nm.

:::warn Typo alert
The course notes print 0.8774794 for $B_3$. The published value is **0.8974794**.
:::

# Other formulas you may see
- **Cauchy:** $n=A+B/\lambda^2+C/\lambda^4$ ($A,B,C$ fitted constants). Fine in the visible, poor in the IR because it ignores the IR resonance.
- **Schott power series:** older catalogs; now replaced by Sellmeier.
- **Herzberger:** used for IR crystals.
- **Temperature-dependent Sellmeier** (Leviton and Frey, NASA): the $B_j$ and $C_j$ change with temperature. Used for cryogenic optics.

:::note How good is a catalog fit?
It describes the **average melt** after a standard anneal. Your piece can differ by $10^{-5}$ to $10^{-4}$. For $10^{-6}$ work, measure your own sample; use the published fit only for the shape.
:::

# The Abbe number: one number for dispersion
$$\nu_d=\frac{n_d-1}{n_F-n_C}$$
- $n_d$, $n_F$, $n_C$ = index at 587.6 nm (yellow), 486.1 nm (blue), 656.3 nm (red).
- **High** $\nu_d$ = **low** dispersion.
- Examples: fused silica 67.8, BK7 64.2, CaF₂ 94.9, dense flints 20–30.
- **Crowns** have $\nu_d$ above about 50–55; **flints** below.
- A six-digit **glass code** like 517642 means $n_d=1.517$ and $\nu_d=64.2$ (BK7).

# Group velocity dispersion
How much the group index changes with wavelength. Fiber people use
$$D=-\frac{\lambda}{c}\frac{d^2n}{d\lambda^2}$$
in ps/(nm·km). For bulk silica: zero at 1.27 µm, about +22 ps/(nm·km) at 1550 nm.

# Why this matters for you
If you measure **group** quantities (frequency scanning), you convert to the phase index with $n=n_g+\lambda\,dn/d\lambda$. Any error in the slope $dn/d\lambda$ becomes an error in $n$.
""")

BODY('abs-1', r"""
# Two walls and some dirt
Every transparent material is clear only between two limits.

# Wall 1: the UV (electronic) edge
- Photons with enough energy lift electrons across the **band gap** $E_g$. The material absorbs.
- Just below the gap, absorption fades exponentially. This is the **Urbach tail**:
$$\alpha(E)=\alpha_0\exp\!\left[\frac{E-E_0}{E_U}\right]$$
  - $\alpha$ = absorption coefficient; $E$ = photon energy.
  - $\alpha_0$, $E_0$ = reference values for the material.
  - $E_U$ = **Urbach energy**: the tail's width. Disorder (glasses) and heat make it wider.
- Fused silica's edge is near 160 nm (about 8 eV). Impurities like iron or titanium pull it toward longer wavelengths.

# Wall 2: the IR (vibration) edge
- Atoms vibrating against each other absorb IR light. In silica the main Si–O vibration is at 9 µm.
- Overtones (multiples) of that vibration absorb weakly at shorter wavelengths. This sets the IR edge.
- **Light atoms and strong bonds** vibrate fast → edge at shorter wavelength (oxides).
- **Heavy atoms and weak bonds** vibrate slowly → edge further out (fluorides 7–10 µm, chalcogenides 12–20 µm).
- Fused silica stops being useful beyond about 3.5 µm.

# The dirt: impurity absorption
- **OH (water) in silica:** strongest at 2.73 µm, weaker overtones at 1.38 µm and 0.95 µm.
- **Transition metals** (iron, copper, chromium) color glass.
- At 1550 nm, OH barely absorbs. But OH content tells you the silica **grade**, and the grade shifts the index at the $10^{-5}$ level.

# Scattering
- Tiny density fluctuations, frozen in when the glass formed, scatter light as $\lambda^{-4}$ (**Rayleigh scattering**). Shorter wavelengths scatter much more.
- Faster cooling freezes in bigger fluctuations, so more scattering.
- Rayleigh scattering plus the IR tail sets the 0.15–0.2 dB/km loss minimum of fiber near 1550 nm.
- Bubbles, inclusions and pores (in ceramics) scatter too, with weaker wavelength dependence.

# What's clear at 1550 nm?
A 1550 nm photon carries $E=1240/1550=0.80$ eV.

| Material | n at 1550 nm | Notes |
|---|---|---|
| Fused silica | 1.444 | isotropic, low expansion, well studied when cold |
| N-BK7 | 1.501 | absorbs beyond about 2 µm |
| CaF₂ | 1.426 | cubic, low index, soft |
| Sapphire | 1.746 / 1.738 | uniaxial (two indices), very hard |
| Silicon | 3.48 | gap 1.12 eV; dn/dT 20× silica's |
| ZnSe | 2.47 | IR window to 20 µm |

:::warn Germanium is not on the list
Its direct gap is about 0.80 eV, the same as the photon energy, so it absorbs 1550 nm strongly. Germanium is a 2–14 µm material.
:::
""")

BODY('phon-1', r"""
# Ions can resonate too
In an ionic crystal (or glass), positive and negative ions can vibrate against each other. That vibration, the **transverse optical (TO) phonon**, couples to light. It acts like a Lorentz oscillator in the IR:
$$\varepsilon(\omega)=\varepsilon_\infty+\frac{(\varepsilon_s-\varepsilon_\infty)\,\omega_T^2}{\omega_T^2-\omega^2-i\gamma\omega}$$
- $\omega$ = light's angular frequency; $\omega_T$ = TO phonon frequency; $\gamma$ = damping.
- $\varepsilon_s$ = **static** permittivity (electrons and ions both respond).
- $\varepsilon_\infty$ = permittivity well above the phonon frequency, where only electrons respond. It's about $n^2$ in the near IR.

# Three things to know
1. **Reststrahlen band.** Between $\omega_T$ and the **longitudinal optical (LO)** frequency $\omega_L$, $\varepsilon$ is negative and the crystal reflects almost everything (NaCl near 60 µm, silica near 9 µm).
2. **Lyddane–Sachs–Teller relation:**
$$\frac{\omega_L^2}{\omega_T^2}=\frac{\varepsilon_s}{\varepsilon_\infty}$$
3. **Polaritons.** Near $\omega_T$, light and lattice vibration mix into one wave; no light wave can travel inside the Reststrahlen band.

:::tip Why this matters at 1550 nm
The IR resonances still reach your wavelength: silica's third Sellmeier term (9.9 µm) is one. Their position and strength change with temperature, so they contribute to how $n$ and $dn/d\lambda$ change on cooling.
:::

# Debye relaxation: dipoles that turn, not ring
Molecules with permanent dipoles (like water) don't resonate. They rotate to follow the field, with a delay $\tau$ (relaxation time):
$$\varepsilon(\omega)=\varepsilon_\infty+\frac{\varepsilon_s-\varepsilon_\infty}{1-i\omega\tau}$$
- Loss peaks at $\omega\tau=1$. For water, $\tau\approx8$ ps → about 19 GHz (microwaves).
- Relevance: adsorbed water on optics, and humidity when measuring in air.

# Raman: a fingerprint of structure
Raman scattering shifts light by vibrational frequencies, so its spectrum fingerprints the material.
- In silica, two bands (D1 near 490 cm⁻¹ and D2 near 605 cm⁻¹) come from small rings of atoms.
- They grow with **fictive temperature** (the temperature at which the glass structure froze). So Raman can estimate a silica sample's thermal history.
- Raman also reveals crystals, stress (peaks shift) and composition.
""")

BODY('semi-1', r"""
# The band gap
In a semiconductor, light can lift an electron across the **band gap** $E_g$ if the photon energy $\hbar\omega$ is large enough ($\hbar$ = reduced Planck constant, $\omega$ = angular frequency).

# Direct vs indirect gaps
- **Direct gap** (GaAs, InP; germanium at its Γ point): the electron can jump straight up. Absorption turns on fast:
$$\alpha\propto\sqrt{\hbar\omega-E_g}$$
  reaching about $10^4$ cm⁻¹ within tens of meV of the gap. ($\alpha$ = absorption coefficient.)
- **Indirect gap** (silicon, GaP): the jump also needs momentum, which only a **phonon** (lattice vibration, energy $\hbar\Omega$) can supply:
$$\alpha\propto(\hbar\omega-E_g\pm\hbar\Omega)^2$$
  This is a weak, two-step process. That's why silicon absorbs only weakly up to 1.1 µm and is **clear at 1550 nm**.

# Excitons
An electron and the hole it left can bind like a tiny hydrogen atom: an **exciton**. Its binding energy:
$$E_b=13.6\ \text{eV}\times\frac{\mu}{m_0\,\varepsilon_r^2}$$
- $\mu$ = reduced mass of the electron–hole pair; $m_0$ = free-electron mass; $\varepsilon_r$ = relative permittivity.
- GaAs: about 5 meV (falls apart at room temperature). Wide-gap materials: larger, so excitons sharpen the absorption edge.

# Temperature moves the gap
- The gap **shrinks** as temperature rises.
- That moves the absorption edge closer to your light. By Kramers–Kronig, $n$ **rises**.
- So small-gap materials have large positive dn/dT: **silicon about 1.8×10⁻⁴ K⁻¹, germanium about 4×10⁻⁴ K⁻¹**, versus silica's 9×10⁻⁶ K⁻¹.

# Free carriers lower the index
Free electrons and holes add a Drude (metal-like) term, which **lowers** $n$ and adds absorption that grows with wavelength. In silicon at 1550 nm (Soref–Bennett):
$$\Delta n\approx-8.8\times10^{-22}\,\Delta N_e-8.5\times10^{-18}\,(\Delta N_h)^{0.8}$$
- $\Delta N_e$, $\Delta N_h$ = added electron and hole densities (per cm³).
- This is how silicon modulators work.

# Trend: smaller gap, higher index
Resonances closer to your wavelength raise the index: Si 3.48, Ge 4.0, GaAs 3.37 (at 1.55 µm), ZnSe 2.47, diamond 2.39.
""")

BODY('metal-1', r"""
# A spring with no spring
Free electrons in a metal aren't bound to atoms. Take the Lorentz oscillator and set the spring to zero ($\omega_0=0$). That's the **Drude model**:
$$\tilde\varepsilon(\omega)=\varepsilon_\infty-\frac{\omega_p^2}{\omega^2+i\gamma\omega}$$
- $\omega$ = light's angular frequency.
- $\omega_p$ = **plasma frequency**: $\omega_p^2=Ne^2/(\varepsilon_0m^*)$, with $N$ = free-electron density, $e$ = electron charge, $m^*$ = effective mass, $\varepsilon_0$ = vacuum permittivity.
- $\gamma$ = collision (damping) rate.
- $\varepsilon_\infty$ = background permittivity from bound electrons.

# Below vs above the plasma frequency
- **Below** $\omega_p$: $\varepsilon$ is negative. Light can't propagate and is **reflected**. Metals have $\omega_p$ in the UV (9–15 eV), so they mirror visible and IR light.
- **Above** $\omega_p$: the material becomes **transparent**.

:::tip Indium tin oxide (ITO)
Fewer free electrons ($N\approx10^{21}$ cm⁻³) put its plasma frequency in the near IR. So ITO is clear in the visible (above $\omega_p$) but reflects the IR (below $\omega_p$). Great for transparent electrodes.
:::

# Skin depth
Light enters a metal only a short distance, the **skin depth**:
$$\delta=\frac{c}{\omega\kappa}$$
($c$ = speed of light, $\kappa$ = extinction coefficient.) For metals in the visible, tens of nanometers. This is why thin metal films are enough for mirrors.

# Where Drude isn't enough
**Interband transitions** (bound electrons jumping between bands) add absorption: they give gold and copper their colors.

# Surface plasmons
At a metal–dielectric boundary, light can bind to the electrons as a surface wave if $\varepsilon_m<-\varepsilon_d$ ($\varepsilon_m$ = metal permittivity, $\varepsilon_d$ = dielectric permittivity). These waves are very sensitive to the index next to the surface: plasmon sensors detect index changes near $10^{-6}$.
""")
