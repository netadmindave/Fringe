# Focus-friendly rewrites, part 2.
BODY('aniso-1', r"""
# When the index depends on direction
In glass, light sees the same index whichever way it travels or however it's polarized. In many crystals it doesn't. That's **anisotropy**, and the index difference is **birefringence**.

# The index ellipsoid
Picture a stretched sphere:
$$\frac{x^2}{n_x^2}+\frac{y^2}{n_y^2}+\frac{z^2}{n_z^2}=1$$
- $x$, $y$, $z$ = the crystal's principal axes.
- $n_x$, $n_y$, $n_z$ = the index for light polarized along each axis.

For any direction of travel, slice the ellipsoid perpendicular to it. The slice is an ellipse; its two half-axes are the two indices that light can have.

# Three kinds of material
- **Isotropic:** glasses and cubic crystals (CaF₂, YAG, spinel, ZnSe, fused silica). One index.
- **Uniaxial:** two of the three are equal. **Ordinary** index $n_o$ and **extraordinary** index $n_e$.
  - Crystalline quartz: $n_e-n_o\approx+0.009$ (visible), about 0.0085 at 1550 nm.
  - Sapphire: about −0.008. Calcite: about −0.17. Lithium niobate: about −0.08.
- **Biaxial:** all three different.

# Stress makes glass birefringent
Squeeze an isotropic material and it becomes uniaxial along the stress direction:
$$\Delta n=K\sigma,\qquad \text{OPD}=K\sigma L$$
- $\Delta n$ = index difference between the two polarizations.
- $K$ = **stress-optic coefficient**, in Brewsters (1 B = $10^{-12}$ Pa⁻¹). Fused silica about 3.5 B; N-BK7 about 2.8 B.
- $\sigma$ = stress (Pa); $L$ = path length; OPD = optical path difference between the two polarizations.

Glass makers quote leftover stress as **nm/cm**: OPD per centimeter of glass. Precision-annealed glass has a few nm/cm.

:::warn Why you care
5 nm/cm through a 1 cm sample is 5 nm of path difference between polarizations. For one polarization that's an index error of $5\times10^{-7}$. Mounts and uneven cooling add more.

What to do: stress-free mounts, one well-defined polarization, and check the sample between crossed polarizers.
:::

# Twisting the polarization
- **Optical activity** (crystalline quartz, sugars): polarization rotates as light travels, $\theta=\pi(n_L-n_R)L/\lambda$. Here $n_L$, $n_R$ are the indices for left- and right-circular light. Quartz: about 21.7°/mm at 589 nm. Fused silica: none.
- **Faraday rotation:** a magnetic field $B$ rotates polarization by $\theta=VBL$ ($V$ = Verdet constant). It **doesn't undo** on the way back, which is how optical isolators work.
""")

BODY('nl-1', r"""
# Index that depends on light power
At low power, the polarization $P$ is proportional to the field $E$. At high power, extra terms appear:
$$P=\varepsilon_0\left(\chi^{(1)}E+\chi^{(2)}E^2+\chi^{(3)}E^3+\dots\right)$$
- $\varepsilon_0$ = vacuum permittivity.
- $\chi^{(1)}$ = ordinary (linear) susceptibility; $\chi^{(2)}$, $\chi^{(3)}$ = second- and third-order susceptibilities.

# Second order: only in some crystals
- $\chi^{(2)}$ is **zero** in materials with inversion symmetry: glass, silicon, many cubic crystals.
- Crystals without it (LiNbO₃, KTP, BBO, GaAs) allow frequency doubling and the **Pockels effect**: an applied voltage changes the index.
- In LiNbO₃: $\Delta n=-\tfrac12n_e^3r_{33}E$, where $n_e$ = extraordinary index, $r_{33}\approx31$ pm/V = electro-optic coefficient, $E$ = applied field. That's how phase and intensity modulators work.

# Third order: every material
The **Kerr effect**: index grows with intensity $I$:
$$n=n_0+n_2I$$
- $n_0$ = normal index; $n_2$ = **Kerr coefficient** (m²/W).
- Fused silica: $n_2\approx2.7\times10^{-20}$ m²/W.
- Matters in your comb's fiber laser (self-phase modulation, solitons), not in your sample.

:::tip Scale check for your bench
10 mW in a 1 mm beam is $I\approx1.3\times10^4$ W/m². Then $n_2I\approx3\times10^{-16}$. Completely negligible.

A bigger worry at any power is heating from absorption (thermal lensing), and even that is tiny in silica at 1550 nm.
:::
""")

BODY('glass-1', r"""
# A frozen liquid
Glass is a liquid that was cooled too fast to crystallize. Its atoms are arranged randomly, like a snapshot of the liquid.

# The ingredients
- **Network formers** (SiO₂, B₂O₃, GeO₂, P₂O₅) build the connected framework.
- **Modifiers** (Na₂O, K₂O, CaO, BaO) break bonds in the network. Result: lower melting temperature, more thermal expansion, usually higher index.
- **Intermediates** (Al₂O₃, TiO₂, PbO, ZnO) can do either job. PbO, La₂O₃, TiO₂ and Nb₂O₅ raise index and dispersion.

**Crowns vs flints** (Schott's rule): crowns have Abbe number above 55 (or above 50 if $n_d>1.60$); flints are below.

# How thick is the liquid? Viscosity landmarks
Viscosity $\eta$ is measured in Pa·s (water ≈ $10^{-3}$).

| Name | $\eta$ (Pa·s) | What happens |
|---|---|---|
| Working point | $10^3$ | soft enough to shape |
| Softening point | $10^{6.6}$ | sags under its own weight |
| Annealing point | $10^{12}$ | stress relaxes in minutes; about $T_g$ |
| Strain point | $10^{13.5}$ | stress relaxes in hours; effectively solid below |

$T_g$ = the **glass transition temperature**, where the liquid becomes a glass.

# Fictive temperature
As the melt cools, its structure keeps up with the temperature for a while. Eventually it moves too slowly and **freezes**.

The **fictive temperature** $T_f$ is the temperature at which the frozen structure would be in balance.
- **Faster cooling** → structure freezes earlier → **higher** $T_f$.
- **Slower cooling** → lower $T_f$.

# Why it matters: the index remembers
Density and index depend on the frozen structure, so on $T_f$:
$$n=n_\text{ref}+\frac{\partial n}{\partial T_f}\,(T_f-T_{f,\text{ref}})$$
- $n_\text{ref}$ and $T_{f,\text{ref}}$ = index and fictive temperature of a reference piece.
- $\partial n/\partial T_f$ = how much the index changes per kelvin of fictive temperature.

Two pieces of the same glass with different cooling histories have different indices.
""")

BODY('glass-2', r"""
# The puzzle
Lenses made by precision molding come out with a **lower** index than the catalog says. Why?

# The answer: cooling rate
- Catalog values are measured after slow cooling at **2 K/h**.
- Molding cools at about **1000 K/h**.
- Faster cooling → higher fictive temperature → lower density → lower index (for normal glasses).

The index follows a simple **log law**:
$$n_d(h_x)=n_d(h_0)+m_{nd}\ln\frac{h_x}{h_0}$$
- $n_d$ = index at 587.6 nm.
- $h_0$ = reference cooling rate (2 K/h); $h_x$ = the cooling rate you used.
- $m_{nd}$ = the slope, **negative** for normal glasses.
- Each factor of 10 in cooling rate shifts the index by the same amount.

# What Fotheringham et al. (2008) did
1. Took two Schott molding glasses: P-SK57 (a crown) and P-LaSF47 (a flint).
2. Cooled samples at 9.6, 47 and 236 K/h and measured $n_d$ with a V-block refractometer ($10^{-5}$ precision).
3. Predicted the same results with a glass-relaxation model (TNM, below).

# The TNM model in plain words
The **Tool–Narayanaswamy–Moynihan** model tracks how the fictive temperature $T_f$ relaxes toward the actual temperature $T$:
$$\tau=\tau_0\exp\!\left[\frac{\Delta h}{R}\left(\frac{x}{T}+\frac{1-x}{T_f}\right)\right]$$
- $\tau$ = how long the structure takes to relax.
- $\tau_0$ = a time scale; $\Delta h$ = activation energy; $R$ = gas constant (8.314 J/(mol·K)).
- $x$ = how much $\tau$ depends on the real temperature vs the frozen structure (0 to 1).
- The relaxation isn't a simple exponential; a stretching exponent $\beta$ describes its shape.

**Where the numbers came from:**
- The four parameters ($\tau_0$, $\beta$, $\Delta h$, $x$) from **DSC** (heat-flow) scans.
- $\partial n_d/\partial T_f$ from **temperature-jump** experiments: about $-1.17\times10^{-4}$ K⁻¹ (P-LaSF47) and $-6.7\times10^{-5}$ K⁻¹ (P-SK57).

# Results
- Model and measurement agreed within the error.
- The log law held up to 236 K/h.
- The UV absorption edge didn't move, so by Kramers–Kronig the change is a pure density effect.

:::warn Fused silica is the exception
Its density **rises** with fictive temperature over the usual range, so it doesn't follow this trend.
:::

# What it means for you
- Two pieces of "the same" glass can differ by $10^{-5}$ to $10^{-4}$. **Measure your own piece and record its history.**
- Don't heat a characterized sample near its annealing range.
- At room temperature and below, silica's structure is frozen, so cycling 300 K ↔ 77 K should be reversible. That's worth checking: measure, cycle, measure again.
""")

BODY('glass-3', r"""
# Not all fused silica is the same
Four manufacturing routes give four types.

| Type | How it's made | OH (water) content | Notes |
|---|---|---|---|
| I | electrically melted natural quartz | low (about 5–20 ppm) | some metal impurities and bubbles |
| II | flame-melted natural quartz | about 100–400 ppm | |
| III | synthetic: burning SiCl₄ in a flame | high (about 1000 ppm) | very pure, UV grade (Corning 7980, Suprasil 1/2) |
| IV | synthetic, then dried | below about 1 ppm | IR grade, no OH bands (Suprasil 300/3001) |

ppm = parts per million.

- Index, dn/dT, homogeneity and stress all differ by type, OH content, chlorine and thermal history.
- **Homogeneity** grades range from about 1 ppm to tens of ppm index variation across a piece.

:::tip For your project
Find out which grade your cryogenic sample is, and compare only with literature values for the same grade.
:::

# Crystals
- One continuous crystal lattice: defined composition, very uniform.
- Often birefringent (sapphire, quartz). Cubic ones (CaF₂, YAG, spinel) aren't.

# Transparent ceramics
Many tiny crystals pressed and heated together (sintered), often finished by hot isostatic pressing (HIP). Examples: YAG, spinel (MgAl₂O₄), ALON, Y₂O₃.

To be transparent they need three things:
1. **Cubic crystals** (or grains much smaller than the wavelength). Otherwise each grain has a different index for a given polarization, and every grain boundary scatters.
2. **Almost no pores**: porosity well below 0.01–0.1%. A pore is a big index step, so it scatters strongly.
3. **Clean grain boundaries** with no second phases.

Why bother: bigger sizes and more doping than single crystals, and they're mechanically strong (armor windows, IR domes, laser materials).
""")

BODY('therm-1', r"""
# Two effects fight
When glass warms, two things change its index (Prod'homme, from Lorentz–Lorenz):
$$\frac{dn}{dT}=\frac{(n^2-1)(n^2+2)}{6n}\,(\varphi-\beta)$$
- $dn/dT$ = index change per kelvin.
- $\beta$ = **volumetric thermal expansion** coefficient ($=3\alpha_L$, where $\alpha_L$ is the linear expansion coefficient). Expansion lowers density, so it **lowers** $n$.
- $\varphi$ = how fast the **polarizability** grows with temperature. Warming shifts the electronic resonances toward your wavelength, so it **raises** $n$.

# Who wins?
- **Low-expansion materials** (fused silica): polarizability wins, dn/dT is **positive**. Silica at 1550 nm: about 8–10×10⁻⁶ K⁻¹, while $\beta$ is only 1.6×10⁻⁶ K⁻¹.
- **High-expansion materials** (CaF₂, phosphate glasses, plastics): expansion wins, dn/dT is **negative**.

# Absolute vs relative dn/dT
Catalogs often list dn/dT relative to **air**. In a vacuum cryostat you need the **absolute** value:
$$\frac{dn_\text{abs}}{dT}=n_\text{air}\frac{dn_\text{rel}}{dT}+n_\text{rel}\frac{dn_\text{air}}{dT}$$
- $n_\text{abs}$ = index relative to vacuum; $n_\text{rel}$ = index relative to air; $n_\text{air}$ = index of air.
- $dn_\text{air}/dT\approx-0.93\times10^{-6}$ K⁻¹.
- For silica the two differ by about $1.3\times10^{-6}$ K⁻¹. Not negligible.

# Optical path changes with temperature
The optical path through a slab is $nL$ ($L$ = thickness). Both change with $T$:
$$\frac{1}{L}\frac{d(nL)}{dT}=\frac{dn}{dT}+n\alpha_L$$
For sample-in minus sample-out, $(n-1)L$, the second term becomes $(n-1)\alpha_L$.

So to get dn/dT alone, you need the expansion $\alpha_L(T)$, or a direct measurement of $L(T)$.

# Cooling toward 77 K
- Both dn/dT and expansion **shrink** as the material gets colder.
- Fused silica's expansion passes through zero (roughly 170–190 K) and is slightly negative below. Its dn/dT drops several-fold by 77 K.
- Reference data: Leviton and Frey (NASA Goddard, CHARMS prism refractometer) measured fused silica and IR crystals from about 30 K to room temperature. Your result gets compared with theirs.

:::warn Temperature accuracy
Index error from temperature is $(dn/dT)\,\delta T$. At room temperature, $10^{-7}$ needs $\delta T\approx10$ mK, including gradients across the beam. At 77 K the smaller dn/dT relaxes this.
:::
""")
