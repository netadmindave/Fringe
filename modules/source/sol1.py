S = {
# ================= comb =================
'c1':r"""**Reasoning.** A mode-locked laser's spectrum is a set of lines spaced by the pulse repetition rate $f_\text{rep}$. The carrier–envelope phase slip shifts every line by the same offset $f_\text{ceo}$. So line $n$ sits at
$$f_n=n\,f_\text{rep}+f_\text{ceo}.$$
**Why not the others.** Swapping $f_\text{rep}$ and $f_\text{ceo}$ would make the spacing $f_\text{ceo}$, which is wrong. $f_\text{rep}/n$ would crowd lines together toward zero, not space them evenly. $c/(nf_\text{rep})$ is a wavelength, not a frequency.""",
'c2':r"""**Given:** $\nu\approx193.4\ \text{THz}$, $f_\text{rep}=100\ \text{MHz}$, $f_\text{ceo}=20\ \text{MHz}$.

**Formula:** solve $f_n=nf_\text{rep}+f_\text{ceo}$ for $n$ and round to the nearest integer:
$$n=\frac{\nu-f_\text{ceo}}{f_\text{rep}}$$
**Substitute:**
$$n=\frac{193.4\times10^{12}-2\times10^{7}}{1\times10^{8}}=1{,}934{,}000-0.2\approx1{,}934{,}000$$
**Result:** $n\approx1.934\times10^{6}$. The offset changes $n$ by only 0.2 of a tooth here, so it doesn't change the rounding.""",
'c3':r"""**Reasoning.** In the cavity, the pulse envelope travels at the group velocity $v_g$ and the carrier at the phase velocity $v_\phi$. Dispersion makes them differ, so after each round trip the carrier peaks have slipped by $\Delta\varphi_\text{ce}$ relative to the envelope. A phase that advances by a fixed amount per pulse is a frequency offset: $f_\text{ceo}=f_\text{rep}\,\Delta\varphi_\text{ce}/2\pi$.

**Why not the others.** Pump frequency noise, cavity drift and spontaneous emission add noise or drift to the comb, but they aren't why a constant offset exists.""",
'c4':r"""**Given:** $f_\text{ceo}=25\ \text{MHz}$, $f_\text{rep}=100\ \text{MHz}$.

**Formula:**
$$\Delta\varphi_\text{ce}=2\pi\,\frac{f_\text{ceo}}{f_\text{rep}}$$
**Substitute:**
$$\Delta\varphi_\text{ce}=2\pi\cdot\frac{25}{100}=\frac{\pi}{2}\approx1.571\ \text{rad}$$
**Meaning:** the carrier slips a quarter cycle under the envelope per pulse, so the pulse shape repeats every 4 pulses.""",
'c5':r"""**Reasoning.** Double tooth $n$ from the red end and beat it against tooth $2n$ at the blue end:
$$2f_n-f_{2n}=2(nf_\text{rep}+f_\text{ceo})-(2nf_\text{rep}+f_\text{ceo})=f_\text{ceo}.$$
Both $f_n$ and $f_{2n}\approx2f_n$ must be present in the spectrum, so it must span a factor of 2 in frequency: an octave.

**Why not the others.** $f_\text{rep}$ is detected directly on a photodiode. Jitter and GPS locking have nothing to do with spectral width.""",
'c6':r"""**Given:** $\delta f_\text{rep}=1\ \text{Hz}$, $f_\text{ceo}$ fixed, $\nu\approx194\ \text{THz}$, $f_\text{rep}=100\ \text{MHz}$.

**Formula:** with $f_\text{ceo}$ fixed, $\delta f_n=n\,\delta f_\text{rep}$, where $n\approx\nu/f_\text{rep}$.

**Substitute:**
$$n\approx\frac{194\times10^{12}}{10^{8}}=1.94\times10^{6},\qquad \delta f_n=1.94\times10^{6}\times1\ \text{Hz}=1.94\ \text{MHz}$$
**Meaning:** a 1 Hz change in $f_\text{rep}$ moves an optical tooth by almost 2 MHz. This lever arm is used to find the beat's sign and the tooth number.""",
'c7':r"""**Answer: false.** The comb is a gear ratio between RF and optical frequencies: $f_n=nf_\text{rep}+f_\text{ceo}$, with both locked to the reference. Fractional errors carry over unchanged: $\delta f_n/f_n\approx\delta f_\text{ref}/f_\text{ref}$. So the comb can never be more accurate than its reference. It can at best match it, and any added comb noise only makes things worse.""",
'c8':r"""**Given:** $f_\text{rep}=100\ \text{MHz}$, tooth at $193.4\ \text{THz}$.

**Formula:** multiplying a frequency by $N$ multiplies the phase fluctuations by $N$, so the phase-noise PSD grows by $N^2$:
$$\Delta\mathcal L=20\log_{10}N,\qquad N=\frac{193.4\times10^{12}}{10^{8}}=1.934\times10^{6}$$
**Substitute:**
$$20\log_{10}(1.934\times10^{6})=20(6.2865)\approx125.7\ \text{dB}$$
**Meaning:** inside the lock bandwidth, the RF reference's phase noise appears on the optical tooth about 126 dB higher.""",
'c9':r"""**Formula:** number of teeth $=$ passband width $/$ tooth spacing.
$$N=\frac{100\times10^{9}\ \text{Hz}}{100\times10^{6}\ \text{Hz}}=1000$$
**Meaning:** about 1000 teeth reach the beat photodiode, out of the roughly $10^5$ or more in the full spectrum.""",
'c10':r"""**Given:** $\Delta\nu=100\ \text{MHz}$, $\lambda=1550\ \text{nm}$.

**Formula:** from $\lambda=c/\nu$, $|d\lambda|=\lambda^2\,d\nu/c$:
$$\Delta\lambda=\frac{\lambda^2\Delta\nu}{c}$$
**Substitute:**
$$\Delta\lambda=\frac{(1.55\times10^{-6})^2(1\times10^{8})}{3\times10^{8}}=\frac{2.4025\times10^{-12}\times10^{8}}{3\times10^{8}}=8.01\times10^{-13}\ \text{m}$$
**Result:** $\approx0.80\ \text{pm}$. That is far finer than an OSA (about 20 pm) can resolve, which is why the teeth are identified with RF beats.""",
'c11':r"""**Reasoning.** $f_\text{rep}=c/(n_gL_\text{cav})$, so changing the cavity length (with a piezo or an intracavity element) changes $f_\text{rep}$. $f_\text{ceo}$ depends on intracavity dispersion and nonlinear phase, both of which change with intracavity power, so the pump current is the usual $f_\text{ceo}$ actuator.

**Why not the others.** The swapped pairing is backwards. HNLF temperature and an external AOM are not the standard in-cavity actuators.""",
'c12':r"""**Formula:**
$$T_\text{rep}=\frac{1}{f_\text{rep}}=\frac{1}{1\times10^{8}\ \text{Hz}}=1\times10^{-8}\ \text{s}=10\ \text{ns}$$
**Meaning:** a pulse every 10 ns. Light travels about 3 m in that time, which matches the cavity round trip.""",
# ================= beat =================
'b1':r"""**Reasoning.** The photocurrent follows $|E_1+E_2|^2$. Expanding gives DC terms, a term at $\nu_1-\nu_2$, and terms at $2\nu_1$, $2\nu_2$ and $\nu_1+\nu_2$. The last three are near 400 THz. No photodiode can respond to that (its bandwidth is GHz at most), so they average to their mean.

**Why not the others.** The sum term doesn't cancel physically; it simply isn't detected. A photodiode is square-law in field, not linear, and polarization affects how big the beat is, not whether the sum frequency appears.""",
'b2':r"""**Given:** $n=1{,}934{,}000$, $f_\text{rep}=100\ \text{MHz}$, $f_\text{ceo}=+20\ \text{MHz}$, laser **above** tooth $n$ by $f_b=25\ \text{MHz}$.

**Formula:**
$$\nu_L=nf_\text{rep}+f_\text{ceo}+f_b$$
**Substitute:** $nf_\text{rep}=1.934\times10^{6}\times10^{8}=193.4\ \text{THz}$ exactly, so
$$\nu_L=193.4\ \text{THz}+20\ \text{MHz}+25\ \text{MHz}$$
**Result:** $45\ \text{MHz}$ above 193.4 THz. If the laser were *below* the tooth, it would be $20-25=-5\ \text{MHz}$, which is why the sign matters.""",
'b3':r"""**Reasoning.** Teeth are 100 MHz apart, so any laser frequency lies within $\pm50\ \text{MHz}$ of some tooth. To name the right integer $n$, the coarse estimate must be closer to the true tooth than to its neighbor, which means error below $f_\text{rep}/2=50\ \text{MHz}$, with margin. Because of the $\pm f_b$ sign ambiguity, $\sim25\ \text{MHz}$ is a comfortable target.

**Why not the others.** 1 GHz error spans ten teeth. 1 kHz is far more than needed. Tooth linewidth is irrelevant to identifying the tooth.""",
'b4':r"""**Reasoning.** Raising $f_\text{rep}$ moves tooth $n$ **up** by $n\,\delta f_\text{rep}$, while the laser stays put.
- Laser **above** the tooth: the gap $\nu_L-f_n$ shrinks, so $f_b$ **decreases**.
- Laser **below** the tooth: the gap $f_n-\nu_L$ grows, so $f_b$ **increases**.

$f_b$ decreased, so the laser is above tooth $n$. (This assumes the step is small enough that tooth $n$ stays the nearest one.)""",
'b5':r"""**Formula:** the beat current amplitude is $i_b=2\mathcal R\sqrt{P_1P_2}$, and RF power $\propto i_b^2\propto P_1P_2$.

**Substitute:** $P_\text{tooth}\to4P_\text{tooth}$ gives
$$\frac{P_\text{RF}'}{P_\text{RF}}=\frac{4P_\text{tooth}P_\text{LO}}{P_\text{tooth}P_\text{LO}}=4$$
**Result:** 4× in power (+6 dB). The beat current amplitude only doubles.""",
'b6':r"""**Answer: true.** The interference term is $2\sqrt{P_1P_2}\,(\hat e_1\cdot\hat e_2)\cos(\Delta\omega t+\Delta\varphi)$. Orthogonal polarizations have $\hat e_1\cdot\hat e_2=\cos90^\circ=0$, so there's no beat at all, only DC. That's why fiber polarization drift makes beat notes fade.""",
'b7':r"""**Reasoning.** The beat signal comes from only the tooth (or two) nearest the laser. Every other tooth adds DC photocurrent, which:
- adds shot noise $\sqrt{2qI}$ without adding signal,
- uses up detector and TIA dynamic range, risking saturation,
- adds more beat products.

Keeping only about 1000 teeth near 1550.12 nm improves the SNR of the beat you care about.

**Why not the others.** A filter can't change tooth linewidth, doesn't lock $f_\text{ceo}$, and doesn't make the comb a CW laser.""",
'b8':r"""**Given:** $f_{b1}=25.000\ \text{MHz}$, $f_{b2}=5.660\ \text{MHz}$, $\delta f_\text{rep}=10\ \text{Hz}$.

**Formula:** tooth $n$ moves by $n\,\delta f_\text{rep}$, and the beat changes by the same amount:
$$n=\frac{|f_{b1}-f_{b2}|}{\delta f_\text{rep}}$$
**Substitute:**
$$n=\frac{25.000-5.660\ \text{MHz}}{10\ \text{Hz}}=\frac{1.934\times10^{7}}{10}=1.934\times10^{6}$$
**Check:** the beat fell, so the laser is above the tooth, and $nf_\text{rep}\approx193.4\ \text{THz}$ is plausible at 1550 nm.""",
'b9':r"""**Reasoning.** A pulse train with period $1/f_\text{rep}$ on a photodiode gives current harmonics at $mf_\text{rep}$, no matter what CW light is present. (These are the teeth beating against each other.) $f_\text{rep}-f_b$ and $f_b$ need the CW laser. $f_\text{ceo}$ only appears after f-2f. $2f_b$ isn't a standard product.""",
'b10':r"""**Reasoning.** The beats appear at $f_b$ and $f_\text{rep}-f_b$.
- Near **0 Hz**: 1/f noise, DC drift and intensity fluctuations dominate, and the beat can't be filtered from DC.
- At **$f_\text{rep}/2=50\ \text{MHz}$**: $f_b=f_\text{rep}-f_b$, so the two beats coincide and can't be separated.
- At **25 MHz**: the image sits at 75 MHz and $f_\text{rep}$ at 100 MHz, both easy to filter.""",
'b11':r"""**Formula:** beat amplitude $\propto\hat e_1\cdot\hat e_2=\cos\theta$.
$$\cos60^\circ=0.5$$
**Result:** the amplitude is halved. RF power drops to $0.5^2=0.25$, which is $-6\ \text{dB}$.""",
}
