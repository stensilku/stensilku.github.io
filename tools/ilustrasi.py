# Isometric illustration generator for StensilKu guides
import math
FONT = "Poppins,system-ui,sans-serif"
INK = "#22313a"; LINE = "#3a4a54"; MUTE = "#5b6b74"
C = dict(
    mica_t="#eef7fb", mica_s1="#c9dde6", mica_s2="#b5ccd6", mica_e="#8fb3c2",
    acr_t="#e3ecef", acr_s1="#bcd3d6", acr_s2="#a6c2c5", acr_e="#7fa6aa",
    wood_t="#e8cfa4", wood_s1="#cfae78", wood_s2="#b9965f",
    pcb_t="#2f8a52", pcb_s1="#226a3e", pcb_s2="#1b5732",
    cu="#d0913f", cu2="#b5762a", paste="#a9b1b6", paste2="#8a9399",
    ic="#2b2f33", ic2="#1d2023", pad="#d8382e", cut="#2f6fd6", ok="#1f9a52",
    tape="#e6b54a", tape2="#cf9a2c", steel="#c9cfd4", steel2="#9aa3aa", steel3="#7d878f",
    accent="#b5501c", bg="#f7f4ef")

class Svg:
    def __init__(s, key, w=400, h=250, S=10, cx=200, cy=60):
        s.key, s.w, s.h, s.S, s.cx, s.cy = key, w, h, S, cx, cy
        s.defs, s.body, s.top = [], [], []
        s.defs.append(f'<filter id="{key}-sh" x="-20%" y="-20%" width="140%" height="160%"><feGaussianBlur stdDeviation="5"/></filter>')
        s.defs.append(f'<linearGradient id="{key}-mica" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff" stop-opacity=".95"/><stop offset=".55" stop-color="{C["mica_t"]}" stop-opacity=".85"/><stop offset="1" stop-color="#d7e9f1" stop-opacity=".85"/></linearGradient>')
        s.defs.append(f'<linearGradient id="{key}-acr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4f8f9"/><stop offset="1" stop-color="{C["acr_t"]}"/></linearGradient>')
        s.defs.append(f'<linearGradient id="{key}-pcb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3aa064"/><stop offset="1" stop-color="{C["pcb_t"]}"/></linearGradient>')
        s.defs.append(f'<linearGradient id="{key}-steel" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{C["steel3"]}"/><stop offset=".45" stop-color="#eef1f3"/><stop offset="1" stop-color="{C["steel2"]}"/></linearGradient>')
        s.defs.append(f'<linearGradient id="{key}-beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff6a5a" stop-opacity=".2"/><stop offset="1" stop-color="#ff3b2f" stop-opacity=".95"/></linearGradient>')
        s.defs.append(f'<radialGradient id="{key}-glow"><stop offset="0" stop-color="#fff" stop-opacity="1"/><stop offset=".35" stop-color="#ffd2c8" stop-opacity=".9"/><stop offset="1" stop-color="#ff6a5a" stop-opacity="0"/></radialGradient>')
        s.defs.append(f'<linearGradient id="{key}-paste" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cdd3d7"/><stop offset="1" stop-color="{C["paste2"]}"/></linearGradient>')
    def g(s, k): return f'url(#{s.key}-{k})'
    def P(s, x, y, z=0):
        return (s.cx + (x - y) * 0.8660254 * s.S, s.cy + (x + y) * 0.5 * s.S - z * s.S)
    def pts(s, arr): return ' '.join(f'{a:.1f},{b:.1f}' for a, b in arr)
    def poly(s, arr3, fill, stroke=LINE, sw=1.1, extra='', top=False):
        el = f'<polygon points="{s.pts([s.P(*p) for p in arr3])}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
        (s.top if top else s.body).append(el)
    def raw(s, el, top=False): (s.top if top else s.body).append(el)
    def shadow(s, x, y, w, d, z=0, op=.22, grow=1.0):
        q = [s.P(x - grow, y - grow, z), s.P(x + w + grow, y - grow, z), s.P(x + w + grow, y + d + grow, z), s.P(x - grow, y + d + grow, z)]
        q = [(a + 6, b + 8) for a, b in q]
        s.body.append(f'<polygon points="{s.pts(q)}" fill="#3b2a1a" opacity="{op}" filter="url(#{s.key}-sh)"/>')
    def slab(s, x, y, w, d, z, h, top, s1, s2, sw=1.1, holes=(), op=1, stroke=LINE, inner=None, inner_walls=None):
        o = f'opacity="{op}"' if op != 1 else ''
        s.poly([(x + w, y, z), (x + w, y + d, z), (x + w, y + d, z + h), (x + w, y, z + h)], s1, stroke, sw, o)
        s.poly([(x, y + d, z), (x + w, y + d, z), (x + w, y + d, z + h), (x, y + d, z + h)], s2, stroke, sw, o)
        outer = [s.P(x, y, z + h), s.P(x + w, y, z + h), s.P(x + w, y + d, z + h), s.P(x, y + d, z + h)]
        d_ = 'M' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b in outer) + 'Z'
        if inner:
            ip = [s.P(a, b, z + h) for a, b in inner]
            d_ += 'M' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b in ip) + 'Z'
        for hx, hy, r in holes:
            c = s.P(hx, hy, z + h); rx, ry = 1.2247 * r * s.S, 0.7071 * r * s.S
            d_ += f'M{c[0]-rx:.1f},{c[1]:.1f}a{rx:.1f},{ry:.1f} 0 1 0 {2*rx:.1f},0a{rx:.1f},{ry:.1f} 0 1 0 {-2*rx:.1f},0Z'
        s.body.append(f'<path d="{d_}" fill="{top}" fill-rule="evenodd" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" {o}/>')
        for hx, hy, r in holes:  # hole depth shading
            c = s.P(hx, hy, z + h); rx, ry = 1.2247 * r * s.S, 0.7071 * r * s.S
            s.body.append(f'<path d="M{c[0]-rx:.1f},{c[1]:.1f}a{rx:.1f},{ry:.1f} 0 0 1 {2*rx:.1f},0" fill="none" stroke="#000" stroke-opacity=".25" stroke-width="2.2"/>')
    def rect(s, x, y, w, d, z, fill, stroke='none', sw=0.8, top=False, extra=''):
        s.poly([(x, y, z), (x + w, y, z), (x + w, y + d, z), (x, y + d, z)], fill, stroke, sw, extra, top)
    def box(s, x, y, w, d, z, h, t, s1, s2, sw=0.8, stroke=LINE):
        s.poly([(x + w, y, z), (x + w, y + d, z), (x + w, y + d, z + h), (x + w, y, z + h)], s1, stroke, sw)
        s.poly([(x, y + d, z), (x + w, y + d, z), (x + w, y + d, z + h), (x, y + d, z + h)], s2, stroke, sw)
        s.poly([(x, y, z + h), (x + w, y, z + h), (x + w, y + d, z + h), (x, y + d, z + h)], t, stroke, sw)
    def ellipse(s, x, y, z, r, fill, stroke=LINE, sw=1, top=False, extra=''):
        c = s.P(x, y, z)
        s.raw(f'<ellipse cx="{c[0]:.1f}" cy="{c[1]:.1f}" rx="{1.2247*r*s.S:.1f}" ry="{0.7071*r*s.S:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>', top)
    def cyl(s, x, y, z, r, h, fill=None, top_fill=None):
        fill = fill or s.g('steel')
        b = s.P(x, y, z); t = s.P(x, y, z + h); rx, ry = 1.2247 * r * s.S, 0.7071 * r * s.S
        s.body.append(f'<path d="M{b[0]-rx:.1f},{t[1]:.1f}V{b[1]:.1f}a{rx:.1f},{ry:.1f} 0 0 0 {2*rx:.1f},0V{t[1]:.1f}Z" fill="{fill}" stroke="{LINE}" stroke-width=".9"/>')
        s.body.append(f'<ellipse cx="{t[0]:.1f}" cy="{t[1]:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{top_fill or "#e9edf0"}" stroke="{LINE}" stroke-width=".9"/>')
    def text(s, x, y, t, size=13, weight=600, anchor='start', fill=INK, top=True):
        lines = t.split('\n')
        sp = ''.join(f'<tspan x="{x}" dy="{0 if i == 0 else size*1.2:.1f}">{l}</tspan>' for i, l in enumerate(lines))
        s.raw(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{sp}</text>', top)
    def call(s, px, py, tx, ty, t, anchor=None, size=14):
        lines = t.split(chr(10)); lh = size * 1.2; wid = max(len(l) for l in lines) * size * 0.58
        n = len(lines)
        if anchor == 'middle':
            if ty < py:  # label above
                ly = ty + 5; base = ty - (n - 1) * lh
            else:
                ly = ty - size; base = ty
            tx = min(max(tx, 8 + wid / 2), s.w - 8 - wid / 2)
            s.raw(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.6" fill="{INK}"/><path d="M{px:.1f},{py:.1f}L{px:.1f},{ly:.1f}" stroke="{INK}" stroke-width="1"/>', True)
            s.text(px if abs(px - tx) < wid / 2 else tx, base, t, size, 500, 'middle'); return
        side = 'R' if anchor == 'start' else 'L' if anchor == 'end' else ('R' if px <= tx else 'L')
        if side == 'R':
            tx = min(tx, s.w - 10 - wid)
            if tx < px + 8 and anchor != 'start': side = 'L'; tx = px - 20
        if side == 'L':
            tx = max(tx, 10 + wid)
        ax = tx - 4 if side == 'R' else tx + 4
        s.raw(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.6" fill="{INK}"/><path d="M{px:.1f},{py:.1f}L{ax:.1f},{ty:.1f}" stroke="{INK}" stroke-width="1"/>', True)
        s.text(tx, ty + size * 0.35 - (n - 1) * lh / 2, t, size, 500, 'start' if side == 'R' else 'end')
    def callP(s, p3, tx, ty, t, anchor=None):
        a, b = s.P(*p3); s.call(a, b, tx, ty, t, anchor)
    def arrow(s, x1, y1, x2, y2, col=None, sw=2.4):
        col = col or C['accent']
        ang = math.atan2(y2 - y1, x2 - x1); L = 9
        a1 = (x2 - L * math.cos(ang - .45), y2 - L * math.sin(ang - .45)); a2 = (x2 - L * math.cos(ang + .45), y2 - L * math.sin(ang + .45))
        s.raw(f'<path d="M{x1:.1f},{y1:.1f}L{x2:.1f},{y2:.1f}M{a1[0]:.1f},{a1[1]:.1f}L{x2:.1f},{y2:.1f}L{a2[0]:.1f},{a2[1]:.1f}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>', True)
    def out(s, label):
        return (f'<svg class="il" viewBox="0 0 {s.w} {s.h}" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg">'
                f'<defs>{"".join(s.defs)}</defs><rect width="{s.w}" height="{s.h}" rx="14" fill="{C["bg"]}"/>' + ''.join(s.body) + ''.join(s.top) + '</svg>')

# ---------- reusable scene parts ----------
def pcb_parts(s, x, y, z, w, d, paste=False, comps=True, pads=True):
    """Simple populated PCB layout on top surface at z (board is w x d)."""
    items = []
    # QFN-like IC centre
    icx, icy = x + w * 0.42, y + d * 0.35
    if pads:
        for i in range(5):
            for (px, py, pw, pd) in [(icx - 1.1, icy + 0.4 + i * 0.8, 0.8, 0.4), (icx + 4.3, icy + 0.4 + i * 0.8, 0.8, 0.4),
                                     (icx + 0.4 + i * 0.8, icy - 1.1, 0.4, 0.8), (icx + 0.4 + i * 0.8, icy + 4.3, 0.4, 0.8)]:
                s.rect(px, py, pw, pd, z, C['paste'] if paste else C['cu'])
        s.rect(icx + 0.6, icy + 0.6, 2.8, 2.8, z, C['paste'] if paste else C['cu'])
        for k in range(4):  # 0603 pairs
            bx, by = x + w * 0.12, y + d * 0.2 + k * 1.6
            s.rect(bx, by, 0.8, 0.9, z, C['paste'] if paste else C['cu']); s.rect(bx + 1.6, by, 0.8, 0.9, z, C['paste'] if paste else C['cu'])
        for k in range(8):  # connector row
            s.rect(x + w * 0.2 + k * 0.9, y + d * 0.82, 0.45, 1.2, z, C['paste'] if paste else C['cu'])
        for k in range(2):
            s.rect(x + w * 0.8, y + d * 0.25 + k * 2.2, 1.4, 1.4, z, C['paste'] if paste else C['cu'])
    if comps:
        s.box(icx, icy, 4.0, 4.0, z, 0.7, C['ic'], C['ic2'], '#14171a', .6)
        for k in range(4):
            bx, by = x + w * 0.12, y + d * 0.2 + k * 1.6
            s.box(bx + 0.1, by + 0.05, 2.2, 0.8, z, 0.6, '#c8a26a' if k % 2 else '#7a5a3c', '#a07f4f', '#8a6a40', '#4a3520', .5)
        s.box(x + w * 0.2, y + d * 0.78, 7.4, 1.6, z, 1.4, '#e6e6e6', '#c7c7c7', '#b0b0b0', '#555', .6)

def board(s, x, y, w, d, z, h=0.8, paste=False, comps=False, pads=True):
    s.slab(x, y, w, d, z, h, s.g('pcb'), C['pcb_s1'], C['pcb_s2'], .9)
    pcb_parts(s, x, y, z + h, w, d, paste, comps, pads)

def stencil_pads(s, x, y, z, w, d, col=None):
    col = col or C['pad']
    icx, icy = x + w * 0.42, y + d * 0.35
    for i in range(5):
        for (px, py, pw, pd) in [(icx - 1.0, icy + 0.45 + i * 0.8, 0.6, 0.3), (icx + 4.4, icy + 0.45 + i * 0.8, 0.6, 0.3),
                                 (icx + 0.45 + i * 0.8, icy - 1.0, 0.3, 0.6), (icx + 0.45 + i * 0.8, icy + 4.4, 0.3, 0.6)]:
            s.rect(px, py, pw, pd, z, col)
    for a in range(2):
        for b in range(2): s.rect(icx + 0.8 + a * 1.3, icy + 0.8 + b * 1.3, 1.0, 1.0, z, col)
    for k in range(4):
        bx, by = x + w * 0.12, y + d * 0.2 + k * 1.6
        s.rect(bx + 0.05, by + 0.05, 0.7, 0.8, z, col); s.rect(bx + 1.65, by + 0.05, 0.7, 0.8, z, col)
    for k in range(8): s.rect(x + w * 0.2 + k * 0.9 + 0.05, y + d * 0.82 + 0.05, 0.35, 1.1, z, col)

def laser_head(s, px, py, tip_z, beam=True):
    a, b = s.P(px, py, tip_z)
    hx, hy = a, b - 70
    s.raw(f'<rect x="{hx-17:.1f}" y="{hy-46:.1f}" width="34" height="30" rx="4" fill="url(#{s.key}-steel)" stroke="{LINE}"/>'
          f'<rect x="{hx-11:.1f}" y="{hy-16:.1f}" width="22" height="16" fill="url(#{s.key}-steel)" stroke="{LINE}"/>'
          f'<path d="M{hx-11:.1f},{hy:.1f}L{hx+11:.1f},{hy:.1f}L{hx+4:.1f},{hy+16:.1f}L{hx-4:.1f},{hy+16:.1f}Z" fill="url(#{s.key}-steel)" stroke="{LINE}"/>'
          f'<path d="M{hx+17:.1f},{hy-36:.1f}c18,0 22,-8 40,-10" fill="none" stroke="#c0392b" stroke-width="2.4"/>', True)
    if beam:
        s.raw(f'<path d="M{hx-2.5:.1f},{hy+16:.1f}L{hx+2.5:.1f},{hy+16:.1f}L{a+0.8:.1f},{b:.1f}L{a-0.8:.1f},{b:.1f}Z" fill="url(#{s.key}-beam)"/>'
              f'<circle cx="{a:.1f}" cy="{b:.1f}" r="11" fill="url(#{s.key}-glow)"/>', True)
    return hx, hy

# ---------- illustrations ----------
def il_import():
    s = Svg('i1', S=9, cx=118, cy=70)
    # laptop
    s.shadow(0, 0, 14, 10, 0, .18)
    s.slab(0, 0, 14, 10, 0, 0.6, '#d9dde0', '#b9bfc4', '#a6adb3', .9)
    s.rect(1, 1.2, 12, 6.2, 0.6, '#c3c9ce', '#8d959b', .6)
    s.rect(4.5, 8, 5, 1.2, 0.6, '#c3c9ce', '#8d959b', .6)
    sc = [s.P(0, 0, 0.6), s.P(14, 0, 0.6), s.P(14, 0, 9.6), s.P(0, 0, 9.6)]
    s.raw(f'<polygon points="{s.pts(sc)}" fill="#2a3138" stroke="{LINE}"/>')
    inner = [s.P(0.7, 0, 1.3), s.P(13.3, 0, 1.3), s.P(13.3, 0, 8.9), s.P(0.7, 0, 8.9)]
    s.raw(f'<polygon points="{s.pts(inner)}" fill="#1f6b43"/>')
    for (a, b, w, h) in [(3, 6.8, 2, 1.2), (3, 4.6, 2, 1.2), (6.5, 3.2, 3, 3), (10.5, 6.2, 1.2, 2), (10.5, 3, 1.2, 2)]:
        q = [s.P(a, 0, b), s.P(a + w, 0, b), s.P(a + w, 0, b - h), s.P(a, 0, b - h)]
        s.raw(f'<polygon points="{s.pts(q)}" fill="{C["cu"]}"/>')
    # arrow
    s.arrow(205, 120, 250, 120)
    # stencil sheet right
    s2 = (300, 70)
    t = Svg('tmp', S=9, cx=s2[0], cy=s2[1])
    s.cx, s.cy = 292, 64
    s.shadow(0, 0, 12, 12, 0, .15)
    s.slab(0, 0, 12, 12, 0, 0.25, s.g('mica'), C['mica_s1'], C['mica_s2'], .9)
    stencil_pads(s, 1.2, 1.2, 0.25, 9.6, 9.6)
    s.text(70, 232, '.kicad_pcb', 14, 600, 'start')
    s.text(300, 232, 'StensilKu', 14, 600, 'middle')
    return s.out('Fail PCB KiCad ditukar menjadi stensil oleh StensilKu')

def il_pads():
    s = Svg('i2', S=9.6, cx=196, cy=52)
    s.shadow(0, 0, 18, 12, 0, .15)
    s.slab(0, 0, 18, 12, 0, 0.3, s.g('mica'), C['mica_s1'], C['mica_s2'])
    z = 0.3
    # shrink pad
    s.rect(1.5, 1.5, 3.6, 3.6, z, 'none', C['ok'], 1.2, extra='stroke-dasharray="3 2"')
    s.rect(1.9, 1.9, 2.8, 2.8, z, C['pad'])
    # fine pitch
    for k in range(4):
        s.rect(7 + k * 0.9, 1.4, 0.5, 3.8, z, 'none', C['ok'], 1, extra='stroke-dasharray="3 2"')
        s.rect(7.08 + k * 0.9, 1.5, 0.34, 3.6, z, C['pad'])
    # window pane
    s.rect(12, 6, 4.6, 4.6, z, 'none', C['ok'], 1.2, extra='stroke-dasharray="3 2"')
    for a in range(3):
        for b in range(3): s.rect(12.3 + a * 1.45, 6.3 + b * 1.45, 1.1, 1.1, z, C['pad'])
    s.callP((1.5, 3.3, z), 120, 40, 'Kecilkan setiap sisi\n(hijau = saiz asal)', 'end')
    s.callP((9.2, 1.4, z), 270, 34, 'Pic halus: jambatan\nantara pin kekal', 'start')
    s.callP((15, 10.6, z), 286, 214, 'Window-pane\n60% liputan', 'start')
    s.callP((1.8, 8.8, z), 170, 214, 'Bukaan minimum\nmelindungi pad halus', 'end')
    for k in range(3): s.rect(1.6 + k * 1.2, 8.6, 0.5, 0.5, z, C['pad'])
    return s.out('Pad dikecilkan, pin pic halus dan window-pane pada pad besar')

def il_calib():
    s = Svg('i3', S=8.4, cx=136, cy=52)
    s.shadow(0, 0, 18, 12, 0, .15)
    hole = [(11.5, 5.5), (15.5, 5.5), (15.5, 9.5), (11.5, 9.5)]
    s.slab(0, 0, 18, 12, 0, 0.3, s.g('mica'), C['mica_s1'], C['mica_s2'], inner=hole)
    z = 0.3
    for i, sz in enumerate([0.2, 0.3, 0.4, 0.6, 0.8, 1.0]):
        s.rect(1.5 + i * 1.6, 1.5, sz, sz, z, C['pad'])
        s.ellipse(1.5 + i * 1.6 + 0.5, 3.6, z, sz / 2, C['pad'], 'none')
    for r in range(3):
        for j in range(8): s.rect(1.5 + j * (0.5 + r * 0.15), 6 + r * 1.8, 0.22 + r * 0.05, 1.1, z, C['pad'])
    # dropped square piece
    s.shadow(20, 9, 4, 4, 0, .2)
    s.slab(20, 9, 3.9, 3.9, 0, 0.3, s.g('mica'), C['mica_s1'], C['mica_s2'])
    # caliper (flat drawing)
    s.raw(f'''<g transform="translate(268 44) rotate(12)"><rect x="0" y="0" width="112" height="16" rx="2" fill="url(#i3-steel)" stroke="{LINE}"/>
<path d="M4 16v44h12V16M38 16v30h12V16" fill="url(#i3-steel)" stroke="{LINE}"/><rect x="30" y="-12" width="48" height="26" rx="4" fill="#e9b84a" stroke="{LINE}"/>
<rect x="36" y="-8" width="30" height="12" rx="2" fill="#cfe3c8" stroke="{LINE}" stroke-width=".8"/><text x="51" y="2" font-family="{FONT}" font-size="9" font-weight="600" text-anchor="middle" fill="{INK}">10.08</text>
{''.join(f'<path d="M{6+i*6} 0v{4 if i%2 else 7}" stroke="{LINE}" stroke-width=".8"/>' for i in range(18))}</g>''', True)
    s.callP((3.0, 1.6, z), 40, 28, 'Pad 0.2–1.0 mm')
    s.callP((1.5, 9.6, z), 24, 200, 'Pin pic halus\n0.4–0.8 mm')
    s.callP((13.5, 9.5, z), 210, 228, 'Lubang 10 mm', 'start')
    s.callP((22, 13, 0.3), 330, 222, 'Kepingan', 'start')
    s.text(390, 150, 'kerf =\n(lubang − kepingan) ÷ 2', 11.5, 500, 'end', MUTE)
    return s.out('Corak ujian dengan pad pelbagai saiz, pin pic halus, ujian kerf dan angkup')

def il_plate():
    s = Svg('i4', S=8.6, cx=196, cy=40)
    s.shadow(0, 0, 22, 16, 0, .18)
    holes = [(2, 2, .7), (20, 2, .7), (2, 14, .7), (17.6, 14, .7)]
    s.slab(0, 0, 22, 16, 0, 0.3, s.g('mica'), C['mica_s1'], C['mica_s2'], holes=holes)
    s.rect(6, 4.5, 10, 7, 0.3, '#2f8a52', C['ok'], 1.1, extra='fill-opacity=".18" stroke-dasharray="4 3"')
    stencil_pads(s, 6, 4.5, 0.3, 10, 7)
    s.callP((0, 0, 0.3), 30, 24, 'Bucu atas tajam')
    s.callP((17.6, 14, 0.3), 250, 222, 'Satu lubang dianjak:\ntidak boleh terbalik', 'start')
    s.callP((2, 14, 0.3), 150, 196, 'Lubang pin 3.2 mm', 'end')
    a, b = s.P(16, 0, 0.3); c, d = s.P(22, 0, 0.3)
    s.raw(f'<path d="M{a:.1f},{b-18:.1f}L{c:.1f},{d-18:.1f}" stroke="{C["accent"]}" stroke-width="1.6"/><path d="M{a:.1f},{b-24:.1f}v12M{c:.1f},{d-24:.1f}v12" stroke="{C["accent"]}" stroke-width="1.2"/>', True)
    s.text((a + c) / 2 + 8, (b + d) / 2 - 26, 'margin', 12, 600, 'start', C['accent'])
    return s.out('Plat stensil dengan margin, lubang pin, lubang dianjak dan bucu atas tajam')

def il_layers():
    s = Svg('i5')
    s.raw(f'''<rect x="22" y="18" width="356" height="214" rx="10" fill="#fff" stroke="#c9ced2"/>
<path d="M22 28a10 10 0 0 1 10-10h336a10 10 0 0 1 10 10v16H22z" fill="#e8ecef"/>
<circle cx="38" cy="31" r="4.5" fill="#ef6a5e"/><circle cx="52" cy="31" r="4.5" fill="#f4bf4f"/><circle cx="66" cy="31" r="4.5" fill="#61c554"/>
<text x="200" y="35" font-family="{FONT}" font-size="11.5" font-weight="600" text-anchor="middle" fill="{MUTE}">Perisian laser · Layer</text>
<g font-family="{FONT}" font-size="12" fill="{INK}"><text x="40" y="66" font-weight="600">Layer</text><text x="120" y="66" font-weight="600">Mod</text><text x="190" y="66" font-weight="600">Laju</text><text x="268" y="66" font-weight="600">Kuasa</text></g>
<path d="M34 74h332" stroke="#dfe3e6"/>
<g font-family="{FONT}" font-size="12.5" fill="{INK}">
<rect x="40" y="86" width="56" height="26" rx="5" fill="{C['pad']}"/><text x="68" y="103" fill="#fff" font-weight="600" text-anchor="middle">PAD</text>
<text x="120" y="104" font-weight="600">Scan</text><text x="190" y="104">ikut ujian</text><rect x="268" y="94" width="80" height="8" rx="4" fill="#e7eaec"/><rect x="268" y="94" width="30" height="8" rx="4" fill="{C['pad']}"/>
<rect x="40" y="124" width="56" height="26" rx="5" fill="{C['cut']}"/><text x="68" y="141" fill="#fff" font-weight="600" text-anchor="middle">POTONG</text>
<text x="120" y="142" font-weight="600">Cut</text><text x="190" y="142">perlahan</text><rect x="268" y="132" width="80" height="8" rx="4" fill="#e7eaec"/><rect x="268" y="132" width="70" height="8" rx="4" fill="{C['cut']}"/>
<rect x="40" y="162" width="56" height="26" rx="5" fill="{C['ok']}"/><text x="68" y="179" fill="#fff" font-weight="600" text-anchor="middle">RUJUK</text>
<text x="120" y="180" font-weight="600">Scan</text><text x="190" y="180">laju</text><rect x="268" y="170" width="80" height="8" rx="4" fill="#e7eaec"/><rect x="268" y="170" width="12" height="8" rx="4" fill="{C['ok']}"/>
</g><text x="40" y="216" font-family="{FONT}" font-size="11.5" fill="{MUTE}">Import 1:1 · unit mm · PLT: pen 1/2/3</text>''')
    return s.out('Tetapan layer dalam perisian laser: pad Scan, potong Cut, rujukan Scan ringan')

def il_bed():
    s = Svg('i6', S=7.6, cx=172, cy=104)
    s.shadow(0, 0, 26, 14, 0, .18)
    s.slab(0, 0, 26, 14, -1.2, 1.2, '#cfd5da', '#aeb6bc', '#9aa3aa', .9)
    for i in range(1, 26, 2):
        a, b = s.P(i, 0.4, 0); c, d = s.P(i, 13.6, 0)
        s.raw(f'<path d="M{a:.1f},{b:.1f}L{c:.1f},{d:.1f}" stroke="#aab2b8" stroke-width=".8"/>')
    s.slab(5, 2.5, 15, 9, 0, 0.2, s.g('mica'), C['mica_s1'], C['mica_s2'], .9)
    for (x, y, rot) in [(4.4, 2, 0), (18.6, 2, 0), (4.4, 10.6, 0), (18.6, 10.6, 0)]:
        s.rect(x, y, 2, 1.4, 0.22, C['tape'], C['tape2'], .7, extra='opacity=".92"')
    hx, hy = laser_head(s, 12.5, 7, 0.2, beam=False)
    a, b = s.P(12.5, 7, 0.2)
    s.raw(f'<path d="M{hx+32:.1f},{hy+16:.1f}V{b:.1f}" stroke="{C["accent"]}" stroke-width="1.6"/><path d="M{hx+26:.1f},{hy+16:.1f}h12M{hx+26:.1f},{b:.1f}h12" stroke="{C["accent"]}" stroke-width="1.6"/>', True)
    s.text(hx + 44, (hy + 16 + b) / 2 + 4, 'jarak fokus', 14, 600, 'start', C['accent'])
    s.callP((4.8, 2.4, 0.22), 150, 70, 'Pita di bucu:\nmika rata, tiada kedut', 'end')
    s.callP((5, 11.5, 0.2), 24, 226, 'Filem mika 0.1–0.15 mm')
    return s.out('Filem mika dilekat rata pada katil laser dengan pita, dan jarak fokus kepala laser')

def il_cut():
    s = Svg('i7', S=9.5, cx=196, cy=92)
    s.shadow(0, 0, 18, 13, 0, .18)
    s.slab(0, 0, 18, 13, 0, 0.3, s.g('mica'), C['mica_s1'], C['mica_s2'])
    z = 0.3
    s.rect(0.9, 0.9, 16.2, 11.2, z, 'none', C['cut'], 1.8)
    stencil_pads(s, 3, 1.8, z, 12, 9.4)
    laser_head(s, 9.3, 5.4, z)
    s.callP((5.2, 3.7, z), 30, 64, 'Merah = Scan (pad)')
    s.callP((15, 12.1, z), 262, 216, 'Biru = Cut\n(bingkai, lubang)', 'start')
    s.text(24, 92, 'Scan pad dahulu,\nkemudian Cut', 12.5, 600, 'start', MUTE)
    return s.out('Kepala laser memotong stensil: pad di-scan dan bingkai dipotong')

def il_light():
    s = Svg('i8', S=9, cx=150, cy=60)
    # lamp glow
    s.raw(f'<circle cx="300" cy="96" r="78" fill="#fff3c9" opacity=".75"/><circle cx="300" cy="96" r="44" fill="#ffe89a" opacity=".85"/><circle cx="300" cy="96" r="24" fill="#fff8de" stroke="#e8c45a" stroke-width="2"/>'
          + ''.join(f'<path d="M{300+34*math.cos(a):.1f},{96+34*math.sin(a):.1f}L{300+52*math.cos(a):.1f},{96+52*math.sin(a):.1f}" stroke="#e8c45a" stroke-width="2.4" stroke-linecap="round"/>' for a in [i * math.pi / 4 for i in range(8)]))
    # tilted stencil (vertical-ish plane facing viewer)
    pts = [(70, 40), (230, 60), (230, 200), (70, 186)]
    s.raw(f'<polygon points="{s.pts(pts)}" fill="url(#i8-mica)" stroke="{LINE}" stroke-width="1.2"/><polygon points="230,60 236,64 236,204 230,200" fill="{C["mica_s1"]}" stroke="{LINE}"/>')
    def q(u, v, w, h):
        def m(a, b): return (70 + 160 * a + 0 * b, 40 + 20 * a + 146 * b - 0 * a)
        return [m(u, v), m(u + w, v), m(u + w, v + h), m(u, v + h)]
    for (u, v, w, h) in [(.15, .2, .08, .06), (.15, .32, .08, .06), (.15, .44, .08, .06), (.4, .3, .22, .26), (.75, .22, .05, .16), (.75, .5, .05, .16)] + [(.32 + k * .045, .7, .022, .12) for k in range(8)]:
        s.raw(f'<polygon points="{s.pts(q(u, v, w, h))}" fill="#fffbe6" stroke="#d9b54c" stroke-width="1"/>')
    s.call(196, 112, 330, 214, 'Setiap bukaan tembus\ncahaya dan bersih', 'start')
    s.call(90, 186, 40, 226, 'Lap dengan IPA', 'start')
    return s.out('Stensil diangkat ke arah lampu untuk menyemak setiap bukaan')

def il_stack():
    s = Svg('i9', S=7.8, cx=160, cy=40, h=280)
    W, D = 20, 14
    holes = [(1.6, 1.6, .55), (W - 1.6, 1.6, .55), (1.6, D - 1.6, .55), (W - 3.4, D - 1.6, .55)]
    s.shadow(0, 0, W, D, -14, .25)
    s.slab(0, 0, W, D, -14, 1.4, s.g('acr'), C['acr_s1'], C['acr_s2'], holes=holes)
    for hx, hy, r in holes: s.cyl(hx, hy, -12.6, .5, 9.5)
    pocket = [(5, 3.5), (15, 3.5), (15, 10.5), (5, 10.5)]
    s.slab(0, 0, W, D, -6.5, 0.9, s.g('acr'), C['acr_s1'], C['acr_s2'], holes=holes, inner=pocket)
    board(s, 5.1, 3.6, 9.8, 6.8, -6.5, 0.8, comps=False)
    s.shadow(0, 0, W, D, 0, .08)
    s.slab(0, 0, W, D, 0, 0.25, s.g('mica'), C['mica_s1'], C['mica_s2'], holes=holes)
    stencil_pads(s, 5.1, 3.6, 0.25, 9.8, 6.8)
    for hx, hy, r in holes:
        a, b = s.P(hx, hy, 0.25); c, d = s.P(hx, hy, -12.6)
        s.raw(f'<path d="M{a:.1f},{b:.1f}L{c:.1f},{d:.1f}" stroke="{LINE}" stroke-width="1" stroke-dasharray="4 4" opacity=".7"/>', True)
    s.callP((W, D / 2, 0.25), 330, 70, 'Stensil (mika)')
    s.callP((W, D / 2, -5.6), 330, 132, 'Locator + PCB')
    s.callP((W, D / 2, -12.6), 330, 196, 'Tapak')
    s.callP((1.6, D - 1.6, -9), 30, 262, 'Pin dowel 3 mm')
    return s.out('Susunan jig: tapak dengan pin dowel, locator dengan PCB, dan stensil di atas')

def il_hinge(lift=False, paste=False, key='i10'):
    s = Svg(key, S=8.6 if not lift else 7.6, cx=196 if not lift else 186, cy=46 if not lift else 92)
    W, D = 22, 15
    s.shadow(0, 0, W, D, 0, .2)
    s.slab(0, 0, W, D, 0, 1.4, s.g('acr'), C['acr_s1'], C['acr_s2'])
    pocket = [(6, 4.5), (16, 4.5), (16, 11.5), (6, 11.5)]
    s.slab(0, 0, W, D, 1.4, 0.8, s.g('acr'), C['acr_s1'], C['acr_s2'], inner=pocket)
    board(s, 6.1, 4.6, 9.8, 6.8, 1.4, 0.8, paste=paste, comps=False, pads=True)
    z = 2.25
    if not lift:
        s.slab(0, 0, W, D, z, 0.2, s.g('mica'), C['mica_s1'], C['mica_s2'], op=.92)
        stencil_pads(s, 6.1, 4.6, z + 0.2, 9.8, 6.8)
        s.rect(-0.3, -0.2, W + 0.6, 1.6, z + 0.2, C['tape'], C['tape2'], .8, top=True, extra='opacity=".9"')
        s.callP((W / 2, 0.6, z + 0.2), 120, 22, 'Pita kapton = engsel', 'end')
        s.callP((W, D, z), 330, 222, 'Tutup seperti kulit buku', 'start')
    else:
        # stencil rotated up around y=0 edge (hinge) ~ 65 deg
        ang = math.radians(52)
        def R(x, y, zz=0): return (x, y * math.cos(ang), z + y * math.sin(ang) + zz)
        corners = [R(0, 0), R(W, 0), R(W, D), R(0, D)]
        s.poly(corners, s.g('mica'), LINE, 1.1, 'opacity=".92"', True)
        for (px, py, pw, pd) in [(9, 6, 4, 4), (7, 6, .7, .8), (7, 8, .7, .8), (8.6, 13.3, 6, .9)]:
            s.poly([R(px, py), R(px + pw, py), R(px + pw, py + pd), R(px, py + pd)], '#ffffff', LINE, .6, 'opacity=".9"', True)
        s.rect(-0.3, -0.2, W + 0.6, 1.4, z, C['tape'], C['tape2'], .8, top=True)
        a, b = s.P(W, D * math.cos(ang), z + D * math.sin(ang))
        s.arrow(a + 22, b + 70, a + 22, b + 20)
        s.text(388, 40, 'Angkat lurus,\nperlahan', 14, 600, 'end')
        s.callP((15, 9, 2.25), 330, 226, 'Paste kemas pada pad', 'start')
    return s.out('Stensil dipasang sebagai engsel dengan pita kapton' if not lift else 'Stensil diangkat lurus meninggalkan paste pada pad')

def il_section():
    s = Svg('i11')
    y0 = 150
    s.raw(f'''<rect x="24" y="{y0}" width="352" height="34" fill="{C['acr_t']}" stroke="{LINE}" stroke-width="1.2"/>
<rect x="24" y="{y0-24}" width="88" height="24" fill="{C['acr_t']}" stroke="{LINE}" stroke-width="1.2"/><rect x="288" y="{y0-24}" width="88" height="24" fill="{C['acr_t']}" stroke="{LINE}" stroke-width="1.2"/>
<rect x="116" y="{y0-24}" width="168" height="24" fill="{C['pcb_t']}" stroke="{LINE}" stroke-width="1.2"/>
<rect x="136" y="{y0-29}" width="20" height="5" fill="{C['cu']}"/><rect x="182" y="{y0-29}" width="36" height="5" fill="{C['cu']}"/><rect x="244" y="{y0-29}" width="20" height="5" fill="{C['cu']}"/>
<rect x="24" y="{y0-35}" width="352" height="6" fill="{C['mica_t']}" stroke="{LINE}" stroke-width="1"/>
<rect x="136" y="{y0-35}" width="20" height="6" fill="{C['bg']}"/><rect x="182" y="{y0-35}" width="36" height="6" fill="{C['bg']}"/><rect x="244" y="{y0-35}" width="20" height="6" fill="{C['bg']}"/>
<path d="M112 {y0-60}v22M116 {y0-60}v22" stroke="{C['accent']}" stroke-width="1.4"/>''')
    s.arrow(88, y0 - 60, 110, y0 - 60, sw=1.6); s.arrow(140, y0 - 60, 118, y0 - 60, sw=1.6)
    s.text(24, y0 - 70, 'Kelegaan 0.1–0.35 mm', 14, 600, 'start')
    s.call(332, y0 - 12, 332, 58, 'Tebal locator\n= tebal PCB', 'middle')
    s.call(226, y0 - 33, 226, 46, 'Stensil rata', 'middle')
    s.call(90, y0 + 17, 90, 222, 'Tapak', 'middle')
    s.call(200, y0 - 12, 200, 222, 'PCB dalam poket', 'middle')
    return s.out('Keratan rentas: PCB dalam poket locator, rata dengan permukaan, stensil di atas')

def il_paste():
    s = Svg('i12', S=9, cx=120, cy=118)
    s.shadow(-3, -3, 6, 6, 0, .2)
    # jar
    s.cyl(0, 0, 0, 3.4, 4.2, fill='url(#i12-steel)', top_fill='#d9dde0')
    s.ellipse(0, 0, 4.2, 2.9, 'url(#i12-paste)', LINE, .8)
    a, b = s.P(0, 0, 4.2)
    s.raw(f'<path d="M{a-6:.1f},{b-2:.1f}L{a+40:.1f},{b-78:.1f}" stroke="#7a5a3c" stroke-width="6" stroke-linecap="round"/><path d="M{a-6:.1f},{b-2:.1f}L{a+6:.1f},{b-22:.1f}" stroke="#9aa3aa" stroke-width="8" stroke-linecap="round"/>', True)
    s.raw(f'<path d="M{a-40:.1f},{b+4:.1f}a40,16 0 0 0 80,0" fill="none" stroke="{C["accent"]}" stroke-width="2.2" stroke-dasharray="1 0"/><path d="M{a+36:.1f},{b-4:.1f}l6,10l-12,2" fill="none" stroke="{C["accent"]}" stroke-width="2.2" stroke-linejoin="round"/>', True)
    # clock
    s.raw(f'''<circle cx="290" cy="104" r="52" fill="#fff" stroke="{LINE}" stroke-width="2"/>
<path d="M290 104V68M290 104l26 16" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>
<path d="M290 52a52 52 0 0 1 49 70" fill="none" stroke="{C['accent']}" stroke-width="6" stroke-linecap="round" opacity=".85"/>
{''.join(f'<path d="M{290+44*math.cos(t):.1f},{104+44*math.sin(t):.1f}L{290+50*math.cos(t):.1f},{104+50*math.sin(t):.1f}" stroke="{LINE}" stroke-width="2"/>' for t in [i*math.pi/6 for i in range(12)])}''')
    s.text(290, 186, '2–4 jam', 15, 700, 'middle', C['accent'])
    s.text(290, 204, 'pada suhu bilik', 12, 500, 'middle', MUTE)
    s.text(120, 226, 'Kacau perlahan ~1 minit', 14, 600, 'middle')
    return s.out('Bekas solder paste dikacau, dan jam 2 hingga 4 jam pada suhu bilik')

def il_squeegee():
    s = Svg('i13', S=8.2, cx=176, cy=78)
    W, D = 22, 15
    s.shadow(0, 0, W, D, 0, .2)
    s.slab(0, 0, W, D, 0, 1.4, s.g('acr'), C['acr_s1'], C['acr_s2'])
    s.slab(0, 0, W, D, 1.4, 0.8, s.g('acr'), C['acr_s1'], C['acr_s2'], inner=[(6, 4.5), (16, 4.5), (16, 11.5), (6, 11.5)])
    board(s, 6.1, 4.6, 9.8, 6.8, 1.4, 0.8, comps=False)
    z = 2.25
    s.slab(0, 0, W, D, z, 0.2, s.g('mica'), C['mica_s1'], C['mica_s2'], op=.94)
    stencil_pads(s, 6.1, 4.6, z + 0.2, 9.8, 6.8, '#7d878d')
    s.rect(-0.3, -0.2, W + 0.6, 1.6, z + 0.2, C['tape'], C['tape2'], .8, extra='opacity=".9"')
    zz = z + 0.2; y0 = 4.2; h = 4.4
    s.poly([(2, y0, zz), (20, y0, zz), (20, y0 - 0.7 * h, zz + 0.7 * h), (2, y0 - 0.7 * h, zz + 0.7 * h)], '#c3ccd2', LINE, 1.3, '', True)
    s.poly([(2, y0 - 0.7 * h, zz + 0.7 * h), (20, y0 - 0.7 * h, zz + 0.7 * h), (20, y0 - 0.7 * h - 1.4, zz + 0.7 * h + 1.4), (2, y0 - 0.7 * h - 1.4, zz + 0.7 * h + 1.4)], '#3b4a55', LINE, 1.1, '', True)
    for i in range(22):
        x = 2.6 + i * 0.8
        a, b = s.P(x, y0 + 0.7, zz)
        s.raw(f'<ellipse cx="{a:.1f}" cy="{b-3:.1f}" rx="7.5" ry="4.6" fill="url(#i13-paste)" stroke="#7d878d" stroke-width=".6"/>', True)
    a, b = s.P(21.5, y0 + 2, zz); c, d = s.P(21.5, y0 + 7, zz)
    s.arrow(a, b, c, d)
    s.text(388, 238, 'Satu sapuan, tekan rata', 14, 600, 'end')
    s.callP((16, y0 - 0.35 * h, zz + 0.35 * h), 330, 60, 'Penyapu 45°')
    s.callP((5, y0 + 0.7, zz + 0.3), 30, 214, 'Solder paste')
    return s.out('Penyapu pada 45 darjah menolak solder paste merentasi stensil')

def il_inspect():
    s = Svg('i14', S=9, cx=170, cy=70)
    s.shadow(0, 0, 18, 12, 0, .2)
    board(s, 0, 0, 18, 12, 0, 0.8, paste=True, comps=False)
    a, b = s.P(8.6, 5, 0.8)
    s.raw(f'''<circle cx="{a:.1f}" cy="{b:.1f}" r="48" fill="#ffffff" fill-opacity=".28" stroke="{LINE}" stroke-width="5"/>
<circle cx="{a:.1f}" cy="{b:.1f}" r="48" fill="none" stroke="#e9edf0" stroke-width="2"/>
<path d="M{a+34:.1f},{b+34:.1f}L{a+80:.1f},{b+80:.1f}" stroke="#2b2f33" stroke-width="11" stroke-linecap="round"/>''', True)
    s.raw('<path d="M330 40l12 12 26-30" fill="none" stroke="#1f9a52" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>', True)
    s.text(40, 226, 'Paste penuh · bentuk tepat · tiada jambatan', 14, 600)
    return s.out('Kanta pembesar menyemak paste pada setiap pad')

def il_place():
    s = Svg('i15', S=9, cx=170, cy=78)
    s.shadow(0, 0, 18, 12, 0, .2)
    board(s, 0, 0, 18, 12, 0, 0.8, paste=True, comps=False)
    # placed resistors
    for k in range(2):
        bx, by = 18 * 0.12, 12 * 0.2 + k * 1.6
        s.box(bx + 0.1, by + 0.05, 2.2, 0.8, 0.8, 0.6, '#7a5a3c', '#a07f4f', '#8a6a40', '#4a3520', .5)
    # IC held above
    icx, icy = 18 * .42, 12 * .35
    s.box(icx, icy, 4, 4, 3.4, 0.7, C['ic'], C['ic2'], '#14171a', .6)
    a, b = s.P(icx + 2, icy + 2, 4.1)
    s.raw(f'<path d="M{a-6:.1f},{b-4:.1f}L{a+70:.1f},{b-120:.1f}M{a+6:.1f},{b-2:.1f}L{a+92:.1f},{b-110:.1f}" stroke="url(#i15-steel)" stroke-width="7" stroke-linecap="round"/>'
          f'<path d="M{a-6:.1f},{b-4:.1f}L{a+70:.1f},{b-120:.1f}M{a+6:.1f},{b-2:.1f}L{a+92:.1f},{b-110:.1f}" stroke="{LINE}" stroke-width="1" fill="none"/>', True)
    c, d = s.P(icx + 2, icy + 2, 0.8)
    s.arrow(c - 60, d - 40, c - 60, d - 6)
    s.text(40, 226, 'Letak lurus, tekan sedikit; jangan gelongsor', 14, 600)
    return s.out('Penyepit meletak cip di atas paste pada PCB')

def il_reflow():
    s = Svg('i16', S=7.4, cx=140, cy=62)
    s.shadow(-1, -1, 22, 15, -3, .25)
    s.slab(-1, -1, 22, 15, -3, 3, '#dfe3e6', '#b9c0c5', '#a5adb3')
    s.slab(1, 1, 18, 11, 0, 0.6, '#c74a2b', '#a83c22', '#8f331c')
    board(s, 4, 2.5, 12, 8, 0.6, 0.8, paste=False, comps=True)
    for i in range(3):
        a, b = s.P(6 + i * 4, 4, 4)
        s.raw(f'<path d="M{a:.1f},{b:.1f}c-6,-8 6,-14 0,-22s6,-14 0,-22" fill="none" stroke="{C["accent"]}" stroke-width="2.4" stroke-linecap="round"/>', True)
    # mini profile chart
    s.raw(f'''<g transform="translate(262 150)"><rect x="0" y="0" width="126" height="84" rx="8" fill="#fff" stroke="#d2d7db"/>
<path d="M12 70h104M12 70V12" stroke="{LINE}" stroke-width="1"/><path d="M12 24h104" stroke="#d2d7db" stroke-dasharray="3 3"/>
<path d="M12 68C24 64 30 46 40 44s22-2 34-4 12-18 18-18 10 6 14 18 8 26 10 28" fill="none" stroke="{C['accent']}" stroke-width="2.4"/>
<text x="64" y="20" font-family="{FONT}" font-size="9.5" fill="{MUTE}">puncak</text></g>''', True)
    s.text(24, 236, 'Plat pemanas / ketuhar reflow', 14, 600)
    return s.out('PCB dengan komponen di atas plat pemanas, dan graf profil reflow')

def il_profile():
    s = Svg('i17')
    X0, Y0, W, H = 52, 196, 320, 160
    zones = [(0, .28, '#e9f1f6', 'Panaskan'), (.28, .6, '#f3efe4', 'Rendam'), (.6, .8, '#fbe6dc', 'Reflow'), (.8, 1, '#e6f1ea', 'Sejukkan')]
    g = ''.join(f'<rect x="{X0+a*W:.1f}" y="{Y0-H}" width="{(b-a)*W:.1f}" height="{H}" fill="{c}"/><text x="{X0+(a+b)/2*W:.1f}" y="{Y0-H+16}" font-family="{FONT}" font-size="11" font-weight="600" text-anchor="middle" fill="{MUTE}">{t}</text>' for a, b, c, t in zones)
    s.raw(g + f'''<path d="M{X0} {Y0}h{W}M{X0} {Y0}v-{H}" stroke="{LINE}" stroke-width="1.4"/>
<path d="M{X0} {Y0-H+40}h{W}" stroke="{C['accent']}" stroke-dasharray="4 4" stroke-width="1.2"/>
<path d="M{X0} {Y0-6}C{X0+40} {Y0-20} {X0+70} {Y0-84} {X0+92} {Y0-88}S{X0+170} {Y0-96} {X0+192} {Y0-100}S{X0+222} {Y0-H+42} {X0+238} {Y0-H+40}S{X0+262} {Y0-110} {X0+280} {Y0-70}S{X0+306} {Y0-24} {X0+W} {Y0-14}" fill="none" stroke="{C['accent']}" stroke-width="3.2" stroke-linecap="round"/>
<text x="{X0-8}" y="{Y0-H+44}" font-family="{FONT}" font-size="11" text-anchor="end" fill="{INK}">puncak</text>
<text x="{X0-8}" y="{Y0-90}" font-family="{FONT}" font-size="11" text-anchor="end" fill="{INK}">150–180</text>
<text x="{X0+W}" y="{Y0+18}" font-family="{FONT}" font-size="11" text-anchor="end" fill="{MUTE}">masa →</text>
<text x="{X0-8}" y="{Y0-H+8}" font-family="{FONT}" font-size="11" text-anchor="end" fill="{MUTE}">°C</text>
<text x="{X0}" y="{Y0+38}" font-family="{FONT}" font-size="12" font-weight="600" fill="{INK}">Puncak: Sn63 ~215 °C · SAC305 ~245 °C</text>''')
    return s.out('Graf profil suhu reflow: panaskan, rendam, reflow dan sejukkan')

def il_clean():
    s = Svg('i18', S=8, cx=150, cy=42)
    s.shadow(0, 0, 18, 13, 0, .15)
    s.slab(0, 0, 18, 13, 0, 0.25, s.g('mica'), C['mica_s1'], C['mica_s2'])
    stencil_pads(s, 3, 2, 0.25, 12, 9.4, '#ffffff')
    # cloth
    s.poly([(10, 6, .6), (16, 5, .6), (17, 10, .6), (11, 11.5, .6)], '#ffffff', LINE, 1, 'opacity=".96"', True)
    a, b = s.P(13, 8, .6)
    s.raw(f'<path d="M{a-40:.1f},{b+24:.1f}c20 10 50 8 72-6" fill="none" stroke="{C["accent"]}" stroke-width="2.4" stroke-linecap="round"/>', True)
    # IPA bottle
    s.raw(f'''<g transform="translate(314 20) scale(.85)"><rect x="0" y="40" width="58" height="110" rx="10" fill="#eaf3fa" stroke="{LINE}" stroke-width="1.4"/>
<rect x="16" y="20" width="26" height="22" fill="#fff" stroke="{LINE}"/><path d="M18 20V8h30l6 6" fill="#fff" stroke="{LINE}"/>
<rect x="8" y="80" width="42" height="34" rx="4" fill="#fff" stroke="{LINE}"/><text x="29" y="102" font-family="{FONT}" font-size="13" font-weight="700" text-anchor="middle" fill="{C['cut']}">IPA</text>
<path d="M-8 12c-10 2-20 6-30 12M-6 22c-12 6-24 12-34 22" stroke="#7fb3da" stroke-width="2" stroke-dasharray="2 4" stroke-linecap="round"/></g>''', True)
    # stack of papers
    s.cx, s.cy = 262, 150
    for i in range(3): s.slab(0, 0, 7, 5, i * 0.3, 0.06, '#ffffff', '#e4e4e4', '#d6d6d6', .7)
    s.text(24, 236, 'Lap dengan IPA', 14, 600)
    s.text(388, 236, 'Simpan rata di antara kertas', 14, 600, 'end')
    return s.out('Stensil dilap dengan IPA dan disimpan rata di antara kertas')

ALL = dict(import_=il_import, pads=il_pads, calib=il_calib, plate=il_plate, layers=il_layers, bed=il_bed, cut=il_cut, light=il_light,
           stack=il_stack, hinge=lambda: il_hinge(False), lift=lambda: il_hinge(True, True, 'i10b'), section=il_section, paste=il_paste,
           squeegee=il_squeegee, inspect=il_inspect, place=il_place, reflow=il_reflow, profile=il_profile, clean=il_clean)

if __name__ == '__main__':
    html = '<html><body style="margin:0;background:#ddd;display:grid;grid-template-columns:repeat(3,400px);gap:8px;padding:8px;font-family:sans-serif">'
    for k, f in ALL.items():
        html += f'<div><div style="font-size:12px">{k}</div>{f()}</div>'
    open('iso_preview.html', 'w').write(html + '</body></html>')
    print('ok', len(ALL))
