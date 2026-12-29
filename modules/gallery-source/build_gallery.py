"""Builds modules/sim-gallery.fringe.json: one working example of every sim type and question type (reference for module authors)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda id, label, mn, mx, val, **k: dict(id=id, label=label, min=mn, max=mx, value=val, **k)

S = {}
S['gal-etalon'] = dict(title='Etalon (Fabry–Pérot) transmission',
  params=[P('R', 'Face reflectance R', 0.01, 0.99, 0.033, step=0.001), P('L', 'Thickness L (mm)', 1, 30, 10, step=0.5), P('n', 'Group index', 1.0, 3.6, 1.4626, step=0.001)],
  vars={'fsr': 'c/(2*n*L*1e-3)', 'F': 'pi*sqrt(R)/(1-R)'},
  plots=[dict(type='line', x=dict(var='df', min=0, max='3*fsr/1e9', label='frequency offset (GHz)'), y=dict(min=0, max=1.05, label='T'),
              series=[dict(y='etalonT(R, 2*pi*df*1e9/fsr)', label='T')])],
  readouts=[dict(label='FSR', expr='fsr/1e9', unit='GHz'), dict(label='Finesse', expr='F'), dict(label='Linewidth', expr='fsr/F/1e6', unit='MHz')],
  note='An uncoated 10 mm silica slab is a weak etalon (R ≈ 3.3%): the transmission ripples by about $4R$ = {{4*R*100|2}}% with period FSR = {{fsr/1e9|4}} GHz.')
S['gal-gauss'] = dict(title='Gaussian beam: radius, curvature, Gouy phase',
  params=[P('w0', 'Waist w₀ (µm)', 5, 2000, 250, log=True, sig=3), P('lam', 'Wavelength (nm)', 400, 2000, 1550, step=10)],
  vars={'zr_m': 'zr(w0*1e-6, lam*1e-9)'},
  plots=[dict(type='line', x=dict(var='z', min='-4*zr_m', max='4*zr_m', label='z (m)'), y=dict(label='radius (mm)'),
              series=[dict(y='gbw(z, w0*1e-6, lam*1e-9)*1e3', label='w(z)'), dict(y='-gbw(z, w0*1e-6, lam*1e-9)*1e3', label='', color='#3fd0ff')],
              markers=[dict(x='zr_m', label='z_R'), dict(x='-zr_m')]),
         dict(type='line', title='Gouy phase', x=dict(var='z', min='-4*zr_m', max='4*zr_m', label='z (m)'), y=dict(label='rad'), series=[dict(y='gouy(z, w0*1e-6, lam*1e-9)', label='ψ(z)', color='#ffb547')])],
  readouts=[dict(label='Rayleigh range', expr='zr_m*1e3', unit='mm'), dict(label='Divergence θ', expr='lam*1e-9/(pi*w0*1e-6)*1e3', unit='mrad')])
S['gal-fresnel'] = dict(title='Fresnel reflectance vs angle',
  params=[P('n1', 'n₁ (incident)', 1, 4, 1, step=0.01), P('n2', 'n₂', 1, 4, 1.444, step=0.001)],
  plots=[dict(type='line', x=dict(var='th', min=0, max=89.9, label='angle of incidence (°)'), y=dict(min=0, max=1, label='R'),
              series=[dict(y='fresnelRs(n1,n2,th)', label='Rs'), dict(y='fresnelRp(n1,n2,th)', label='Rp')],
              markers=[dict(x='deg(atan(n2/n1))', label='Brewster'), dict(x='n1>n2 ? deg(asin(n2/n1)) : -1', label='critical', color='#ff5c7a')])],
  readouts=[dict(label='R at normal incidence', expr='((n1-n2)/(n1+n2))^2'), dict(label='Brewster', expr='deg(atan(n2/n1))', unit='°')])
S['gal-sellmeier'] = dict(title='Sellmeier dispersion: phase and group index (fused silica)',
  params=[P('T0', 'Shift all B by (×10⁻³, toy)', -5, 5, 0, step=0.1)],
  vars={'B1': '0.6961663*(1+T0*1e-3)', 'B2': '0.4079426*(1+T0*1e-3)', 'B3': '0.8974794*(1+T0*1e-3)'},
  plots=[dict(type='line', x=dict(var='l', min=0.3, max=2.5, label='wavelength (µm)'), y=dict(label='index'),
              series=[dict(y='sellmeier(l,B1,0.0684043,B2,0.1162414,B3,9.896161)', label='n'),
                      dict(y='sellmeier(l,B1,0.0684043,B2,0.1162414,B3,9.896161) - l*(sellmeier(l+1e-4,B1,0.0684043,B2,0.1162414,B3,9.896161)-sellmeier(l-1e-4,B1,0.0684043,B2,0.1162414,B3,9.896161))/2e-4', label='n_g')],
              markers=[dict(x=1.55, label='1550 nm')])],
  readouts=[dict(label='n(1.55)', expr='sellmeier(1.55,B1,0.0684043,B2,0.1162414,B3,9.896161)', sig=7)])
S['gal-fft'] = dict(title='Sampling, aliasing and beat notes (FFT)',
  params=[P('f1', 'Tone 1 (MHz)', 1, 120, 25, step=0.5), P('f2', 'Tone 2 (MHz)', 1, 120, 80, step=0.5), P('fs', 'Sample rate (MS/s)', 20, 250, 125, step=1),
          P('nz', 'Noise rms', 0.0001, 0.3, 0.01, log=True), dict(id='win', label='Window', type='select', options=[['Hann', 0], ['Rectangular', 1]], value=0)],
  plots=[dict(type='fft', signal='sin(2*pi*f1*1e6*t) + 0.5*sin(2*pi*f2*1e6*t) + randn(0,nz)', fs='fs*1e6', N=2048, window='win', fmax='fs*1e6/2')],
  readouts=[dict(label='Nyquist', expr='fs/2', unit='MHz'), dict(label='Tone 2 appears at', expr='abs(f2 - fs*round(f2/fs))', unit='MHz')],
  note='Any tone above Nyquist ({{fs/2|3}} MHz) folds back to $|f-k f_s|$. Your 80 MHz cryostat beat sampled at 125 MS/s shows up at 45 MHz.')
S['gal-pi'] = dict(title='PI loop step response (ODE)',
  params=[P('Kp', 'Proportional gain Kp', 0, 10, 1.5, step=0.05), P('Ki', 'Integral gain Ki (1/s)', 0, 50, 5, step=0.5), P('tau', 'Plant time constant (s)', 0.05, 2, 0.5, step=0.01)],
  plots=[dict(type='ode', t=dict(min=0, max=5, n=500), state={'y': 0, 'I': 0}, deriv={'y': '(Kp*(1-y) + Ki*I - y)/tau', 'I': '1-y'},
              series=[dict(y='y', label='output'), dict(y='1', label='setpoint', color='#6f7bb0')], y=dict(label='y'), x=dict(label='time (s)'))],
  readouts=[dict(label='final output', expr='y', sig=3)], note='First-order plant $\\tau\\dot y=u-y$ with $u=K_p e+K_i\\int e$. Integral action removes the steady-state error; too much makes it ring.')
S['gal-rate'] = dict(title='Laser rate equations: relaxation oscillations (ODE)',
  params=[P('pump', 'Pump / threshold', 1.05, 5, 2, step=0.05), P('tr', 'Photon lifetime / carrier lifetime', 0.005, 0.1, 0.01, log=True)],
  plots=[dict(type='ode', t=dict(min=0, max=40, n=800), substeps=20, state={'N': 0, 'P': 1e-4},
              deriv={'N': 'pump - N - N*P', 'P': '((N-1)*P + 1e-5)/tr'}, series=[dict(y='N', label='inversion N'), dict(y='P', label='photons P')], x=dict(label='time (carrier lifetimes)'))],
  note='Normalized rate equations: $\\dot N=p-N-NP$, $\\tau_r\\dot P=(N-1)P$. The inversion clamps at threshold (N → 1) and P → p − 1 after damped relaxation oscillations.')
S['gal-mc'] = dict(title='Monte Carlo uncertainty: n = 1 + ΔOPD/L', resample=True,
  params=[P('uA', 'u(ΔOPD) (nm)', 0.1, 20, 1, log=True), P('uL', 'u(L) (nm)', 0.1, 2000, 3, log=True), P('ga', 'Ghost amplitude (nm, arcsine)', 0, 10, 0, step=0.1)],
  plots=[dict(type='hist', expr='1e6*((4.44024e-3 + randn(0,uA*1e-9) + randarc(ga*1e-9))/(10e-3 + randn(0,uL*1e-9)) - 0.444024)', N=20000, bins=60, x=dict(label='(n − n₀) × 10⁶'))],
  readouts=[dict(label='Linear prediction u(n)', expr='rss(uA*1e-9/10e-3, 0.444*uL*1e-9/10e-3, ga*1e-9/sqrt(2)/10e-3)*1e6', unit='×10⁻⁶'), dict(label='Monte Carlo sd', expr='mc_sd', unit='×10⁻⁶')],
  note='Turn up the ghost amplitude to see a non-Gaussian (arcsine) output: the 95% interval no longer equals ±2 sd.')
S['gal-budget'] = dict(title='Error budget bars',
  params=[P('L', 'L (mm)', 1, 30, 10, step=0.5), P('dL', 'δL (nm)', 0.1, 1000, 5, log=True), P('dO', 'δOPD (nm)', 0.1, 100, 1, log=True), P('dT', 'δT (mK)', 0.1, 1000, 10, log=True)],
  plots=[dict(type='bars', items=[dict(label='Length', value='0.444*dL/(L*1e6)'), dict(label='OPD', value='dO/(L*1e6)'), dict(label='Temperature', value='9e-6*dT*1e-3')],
              total='rss', refs=[dict(value=1e-7, label='10⁻⁷'), dict(value=1e-6, label='10⁻⁶')])])
S['gal-film'] = dict(title='Thin films: single-layer AR and a quarter-wave Bragg mirror (transfer matrix)',
  params=[P('l0', 'Design wavelength (nm)', 800, 2000, 1550, step=10), P('np', 'Pairs', 0, 15, 6, step=1), P('ang', 'Angle (°)', 0, 70, 0, step=1),
          dict(id='pol', label='Polarization', type='select', options=[['s', 0], ['p', 1]], value=0)],
  plots=[dict(type='stack', title='MgF₂ quarter-wave AR on silica', x=dict(min=800, max=2200), incident={'n': 1}, substrate={'n': 1.444},
              layers=[dict(n=1.38, d='l0/(4*1.38)')], angle='ang', pol='pol', show=['R'], ymax=0.05),
         dict(type='stack', title='(HL)ᴺ mirror: Ta₂O₅/SiO₂', x=dict(min=800, max=2200), incident={'n': 1}, substrate={'n': 1.444},
              layers=[dict(repeat='np', group=[dict(n=2.07, d='l0/(4*2.07)'), dict(n=1.444, d='l0/(4*1.444)')])], angle='ang', pol='pol', show=['R', 'T'])],
  readouts=[dict(label='Mirror peak R (normal inc., lossless)', expr='((1-1.444*(2.07/1.444)^(2*np))/(1+1.444*(2.07/1.444)^(2*np)))^2', sig=6)])
S['gal-rays'] = dict(title='Paraxial ray trace: Keplerian telescope',
  params=[P('f1', 'f₁ (mm)', 20, 200, 100, step=1), P('f2', 'f₂ (mm)', 10, 200, 50, step=1), P('h', 'Object height (mm)', 0.5, 10, 3, step=0.5)],
  plots=[dict(type='rays', object={'z': 0, 'h': 'h'}, elements=[dict(type='lens', z=150, f='f1', label='f₁'), dict(type='lens', z='150+f1+f2', f='f2', label='f₂'), dict(type='screen', z='150+f1+f2+250', label='screen')],
              rays=7, spread=0.02, zmax='150+f1+f2+250', height=230)],
  readouts=[dict(label='Image z', expr='zImage', unit='mm'), dict(label='Magnification', expr='mag'), dict(label='System EFL', expr='efl', unit='mm')],
  note='Afocal when the lenses are separated by $f_1+f_2$: angular magnification $f_1/f_2$ = {{f1/f2|3}}.')
S['gal-map'] = dict(title='Interference and diffraction maps',
  params=[P('tilt', 'Beam tilt (mrad)', 0, 5, 1, step=0.05), P('wa', 'Wavefront curvature (waves at edge)', -5, 5, 0, step=0.1), P('lam', 'Wavelength (µm)', 0.4, 2, 1.55, step=0.01)],
  plots=[dict(type='map', title='Two-beam fringes on a 5 mm detector', x=dict(min=-2.5, max=2.5, label='x (mm)'), y=dict(min=-2.5, max=2.5, label='y (mm)'), n=120,
              z='1 + cos(2*pi*(tilt*1e-3*x*1e-3/(lam*1e-6) + wa*(x^2+y^2)/6.25))', cmap='gray'),
         dict(type='map', title='Airy pattern (circular aperture)', x=dict(min=-3, max=3, label='x (λF#)'), y=dict(min=-3, max=3, label='y'), n=120,
              z='(2*besselj(1, pi*sqrt(x^2+y^2)+1e-9)/(pi*sqrt(x^2+y^2)+1e-9))^2', cmap='viridis')],
  readouts=[dict(label='Fringe period', expr='lam/(tilt*1e-3)*1e-3', unit='mm')])
S['gal-pol'] = dict(title='Polarization ellipse (parametric + animation)', animate=dict(min=0, max='2*pi', speed=2),
  params=[P('ax', 'Ex amplitude', 0, 1, 1, step=0.01), P('ay', 'Ey amplitude', 0, 1, 0.6, step=0.01), P('d', 'Phase δ (°)', 0, 360, 45, step=1)],
  plots=[dict(type='param', s=dict(min=0, max='2*pi', n=300), series=[dict(x='ax*cos(s)', y='ay*cos(s - rad(d))', label='E-field tip')], equal=True,
              x=dict(min=-1.1, max=1.1, label='Ex'), y=dict(min=-1.1, max=1.1, label='Ey'), points=[dict(x='ax*cos(t)', y='ay*cos(t-rad(d))', label='now')])],
  readouts=[dict(label='Ellipticity angle χ', expr='deg(0.5*asin(2*ax*ay*sin(rad(d))/(ax^2+ay^2)))', unit='°'), dict(label='Orientation ψ', expr='deg(0.5*atan2(2*ax*ay*cos(rad(d)), ax^2-ay^2))', unit='°')])
S['gal-fourier'] = dict(title='Fourier series of a square wave (sum)',
  params=[P('N', 'Harmonics (odd terms)', 1, 60, 5, step=1)],
  plots=[dict(type='line', x=dict(var='x', min=0, max='4*pi', n=800, label='phase'), y=dict(min=-1.4, max=1.4),
              series=[dict(y='sq(x)', label='square', color='#6f7bb0'), dict(y='4/pi*sum(k, 1, N, sin((2*k-1)*x)/(2*k-1))', label='partial sum')])],
  note='The overshoot near each jump stays near 9% however many terms you add (Gibbs phenomenon).')
S['gal-packet'] = dict(title='Phase velocity vs group velocity (animation)', animate=dict(min=0, max=20, speed=3),
  params=[P('vp', 'Phase velocity', 0.2, 2, 1, step=0.05), P('vg', 'Group velocity', 0.2, 2, 0.6, step=0.05)],
  plots=[dict(type='line', x=dict(var='x', min=-5, max=25, n=900), y=dict(min=-1.1, max=1.1),
              series=[dict(y='gpk(x, vg*t, 4)*cos(6*(x - vp*t))', label='field'), dict(y='gpk(x, vg*t, 4)', label='envelope', color='#ffb547', dash=[4, 4])])],
  note='Crests move at $v_p$; the envelope (and the energy and information) moves at $v_g$. In glass at 1550 nm, $v_p=c/n$ and $v_g=c/n_g$ with $n_g>n$.')
S['gal-bode'] = dict(title='Bode plot of an RC low-pass (log axes)',
  params=[P('R', 'R (Ω)', 10, 1e6, 1000, log=True), P('Cn', 'C (nF)', 0.01, 1000, 10, log=True)],
  vars={'fc': '1/(2*pi*R*Cn*1e-9)'},
  plots=[dict(type='line', x=dict(var='f', min=1, max=1e8, log=True, label='frequency (Hz)'), y=dict(min=-80, max=5, label='dB'),
              series=[dict(y='-10*log10(1+(f/fc)^2)', label='|H|')], markers=[dict(x='fc', label='f_c')], hlines=[dict(y=-3, label='−3 dB')])],
  readouts=[dict(label='Corner f_c', expr='fc', unit='Hz')])

lessons = [
 dict(id='g-1', title='What modules can do now', minutes=4, body=r"""
# A gallery and a reference
Every simulator below is defined **inside this JSON module**, not in the app. New modules can add their own without an app update.

:::tip How to embed
Define `"sims": {"my-sim": {...}}` at module level and write `[[sim:my-sim]]` in any lesson, prompt or solution.
:::

:::details Expression language (click to open)
Arithmetic `+ - * / ^`, comparisons, `a ? b : c`, `sum(k, 1, N, expr)`, `prod(...)`, constants `pi c h hbar kB qe eps0 mu0 NA me`, and functions such as `sin exp ln log10 sqrt hypot atan2 sinc gauss gpk lpk erf besselj db dbv undb etalonT fresnelRs fresnelRp sellmeier planck gbw gbR gouy zr rss rand randn randu randarc randtri wrap clamp`.
:::

[[sim:gal-etalon]]
"""),
 dict(id='g-2', title='Beams, interfaces and dispersion', minutes=5, body="[[sim:gal-gauss]]\n\n[[sim:gal-fresnel]]\n\n[[sim:gal-sellmeier]]\n\n[[sim:gal-packet]]"),
 dict(id='g-3', title='Signals, loops and dynamics', minutes=5, body="[[sim:gal-fft]]\n\n[[sim:gal-pi]]\n\n[[sim:gal-rate]]\n\n[[sim:gal-bode]]\n\n[[sim:gal-fourier]]"),
 dict(id='g-4', title='Uncertainty tools', minutes=4, body="[[sim:gal-mc]]\n\n[[sim:gal-budget]]"),
 dict(id='g-5', title='Optics design tools', minutes=5, body="[[sim:gal-film]]\n\n[[sim:gal-rays]]\n\n[[sim:gal-map]]\n\n[[sim:gal-pol]]\n\n:::warn Paraxial only\nThe ray tracer uses thin lenses and small angles. Use it for layouts and first-order numbers, not aberrations.\n:::"),
]
qs = [
 dict(id='g-multi', type='multi', prompt='Which of these errors are reduced by averaging many readings? (Select all.)',
      choices=['White detector noise', 'A cosine error from sample tilt', 'Laser phase noise uncorrelated between readings', 'A wrong length calibration'], answers=[0, 2],
      solution='Averaging reduces uncorrelated random errors as $1/\\sqrt N$. Tilt and calibration errors are identical in every reading.'),
 dict(id='g-order', type='order', prompt='Put the steps of a GUM uncertainty evaluation in order.',
      items=['Write the measurement model', 'Estimate each input and its standard uncertainty', 'Compute sensitivity coefficients', 'Combine (with correlations)', 'Expand with a coverage factor and report'],
      solution='Model → inputs → sensitivities → combine → expand and report.'),
 dict(id='g-match', type='match', prompt='Match each distribution to its standard uncertainty for half-width $a$.',
      pairs=[['Rectangular', 'a/√3'], ['Triangular', 'a/√6'], ['Arcsine (U-shaped)', 'a/√2'], ['Resolution step q', 'q/√12']], solution='Rectangular $a/\\sqrt3$, triangular $a/\\sqrt6$, arcsine $a/\\sqrt2$, resolution $q/\\sqrt{12}$.'),
 dict(id='g-tmpl', type='numeric', kind='math', vars={'L': [5, 25, 0.5], 'A': {'min': 2, 'max': 12, 'step': 0.01}},
      prompt='Sample in/out in vacuum: $L={{L|3}}$ mm and $\\Delta\\text{OPD}={{A|4}}$ mm. What is $n$? (New numbers every time.)', expr='1 + A/L', tol=1e-5,
      solution='$n=1+\\Delta\\text{OPD}/L=1+{{A|4}}/{{L|3}}={{answer|7}}$.', hint='n = 1 + ΔOPD/L.'),
 dict(id='g-tmpl2', type='numeric', kind='math', vars={'Lmm': [2, 30, 1]}, let={'fsr': 'c/(2*1.4626*Lmm*1e-3)'},
      prompt='A silica etalon ($n_g=1.4626$) is {{Lmm|2}} mm thick. What is its free spectral range in GHz?', expr='fsr/1e9', tol=0.005,
      solution='$\\text{FSR}=c/(2n_gL)={{fsr/1e9|4}}$ GHz. Here is that etalon: [[sim:gal-etalon L={{Lmm|3}}]]'),
 dict(id='g-sim-q', type='mcq', prompt='Use the simulator: in the Fresnel plot for glass ($n_2=1.5$), at what angle does $R_p$ vanish? [[sim:gal-fresnel]]',
      choices=['About 56°', 'About 42°', 'About 34°', 'About 48°'], answer=0, solution='Brewster: $\\tan\\theta_B=1.5$, so 56.3°. (42° is the critical angle going the other way.)'),
]
mod = dict(format='fringe-module', formatVersion=1, id='sim-gallery', title='Sim Gallery & Module Features', icon='🧪', color='#ff8a3d', moduleVersion='1.0.0', minApp=19,
           requires=['sims-v1', 'q-multi', 'q-order', 'q-match', 'q-numeric-template', 'md-callouts'],
           author='Built for Dave · CREOL', description='Working examples of every simulator type (line, parametric, map, bars, ODE, FFT, Monte Carlo, thin-film stack, ray trace, animation) and every question type. A reference for future modules.',
           sims=S, units=[dict(id='gal', title='Simulators & new question types', icon='🧪', summary='Every sim type and question type in one place.', lessons=lessons, questions=qs)])
out = os.path.join(HERE, '..', 'sim-gallery.fringe.json'); json.dump(mod, open(out, 'w'), ensure_ascii=False, indent=1); print(out, len(S), 'sims', len(qs), 'questions')
