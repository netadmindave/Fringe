# Symbol glossary and one-line key ideas for the Index & Optical Materials module.
GLOSS({
 r'n': r'refractive index (real part): how much slower light travels in the material, $c/v$',
 r'\tilde n': r'complex refractive index, $n+i\kappa$',
 r'\kappa': r'extinction coefficient: the imaginary part of the index; sets how fast light is absorbed',
 r'n_1': r'index of the material the light comes from', r'n_2': r'index of the material the light goes into',
 r'n_0': r'linear (low-intensity) refractive index', r'n_g': r'group index: the index for pulses and for how phase changes with frequency, $n-\lambda\,dn/d\lambda$',
 r'n_d': r'index at the helium d line, 587.6 nm (the standard catalog index)', r'n_F': r'index at the hydrogen F line, 486.1 nm (blue)', r'n_C': r'index at the hydrogen C line, 656.3 nm (red)',
 r'n_o': r'ordinary index of a uniaxial crystal', r'n_e': r'extraordinary index of a uniaxial crystal', r'n_x': r'principal index along x', r'n_y': r'principal index along y', r'n_z': r'principal index along z',
 r'n_L': r'index for left-circular light', r'n_R': r'index for right-circular light',
 r'\varepsilon': r'relative permittivity (dielectric function): how strongly the material polarizes in an electric field',
 r'\varepsilon_r': r'complex relative permittivity, $\varepsilon_1+i\varepsilon_2=\tilde n^2$',
 r'\varepsilon_1': r'real part of the permittivity, $n^2-\kappa^2$', r'\varepsilon_2': r'imaginary part of the permittivity, $2n\kappa$ (absorption)',
 r'\varepsilon_0': r'vacuum permittivity, $8.854\times10^{-12}$ F/m', r'\varepsilon_s': r'static (DC) permittivity, including ionic polarization',
 r'\varepsilon_\infty': r'permittivity above the phonon resonances (electronic part only), about $n^2$ in the near IR',
 r'\varepsilon_d': r'permittivity of the dielectric next to a metal', r'\varepsilon_m': r'permittivity of the metal',
 r'\chi': r'electric susceptibility: polarization per unit field, $\varepsilon_r-1$', r'\chi^{(2)}': r'second-order susceptibility (SHG, Pockels)', r'\chi^{(3)}': r'third-order susceptibility (Kerr effect)',
 r'\alpha': r'absorption coefficient: intensity falls as $e^{-\alpha z}$',
 r'\alpha_0': r'Urbach-tail prefactor (absorption at the reference energy)', r'\alpha_L': r'linear thermal expansion coefficient, $\frac1L\frac{dL}{dT}$',
 r'\alpha_p': r'electronic polarizability', r'\alpha_j': r'polarizability of species $j$',
 r'\beta': r'volumetric thermal expansion coefficient, $3\alpha_L$', r'\beta_2': r'group-velocity dispersion parameter',
 r'\varphi': r'phase (radians)',
 r'\lambda': r'wavelength (in vacuum unless stated)', r'\lambda_0': r'vacuum wavelength', r'\Lambda': r'synthetic wavelength, $c/\Delta\nu$ (in OPD)',
 r'\nu': r'optical frequency (Hz)', r'\nu_d': r'Abbe number, $(n_d-1)/(n_F-n_C)$: high means low dispersion',
 r'\omega': r'angular frequency, $2\pi\times$ frequency (rad/s)', r'\omega_0': r'resonance frequency of an oscillator', r'\omega_p': r'plasma frequency, $\sqrt{Ne^2/\varepsilon_0m}$',
 r'\omega_L': r'longitudinal optical (LO) phonon frequency; also the top edge of the reflecting band', r'\omega_T': r'transverse optical (TO) phonon frequency',
 r'\omega_{0j}': r'resonance frequency of oscillator $j$', r'\omega_{pj}': r'strength (plasma frequency) of oscillator $j$',
 r'\gamma': r'damping rate of an oscillator (sets the linewidth)', r'\tau': r'time constant or relaxation time', r'\tau_0': r'pre-exponential relaxation time (TNM model)',
 r'\theta': r'angle', r'\theta_i': r'angle of incidence, measured from the surface normal', r'\theta_t': r'angle of transmission (refraction), from the normal',
 r'\theta_B': r'Brewster angle: p-polarized light is not reflected', r'\theta_c': r'critical angle for total internal reflection',
 r'r_s': r'amplitude reflection coefficient for s-polarization (field perpendicular to the plane of incidence)',
 r'r_p': r'amplitude reflection coefficient for p-polarization (field in the plane of incidence)',
 r'R': r'reflectance: fraction of power reflected', r'T': r'temperature (K)',
 r't': r'time', r'T_f': r'fictive temperature: where the glass’s frozen structure would be in equilibrium', r'T_g': r'glass transition temperature',
 r'E': r'electric field', r'E_0': r'reference energy of the Urbach tail', r'E_U': r'Urbach energy: width of the exponential absorption tail',
 r'E_g': r'band-gap energy', r'E_b': r'exciton binding energy', r'H': r'magnetic field', r'P': r'polarization: dipole moment per unit volume',
 r'D': r'electric displacement field', r'I': r'optical intensity (W/m²)',
 r'L': r'sample thickness or length', r'\Delta\text{OPD}': r'change in optical path difference, e.g. sample in minus sample out',
 r'N': r'number density of oscillators, atoms or carriers (per m³)', r'N_A': r'Avogadro constant', r'N_e': r'electron density change', r'N_h': r'hole density change',
 r'M': r'molar mass', r'R_m': r'molar refraction', r'\rho': r'density',
 r'm': r'mass of the oscillating charge', r'm_0': r'free-electron mass', r'm_{nd}': r'slope of index vs ln(cooling rate)',
 r'q': r'charge of the oscillating particle', r'e': r'elementary charge, $1.602\times10^{-19}$ C (or Euler’s number in $e^x$)', r'c': r'speed of light in vacuum, 299 792 458 m/s',
 r'f_j': r'oscillator strength of resonance $j$', r'f': r'frequency (Hz)',
 r'B_j': r'Sellmeier strength of term $j$ (unitless)', r'C_j': r'Sellmeier resonance wavelength of term $j$ (µm)', r'B_3': r'third Sellmeier strength', r'A': r'Cauchy constant term',
 r'B': r'Cauchy $1/\lambda^2$ coefficient', r'C': r'Cauchy $1/\lambda^4$ coefficient', r'a_0': r'Schott power-series coefficient', r'a_1': r'Schott power-series coefficient', r'a_2': r'Schott power-series coefficient',
 r'P_{g,F}': r'relative partial dispersion between the g and F lines', r'F': r'finesse of an etalon',
 r'K': r'stress-optic coefficient (Brewsters, $10^{-12}$ Pa$^{-1}$)', r'\sigma': r'mechanical stress (Pa)', r'k': r'wavenumber, $2\pi n/\lambda$',
 r'r_{33}': r'Pockels (electro-optic) coefficient of LiNbO₃, pm/V', r'\mu': r'reduced effective mass of the electron–hole pair', r'\Omega': r'phonon frequency',
 r'\Psi': r'ellipsometry amplitude-ratio angle', r'h': r'cooling rate (K/h)', r'h_0': r'reference cooling rate (catalog: 2 K/h)', r'h_x': r'cooling rate of interest',
 r'x': r'position (or displacement of the oscillating charge)', r'y': r'position', r'z': r'propagation distance',
 r'R_s': r'reflectance for s-polarization, $|r_s|^2$', r'R_p': r'reflectance for p-polarization, $|r_p|^2$', r'T_{f,\text{ref}}': r'fictive temperature of the reference (catalog) glass', r'n_\text{ref}': r'index of the reference glass',
 r'I_0': r'intensity entering the material', r'N_j': r'number density of species $j$', r'V': r'Verdet constant: Faraday rotation per unit field and length', r'\eta': r'viscosity (Pa·s)',
 r'v_p': r'phase velocity, $c/n$', r'u': r'standard uncertainty', r'u_c': r'combined standard uncertainty', r'x_i': r'input quantity $i$ of the measurement model',
 r'i': r'imaginary unit, $\sqrt{-1}$', r'j': r'index counting resonances or species', r'd': r'thickness, or an infinitesimal (as in $dn/dT$)',
 r'\delta': r'small change or uncertainty in the quantity that follows it',
 r'\delta n': r'change or uncertainty in the index', r'\delta L': r'uncertainty in the sample length', r'\delta T': r'temperature change or uncertainty',
})
SYMS('glass-2', [[r'R', r'gas constant, 8.314 J/(mol·K)'], [r'\beta', r'stretching exponent of the relaxation (KWW)'], [r'\Delta h', r'activation energy of structural relaxation'], [r'x', r'nonlinearity parameter: how much τ depends on structure vs temperature'], [r'\tau', r'structural relaxation time']])
SYMS('meas-1', [[r'A', r'prism apex angle'], [r'\delta', r'minimum deviation angle of the beam through the prism']])
SYMS('therm-1', [[r'\varphi', r'temperature coefficient of polarizability, $\frac{1}{\alpha_p}\frac{d\alpha_p}{dT}$'], [r'\beta', r'volumetric thermal expansion, $3\alpha_L$']])
SYMS('local-1', [[r'\alpha', r'polarizability of one atom or ion (dipole per unit local field)'], [r'E_\text{loc}', r'local field: the field an atom actually feels, applied field plus neighbors']])
SYMS('cplx-1', [[r'\alpha', r'absorption coefficient: intensity falls as $e^{-\alpha z}$']])
SYMS('abs-1', [[r'\alpha', r'absorption coefficient (cm⁻¹)'], [r'E', r'photon energy (eV)']])
SYMS('metro-1', [[r'm', r'integer fringe order']])
SYMS('cplx-2', [[r't', r'amplitude transmission coefficient: transmitted field ÷ incoming field'], [r'T', r'transmittance: fraction of power transmitted'], [r'R', r'reflectance: fraction of power reflected']])
SYMS('nl-1', [[r'n_2', r'Kerr (nonlinear) index coefficient: index change per unit intensity, m²/W'], [r'E', r'applied electric field']])
SYMS('disp-1', [[r'D', r'fiber dispersion parameter, ps/(nm·km)'], [r'A', r'Cauchy constant term'], [r'F', r'the hydrogen F spectral line, 486.1 nm']])
SYMS('kk-1', [[r'\mathcal P', r'principal value of the integral (skip the singular point symmetrically)']])
SYMS('metal-1', [[r'\delta', r'skin depth: how far the field penetrates into the metal']])
SYMS('lor-1', [[r'x', r'displacement of the bound charge from equilibrium']])

KEY('cplx-1', "One complex number per frequency describes a material: n sets the speed of light, κ sets absorption. Phase measurements give n; anything that measures how phase changes with frequency gives the group index n_g. For silica at 1550 nm they differ by 0.0186.")
KEY('lor-1', "Every resonance acts like a damped spring. Below a resonance the index rises with frequency; at it, light is absorbed; just above it, the material reflects. Glass at 1550 nm sits between its UV and IR resonances.")
KEY('local-1', "Each atom feels its neighbors' fields too, which gives Lorentz–Lorenz: (n²−1)/(n²+2) ∝ density × polarizability. Anions (oxygen) set most of the index, and density changes move the index.")
KEY('kk-1', "Causality links index and absorption: the index at a transparent wavelength is set by absorption somewhere else, mostly the nearest strong edge. An index change needs a density change or a moving absorption edge.")
KEY('disp-1', "Sellmeier fits describe n(λ) with a few resonance terms. The Abbe number measures dispersion. A catalog fit gives the shape, but your piece can be off by 10⁻⁵ or more, so measure your own sample.")
KEY('abs-1', "Every transparent material has two walls: the UV electronic edge and the IR vibration edge, plus impurity bands (OH in silica) and scattering. At 1550 nm (0.80 eV), Ge absorbs but Si, GaAs and silica don't.")
KEY('phon-1', "Ions vibrating in the crystal are IR resonances. Between the TO and LO frequencies the crystal reflects strongly. Raman spectra fingerprint structure, even the fictive temperature of silica.")
KEY('semi-1', "Near the band gap, direct-gap materials absorb strongly and indirect-gap ones weakly. The gap shrinks as temperature rises, which is why silicon's dn/dT is 20 times silica's. Free carriers lower the index.")
KEY('metal-1', "Free electrons are an oscillator with no spring: below the plasma frequency the material reflects, above it it transmits. That's why metals mirror and ITO is clear in the visible.")
KEY('aniso-1', "In crystals the index can depend on direction and polarization. Stress makes glass birefringent too: a few nm/cm of residual stress is already a 10⁻⁷-level index error for one polarization.")
KEY('nl-1', "At high intensity the index changes with light power (Kerr effect), and some crystals change index with voltage (Pockels). At your 10 mW, the Kerr change is about 10⁻¹⁶: negligible.")
KEY('glass-1', "Glass is a frozen liquid. Faster cooling freezes the structure at a higher fictive temperature, and the index depends on that frozen structure.")
KEY('glass-2', "Fast cooling lowers the index of normal glasses (fused silica is the exception). Two pieces of the same glass with different thermal histories can differ by 10⁻⁵ to 10⁻⁴.")
KEY('glass-3', "Fused silica comes in four types with different OH content and history, which shift the index at the 10⁻⁵ level. Transparent ceramics need cubic grains and almost no pores.")
KEY('therm-1', "dn/dT is a contest between expansion (lowers n) and polarizability growth (raises n). For silica the second wins. In vacuum you need absolute dn/dT, and 10⁻⁷ at room temperature needs about 10 mK.")
KEY('meas-1', "Different index methods measure different things to different accuracy. The minimum-deviation prism is the reference (~10⁻⁶); interferometers can do better but always need the sample thickness.")
KEY('metro-1', "An interferometer measures (n − 1)·L, so index needs thickness. For 10 mm of silica, 10⁻⁷ needs L to about 2 nm and the optical path to 1 nm. A micrometer only fixes the fringe order.")
KEY('metro-2', "List every error source, multiply each by how strongly it moves n, and add in quadrature. Fix the biggest term first, and check the budget against real day-to-day scatter.")
