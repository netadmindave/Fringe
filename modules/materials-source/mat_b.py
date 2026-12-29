# =====================================================================
U('abs', 'Transparency windows & loss mechanisms', '🪟', "UV edge, Urbach tail, multiphonon edge, OH and impurity bands, Rayleigh scattering, choosing a 1550 nm material.")
L('abs-1', 'What bounds the window', 8, r"""
# Two walls and some dirt
Every insulator is transparent between two intrinsic edges:

**UV (electronic) edge.** Photons excite electrons across the gap (or to excitons). Below the gap the absorption falls exponentially, the **Urbach tail**,
$$\alpha(E)=\alpha_0\exp\!\left[\frac{E-E_0}{E_U}\right],$$
whose width $E_U$ grows with temperature and disorder (glasses have broader tails than crystals). Silica's edge is near 155–160 nm (≈8 eV); impurities and defects (oxygen-deficient centers, Fe, Ti) pull it to longer wavelength.

**IR (multiphonon) edge.** The fundamental lattice vibrations absorb strongly (Si–O stretch ≈9 µm). Overtones and combinations give an absorption that decays roughly exponentially toward shorter wavelength. **Light atoms and strong bonds push the edge to shorter wavelength** (oxides); heavy atoms and weak bonds push it out (fluorides ~7–10 µm, chalcogenides 12–20 µm, Ge, ZnSe). Fused silica becomes unusable beyond about 3.5 µm.

**Extrinsic absorption.** In silica the big one is **OH**: fundamental at 2.73 µm, overtones at 1.38 µm and 0.95 µm, combination near 2.2 µm. Transition metals (Fe²⁺ broad band near 1 µm, Cu²⁺, Cr³⁺) color glass. At 1550 nm, OH has little direct effect but **OH content correlates with grade, and grade changes the index** at the $10^{-5}$ level.

**Scattering.** Density and composition fluctuations frozen in at the fictive temperature give **Rayleigh scattering** $\propto\lambda^{-4}$. Lower $T_f$ means less scattering. With the IR tail this sets the 0.15–0.2 dB/km fiber minimum near 1550 nm. Bubbles, inclusions, pores (in ceramics) and crystallites give Mie scattering, much less wavelength dependent.

## Photon energy at 1550 nm
$E=1240/1550\ \text{eV}=0.80$ eV. Anything with a gap above ~0.9 eV is transparent (Si 1.12 eV, GaAs 1.42 eV, ZnSe 2.7 eV, sapphire, silica). **Germanium is not:** its direct gap at Γ is ≈0.80 eV, so it absorbs strongly at 1550 nm and is a 2–14 µm material.

## A 1550 nm materials menu
| Material | n (1550) | note |
|---|---|---|
| Fused silica | 1.444 | isotropic, low CTE, cheap, well studied cryogenically |
| N-BK7 | 1.501 | absorbs beyond ~2 µm |
| CaF₂ | 1.426 | cubic, low n, stress-birefringent, soft |
| Sapphire | 1.746 / 1.738 | uniaxial, hard, high thermal conductivity |
| Silicon | 3.48 | dn/dT ≈ 1.8×10⁻⁴ K⁻¹, 31% reflection per face |
| ZnSe | ≈2.47 | cubic, IR window to 20 µm |
""")
NQ('ab-1', r"Photon energy of 1550 nm light, in eV ($E=1239.84/\lambda_\text{nm}$)?", 1239.84/1550, 'eV',
   r"$1239.84/1550=0.800$ eV.", "hc = 1239.84 eV·nm.", tol=0.005, d=1)
MC('ab-2', r"Which of these is **not** a usable window material at 1550 nm?",
   r"Germanium, because its direct gap near 0.8 eV absorbs 1550 nm light",
   r"Silicon, because its indirect gap at 1.12 eV absorbs 1550 nm light strongly",
   r"Sapphire, because its multiphonon edge starts near 1.5 µm",
   r"Calcium fluoride, because its UV edge extends past 1.5 µm",
   r"Ge's direct (Γ) gap ≈0.80 eV equals the 1550 nm photon energy, so absorption is strong. Si (1.12 eV indirect) is transparent; sapphire's IR edge is near 5 µm; CaF₂ transmits ~0.13–10 µm.",
   "Compare gaps to 0.80 eV.", d=2)
MC('ab-3', r"Why do fluoride and chalcogenide glasses transmit farther into the IR than silicates?",
   r"Heavier atoms and weaker bonds lower the phonon frequencies, moving the multiphonon edge out",
   r"Their band gaps are larger, which moves the electronic absorption edge to much longer wavelength",
   r"They contain no OH, and OH absorption is what sets the IR edge in oxides",
   r"Their higher density reduces Rayleigh scattering, which dominates in the IR",
   r"Vibrational frequency scales as $\sqrt{k/\mu}$. Heavier ions (larger μ) and weaker bonds (smaller k) give lower fundamentals, so overtone absorption sets in at longer wavelength.",
   "ω = √(k/μ).")
NQ('ab-4', r"Rayleigh scattering goes as $\lambda^{-4}$. If silica fiber scatters 1.5 dB/km at 850 nm, what does that scale to at 1550 nm?", 1.5*(850/1550)**4, 'dB/km',
   r"$1.5\times(850/1550)^4=1.5\times0.0905=0.136$ dB/km, close to the scattering floor of real fiber at 1550 nm.", "Ratio to the fourth power.", tol=0.02)
MC('ab-5', r"Why does lowering a glass's fictive temperature reduce Rayleigh scattering?",
   r"Density fluctuations frozen in at $T_f$ scale with $T_f$, so a lower $T_f$ freezes in smaller ones",
   r"A lower $T_f$ raises the band gap, which reduces the scattering through the Kramers–Kronig relations",
   r"A lower $T_f$ removes OH from the glass, and OH is the main scatterer",
   r"A lower $T_f$ makes the glass birefringent, which suppresses scattering",
   r"Rayleigh scattering in glass ∝ $T_f\,\beta_T(T_f)$ (isothermal compressibility at $T_f$). Slower cooling lets the structure equilibrate longer, so frozen fluctuations are smaller.",
   "Fluctuations are frozen at T_f.", d=2)
MC('ab-6', r"Your fused silica sample's grade is unknown. Which property most directly tells you whether it is a 'wet' (Type III) or 'dry' (Type IV) synthetic silica?",
   r"The OH absorption band near 2.73 µm (or 1.38 µm) in a transmission spectrum",
   r"The index at 1550 nm, compared with Malitson's Sellmeier fit to a few parts in $10^{4}$",
   r"The UV edge position near 160 nm in a reflectance spectrum",
   r"The stress birefringence measured between crossed polarizers",
   r"OH content (≈1000 ppm wet vs ≲1 ppm dry) shows directly as the 2.73 µm band and its 1.38 µm overtone. Index differences between grades are real but too small and too history-dependent to identify the grade.",
   "Look for the OH fingerprint.", d=2)
TF('ab-7', r"The Urbach tail is steeper (smaller $E_U$) in a well-ordered crystal than in a glass of similar composition.", True,
   r"Disorder broadens the distribution of local gaps, so glasses have larger $E_U$; temperature (phonons) broadens it too.",
   "Disorder broadens.")
NQ('ab-8', r"An Urbach tail has $E_U=0.1$ eV. By what factor does $\alpha$ drop when the photon energy decreases by 0.5 eV?", exp(0.5/0.1), '×',
   r"$\exp(0.5/0.1)=e^5=148$.", "α ∝ exp(E/E_U).", tol=0.01)

# =====================================================================
U('phon', 'Phonons, IR response, Debye relaxation & Raman', '🎵', "Ionic polarizability, Reststrahlen, LST, polaritons, Debye relaxation and Raman as a materials probe.")
L('phon-1', 'Lattice vibrations and light', 8, r"""
# Ionic resonances
In an ionic or polar crystal the **transverse optical (TO)** phonon at $\omega_T$ couples to light; it is a Lorentz oscillator in the IR:
$$\varepsilon(\omega)=\varepsilon_\infty+\frac{(\varepsilon_s-\varepsilon_\infty)\,\omega_T^2}{\omega_T^2-\omega^2-i\gamma\omega}.$$
$\varepsilon_\infty$ is the electronic part ($=n^2$ well above the phonons, e.g. in the NIR); $\varepsilon_s$ is the static value including ionic polarization.

- **Reststrahlen band:** between $\omega_T$ and $\omega_L$, $\varepsilon<0$ and reflectance is near 1 (NaCl at ~60 µm; SiO₂ near 9 µm).
- **Lyddane–Sachs–Teller:** $\omega_L^2/\omega_T^2=\varepsilon_s/\varepsilon_\infty$.
- **Phonon-polariton:** near $\omega_T$ light and the TO phonon mix; no propagating mode exists inside the Reststrahlen gap.

## Why this matters at 1550 nm
The IR oscillators still contribute to $n$ at 1550 nm (third Sellmeier pole of silica at 9.9 µm), and their strength and position change with temperature. Their tail is part of why $n(T)$ and $dn/d\lambda$ change on cooling.

## Debye relaxation
Permanent dipoles (polar liquids like water) don't resonate; they **relax**:
$$\varepsilon(\omega)=\varepsilon_\infty+\frac{\varepsilon_s-\varepsilon_\infty}{1-i\omega\tau}.$$
Loss peaks at $\omega\tau=1$ (water, $\tau\approx8$ ps → ~19 GHz). This is a microwave effect, but adsorbed water on optics and humidity in air both matter for index work in air.

## Raman as a materials probe
Raman spectra fingerprint structure: silica's D1 (≈490 cm⁻¹) and D2 (≈605 cm⁻¹) bands come from 4- and 3-membered rings and **grow with fictive temperature**, so Raman can estimate $T_f$ of a silica sample. Crystalline phases, stress (peak shifts) and composition also show up.
""")
NQ('ph-1', r"An ionic crystal has $\varepsilon_s=5.9$ and $\varepsilon_\infty=2.25$. Using LST, what is $\omega_L/\omega_T$?", sqrt(5.9/2.25), '',
   r"$\sqrt{5.9/2.25}=\sqrt{2.62}=1.62$ (NaCl-like).", "ω_L/ω_T = √(ε_s/ε_∞).", tol=0.005, d=1)
MC('ph-2', r"For a polar crystal, what is $\varepsilon_\infty$ in practice?",
   r"$\varepsilon$ above the phonons but below the electronic resonances, $\approx n^2$ in the NIR",
   r"The dielectric constant at very high frequency, which approaches 1 for this material",
   r"The static dielectric constant measured with DC fields across the crystal",
   r"The value of $\varepsilon$ at the TO phonon frequency, where it diverges",
   r"'∞' means 'high compared with the phonons': only electronic polarization responds. For NaCl, $\varepsilon_\infty\approx2.25=1.5^2$.",
   "High relative to what?")
MC('ph-3', r"Why can Raman spectroscopy estimate the fictive temperature of a silica sample?",
   r"The D1 and D2 ring bands grow with $T_f$, so their intensity ratio calibrates $T_f$",
   r"The Stokes/anti-Stokes ratio gives the temperature at which the glass froze",
   r"The Raman peak at 9 µm shifts linearly with the cooling rate",
   r"Raman measures the density directly, and density then gives $T_f$ through Lorentz–Lorenz",
   r"Small (3- and 4-membered) rings are high-energy structures, more abundant at high $T_f$. Their D2/D1 bands are calibrated against samples of known $T_f$. (IR band position near 2260 cm⁻¹ is another common method.)",
   "Which structural units depend on T_f?", d=2)
NQ('ph-4', r"Debye relaxation: loss peaks at $f=1/(2\pi\tau)$. For $\tau=8.3$ ps, what is $f$ in GHz?", 1/(2*pi*8.3e-12)/1e9, 'GHz',
   r"$1/(2\pi\times8.3\times10^{-12})=19.2$ GHz.", "f = 1/(2πτ).", tol=0.01, d=1)
TF('ph-5', r"Inside the Reststrahlen band a polar crystal reflects strongly because $\varepsilon_1<0$ there.", True,
   r"With $\varepsilon_1<0$ and small loss, $\tilde n$ is nearly imaginary, so $R\to1$.", "Sign of ε₁ between ω_T and ω_L.")
QI('q5312-101', 'q5312-102', 'q5312-103', 'q5312-104', 'q5312-105', 'q5312-106', 'q5312-108', 'q5312-109', 'q5312-110', 'n5312-8-3',
   'q5312-86', 'q5312-111', 'q5312-112', 'q5312-113', 'q5312-114', 'q5312-115', 'q5312-116', 'q5312-117', 'q5312-118', 'q5312-119', 'q5312-120', 'n5312-7-3',
   'q5312-91', 'q5312-92', 'q5312-93', 'q5312-94', 'q5312-95', 'q5312-96', 'q5312-97', 'q5312-98', 'n5312-7-4')

# =====================================================================
U('semi', 'Semiconductors: gaps, excitons & carriers', '🔋', "Direct vs indirect absorption, excitons, free-carrier index changes, and why Si has a huge dn/dT.")
L('semi-1', 'Band-edge optics', 8, r"""
# Absorption near the gap (Fox ch. 3–4)
- **Direct gap** (GaAs, InP, Ge at Γ): $\alpha\propto\sqrt{\hbar\omega-E_g}$, rising to ~$10^4$ cm⁻¹ within tens of meV.
- **Indirect gap** (Si, Ge's lowest gap, GaP): needs a phonon, $\alpha\propto(\hbar\omega-E_g\pm\hbar\Omega)^2$, weak (~$10$–$10^3$ cm⁻¹). Si absorbs weakly out to ~1.1 µm and is transparent at 1550 nm.
- **Excitons:** bound electron–hole pairs, hydrogenic $E_b=13.6\ \text{eV}\,\mu^*/(m_0\varepsilon_r^2)$ (GaAs ≈5 meV), sharpen the edge and dominate in wide-gap and organic materials (Frenkel excitons).
- **Temperature:** the gap shrinks as $T$ rises (Varshni), moving the edge red. By Kramers–Kronig this **raises $n$** below the gap, which is why small-gap materials have large positive $dn/dT$ (Si ≈1.8×10⁻⁴ K⁻¹, Ge ≈4×10⁻⁴ K⁻¹ in the IR).

## Carriers change the index
Free carriers add a Drude term: $\Delta\varepsilon=-\omega_p^2/\omega^2$, so the index **drops** with carrier density and long-wavelength absorption rises ($\propto\lambda^2$ classically). In silicon at 1550 nm (Soref–Bennett):
$$\Delta n\approx-8.8\times10^{-22}\Delta N_e-8.5\times10^{-18}(\Delta N_h)^{0.8}\quad(\text{cm}^{-3}).$$
Band filling (Burstein–Moss) and band-gap shrinkage also shift $n$ near the edge.

## Index and gap trend
Smaller gap → resonances closer → larger $n$ below the gap (Si 3.48, Ge 4.0, GaAs 3.37 at 1.55 µm; ZnSe 2.47; diamond 2.39). Empirical rules (Moss, Ravindra) capture the trend but not to better than ~10%.
""")
NQ('se-1', r"What is the absorption cutoff wavelength (µm) of GaAs, $E_g=1.42$ eV?", 1.23984/1.42, 'µm',
   r"$\lambda=1.23984/1.42=0.873\ \mu$m. GaAs is transparent at 1550 nm.", "λ(µm) = 1.24/E(eV).", tol=0.005, d=1)
NQ('se-2', r"Using Soref–Bennett, what is $\Delta n$ in Si at 1550 nm from $\Delta N_e=10^{18}$ cm⁻³ electrons alone? Give it in units of $10^{-4}$.", -8.8e-22*1e18/1e-4, '×10⁻⁴',
   r"$-8.8\times10^{-22}\times10^{18}=-8.8\times10^{-4}$.", "Multiply.", tol=0.01)
NQ('se-3', r"Silicon's thermo-optic coefficient at 1550 nm is $1.8\times10^{-4}\ \text{K}^{-1}$, fused silica's about $9\times10^{-6}\ \text{K}^{-1}$. What is the ratio?", 1.8e-4/9e-6, '×',
   r"$1.8\times10^{-4}/9\times10^{-6}=20$. Small-gap materials have far larger dn/dT.", "Divide.", tol=0.01, d=1)
MC('se-4', r"Why is the band-edge absorption of silicon so much weaker than that of GaAs?",
   r"Si's gap is indirect, so absorption needs a phonon to conserve momentum",
   r"Si's gap is larger than GaAs's, so fewer photons have enough energy",
   r"Si has weak excitons, and excitons provide most band-edge absorption",
   r"Si's electrons are heavier, which lowers the joint density of states to zero",
   r"Si's conduction minimum is near X, not at Γ. A photon carries almost no momentum, so a phonon must be absorbed or emitted: a second-order, weaker process.",
   "Where is the conduction-band minimum?")
MC('se-5', r"Why does the index of a semiconductor below its gap rise with temperature?",
   r"The gap shrinks as $T$ rises, moving the absorption edge closer, which raises $n$ by Kramers–Kronig",
   r"Thermal expansion increases the density, which raises $n$ by Lorentz–Lorenz",
   r"Thermally excited carriers add a positive Drude term to the index",
   r"Phonon populations grow with temperature, and the extra phonons raise $n$ at optical frequencies",
   r"Expansion actually lowers density (and $n$). The dominant effect is the red shift of the gap (Varshni), pulling the strong resonance nearer. Thermally generated carriers would lower $n$ and are few in Si at room temperature.",
   "Which way does E_g move with T?", d=2)
NQ('se-6', r"Hydrogenic exciton binding energy $E_b=13.6\ \text{eV}\times\mu^*/\varepsilon_r^2$ for ZnSe with $\mu^*=0.13$, $\varepsilon_r=8.8$. Give $E_b$ in meV.", 13600*0.13/8.8**2, 'meV',
   r"$13600\times0.13/77.4=22.8$ meV, so excitons survive near room temperature ($kT=26$ meV) better than in GaAs.", "Use meV for 13.6 eV.", tol=0.02)
QI('q5312-131', 'q5312-132', 'q5312-133', 'q5312-134', 'q5312-135', 'q5312-136', 'q5312-137', 'q5312-138', 'q5312-139', 'q5312-140', 'n5312-8-1', 'n5312-8-2', 'q5312-107')

# =====================================================================
U('metal', 'Drude metals, plasmas & plasmonics', '🪙', "Free-electron optics, plasma frequency, skin depth, conductive oxides and plasmons.")
L('metal-1', 'Drude in brief', 6, r"""
# Free electrons: a Lorentz oscillator with no spring
Set $\omega_0=0$:
$$\tilde\varepsilon(\omega)=\varepsilon_\infty-\frac{\omega_p^2}{\omega^2+i\gamma\omega},\qquad \omega_p^2=\frac{Ne^2}{\varepsilon_0m^*}.$$
- Below $\omega_p$: $\varepsilon_1<0$, high reflectance (metals, UV $\omega_p$ ~9–15 eV).
- Above $\omega_p$: transparent (alkali metals in the UV; ITO and doped semiconductors in the NIR, which is why ITO is clear in the visible but reflects in the IR).
- **Skin depth** $\delta=c/(\omega\kappa)$, tens of nm for metals in the visible. Mirrors, coatings and the metal parts of your cryostat all live here.
- Interband transitions break the simple model (gold's color, copper's edge).
- **Surface plasmons** exist at metal–dielectric interfaces where $\varepsilon_m<-\varepsilon_d$; they confine light below the diffraction limit and sense index changes ($\sim10^{-6}$ RIU in SPR sensors).
""")
NQ('me-1', r"A doped semiconductor has $N=10^{20}$ cm⁻³ and $m^*=0.35m_0$, $\varepsilon_\infty=4$. The screened plasma wavelength is $\lambda_p=2\pi c\sqrt{\varepsilon_\infty}/\omega_p$. Find $\lambda_p$ in µm.",
   2*pi*299792458*sqrt(4)/sqrt(1e26*(1.602176634e-19)**2/(8.8541878128e-12*0.35*9.1093837e-31))*1e6, 'µm',
   r"$\omega_p=\sqrt{Ne^2/\varepsilon_0m^*}=\sqrt{10^{26}(2.567\times10^{-38})/(8.854\times10^{-12}\times3.19\times10^{-31})}=9.54\times10^{14}$ rad/s. $\lambda_p=2\pi c\cdot2/\omega_p=3.95\ \mu$m. Ten times the density (ITO, ~10²¹ cm⁻³) moves it to ≈1.25 µm, into the NIR.",
   "N in m⁻³; screened plasma frequency is ω_p/√ε_∞.", tol=0.03, d=3)
MC('me-2', r"Why is ITO transparent in the visible yet reflective in the mid-IR?",
   r"Its carrier density puts the plasma frequency in the NIR, so visible light is above $\omega_p$",
   r"Its band gap lies in the mid-IR, so visible photons pass through below the gap without absorption",
   r"Its interband transitions only absorb in the mid-IR region",
   r"Its free electrons are too heavy to respond to visible light",
   r"With $N\sim10^{21}$ cm⁻³ and $m^*\approx0.35m_0$, $\lambda_p\approx1.5$–2 µm. Above $\omega_p$ (visible) $\varepsilon_1>0$; below (IR) $\varepsilon_1<0$ and it reflects. The wide gap (~3.7 eV) keeps the visible free of interband absorption.",
   "Where is ω_p?")
QU('u5312-2')

# =====================================================================
U('aniso', 'Anisotropy, stress birefringence & chirality', '💠', "Index ellipsoid, uniaxial crystals, photoelasticity and annealing specs, optical activity and Faraday rotation.")
L('aniso-1', 'When n depends on direction', 8, r"""
# The index ellipsoid
In a crystal $\mathbf D=\varepsilon_0\boldsymbol\varepsilon\mathbf E$ with a symmetric tensor. In principal axes, the **indicatrix**
$$\frac{x^2}{n_x^2}+\frac{y^2}{n_y^2}+\frac{z^2}{n_z^2}=1$$
gives the two allowed indices for any propagation direction (the axes of the ellipse cut perpendicular to $\mathbf k$).
- **Cubic** crystals and glasses: isotropic (CaF₂, YAG, spinel, ZnSe, fused silica).
- **Uniaxial** (tetragonal, hexagonal, trigonal): $n_o$, $n_e$. Quartz $\Delta n=n_e-n_o\approx+0.009$ (visible; ≈0.0085 at 1550 nm); sapphire ≈ −0.008; calcite ≈ −0.17; LiNbO₃ ≈ −0.08.
- **Biaxial**: three different indices.

## Stress-induced birefringence (photoelasticity)
Stress makes an isotropic solid uniaxial along the stress axis:
$$\Delta n=K\,\sigma,\qquad \text{OPD}=K\sigma L.$$
$K$ = stress-optic coefficient, in Brewsters (1 B = $10^{-12}\ \text{Pa}^{-1}$): fused silica ≈3.5 B, N-BK7 ≈2.8 B, SF glasses lower (some lead glasses near 0). Glass makers quote residual stress birefringence in **nm/cm** (OPD per cm of path): precision-annealed glass is a few nm/cm.

**Why you care:** 5 nm/cm through a 1 cm sample is 5 nm of polarization-dependent path. For one polarization that's an index error of $5\times10^{-7}$. Mounting stress and thermal gradients on cooldown add more. So: stress-free mounts, polarization-controlled light, and a birefringence check of the sample between crossed polarizers.

## Chirality and magneto-optics
- **Optical activity** (crystalline quartz, sugars): $\theta=\pi(n_L-n_R)L/\lambda$; quartz rotates ≈21.7°/mm at 589 nm. Fused silica has none.
- **Faraday rotation**: $\theta=VBL$, nonreciprocal (doesn't undo on reflection), so isolators work. Silica's Verdet constant is small (≈0.6 rad/(T·m) at 1550 nm); TGG and YIG are large.
""")
NQ('an-1', r"Fused silica has stress-optic coefficient $K=3.5\times10^{-12}\ \text{Pa}^{-1}$. What birefringence $\Delta n$ does a 1 MPa residual stress produce? Give it in units of $10^{-6}$.", 3.5e-12*1e6/1e-6, '×10⁻⁶',
   r"$\Delta n=K\sigma=3.5\times10^{-12}\times10^6=3.5\times10^{-6}$, i.e., 35 nm/cm.", "Δn = Kσ.", tol=0.01, d=1)
NQ('an-2', r"A sample with 4 nm/cm residual birefringence is 10 mm thick. What polarization-dependent OPD results, in nm?", 4*1.0, 'nm',
   r"4 nm/cm × 1 cm = 4 nm. In a 10 mm sample that's a polarization-dependent index difference of $4\times10^{-7}$.", "nm/cm × cm.", tol=0.01, d=1)
NQ('an-3', r"What retardance, in waves, is 4 nm of OPD at 1550 nm?", 4/1550, 'waves',
   r"$4/1550=0.0026$ waves (0.9°). Small for polarization optics, large for $10^{-7}$ index metrology.", "OPD/λ.", tol=0.01, d=1)
MC('an-4', r"For $10^{-7}$-level index work on a stressed sample, what is the best practical response to residual birefringence?",
   r"Use a defined linear polarization along a stress axis and map the birefringence",
   r"Use circular polarization, which averages the two indices whatever the stress direction is",
   r"Ignore it, because birefringence only affects the extinction coefficient",
   r"Use unpolarized light so that the stress effects average to zero",
   r"With a known polarization along a principal axis you measure one well-defined index; mapping $\Delta n$ (crossed polarizers or a polarimeter) bounds the error. Circular or unpolarized light gives an ill-defined mixture that changes with any stress rotation.",
   "Make the measured index well defined.", d=2)
MC('an-5', r"Which material is optically isotropic (no birefringence when unstressed)?",
   r"YAG, a cubic garnet used as transparent ceramic and laser host",
   r"Sapphire, a hexagonal (trigonal) crystal used as a hard window",
   r"Crystalline quartz, a trigonal crystal used for waveplates",
   r"Lithium niobate, a trigonal crystal used for modulators",
   r"Cubic crystals (YAG, spinel, CaF₂) are isotropic. This is why transparent **polycrystalline** ceramics must be cubic: grains of a birefringent crystal scatter at every boundary.",
   "Which one is cubic?")
NQ('an-6', r"A quartz plate with $\Delta n=0.0085$ at 1550 nm: what thickness (µm) gives a zero-order quarter wave?", 1.55/(4*0.0085), 'µm',
   r"$d=\lambda/(4\Delta n)=1.55/0.034=45.6\ \mu$m. Too thin to handle, so zero-order plates are often two plates cemented with axes crossed.",
   "Δn·d = λ/4.", tol=0.01)
TF('an-7', r"A double pass through a Faraday rotator doubles the rotation instead of cancelling it.", True,
   r"Faraday rotation is set by $\mathbf B$, not by the propagation direction, so it accumulates on reflection. Natural optical activity cancels on a round trip.",
   "Reciprocal vs nonreciprocal.")
QU('u5312-10')
QI('q6111-126', 'q6111-185', 'q6111-197', 'q6111-199', 'q6115-22', 'q6115-26', 'q6115-28', 'q6211-55', 'q6211-58', 'q6111-180', 'q6111-198')
