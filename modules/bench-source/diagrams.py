"""Labeled block diagrams for the bench modules. Each returns dict(svg, w, h, boxes, title).
Boxes are the label areas that diagram questions hide. Arrows animate (signal flow)."""
from xml.sax.saxutils import escape

STYLE = """<style>
.b{fill:#16214a;stroke:#3fd0ff;stroke-width:2}.b2{fill:#1d1a3f;stroke:#a07cff;stroke-width:2}.b3{fill:#12301f;stroke:#36d399;stroke-width:2}.b4{fill:#33240c;stroke:#ffb547;stroke-width:2}
.t{fill:#e8ecff;font:600 15px system-ui,sans-serif;text-anchor:middle;dominant-baseline:central}
.s{fill:#9aa3c7;font:500 12px system-ui,sans-serif;text-anchor:middle}
.a{fill:none;stroke:#7f8fc4;stroke-width:2.2;stroke-dasharray:7 6;animation:fl 1.1s linear infinite}
.o{fill:none;stroke:#ff8a3d;stroke-width:2.6;stroke-dasharray:7 6;animation:fl .9s linear infinite}
.r{fill:none;stroke:#36d399;stroke-width:2.2;stroke-dasharray:7 6;animation:fl 1.1s linear infinite}
@keyframes fl{to{stroke-dashoffset:-26}}
</style>
<defs><marker id="m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0L10,5L0,10z" fill="#9aa3c7"/></marker></defs>"""


class D:
    def __init__(self, w, h, title):
        self.w, self.h, self.title, self.parts, self.boxes = w, h, title, [], []

    def box(self, x, y, w, h, label, cls='b', sub=None):
        lines = label.split('\n')
        self.parts.append(f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="10"/>')
        n = len(lines)
        for i, ln in enumerate(lines):
            yy = y + h / 2 + (i - (n - 1) / 2) * 18
            self.parts.append(f'<text class="t" x="{x + w / 2}" y="{yy}">{escape(ln)}</text>')
        if sub:
            self.parts.append(f'<text class="s" x="{x + w / 2}" y="{y + h + 15}">{escape(sub)}</text>')
        self.boxes.append(dict(x=x, y=y, w=w, h=h, label=label.replace('\n', ' ')))

    def arrow(self, pts, cls='a'):
        d = 'M' + ' L'.join(f'{x},{y}' for x, y in pts)
        self.parts.append(f'<path class="{cls}" d="{d}" marker-end="url(#m)"/>')

    def note(self, x, y, text):
        self.parts.append(f'<text class="s" x="{x}" y="{y}">{escape(text)}</text>')

    def out(self):
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}">'
               f'<rect width="100%" height="100%" fill="#0b1128"/>{STYLE}{"".join(self.parts)}</svg>')
        return dict(title=self.title, svg=svg, w=self.w, h=self.h, boxes=self.boxes)


def sa_path():
    d = D(640, 330, 'HP 8563E signal path')
    d.box(20, 40, 130, 60, 'Input\nattenuator')
    d.box(190, 40, 110, 60, 'Mixer')
    d.box(190, 175, 110, 56, 'Swept LO', 'b2', sub='10 MHz ref (GPS) sets it')
    d.box(340, 40, 120, 60, 'RBW filter\n(IF)')
    d.box(500, 40, 120, 60, 'Log\namplifier')
    d.box(500, 250, 120, 60, 'Envelope\ndetector')
    d.box(340, 250, 120, 60, 'VBW filter')
    d.box(190, 250, 120, 60, 'Display\ndetector', 'b3')
    d.box(20, 250, 130, 60, 'Screen:\n601 points', 'b4')
    d.arrow([(150, 70), (188, 70)]); d.arrow([(245, 175), (245, 102)], 'a')
    d.arrow([(300, 70), (338, 70)]); d.arrow([(460, 70), (498, 70)])
    d.arrow([(560, 100), (560, 248)]); d.arrow([(500, 280), (462, 280)])
    d.arrow([(340, 280), (312, 280)]); d.arrow([(190, 280), (152, 280)])
    d.note(85, 25, 'your beat in')
    return d.out()


def lock_chain():
    d = D(660, 450, 'Laser-to-comb lock chain')
    d.box(15, 30, 120, 60, 'HP 8168D\nlaser')
    d.box(165, 30, 120, 60, 'Polarization\npaddles')
    d.box(315, 30, 130, 60, 'Brimrose\nAOM', 'b4', sub='+400…500 MHz')
    d.box(315, 150, 130, 56, 'AOM driver\n(VCO)', 'b4')
    d.box(485, 30, 160, 60, 'To experiment\n(1×4 splitter)', 'b3')
    d.box(485, 150, 160, 56, '3 dB coupler')
    d.box(485, 260, 160, 56, 'FFC-100\ncomb', 'b2')
    d.box(255, 260, 160, 56, 'ITU Ch.34\nfilter')
    d.box(15, 260, 175, 56, 'f_opt\nphotodetector')
    d.box(15, 352, 175, 56, '50 MHz\nlow-pass')
    d.box(255, 352, 160, 56, 'SLICE-OPL #2', 'b2', sub='DDS target, e.g. 25 MHz')
    d.box(485, 352, 160, 56, 'GPS 10 MHz', 'b3')
    d.arrow([(135, 60), (163, 60)], 'o'); d.arrow([(285, 60), (313, 60)], 'o')
    d.arrow([(445, 60), (483, 60)], 'o'); d.arrow([(445, 75), (470, 75), (470, 178), (483, 178)], 'o')
    d.arrow([(565, 260), (565, 208)], 'o'); d.arrow([(485, 190), (430, 230), (335, 258)], 'o')
    d.arrow([(255, 288), (192, 288)], 'o'); d.arrow([(100, 316), (100, 350)])
    d.arrow([(190, 380), (253, 380)]); d.arrow([(485, 380), (417, 380)], 'r')
    d.arrow([(380, 352), (380, 208)], 'a'); d.arrow([(380, 150), (380, 92)], 'a')
    d.note(330, 442, 'light (orange) · RF (gray) · reference (green)')
    return d.out()


def opl_inside():
    d = D(640, 340, 'Inside the SLICE-OPL')
    d.box(15, 30, 130, 56, 'Beat input', 'b4', sub='−10…+10 dBm')
    d.box(175, 30, 130, 56, 'N1 prescaler', sub='keep f/N1 < 175 MHz')
    d.box(335, 30, 120, 56, 'N2 divider')
    d.box(485, 30, 140, 56, 'Phase-freq\ndetector', 'b2')
    d.box(485, 150, 140, 56, 'M2 divider')
    d.box(335, 150, 120, 56, 'DDS', 'b2', sub='sets the target')
    d.box(175, 150, 130, 56, 'Reference\n(TCXO / GPS)', 'b3')
    d.box(485, 265, 140, 56, 'PID loop\nfilter')
    d.box(335, 265, 120, 56, 'Output\nlimits')
    d.box(175, 265, 130, 56, 'Actuator\n(AOM tuning)', 'b4')
    d.arrow([(145, 58), (173, 58)]); d.arrow([(305, 58), (333, 58)]); d.arrow([(455, 58), (483, 58)])
    d.arrow([(305, 178), (333, 178)], 'r'); d.arrow([(455, 178), (483, 178)], 'r'); d.arrow([(555, 150), (555, 88)], 'r')
    d.arrow([(625, 58), (632, 58), (632, 293), (627, 293)]); d.arrow([(485, 293), (457, 293)]); d.arrow([(335, 293), (307, 293)], 'o')
    return d.out()


def mzi():
    d = D(660, 400, 'Cryostat Mach–Zehnder, heterodyne')
    d.box(15, 160, 110, 56, 'Light in\n(locked)', 'b4')
    d.box(160, 160, 100, 56, 'Beam\nsplitter 1')
    d.box(300, 30, 120, 56, 'Sample', 'b2', sub='n(T), L(T)')
    d.box(455, 30, 130, 56, 'AeroDIODE\nAOM', 'b4', sub='+80 MHz')
    d.box(300, 290, 120, 56, 'Reference\narm mirror')
    d.box(455, 160, 100, 56, 'Beam\nsplitter 2')
    d.box(585, 100, 70, 56, 'Det A', 'b3')
    d.box(585, 225, 70, 56, 'Det B', 'b3')
    d.box(430, 330, 120, 56, '180°\ncombine')
    d.box(160, 330, 140, 56, 'I/Q\ndemodulator', 'b2')
    d.box(15, 330, 110, 56, 'Rigol\n(GPS clock)', 'b3')
    d.arrow([(125, 188), (158, 188)], 'o'); d.arrow([(210, 160), (210, 58), (298, 58)], 'o'); d.arrow([(420, 58), (453, 58)], 'o')
    d.arrow([(520, 86), (520, 158)], 'o'); d.arrow([(210, 216), (210, 318), (298, 318)], 'o'); d.arrow([(420, 318), (480, 318), (500, 218)], 'o')
    d.arrow([(555, 175), (583, 130)], 'o'); d.arrow([(555, 200), (583, 250)], 'o')
    d.arrow([(620, 156), (640, 156), (640, 358), (552, 358)]); d.arrow([(620, 281), (620, 340), (552, 345)])
    d.arrow([(430, 358), (302, 358)]); d.arrow([(160, 358), (127, 358)])
    return d.out()


ALL = {'sa-path': sa_path, 'lock-chain': lock_chain, 'opl-inside': opl_inside, 'mzi': mzi}
