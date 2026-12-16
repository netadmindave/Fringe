S = {
# ================= mzi =================
'm1':r"""**Formula:**
$$V=\frac{2\sqrt{P_1P_2}}{P_1+P_2}$$
**Substitute** $P_1=1$, $P_2=0.25$:
$$V=\frac{2\sqrt{0.25}}{1.25}=\frac{2(0.5)}{1.25}=0.8$$
**Meaning:** a 4:1 power imbalance still gives 80% visibility. Visibility is forgiving of imbalance.""",
'm2':r"""**Reasoning.** A lossless beamsplitter is unitary, so the total output power must equal the input power for every phase. If $I_+=\tfrac12[P_1+P_2+2\sqrt{P_1P_2}\cos\Delta\varphi]$, then $I_-$ must carry $-\cos\Delta\varphi$ so that $I_++I_-=P_1+P_2$. Complementary outputs are energy conservation. No inverted detector or AOM is involved.""",
'm3':r"""**Reasoning.**
$$I_+-I_-=2\sqrt{P_1P_2}\,\gamma\cos\Delta\varphi$$
- The interference term appears with opposite signs, so it **doubles**.
- The DC terms $\tfrac12(P_1+P_2)$ are identical, so they **cancel**, along with any common intensity noise on them.

Frequency noise is a real phase difference, so it isn't cancelled. Visibility is a property of the light, not the detection.""",
'm4':r"""**Given:** $\Delta\text{OPL}=4.44\ \text{mm}$, $\delta\nu=1\ \text{MHz}$.

**Formula:** $\tau=\Delta\text{OPL}/c$, and $\delta\varphi=2\pi\tau\,\delta\nu$.

**Substitute:**
$$\tau=\frac{4.44\times10^{-3}}{2.998\times10^{8}}=1.48\times10^{-11}\ \text{s}$$
$$\delta\varphi=2\pi(1.48\times10^{-11})(10^{6})=9.31\times10^{-5}\ \text{rad}$$
**Meaning:** small per MHz, but the free-running laser drifts hundreds of MHz.""",
'm5':r"""**Formula:** at fixed measured phase, $\varphi=2\pi\nu(n-1)L/c$, so a fractional change in $\nu$ looks like a fractional change in $(n-1)$:
$$\frac{\delta n}{n-1}=\frac{\delta\nu}{\nu}\;\Rightarrow\;\delta n=(n-1)\frac{\delta\nu}{\nu}$$
**Substitute:**
$$\delta n=0.444\times\frac{3\times10^{8}}{1.934\times10^{14}}=0.444\times1.55\times10^{-6}=6.89\times10^{-7}$$
**Meaning:** with $dn/dT\approx10^{-5}$/K, that mimics about 0.07 K. That's why the laser is locked.""",
'm6':r"""**Formula:** for a Lorentzian line
$$L_c\approx\frac{c}{\pi\Delta\nu}$$
**Substitute:**
$$L_c=\frac{3\times10^{8}}{\pi\times10^{5}}=955\ \text{m}$$
**Meaning:** a 4 mm path imbalance is nothing compared with this, so coherence doesn't limit the visibility.""",
'm7':r"""**Answer: false.** Laser frequency noise $\delta\nu$ produces a real differential phase $2\pi\tau\delta\nu$ in an unequal-arm interferometer. It moves the fringe, so the two outputs change in opposite directions and the difference keeps it. Balancing removes only noise that is the same on both outputs, like intensity noise on the DC terms.""",
'm8':r"""**Reasoning.** Visibility is
$$V=\frac{2\sqrt{P_1P_2}}{P_1+P_2}\cdot\gamma_\text{pol}\cdot\gamma_\text{mode}\cdot\gamma_\text{coh}$$
Unequal powers lower the first factor, polarization mismatch lowers $\gamma_\text{pol}$, and poor overlap lowers $\gamma_\text{mode}$. So all of them reduce it.""",
'm9':r"""**Formula:** at normal incidence
$$R=\left(\frac{n-1}{n+1}\right)^2$$
**Substitute:**
$$R=\left(\frac{0.444}{2.444}\right)^2=(0.1817)^2=0.0330$$
**Meaning:** 3.3% per face. The uncoated sample is a weak etalon. That causes cyclic errors, but you can also use it to measure $L$.""",
'm10':r"""**Formula:**
$$\frac{d\varphi}{dT}=\frac{2\pi}{\lambda}\,\frac{d\,\text{OPL}}{dT}$$
**Substitute:**
$$\frac{d\varphi}{dT}=\frac{2\pi\times1.0\times10^{-7}}{1.55\times10^{-6}}=0.405\ \text{rad/K}$$
**Meaning:** about one fringe per 15 K near room temperature. The 300→77 K run covers many fringes (fewer per kelvin as dn/dT shrinks), so phase must be tracked continuously.""",
'm11':r"""**Formula:** for a tilted plate,
$$\Delta\text{OPL}(\theta)=L\left[\sqrt{n^2-\sin^2\theta}-\cos\theta\right]-(n-1)L\approx\frac{L(n-1)\theta^2}{2n}$$
**Substitute:**
$$\Delta\text{OPL}=\frac{0.01\times0.444\times(10^{-3})^2}{2\times1.444}=\frac{4.44\times10^{-9}}{2.888}=1.54\times10^{-9}\ \text{m}$$
**Result:** 1.54 nm, about 6 mrad of phase. Because it's second order, a little tilt is cheap. That's why tilting to kill ghosts works.""",
'm12':r"""**Reasoning.** The interferometer's own arms change with temperature too: mounts contract and the baseplate bends. Run the same thermal cycle with the sample moved out of the beam (motorized stage). That records the interferometer's drift alone, so subtracting it isolates the sample's contribution. More laser power, faster cooling and wider filters don't separate the two effects.""",
# ================= pd =================
'd1':r"""**Formula:**
$$\mathcal R=\frac{\eta q}{h\nu}=\eta\,\frac{\lambda[\mu\text{m}]}{1.24}\ \text{A/W}$$
**Substitute:**
$$\mathcal R=0.8\times\frac{1.55}{1.24}=0.8\times1.25=1.0\ \text{A/W}$$""",
'd2':r"""**Formula:**
$$E=\frac{hc}{\lambda},\qquad E[\text{eV}]=\frac{1.2398}{\lambda[\mu\text{m}]}=\frac{1.2398}{1.55}=0.80\ \text{eV}$$
**Meaning:** below silicon's 1.12 eV gap, above InGaAs's ~0.75 eV.""",
'd3':r"""**Formula:**
$$i_n=\sqrt{2qI}$$
**Substitute:**
$$i_n=\sqrt{2(1.602\times10^{-19})(10^{-3})}=\sqrt{3.2\times10^{-22}}=1.79\times10^{-11}\ \text{A}/\sqrt{\text{Hz}}$$
**Result:** $17.9\ \text{pA}/\sqrt{\text{Hz}}$.""",
'd4':r"""**Formula:**
$$i_n=\sqrt{\frac{4kT}{R}}$$
**Substitute:**
$$i_n=\sqrt{\frac{4(1.381\times10^{-23})(300)}{50}}=\sqrt{3.31\times10^{-22}}=1.82\times10^{-11}\ \text{A}/\sqrt{\text{Hz}}$$
**Result:** $18.2\ \text{pA}/\sqrt{\text{Hz}}$, almost the same as the shot noise at 1 mA.""",
'd5':r"""**Set equal:** $2qI=\dfrac{4kT}{R}$, so
$$I=\frac{2kT}{qR}=\frac{2(kT/q)}{R}$$
**Substitute** $kT/q=25.85\ \text{mV}$ at 300 K:
$$I=\frac{2\times0.02585}{50}=1.03\times10^{-3}\ \text{A}$$
**Result:** about 1 mA. Above that, a 50 Ω-terminated detector is shot-noise limited.""",
'd6':r"""**Formula:**
$$f_{3\text{dB}}=\frac{1}{2\pi RC}=\frac{1}{2\pi(50)(10^{-12})}=\frac{1}{3.14\times10^{-10}}=3.18\times10^{9}\ \text{Hz}$$
**Result:** 3.18 GHz. Bigger active areas mean more capacitance and less bandwidth.""",
'd7':r"""**Formula:**
$$i_b=2\mathcal R\sqrt{P_1P_2}$$
**Substitute:**
$$i_b=2(1)\sqrt{10^{-3}\times10^{-5}}=2\sqrt{10^{-8}}=2\times10^{-4}\ \text{A}=200\ \mu\text{A}$$
**Meaning:** the beat current is 20× the 10 µA DC from the weak beam alone. That's heterodyne gain.""",
'd8':r"""**Reasoning.** A photon at 1550 nm carries 0.80 eV. Silicon's bandgap is 1.12 eV, so the photon can't create an electron–hole pair and silicon is transparent (cutoff about 1.1 µm). InGaAs (about 0.75 eV, cutoff about 1.7 µm) absorbs it efficiently. Speed, capacitance and fiber coupling aren't the reason.""",
'd9':r"""**Reasoning.** LO shot noise grows as $\sqrt{P_\text{LO}}$, and the beat signal grows as $\sqrt{P_\text{LO}}$ too. Thermal and TIA noise don't grow at all. Once the LO's shot noise exceeds the electronic noise, the SNR stops improving with LO power and equals
$$\text{SNR}=\frac{\eta P_s}{h\nu B},$$
the quantum limit. The signal doesn't need to be stronger than the LO, cooling is unnecessary, and the beat frequency doesn't matter.""",
'd10':r"""**Answer: true.** $i_n=\sqrt{2qIB}\propto\sqrt I$. Since the signal is $\propto I$, a DC measurement's SNR in amplitude grows as $\sqrt I$.""",
'd11':r"""**Formula:** NEP is the optical power that produces a photocurrent equal to the noise:
$$\text{NEP}=\frac{i_n}{\mathcal R}=\frac{10\ \text{pA}/\sqrt{\text{Hz}}}{1\ \text{A/W}}=10\ \text{pW}/\sqrt{\text{Hz}}$$""",
'd12':r"""**Reasoning.** Shot noise comes from random photon arrivals at each diode separately, so the two are **uncorrelated**. Subtracting uncorrelated noise adds the powers:
$$i_{n,\text{tot}}^2=2q(I_1+I_2)B$$
Classical intensity noise (RIN) is identical on both outputs, so subtraction cancels it, up to the CMRR.""",
# ================= index =================
'x1':r"""**Formula:**
$$n_g=n-\lambda\frac{dn}{d\lambda}$$
**Substitute** ($dn/d\lambda$ is negative: normal dispersion):
$$n_g=1.444-(1.55)(-0.0119)=1.444+0.0184=1.4624$$
**Meaning:** in a frequency scan, light in fused silica behaves as if $n\approx1.462$, not 1.444.""",
'x2':r"""**Derivation:**
$$\varphi=\frac{2\pi\nu}{c}(n-1)L\;\Rightarrow\;\frac{d\varphi}{d\nu}=\frac{2\pi L}{c}\left[(n-1)+\nu\frac{dn}{d\nu}\right]=\frac{2\pi L}{c}(n_g-1)$$
since $n_g=n+\nu\,dn/d\nu$. So a frequency scan measures the **group** index. Mixing up phase and group index here would cause an error of about 0.018 for fused silica, which is enormous.""",
'x3':r"""**Formula:**
$$\frac{dn}{dT}=\frac{\lambda}{2\pi L}\frac{d\varphi}{dT}-(n-1)\alpha$$
**First term:**
$$\frac{1.55\times10^{-6}}{2\pi(0.01)}\times0.40=2.467\times10^{-5}\times0.40=9.87\times10^{-6}\ \text{K}^{-1}$$
**Expansion correction:**
$$(n-1)\alpha=0.444\times0.5\times10^{-6}=0.22\times10^{-6}\ \text{K}^{-1}$$
**Result:**
$$\frac{dn}{dT}=9.87\times10^{-6}-0.22\times10^{-6}=9.65\times10^{-6}\ \text{K}^{-1}$$""",
'x4':r"""**Reasoning.** From Lorentz–Lorenz, $\frac{n^2-1}{n^2+2}\propto N\alpha_p$. Heating:
- **expands** the material, so the number density $N$ falls and $n$ falls;
- red-shifts the UV absorption edge and increases lattice anharmonicity, so the polarizability $\alpha_p$ rises and $n$ rises.

The sign of dn/dT depends on which wins. In fused silica expansion is tiny, so $\alpha_p$ wins and dn/dT is positive. Fresnel loss, group velocity and electro-optic effects are unrelated.""",
'x5':r"""**Formula:**
$$\text{FSR}=\frac{c}{2n_gL}$$
**Substitute:**
$$\text{FSR}=\frac{2.998\times10^{8}}{2(1.4626)(0.01)}=\frac{2.998\times10^{8}}{0.029252}=1.025\times10^{10}\ \text{Hz}$$
**Result:** 10.25 GHz. A comb-referenced scan of a few FSRs measures $n_gL$ to high precision.""",
'x6':r"""**Reasoning:**
$$n_gL-(n_g-1)L=L$$
**Substitute:**
$$L=14.6262-4.6258=10.0004\ \text{mm}$$
**Meaning:** both quantities come from the same laser at the same spot on the sample, so L is traceable through the comb. Then $n_g=14.6262/10.0004=1.4626$.""",
'x7':r"""**Answer: true.**
$$(n-1)\alpha=0.444\times0.5\times10^{-6}\approx0.22\times10^{-6}\ \text{K}^{-1}$$
compared with $dn/dT\approx10^{-5}\ \text{K}^{-1}$, so about a 2% correction at 300 K. It grows in relative importance at low temperature as dn/dT shrinks.""",
'x8':r"""**Reasoning.** The interferometer measures $\varphi$ modulo $2\pi$:
$$(n-1)L=(N+\epsilon)\lambda.$$
Tracking gives changes in $\varphi$, which is enough for dn/dT, but the absolute value needs the integer $N$. Finding it needs an independent estimate of $(n-1)L$ good to better than $\lambda/2$ (from L, Sellmeier, excess fractions, or a frequency scan).""",
'x9':r"""**Formula:** from $(n-1)L=\text{measured}$, a length error shows up as
$$\delta n=(n-1)\frac{\delta L}{L}$$
**Substitute:**
$$\delta n=0.444\times\frac{1\times10^{-6}}{1\times10^{-2}}=4.44\times10^{-5}$$
**Meaning:** fine for dn/dT (where L only scales the result), but significant for absolute n. That's why L is measured interferometrically.""",
'x10':r"""**Reasoning.** Lorentz–Lorenz (Clausius–Mossotti):
$$\frac{n^2-1}{n^2+2}=\frac{N\alpha_p}{3\varepsilon_0}$$
connects the macroscopic index to the microscopic number density times the molecular polarizability. Causality linking index and absorption is Kramers–Kronig.""",
'x11':r"""**Reasoning.** IR detectors and optics are cooled (77 K or colder) to suppress the thermal background. Lenses must focus correctly at that temperature, so designers need $n$ and $dn/dT$ at the operating temperature. Using room-temperature values gives focus shifts and aberrations at the $10^{-4}$ level.""",
'x12':r"""**Reasoning.** Minimum-deviation refractometry measures an angle:
$$n=\frac{\sin\frac{A+\delta_\text{min}}{2}}{\sin\frac{A}{2}}$$
which gives absolute $n$ directly, with no integer fringe order to find. Interferometry wins on *relative* precision (dn/dT), but needs extra steps for absolute $n$. The prism method needs a prism and windows, which is the opposite of the other options listed.""",
}
