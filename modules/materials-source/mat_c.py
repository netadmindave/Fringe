# =====================================================================
U('nl', 'Nonlinear index & electro-optics', '⚡', "χ⁽²⁾ and χ⁽³⁾, the Kerr index n₂, Pockels modulators, and why none of it touches a 10 mW index measurement.")
L('nl-1', 'Field-dependent index', 6, r"""
# Expanding the polarization
$P=\varepsilon_0(\chi^{(1)}E+\chi^{(2)}E^2+\chi^{(3)}E^3+\dots)$.
- $\chi^{(2)}$ vanishes in **centrosymmetric** media (glass, silicon, cubic-centrosymmetric crystals). Non-centrosymmetric crystals (LiNbO₃, KTP, BBO, GaAs) allow SHG and the **Pockels** (linear electro-optic) effect: $\Delta(1/n^2)=rE$, e.g. $\Delta n=-\tfrac12n_e^3r_{33}E$ in LiNbO₃ ($r_{33}\approx31$ pm/V).
- $\chi^{(3)}$ exists in every material: the **optical Kerr effect** $n=n_0+n_2I$, $n_2=\frac{3\chi^{(3)}}{4n_0^2\varepsilon_0c}$ (SI, intensity form). Fused silica $n_2\approx2.7\times10^{-20}\ \text{m}^2/\text{W}$.
- The DC Kerr effect and electrostriction also exist; thermal lensing (from absorption) usually dwarfs electronic $n_2$ for CW beams.

## Scale for your bench
A 10 mW beam of 1 mm diameter has $I\approx1.3\times10^4\ \text{W/m}^2$, so $n_2I\approx3\times10^{-16}$: utterly negligible. Nonlinear index matters for the comb's fiber oscillator and amplifiers (SPM, solitons), not for the sample.
""")
NQ('nl-1q', r"Kerr index change in fused silica ($n_2=2.7\times10^{-20}$ m²/W) for 10 mW in a 1 mm diameter beam (use $I=P/\pi r^2$). Give $\Delta n$ in units of $10^{-16}$.",
   2.7e-20*0.010/(pi*(0.5e-3)**2)/1e-16, '×10⁻¹⁶',
   r"$I=0.01/(\pi\times2.5\times10^{-7})=1.27\times10^4$ W/m². $\Delta n=2.7\times10^{-20}\times1.27\times10^4=3.4\times10^{-16}$.", "Compute I first.", tol=0.02, d=1)
NQ('nl-2q', r"A transverse LiNbO₃ modulator: $V_\pi=\frac{\lambda d}{n_e^3r_{33}L}$ with $\lambda=1.55\ \mu$m, $d=10\ \mu$m, $L=20$ mm, $n_e=2.14$, $r_{33}=31$ pm/V. Find $V_\pi$ in volts.",
   1.55e-6*10e-6/(2.14**3*31e-12*0.02), 'V',
   r"$n_e^3=9.80$. $V_\pi=1.55\times10^{-6}\times10^{-5}/(9.80\times3.1\times10^{-11}\times0.02)=2.55$ V.", "Keep SI units.", tol=0.02, d=2)
MC('nl-3q', r"Why does fused silica have no Pockels effect but does show a Kerr effect?",
   r"It is isotropic and centrosymmetric, which kills χ⁽²⁾ but not χ⁽³⁾",
   r"It is amorphous, which kills χ⁽³⁾ but leaves χ⁽²⁾ for Pockels",
   r"Its band gap is too large for any second-order response to occur at all",
   r"Its index is too low for an applied field to change it linearly",
   r"Under inversion $P\to-P$, $E\to-E$; an even-order term would not change sign, so $\chi^{(2)}=0$. Odd orders survive in every medium. (Poling silica can create an effective χ⁽²⁾ by freezing in a field.)",
   "Inversion symmetry.")
QU('u5312-4')
QI('q6115-94', 'n6115-7-2', 'n6115-7-6', 'q6115-154', 'q6115-142')

# =====================================================================
U('glass', 'Glass science: structure, T_g & fictive temperature', '🏺', "Network formers and modifiers, viscosity points, annealing, fictive temperature, the cooling-rate index law, fused-silica grades and transparent ceramics.")
L('glass-1', 'What glass is', 8, r"""
# A frozen liquid
Glass is a non-crystalline solid formed by cooling a melt fast enough to avoid crystallization. Zachariasen's rules: small cation coordination (3–4), corner-sharing polyhedra, no long-range order.
- **Network formers:** SiO₂, B₂O₃, GeO₂, P₂O₅ (form the continuous random network).
- **Modifiers:** Na₂O, K₂O, CaO, BaO break Si–O–Si bridges into non-bridging oxygens (NBOs): lower viscosity and $T_g$, raise CTE, usually raise $n$.
- **Intermediates:** Al₂O₃, TiO₂, PbO, ZnO can join or modify the network. PbO, La₂O₃, TiO₂, Nb₂O₅ raise index and dispersion (flints, lanthanum crowns/flints).
- **Crowns vs flints** (Schott): crowns $\nu_d>55$ (for $n_d<1.60$) or $>50$ (for $n_d>1.60$); flints below.

## Viscosity landmarks
| point | η (Pa·s) | meaning |
|---|---|---|
| working | $10^3$ | forming |
| softening (Littleton) | $10^{6.6}$ | sags under own weight |
| annealing | $10^{12}$ | stress relaxes in minutes; ≈ $T_g$ |
| strain | $10^{13.5}$ | stress relaxes in hours; below it, effectively rigid |

## The glass transition and fictive temperature
On cooling, the liquid's structure keeps up with temperature until relaxation times exceed the cooling time; then structure **freezes**. The temperature at which the frozen structure would be in equilibrium is the **fictive temperature** $T_f$. Faster cooling → structure freezes earlier → higher $T_f$.

Properties (density, enthalpy, **index**) of the glass depend on $T_f$:
$$n=n_\text{ref}+\frac{\partial n}{\partial T_f}(T_f-T_{f,\text{ref}}).$$
""")
L('glass-2', 'The index drop paper (Fotheringham et al. 2008)', 7, r"""
# Cooling rate sets the index
Precision-molded lenses come out with **lower** index than catalog values. Catalog $n_d$ refers to a 2 K/h anneal; molding cools at ~1000 K/h. Empirically
$$n_d(h_x)=n_d(h_0)+m_{nd}\ln\frac{h_x}{h_0},$$
with $m_{nd}<0$ for normal glasses (so faster cooling, higher $T_f$, lower density, lower index).

**What they did:** two Schott low-$T_g$ molding glasses (P-SK57, crown; P-LaSF47, flint). They measured $n_d$ after cooling at 9.6, 47 and 236 K/h (V-block refractometer, $10^{-5}$ precision) and **simulated** the same histories with the **Tool–Narayanaswamy–Moynihan (TNM)** model.

**TNM in one breath:** $T_f(t)$ relaxes toward $T$ with a stretched-exponential (KWW, exponent $\beta$) response in reduced time; the relaxation time $\tau=\tau_0\exp\!\left[\frac{\Delta h}{R}\left(\frac{x}{T}+\frac{1-x}{T_f}\right)\right]$ depends on both $T$ and $T_f$ (nonlinearity $x$). Four parameters ($\tau_0,\beta,\Delta h,x$) came from **DSC** scans; $\partial n_d/\partial T_f$ came from **temperature-jump** experiments: about $-1.17\times10^{-4}\ \text{K}^{-1}$ (P-LaSF47) and $-6.7\times10^{-5}\ \text{K}^{-1}$ (P-SK57).

**Results:** measured and simulated indices agreed within error; the log law held up to 236 K/h; the UV edge didn't move, so (by Kramers–Kronig) the change is a density effect.

**Exception:** fused silica is anomalous (density **rises** with $T_f$ over the usual range), so it does not follow the normal-glass trend.

## What this means for you
- Two pieces of "the same" glass with different thermal histories differ in index at the $10^{-5}$–$10^{-4}$ level. **Measure your own piece; record its history.**
- Annealing changes $n$; don't heat a characterized sample near its annealing range.
- A sample's $T_f$ can drift (structural relaxation) only near $T_g$; at room temperature and cryogenic temperatures fused silica's structure is effectively frozen, so cycling 300↔77 K should be reversible. That's a testable claim worth checking (repeatability after thermal cycles).
""")
L('glass-3', 'Fused silica grades and transparent ceramics', 7, r"""
# Not all fused silica is the same
| Type | Made by | OH | notes |
|---|---|---|---|
| I | electric fusion of natural quartz | low (~5–20 ppm) | metallic impurities, some bubbles |
| II | flame fusion of natural quartz | ~100–400 ppm | e.g., Homosil, Infrasil 1 is Type I |
| III | flame hydrolysis of SiCl₄ (synthetic) | high (~1000 ppm) | Corning 7980, Suprasil 1/2: very pure, UV grade |
| IV | synthetic, plasma or soot, dried | ≲1 ppm | Suprasil 300/3001: dry, IR grade, no OH bands |

Index, dn/dT, homogeneity and stress all vary with type, OH, chlorine and $T_f$. Homogeneity grades run from about 1 ppm to tens of ppm $\Delta n$ across an aperture. **Find out which grade your cryogenic sample is.**

## Crystals and ceramics
- **Single crystals:** defined composition, very homogeneous, but often birefringent (sapphire, quartz) and cleave/twin; cubic ones (CaF₂, YAG, spinel) are isotropic.
- **Transparent polycrystalline ceramics** (YAG, spinel MgAl₂O₄, ALON, Y₂O₃): sintered (often hot-pressed, HIP) from powders. Transparency needs:
  1. **Cubic** crystal structure, or grains much smaller than λ, so grain boundaries don't scatter from birefringence.
  2. **Porosity** far below 0.01–0.1%: pores are strong Mie scatterers because the index step (n−1) is large.
  3. Clean grain boundaries and no second phases.
- Advantages: larger sizes and doping levels than crystals, mechanical strength (armor, IR domes, laser gain media).
""")
NQ('gl-1', r"A hypothetical glass has $m_{nd}=-0.0010$. How much does $n_d$ change going from the catalog rate of 2 K/h to a molding rate of 1000 K/h?", -0.0010*log(1000/2), '',
   r"$\Delta n=m\ln(500)=-0.0010\times6.21=-0.0062$. That's a huge shift for a lens designer.", "Natural log of the rate ratio.", tol=0.01)
NQ('gl-2', r"P-LaSF47 has $\partial n_d/\partial T_f=-1.17\times10^{-4}\ \text{K}^{-1}$. If a faster cool raises $T_f$ by 15 K, what is $\Delta n_d$? Give it in units of $10^{-4}$.", -1.17e-4*15/1e-4, '×10⁻⁴',
   r"$-1.17\times10^{-4}\times15=-1.76\times10^{-3}=-17.6\times10^{-4}$.", "Δn = (∂n/∂T_f)ΔT_f.", tol=0.01)
NQ('gl-3', r"The log law: by what factor does the index drop grow if the cooling-rate ratio goes from 10× to 100×?", log(100)/log(10), '×',
   r"$\ln100/\ln10=2$. Each decade of cooling rate gives the same index step.", "ln(100)/ln(10).", tol=0.001, d=1)
MC('gl-4', r"What is the fictive temperature of a glass?",
   r"The temperature at which the glass's frozen structure would be in equilibrium",
   r"The temperature at which the glass's viscosity reaches $10^{12}$ Pa·s",
   r"The temperature at which the glass crystallizes when reheated slowly",
   r"The temperature at which the glass's index matches its catalog value",
   r"$T_f$ characterizes the frozen-in structure. It's near $T_g$ but depends on cooling rate: faster cooling, higher $T_f$. The viscosity definition describes the annealing point, a material constant.",
   "Structure, not viscosity.")
MC('gl-5', r"In the TNM model, what does the nonlinearity parameter $x$ describe?",
   r"How much the relaxation time depends on the structure ($T_f$) versus the actual temperature $T$",
   r"How stretched the relaxation function is compared with a single exponential",
   r"The ratio of configurational to vibrational heat capacity at $T_g$",
   r"The fraction of non-bridging oxygens frozen into the network",
   r"$\tau=\tau_0\exp[\frac{\Delta h}{R}(\frac{x}{T}+\frac{1-x}{T_f})]$. $x=1$: τ depends only on T (linear); smaller $x$: structure matters. Stretching is the KWW β.",
   "Look at where x appears in τ.", d=2)
MC('gl-6', r"How did Fotheringham et al. get $\partial n_d/\partial T_f$, the index analog of the configurational heat capacity?",
   r"From temperature-jump experiments: index vs time after a step, fitted with TNM $T_f(t)$",
   r"From DSC scans at several heating rates, fitted with the four-parameter TNM model",
   r"From the slope of $n_d$ against cooling rate on a log axis",
   r"From the shift of the UV absorption edge with cooling rate",
   r"DSC gave the four TNM parameters. Then index measured after jumps between two temperatures was fit as $n_d(0)+\frac{\partial n_d}{\partial T_f}[T_f(t)-T_f(0)]$, with $T_f(t)$ from TNM.",
   "Two different experiments for two different things.", d=2)
MC('gl-7', r"Why does fused silica not follow the normal 'faster cooling → lower index' rule?",
   r"Its density increases with fictive temperature over the usual range, unlike normal glasses",
   r"It has a very high glass transition, so its fictive temperature stays fixed",
   r"Its index depends only on OH content and not on its thermal history",
   r"It crystallizes during fast cooling, which raises the index",
   r"Silica has a density anomaly (like water): higher $T_f$ gives a denser glass, so $\partial n/\partial T_f>0$. The paper explicitly excludes fused silica from the log law.",
   "Silica is anomalous.", d=2)
MC('gl-8', r"Why must polycrystalline transparent ceramics generally use a cubic crystal structure?",
   r"Non-cubic grains are birefringent, so randomly oriented grains scatter at every boundary",
   r"Only cubic crystals can be sintered to full density, even with hot isostatic pressing",
   r"Cubic crystals have no phonons, so their IR edge lies beyond 20 µm",
   r"Cubic crystals are the only ones with a band gap above 3 eV",
   r"Each grain of a birefringent crystal presents a different index to a given polarization, so every boundary is an index step. Cubic grains look identical. (Sub-wavelength grains can work for weakly birefringent materials like alumina.)",
   "Index mismatch at boundaries.")
NQ('gl-9', r"A pore in YAG ($n=1.82$) is an index step to 1. Compare: what is the normal-incidence reflectance (%) of that interface?", 100*((1.82-1)/(1.82+1))**2, '%',
   r"$(0.82/2.82)^2=8.5\%$. Each pore is a strong scatterer; that's why porosity must be ≲0.01%.", "R = ((n−1)/(n+1))².", tol=0.01, d=1)
MC('gl-10', r"Which viscosity point is closest to the glass transition temperature $T_g$?",
   r"The annealing point, about $10^{12}$ Pa·s",
   r"The softening point, about $10^{6.6}$ Pa·s",
   r"The working point, about $10^{3}$ Pa·s",
   r"The melting point, about $10$ Pa·s",
   r"$T_g$ (for typical DSC rates) corresponds to η ≈ $10^{12}$ Pa·s, the annealing point. The strain point ($10^{13.5}$) is a bit lower.",
   "Where internal stress relaxes in minutes.", d=1)
MC('gl-11', r"Your fused silica sample's grade is unknown and you need $10^{-6}$ absolute index. Why does the grade matter?",
   r"OH, chlorine and thermal history differ by grade and shift the index at the $10^{-5}$ level",
   r"Only Type IV silica is transparent at 1550 nm, so the other grades can't be measured there",
   r"Grade sets the crystal orientation, which changes the birefringence",
   r"Grade determines the Sellmeier pole positions, which move by tens of nm",
   r"Different manufacturing routes leave different OH, Cl, impurities and $T_f$, and catalog indices differ between grades at the $10^{-5}$ level. You need to know (or measure) what you have, and compare with literature data for the **same** grade.",
   "What differs between Types I–IV?", d=2)
OR('gl-12', r"Explain the fictive temperature concept and how it explains the index drop after precision molding.",
   r"""Glass is a nonequilibrium material. On cooling, structure follows temperature until relaxation times exceed the experimental time scale; the structure freezes. $T_f$ is the temperature at which that frozen structure would be in equilibrium. Faster cooling freezes earlier: higher $T_f$. Density depends on $T_f$ (for normal glasses, higher $T_f$ → lower density), and with an unchanged UV edge, Kramers–Kronig/Lorentz–Lorenz say index follows density: $n=n_\text{ref}+\frac{\partial n}{\partial T_f}(T_f-T_{f,\text{ref}})$. Catalog values are for 2 K/h; molding cools at ~1000 K/h; $T_f$ rises, index drops, following $n=n_0+m\ln(h/h_0)$. TNM (τ₀, β, Δh, x from DSC; ∂n/∂T_f from temperature jumps) reproduced the measured values. Fused silica is anomalous.""",
   ['Glass is nonequilibrium; structure freezes', 'Definition of T_f', 'Cooling rate → T_f', 'T_f → density → n (UV edge fixed)', 'Log law with m < 0', 'TNM parameters from DSC and T-jumps', 'Silica exception'], d=3)

# =====================================================================
U('therm', 'Temperature dependence: dn/dT, expansion & cryogenics', '🌡️', "Physics of the thermo-optic coefficient, absolute vs relative dn/dT, optical path vs temperature, and what changes toward 77 K.")
L('therm-1', 'Why n changes with T', 8, r"""
# Two competing effects (Simmons & Potter §3.4.1.4)
Differentiate Lorentz–Lorenz (Prod'homme):
$$\frac{dn}{dT}=\frac{(n^2-1)(n^2+2)}{6n}\,(\varphi-\beta),\qquad \varphi=\frac{1}{\alpha_p}\frac{d\alpha_p}{dT},\ \ \beta=3\alpha_L .$$
- **Expansion** ($\beta$, volumetric CTE) lowers density → lowers $n$.
- **Polarizability growth** ($\varphi$) raises $n$; physically, the electronic resonances (band gap) shift red as $T$ rises (Ghosh's model writes $dn/dT$ in terms of the thermal expansion and the temperature shift of an effective excitonic gap).
- Low-CTE materials (fused silica): $dn/dT>0$. High-CTE glasses (phosphates, borates, fluorides like CaF₂, many plastics): $dn/dT<0$. Some change sign with temperature.

For fused silica near room temperature at 1550 nm, $dn/dT\approx8$–$10\times10^{-6}\ \text{K}^{-1}$ while $\beta\approx1.6\times10^{-6}\ \text{K}^{-1}$: the polarizability term dominates.

## Absolute vs relative
Catalogs often give **relative** dn/dT (index relative to air). In a vacuum cryostat you need **absolute**:
$$\frac{dn_\text{abs}}{dT}=n_\text{air}\frac{dn_\text{rel}}{dT}+n_\text{rel}\frac{dn_\text{air}}{dT},\qquad \frac{dn_\text{air}}{dT}\approx-0.93\times10^{-6}\ \text{K}^{-1}.$$
The difference is about $1.3\times10^{-6}\ \text{K}^{-1}$ for silica: not negligible.

## Optical path vs temperature
Optical path through a slab: $nL$. In vacuum,
$$\frac{1}{L}\frac{d(nL)}{dT}=\frac{dn}{dT}+n\alpha_L,$$
and for a sample-in/sample-out difference $(n-1)L$: $\frac{dn}{dT}+(n-1)\alpha_L$. Separating $dn/dT$ from expansion requires knowing $\alpha_L(T)$ or measuring $L(T)$.

## Cooling toward 77 K
- Both $dn/dT$ and CTE shrink as phonons freeze out. Fused silica's CTE falls through zero (roughly 170–190 K) and is slightly negative below; its $dn/dT$ drops several-fold by 77 K.
- Leviton & Frey (NASA Goddard, CHARMS prism refractometer) published temperature-dependent Sellmeier fits for fused silica and IR crystals from ~30 K to room temperature: essential reading, and the comparison point for your result.
- Temperature measurement and gradients dominate: you need $\delta T<\delta n/(dn/dT)$. At room temperature, $10^{-7}$ needs ~10 mK; at 77 K the smaller dn/dT relaxes this.
""")
NQ('th-1', r"Fused silica at 1550 nm: $n=1.444$, $dn/dT=9\times10^{-6}\ \text{K}^{-1}$, $\alpha_L=0.55\times10^{-6}\ \text{K}^{-1}$. How fast does the optical path $nL$ of a 10 mm sample change, in nm/K?", (9e-6+1.444*0.55e-6)*10e6, 'nm/K',
   r"$\frac{d(nL)}{dT}=L(dn/dT+n\alpha)=10\ \text{mm}\times(9+0.79)\times10^{-6}=97.9$ nm/K, about 0.063 waves/K at 1550 nm.", "L(dn/dT + nα); 10 mm = 10⁷ nm.", tol=0.01)
NQ('th-2', r"To keep the index error from temperature below $1\times10^{-7}$ with $dn/dT=9\times10^{-6}\ \text{K}^{-1}$, what temperature uncertainty (mK) can you allow?", 1e-7/9e-6*1000, 'mK',
   r"$\delta T=10^{-7}/9\times10^{-6}=0.011$ K = 11 mK, including gradients across the beam path.", "δT = δn/(dn/dT).", tol=0.01, d=1)
NQ('th-3', r"Prod'homme for fused silica: prefactor $0.512$, $dn/dT=9.0\times10^{-6}$, $\beta=1.65\times10^{-6}$ (all K⁻¹). What polarizability coefficient $\varphi$ does that imply, in units of $10^{-6}\ \text{K}^{-1}$?", (9.0e-6/0.512+1.65e-6)/1e-6, '×10⁻⁶ K⁻¹',
   r"$\varphi=\frac{dn/dT}{0.512}+\beta=17.6+1.65=19.2\times10^{-6}\ \text{K}^{-1}$. Polarizability growth outweighs expansion about 12:1.", "Solve for φ.", tol=0.01, d=3)
NQ('th-4', r"Difference between absolute and relative dn/dT for silica: $n_\text{rel}\,dn_\text{air}/dT$ with $n_\text{rel}=1.444$ and $dn_\text{air}/dT=-0.93\times10^{-6}$. Give it in units of $10^{-6}\ \text{K}^{-1}$.", 1.444*-0.93, '×10⁻⁶ K⁻¹',
   r"$1.444\times(-0.93)=-1.34\times10^{-6}\ \text{K}^{-1}$: absolute dn/dT is about 1.3 ppm/K lower than relative.", "Multiply.", tol=0.01)
MC('th-5', r"Why does CaF₂ have a negative dn/dT while fused silica's is positive?",
   r"CaF₂'s large expansion outweighs its polarizability rise; silica barely expands",
   r"CaF₂ is a crystal, and cubic crystals have negative dn/dT",
   r"CaF₂ absorbs at 1550 nm, which reverses the sign through Kramers–Kronig",
   r"Silica's index is set by OH, which increases with temperature",
   r"$dn/dT\propto\varphi-\beta$. CaF₂: $\alpha_L\approx18.9\times10^{-6}$, so $\beta\approx57\times10^{-6}$ beats φ. Silica: $\beta\approx1.6\times10^{-6}$, small next to φ.",
   "Compare β for each.", d=2)
MC('th-6', r"In a sample-in/sample-out vacuum measurement versus temperature, the measured quantity changes as $\frac{d}{dT}[(n-1)L]$. What extra information do you need to report dn/dT?",
   r"The sample's expansion $\alpha_L(T)$, or an independent measurement of $L(T)$",
   r"Nothing, since $(n-1)L$ changes only through $n$ at constant $L$",
   r"The group index of the sample at each temperature",
   r"The absolute frequency of the laser to better than 1 kHz",
   r"$\frac{d}{dT}[(n-1)L]=L[\frac{dn}{dT}+(n-1)\alpha_L]$. For silica $(n-1)\alpha_L\approx0.24\times10^{-6}$, a few % of dn/dT, so CTE data or a length measurement are needed.",
   "Expand the derivative.", d=2)
QI('q6115-143', 'n6115-10-1')

# =====================================================================
U('meas', 'Measuring refractive index: methods & limits', '📐', "Minimum deviation, V-block, Abbe, prism coupler, ellipsometry, Becke line, interferometric and low-coherence methods, and the air-index correction.")
L('meas-1', 'The classic methods', 9, r"""
# What each method measures and how well (Simmons & Potter §3.5.1)
| Method | Measures | Typical accuracy | Notes |
|---|---|---|---|
| **Minimum-deviation prism** | phase index, absolute | $\pm5\times10^{-6}$ with 0.5″ angles; ~$10^{-6}$ at national labs | needs a prism of the material; the gold standard (NIST, PTB, NASA CHARMS cryogenic) |
| **V-block (Hilger–Chance)** | index relative to the block | $\sim10^{-5}$ | fast; needs a calibrated block; used in glass plants and in the index-drop paper |
| **Abbe refractometer** | critical angle → $n$ | $\pm2\times10^{-4}$ | sample index below the prism's (1.6–1.8); needs contact liquid |
| **Prism coupler** | mode angles → film or bulk index | $\sim10^{-4}$–$5\times10^{-5}$ | works at 1550 nm; thin films and substrates |
| **Ellipsometry** | $\Psi,\Delta$ → $n,k$, thickness | model dependent | films; bulk with a known angle |
| **Becke line** | match to immersion oil | $\sim10^{-3}$ | powders, fragments; the line moves into the higher-index side as you raise focus |
| **Femtosecond transit time / low coherence** | group index × L | depends on L | white-light or OCT; gives $n_g$ |
| **Interferometry (fringes, Fabry–Pérot, scanning)** | $nL$ or $n_gL$ | can reach $<10^{-6}$ | needs $L$, or a scheme that separates $n$ and $L$ |

## Minimum deviation
For apex angle $A$ and minimum deviation $\delta$:
$$n=\frac{\sin\frac{A+\delta}{2}}{\sin\frac A2}.$$
Error propagation: $\frac{\partial n}{\partial\delta}=\frac{\cos\frac{A+\delta}{2}}{2\sin\frac A2}$, so a 1″ angle error is a few $10^{-6}$ in $n$. Measure both sides (rotate 180°) to get $2\delta$.

## Index of air
If any part of the beam path is in air: $n_\text{air}-1\approx2.7\times10^{-4}$ at 1550 nm (Ciddor/Edlén formulas), with $\partial n/\partial T\approx-0.93\times10^{-6}\ \text{K}^{-1}$, $\partial n/\partial P\approx+2.7\times10^{-9}\ \text{Pa}^{-1}$ and a small humidity term. Catalog indices are relative to air; vacuum avoids the correction entirely.

## Measuring n and thickness together
- **Low-coherence + confocal:** an OCT-type scan gives $n_gL$; the focus shift through the slab gives roughly $L/n$; together they give both (with dispersion corrections).
- **Rotating-plate (tilt) fringe counting:** fringe count vs angle depends on both $n$ and $L$.
- **Etalon/channel spectrum:** fringe spacing $\Delta\nu=c/2n_gL$.
- Covered in depth in the next unit.
""")
NQ('ms-1', r"Minimum-deviation measurement: $A=60.000°$, $\delta=37.50°$. What is $n$?", sin(radians((60+37.5)/2))/sin(radians(30)), '',
   r"$n=\sin48.75°/\sin30°=0.75184/0.5=1.50368$.", "n = sin((A+δ)/2)/sin(A/2).", tol=0.00002, d=1)
NQ('ms-2', r"A minimum-deviation prism has apex angle $A=60.000°$ and minimum deviation $\delta=37.50°$, with $n=\sin\frac{A+\delta}{2}/\sin\frac A2$. How much does a 1 arcsecond error in $\delta$ change $n$? Give it in units of $10^{-6}$.", cos(radians(48.75))/(2*sin(radians(30)))*radians(1/3600)/1e-6, '×10⁻⁶',
   r"$\partial n/\partial\delta=\cos48.75°/(2\sin30°)=0.659$ per radian. 1″ = $4.85\times10^{-6}$ rad, so $\delta n=3.2\times10^{-6}$.", "Differentiate, then convert arcsec to rad.", tol=0.02, d=2)
NQ('ms-3', r"A 10.000 mm fused-silica etalon shows fringes (transmission maxima) every 10.25 GHz in a frequency scan. What group index does that imply? ($\Delta\nu=c/2n_gL$)", 299792458/(2*0.01*10.25e9), '',
   r"$n_g=c/(2L\Delta\nu)=2.998\times10^8/(2\times0.01\times1.025\times10^{10})=1.4624$.", "Solve for n_g.", tol=0.0002)
MC('ms-4', r"Why is the minimum-deviation prism method considered the reference for absolute index?",
   r"It needs only angles, which are traceable with sub-arcsecond accuracy",
   r"It needs no sample preparation and works on any shape of sample",
   r"It measures the group index directly, which is free of dispersion errors",
   r"It compares the sample with a standard reference glass whose index is defined by international agreement",
   r"Index follows from two angles (apex and deviation) through Snell's law; angles are measured on precision goniometers. No length or reference index is needed. The cost is needing a well-made prism.",
   "What quantities enter the formula?")
MC('ms-5', r"An Abbe refractometer cannot measure a silicon sample. Why?",
   r"The sample's index must be below the prism's (≈1.6–1.8) for a critical angle to exist",
   r"Silicon absorbs the visible light the refractometer uses, so no shadow edge is ever seen",
   r"Silicon is birefringent, so the shadow edge splits and can't be read",
   r"Silicon is too hard to polish flat enough for optical contact",
   r"The method uses total internal reflection from the prism into the sample; that needs $n_\text{sample}<n_\text{prism}$. (Silicon also absorbs visible light, but the index limit applies first.)",
   "Critical angle requires going from high to low index.")
NQ('ms-6', r"Lab air drifts by 1 K during a measurement in air. What index change of the air results, in units of $10^{-7}$?", 0.93e-6*1/1e-7, '×10⁻⁷',
   r"$0.93\times10^{-6}\times1=9.3\times10^{-7}$. If the air path differs between arms (e.g., sample in/out in air), that's an error far above $10^{-7}$. Vacuum removes it.", "dn/dT of air.", tol=0.01, d=1)
MC('ms-7', r"In the Becke line test, as you raise the microscope focus above a grain immersed in oil, the bright line moves…",
   r"into the medium with the higher index",
   r"into the medium with the lower index",
   r"away from both media toward the field edge",
   r"nowhere, since it appears only near an index match",
   r"The interface acts like a weak lens; light concentrates on the higher-index side above focus. When the line vanishes, oil and grain match.",
   "Higher index concentrates light.")

# =====================================================================
U('metro', 'Absolute index & thickness metrology at 1550 nm', '🎯', "The n·L problem, fringe order, separating n and L, and building an error budget toward 10⁻⁶–10⁻⁷.")
L('metro-1', 'The n·L problem', 9, r"""
# Every transmission interferometer measures a product
Light through a slab of thickness $L$ picks up phase $\varphi=2\pi\nu nL/c$. Comparing with the same path in vacuum (sample in vs out):
$$\Delta\text{OPD}=(n-1)L .$$
So index needs **length**, and the error propagates as
$$\delta n=\frac{\delta(\Delta\text{OPD})}{L}\ \oplus\ (n-1)\frac{\delta L}{L}\ \oplus\ (n-1)\frac{\delta\nu}{\nu}.$$
For fused silica, $L=10$ mm, $n-1=0.444$:
- $\delta n=10^{-7}$ needs $\delta(\Delta\text{OPD})\le1$ nm **and** $\delta L\le2.3$ nm.
- A good micrometer (±1 µm) limits you to $4\times10^{-5}$. That's why the **independent, in-situ length measurement** is the heart of the problem.
- Frequency: $\delta\nu/\nu\le2.3\times10^{-7}$, i.e. ≈43 MHz at 193 THz. A comb-locked laser is far better; a free-running one isn't.

## Fringe order
A phase meter gives only the fraction of a fringe. $(n-1)L/\lambda\approx2865$ fringes for 10 mm of silica at 1550 nm: you need the **integer** too.
- **Synthetic wavelength:** measuring at two frequencies $\Delta\nu$ apart gives a phase difference that wraps every $\Lambda=c/\Delta\nu$ of OPD. Successively larger $\Delta\nu$ (excess fractions, à la gauge-block interferometry) bootstraps the order. 100 GHz → 3 mm.
- **Frequency scanning:** $d\varphi/d\nu=2\pi(n_g-1)L/c$ (for in/out), so a scan gives a **group** OPD. Convert to phase using dispersion (and its uncertainty).
- **Prior knowledge:** if $n$ is known to $\ll\lambda/(2L)$ from the literature (≈$8\times10^{-5}$ for 10 mm), you can pick the integer directly. A good literature value plus a micrometer may be enough to fix the order; then the phase fraction gives the fine value.

## Ways to get L in situ
1. **Platen / step-height geometry** (gauge-block style): sample on a reflective platen; one beam measures to the top surface vs the platen (a vacuum step = $L$), another passes through the glass to the platen ($nL$). Both from the same interferometer and laser.
2. **Etalon echo:** the doubly reflected beam inside the slab delays by $2n_gL$ (group), giving $n_gL$ from the same beam that gives $(n-1)L$. Two equations, but they involve $n$ and $n_g$, so dispersion ($n_g-n=-\lambda\,dn/d\lambda$) must be known well.
3. **Mechanical length at room temperature + CTE** to transfer to 77 K: limited by the CTE integral's uncertainty.
4. **Dual-comb or multi-wavelength ranging** of the two faces: absolute distance to each surface.
""")
L('metro-2', 'Building the error budget', 8, r"""
# Sum independent terms in quadrature
$$u_c(n)=\sqrt{\sum_i\left(\frac{\partial n}{\partial x_i}u(x_i)\right)^2}$$
(GUM). List every input; estimate its sensitivity coefficient and uncertainty; find the dominant ones; attack those first.

| Source | Sensitivity | Notes |
|---|---|---|
| OPD / phase | $1/L$ | phase noise, detector nonlinearity, periodic (cyclic) error, polarization leakage |
| Length $L$ | $(n-1)/L$ | the hard one; in situ at temperature |
| Laser frequency | $(n-1)/\nu$ | negligible with comb lock |
| Temperature | $dn/dT$ | sensor calibration, gradients, self-heating |
| Tilt of sample | $\approx(n-1)\theta^2/2n$ fractional | cosine-type error |
| Etalon ghosts | $\sim R$ rad of phase | uncoated faces, 3.3% each |
| Wedge / non-parallelism | beam position matters | maps thickness variation into OPD |
| Inhomogeneity | ppm across aperture | beam samples a small region |
| Birefringence | nm/cm | define polarization |
| Air | $2.7\times10^{-4}$ | none in vacuum; residual gas at cryo is negligible |
| Gouy phase / beam divergence | depends on beam | slab inside a focused beam shifts the phase |
| Surface layers | nm-scale | polishing-damaged or hydrated layers |

[[widget:nbudget]]

## Validation, not just budgets
Independent checks catch what a budget misses: a sample of known index (a well-characterized silica reference), swapping in a different piece of the same glass, different thicknesses (a thickness series separates surface effects), reversing the sample, repeating after thermal cycles.
""")
NQ('mt-1', r"Sample in/out in vacuum: $L=10.0000$ mm and $\Delta\text{OPD}=4.44024$ mm. What is $n$?", 1+4.44024/10.0, '',
   r"$n=1+\Delta\text{OPD}/L=1+0.444024=1.444024$.", "n = 1 + ΔOPD/L.", tol=0.000002, d=1)
NQ('mt-2', r"For $L=10$ mm of silica, what length uncertainty (nm) gives an index uncertainty of $1\times10^{-7}$?", 1e-7*10e6/0.444, 'nm',
   r"$\delta L=\delta n\,L/(n-1)=10^{-7}\times10^7\ \text{nm}/0.444=2.25$ nm.", "δn = (n−1)δL/L.", tol=0.01)
NQ('mt-3', r"With a ±1 µm micrometer measurement of a 10 mm silica sample, what is the resulting index uncertainty? Give it in units of $10^{-5}$.", 0.444*1e-3/10/1e-5, '×10⁻⁵',
   r"$0.444\times(1\ \mu\text{m}/10\ \text{mm})=4.4\times10^{-5}$.", "Same formula, δL = 1 µm.", tol=0.01, d=1)
NQ('mt-4', r"What laser-frequency error (MHz) gives $\delta n=1\times10^{-7}$ for silica at 193.4 THz? ($\delta n=(n-1)\delta\nu/\nu$)", 1e-7/0.444*193.4e12/1e6, 'MHz',
   r"$\delta\nu=10^{-7}\times193.4\times10^{12}/0.444=43.6$ MHz. A GPS-referenced comb lock is better by many orders; a free-running laser drifting 600 MHz to 1 GHz is not.", "Solve for δν.", tol=0.01)
NQ('mt-5', r"How many fringes of $(n-1)L$ does 10 mm of silica ($n-1=0.444024$) contain at 1550 nm?", 0.444024*10e-3/1.55e-6, 'fringes',
   r"$4.44024\times10^{-3}/1.55\times10^{-6}=2864.7$. The phase meter sees 0.7; you must find 2864.", "(n−1)L/λ.", tol=0.0005, d=1)
NQ('mt-6', r"Synthetic wavelength (in OPD) for two frequencies 100 GHz apart, $\Lambda=c/\Delta\nu$, in mm?", 299792458/100e9*1000, 'mm',
   r"$3\times10^8/10^{11}=3.0$ mm. A 50 GHz step gives 6 mm, unambiguous over the whole 4.44 mm in/out OPD.", "Λ = c/Δν.", tol=0.01, d=1)
NQ('mt-7', r"A 10 mm silica slab is tilted by angle θ in the beam. The fractional error in $(n-1)$ is about $\theta^2/2n$. What tilt (mrad) keeps the index error below $10^{-7}$? ($n=1.444$; set $(n-1)\theta^2/2n=10^{-7}$)", sqrt(2*1.444*1e-7/0.444)*1000, 'mrad',
   r"$\theta=\sqrt{2n\,\delta n/(n-1)}=\sqrt{2(1.444)(10^{-7})/0.444}=8.1\times10^{-4}$ rad = 0.81 mrad (≈2.8 arcmin). Align by back-reflection.", "Solve for θ.", tol=0.01, d=2)
NQ('mt-8', r"Your budget has independent terms of $3\times10^{-7}$ (length), $2\times10^{-7}$ (OPD) and $1\times10^{-7}$ (temperature). Combined standard uncertainty, in units of $10^{-7}$?", sqrt(3**2+2**2+1**2), '×10⁻⁷',
   r"$\sqrt{9+4+1}=3.74\times10^{-7}$. Length dominates; halving it gives 2.45.", "Root-sum-square.", tol=0.005, d=1)
NQ('mt-9', r"Etalon-echo approach: in/out gives $A=(n-1)L=4.44024$ mm; the echo gives $B=n_gL=14.62596$ mm; dispersion gives $n_g-n=0.018572$. Solve $L=(B-A)/(1+(n_g-n))$, in mm.", (14.62596-4.44024)/(1+0.018572), 'mm',
   r"$B-A=(n_g-n+1)L$, so $L=10.18572/1.018572=10.0000$ mm. Then $n=1+A/L$.", "Subtract the two equations.", tol=0.00001, d=3)
NQ('mt-10', r"In the etalon-echo method for 10 mm fused silica ($n-1=0.444$, $n_g-n=0.018572$), the index error from dispersion is $\delta n\approx\frac{n-1}{1+(n_g-n)}\,\delta(n_g-n)$. What dispersion uncertainty $\delta(n_g-n)$ keeps $\delta n\le10^{-7}$? Give it in units of $10^{-7}$.", 1e-7*(1+0.018572)/0.444/1e-7, '×10⁻⁷',
   r"$\delta(n_g-n)=10^{-7}\times1.0186/0.444=2.3\times10^{-7}$. That requires $dn/d\lambda$ to about $1.5\times10^{-7}\ \mu\text{m}^{-1}$ (since $n_g-n=-\lambda\,dn/d\lambda$): the dispersion slope has to be measured, e.g. from echo delays across the comb span, not taken from a catalog.", "Rearrange.", tol=0.02, d=3)
MC('mt-11', r"Why does the platen (step-height) geometry avoid the dispersion problem of the etalon-echo method?",
   r"Both are phase readings at one frequency: the vacuum step gives $L$, the glass path $nL$",
   r"The platen reflection carries the group delay, which removes the phase ambiguity",
   r"It uses white light, so dispersion averages out over the bandwidth",
   r"The platen is in contact with the sample, so the thickness is fixed mechanically and needn't be measured",
   r"Step height in vacuum is a pure length ($L$) and the path through the glass to the platen is $nL$, both read as phase at one locked frequency. No group index enters. (Contact/wringing layer thickness and platen flatness become the new error terms.)",
   "Which quantities does each beam measure?", d=3)
MC('mt-12', r"Which validation step best detects a surface-layer or polishing-related error that your budget missed?",
   r"Measure a thickness series of the same material: a surface effect doesn't scale with $L$",
   r"Repeat the same measurement many times to reduce the statistical error of the mean",
   r"Change the laser power to see whether the index depends on intensity",
   r"Measure at a second temperature to check the sign of dn/dT",
   r"A fixed offset in OPD from surfaces gives an apparent index error ∝ 1/L. Plotting OPD vs L separates the bulk slope from the intercept. Repetition only reduces random error.",
   "What scales with L and what doesn't?", d=2)
MC('mt-13', r"Literature index for your silica is known to ±$2\times10^{-5}$ and you measure the phase fraction of $(n-1)L$ for $L=10$ mm. Can you fix the fringe order from the literature value alone?",
   r"Yes: ±$2\times10^{-5}$ is ±0.13 fringe, well inside ±0.5 fringe",
   r"No: you need the literature value to ±$10^{-7}$ to pick the order",
   r"Yes, but only if the laser is scanned over 100 GHz as well",
   r"No: the fringe order can only come from a wavemeter reading",
   r"Fringe-order uncertainty = $\delta n\,L/\lambda=2\times10^{-5}\times10^{-2}/1.55\times10^{-6}=0.13$. Below 0.5, so the integer is unambiguous, provided $L$ is also known well enough: $\delta L(n-1)/\lambda<0.5$ → $\delta L<1.7\ \mu$m.",
   "Convert δn to fringes.", d=3)
OR('mt-14', r"Your committee asks: 'What limits your absolute index accuracy, and what's your plan to reach 10⁻⁶?' Answer for a 10 mm fused-silica sample at 1550 nm, 300 K to 77 K.",
   r"""Index comes from $(n-1)L$: δn = δOPD/L ⊕ (n−1)δL/L ⊕ (n−1)δν/ν ⊕ (dn/dT)δT ⊕ systematic terms. Frequency is negligible (GPS-referenced comb; 43 MHz would already be 10⁻⁷). For 10⁻⁶: OPD to 10 nm and L to 22 nm, in situ at temperature. Micrometer (±1 µm → 4×10⁻⁵) only fixes the fringe order. Length plan: platen/step-height geometry or etalon-echo with measured dispersion; check with a thickness series. OPD: lock-in phase with I/Q, average etalon ghosts over an FSR or wedge/AR, align tilt < a few mrad, define polarization (stress birefringence nm/cm), stress-free mount. Temperature: calibrated sensor on the sample, gradients < 0.1 K at 300 K (looser at 77 K). Validate with a known sample and a second piece, repeat after cycles, compare with Leviton & Frey. Uncertainty per GUM.""",
   ['Index needs L: (n−1)L', 'Sensitivity numbers for OPD, L, ν', 'Micrometer only fixes fringe order', 'In-situ length plan', 'Systematics: ghosts, tilt, birefringence, mount', 'Temperature requirement', 'Validation and GUM budget'], d=3)

# =====================================================================
U('cand', 'Candidacy oral practice: index & materials', '🎓', "Committee-style questions that tie the physics to your project.")
OR('cd-1', r"Why measure index at 1550 nm, and why start with fused silica?",
   r"""1550 nm: mature, low-cost telecom sources, detectors, fiber components, EDFAs, and frequency combs with GPS-traceable teeth; it's in the transparency window of many IR materials (silica, Si, GaAs, chalcogenides) and relevant to IR astronomical instruments. Fused silica: isotropic, very homogeneous, low CTE, well characterized (Malitson, Leviton & Frey cryogenic data) so the result can be validated; cheap and available with good polish; uncoated reflectance only 3.3%. Then transfer the method to other 1550-transparent materials.""",
   ['Telecom components and combs', 'Traceable frequency', 'Transparency of target materials', 'Silica: isotropic, homogeneous, low CTE', 'Literature data for validation', 'Method transfers'], d=2)
OR('cd-2', r"Explain physically why fused silica's index increases with temperature while CaF₂'s decreases.",
   r"""Lorentz–Lorenz differentiated: $dn/dT\propto(\varphi-\beta)$. Expansion lowers density (β, volumetric CTE) and lowers n; the polarizability (electronic resonances red-shifting, band gap shrinking, plus the IR oscillators) rises with T and raises n. Silica: β ≈ 1.6×10⁻⁶ K⁻¹, tiny, so φ wins (dn/dT ≈ +9×10⁻⁶). CaF₂: β ≈ 57×10⁻⁶ K⁻¹ dominates, dn/dT negative (≈ −10×10⁻⁶). Toward cryogenic temperatures both terms shrink as phonons freeze out.""",
   ['Lorentz–Lorenz / Prod\'homme', 'Expansion lowers n', 'Polarizability rises (gap shift)', 'Silica: low β', 'CaF₂: high β', 'Cryogenic freeze-out'], d=2)
OR('cd-3', r"A committee member who works on transparent ceramics asks: 'Could your method measure a polycrystalline ceramic? What would go wrong?'",
   r"""In principle yes if it's transparent at 1550 nm. Issues: residual porosity and second phases scatter (Mie), reducing contrast and adding phase noise; for non-cubic ceramics, grain birefringence scrambles polarization and gives a speckle-like phase; index inhomogeneity at grain/dopant level averages over the beam; grain boundaries may have different composition. Cubic ceramics (YAG, spinel, Y₂O₃) are fine if fully dense (porosity ≲0.01%). Need parallel polished faces, check scattering loss and depolarization first, use a larger beam to average, and compare with single-crystal values.""",
   ['Scattering from pores', 'Birefringent grains if non-cubic', 'Inhomogeneity / averaging', 'Cubic and dense ceramics OK', 'Pre-checks: loss, depolarization', 'Compare with single crystal'], d=3)
OR('cd-4', r"Derive the relation between phase index and group index and say which one each of your measurements returns.",
   r"""$k=n\omega/c$; group velocity $v_g=d\omega/dk$ → $n_g=c\,dk/d\omega=n+\omega\,dn/d\omega=n-\lambda\,dn/d\lambda$. Fixed-frequency phase (locked laser, sample in/out) returns $(n-1)L$ (phase index). Frequency scanning (dφ/dν), fringe spacing of the sample etalon, time of flight or white-light/OCT return group quantities ($n_gL$ or $(n_g-1)L$). For silica at 1550 nm, $n_g-n\approx0.0186$; conversion needs dispersion known to the target accuracy.""",
   ['k = nω/c', 'n_g = n + ω dn/dω = n − λ dn/dλ', 'Phase measurement → n', 'Scanning / FSR / time of flight → n_g', 'Magnitude 0.0186', 'Dispersion needed to convert'], d=2)
OR('cd-5', r"What is the Kramers–Kronig relation and how would you use it to argue whether a measured index change is real?",
   r"""Causality + linearity → χ(ω) analytic in the upper half plane → $n(\omega)-1=\frac2\pi\mathcal P\int\frac{\omega'\kappa(\omega')}{\omega'^2-\omega^2}d\omega'$. Index at a transparent frequency is set by absorption elsewhere, mainly the nearest strong edge (UV for silica). A change in n must come with a change in absorber density or a shift of absorption. So check: did density change (thermal history, T_f; thermal expansion), or did the UV/IR edge move (temperature, composition, radiation damage)? If neither could happen, suspect a measurement artifact.""",
   ['Causality and linearity', 'Formula', 'Nearest absorption dominates', 'Change needs density change or edge shift', 'Use as a sanity check'], d=2)
OR('cd-6', r"How do you know the temperature of your sample to 10 mK at 300 K and what's different at 77 K?",
   r"""Calibrated sensor (Pt RTD or Si diode / Cernox with calibration traceable to ITS-90) mounted on or in a dummy of the same material close to the beam path; four-wire measurement, low excitation to avoid self-heating; radiation shielding; wait for equilibrium and measure gradients with two sensors; check fixed points (77 K LN₂ boiling point at known pressure, ice point). At 77 K dn/dT is smaller so δT tolerance loosens, but thermal contact, radiative loads from warmer surfaces, and lag between sensor and sample matter more; CTE goes negative in silica, changing mounting stresses.""",
   ['Calibrated, traceable sensor', 'Placement near beam, same material', 'Four-wire, low excitation', 'Gradients and equilibrium', 'Fixed-point checks', '77 K: smaller dn/dT, contact and radiation issues'], d=2)
OR('cd-7', r"Why does a comb-referenced laser matter if the index only depends on the laser frequency through (n−1)δν/ν?",
   r"""Strictly, 10⁻⁷ needs only ~43 MHz knowledge of ν for a 10 mm sample. But the comb gives (1) a stable frequency, so the phase drift isn't laser drift; (2) known frequency steps for synthetic-wavelength fringe-order determination and dispersion measurement across the comb span (n_g, dn/dλ); (3) traceability for the SI-length scale used in the length measurement; (4) the ability to hop between known teeth to scan with a known frequency axis. The drift of a free-running laser (hundreds of MHz to GHz) is also directly a phase noise in an unequal-path interferometer.""",
   ['43 MHz is enough for ν itself', 'Stability for phase', 'Known steps for fringe order', 'Dispersion across comb span', 'Traceable length scale', 'Unequal-path phase noise'], d=3)
OR('cd-8', r"Your result for the index of fused silica differs from Leviton & Frey by 3×10⁻⁵. How do you decide whether you're wrong?",
   r"""First, is it the same material? Grade (Type I–IV), OH, Cl, thermal history and $T_f$ can account for 10⁻⁵ differences; get the manufacturer and melt data. Compare your uncertainty budget with theirs (CHARMS quotes ~10⁻⁵-level absolute uncertainty). Check absolute vs relative (air), temperature scale, wavelength (vacuum vs air wavelength!), and phase vs group index. Then test your method: a second piece, a thickness series, a known reference sample, reversing the sample, repeat after cycling. If those agree internally and the difference persists, report it as a material difference with stated uncertainty.""",
   ['Same grade and history?', 'Compare uncertainty budgets', 'Air vs vacuum, temperature scale, vacuum wavelength', 'Phase vs group', 'Internal validation tests', 'Report with uncertainty'], d=3)
MC('cd-9', r"A committee member asks the vacuum wavelength of your locked laser at 193.414 THz. What is it?",
   r"1550.0 nm, from $\lambda=c/\nu$ with $c=299\,792\,458$ m/s",
   r"1549.6 nm, because $\lambda$ is quoted in air with $n_\text{air}=1.00027$",
   r"1550.4 nm, because the comb adds $f_\text{ceo}$ to the frequency",
   r"2.23 µm, because $\lambda=c/2\nu$ in a round-trip interferometer",
   r"$299792458/193.414\times10^{12}=1.5500\ \mu$m (vacuum). Air wavelength would be shorter by $n_\text{air}$: 1549.58 nm. Mixing air and vacuum wavelengths is a 2.7×10⁻⁴ mistake.",
   "λ = c/ν in vacuum.", d=1)
NQ('cd-10', r"Air vs vacuum wavelength: by how many nm does the air wavelength of 1550.000 nm (vacuum) differ if $n_\text{air}-1=2.7\times10^{-4}$?", 1550*2.7e-4/(1+2.7e-4), 'nm',
   r"$\lambda_\text{air}=\lambda_0/n_\text{air}$, difference $\approx1550\times2.7\times10^{-4}=0.42$ nm. Always state which.", "λ₀(n−1)/n.", tol=0.01, d=1)
