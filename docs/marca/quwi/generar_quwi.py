"""Quwi v3 · generador SVG. Trazo a mano en la geometría (puntos con deriva sembrada),
relleno desfasado del contorno y línea de plumilla (doble trazo desplazado)."""
import math, random

INK = "#3B2620"; FUR = "#F8C592"; CANELA = "#E9975C"; WHITE = "#FFFCF6"
PINK = "#FFB4A6"; FRAME = "#EE6B55"; TAPE = "#F4E6B8"; PENCIL = "#FFD25E"; SHADOW = "#C9D8DE"

def cr(pts, closed=True):
    n = len(pts); d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0 = pts[(i - 1) % n] if (closed or i > 0) else pts[i]
        p1 = pts[i]; p2 = pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if (closed or i + 2 < n) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    return d + (" Z" if closed else "")

class Pen:
    def __init__(self, seed): self.r = random.Random(seed)
    def j(self, pts, a=1.4):
        return [(x + self.r.uniform(-a, a), y + self.r.uniform(-a, a)) for x, y in pts]
    def blob(self, pts, a=1.4, closed=True): return cr(self.j(pts, a), closed)

def nib(d, w=3.4, extra=""):
    """línea de plumilla: el mismo trazo dos veces, desplazado: grosor cambia con la dirección"""
    return (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
            f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w*0.8:.2f}" stroke-linecap="round" stroke-linejoin="round" transform="translate(1.5 1.1)" {extra}/>')

def ln(d, w=2.6, c=INK, extra=""):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'

def rrect(cx, cy, w, h, r=None, n=3.2, k=32):
    """superelipse: entre círculo y cuadrado, como montura de carey"""
    pts = []
    for i in range(k):
        t = 2 * math.pi * i / k; c, s_ = math.cos(t), math.sin(t)
        pts.append((cx + w / 2 * math.copysign(abs(c) ** (2 / n), c), cy + h / 2 * math.copysign(abs(s_) ** (2 / n), s_)))
    return pts

BODY = [(122,54),(158,60),(182,82),(190,116),(196,148),(212,180),(203,207),(152,217),(90,217),(37,207),(28,180),(44,148),(50,116),(58,82),(86,60)]
BLAZE = [(122,62),(134,74),(134,104),(146,138),(168,166),(178,206),(122,216),(64,206),(72,166),(96,138),(108,104),(110,74)]

MOODS = {
  "hola":       dict(eyes="dot", glasses=(0, -4), mouth="teeth", paws="wave", pencil="hold", ears="up"),
  "concentrado":dict(eyes="down", glasses=(6, 3), mouth="chew", paws="pencil", pencil="chew", ears="up"),
  "popcorn":    dict(eyes="happy", glasses=(-20, -7), mouth="open", paws="up", pencil=None, ears="fly", lift=24),
  "preocupado": dict(eyes="peek", glasses=(24, 2), mouth="wobble", paws="hold", pencil=None, ears="flat", sweat=True),
  "dormido":    dict(eyes="closed", glasses=("top",), mouth="small", paws="rest", pencil=None, ears="flat", zz=True),
  "wheek":      dict(eyes="big", glasses=(-8, 0), mouth="wheek", paws="out", pencil=None, ears="up", wheek=True),
}

def front(mood="hola", uid="q", seed=7):
    m = MOODS[mood]; P = Pen(seed); Q = Pen(seed + 101)
    lift = m.get("lift", 0); o = []
    # sombra en el suelo (se encoge si salta)
    sx = 70 - lift * 0.9
    o.append(f'<ellipse cx="121" cy="224" rx="{sx:.0f}" ry="{6 - lift*0.08:.1f}" fill="{SHADOW}"/>')
    o.append(f'<g transform="translate(0 {-lift})">')
    if lift:
        for x in (38, 50, 190, 202):
            o.append(ln(f"M{x} {226} l{-3 if x < 120 else 3} 12", 2.4))
    # patitas traseras
    for x in (92, 150):
        d = P.blob([(x-13,214),(x,208),(x+13,214),(x+11,222),(x,225),(x-11,222)], 0.8)
        o.append(f'<path d="{d}" fill="{PINK}"/>' + nib(d, 2.6))
        o.append(ln(f"M{x-5} 222 v-3 M{x+5} 222 v-3", 1.8))
    # orejas
    ear = m["ears"]
    def earpts(s):
        if ear == "flat": base = [(62,92),(40,96),(26,112),(34,122),(56,108)]
        elif ear == "fly": base = [(66,80),(46,58),(30,52),(32,70),(54,90)]
        else: base = [(66,80),(44,68),(28,78),(34,96),(56,96)]
        return [(240 - x if s else x, y) for x, y in base]
    for s in (0, 1):
        d = P.blob(earpts(s), 1.0)
        o.append(f'<path d="{d}" fill="{CANELA}"/>' + nib(d, 3.2))
        inner = [(x * 0.55 + (66 if not s else 174) * 0.45, y * 0.55 + 86 * 0.45) for x, y in earpts(s)]
        o.append(f'<path d="{P.blob(inner, 0.6)}" fill="{PINK}"/>')
    # cuerpo: relleno desfasado del contorno
    body_fill = Q.blob(BODY, 1.6); body_line = P.blob(BODY, 1.2)
    o.append(f'<clipPath id="{uid}c"><path d="{body_fill}"/></clipPath>')
    o.append(f'<path d="{body_fill}" fill="{FUR}" transform="translate(1.6 1.8)"/>')
    o.append(f'<g clip-path="url(#{uid}c)" transform="translate(1.6 1.8)"><path d="{Q.blob(BLAZE, 2)}" fill="{WHITE}"/>'
             f'<path d="{Q.blob([(150,64),(184,80),(196,118),(176,112),(160,92)],1.5)}" fill="{CANELA}" opacity=".55"/></g>')
    # pelito suelto en los costados (rayitas irregulares)
    for (x, y, a) in [(30,176,-1),(26,188,-1),(206,172,1),(212,186,1),(46,140,-1),(194,140,1)]:
        o.append(ln(f"M{x} {y} l{a*P.r.uniform(5,8):.1f} {P.r.uniform(-3,2):.1f}", 2.2))
    o.append(nib(body_line, 3.6))
    # remolino abisinio en la coronilla
    cx, cy = 122, 60
    for i, ang in enumerate([-172, -146, -120, -96, -72, -46, -20]):
        a = math.radians(ang + P.r.uniform(-6, 6)); L = P.r.uniform(20, 28) * (1 - abs(ang + 96) / 260)
        tip = (cx + L * math.cos(a), cy - 4 + L * math.sin(a))
        l1 = (cx + 7 * math.cos(a - 0.7), cy + 7 * math.sin(a - 0.7)); r1 = (cx + 7 * math.cos(a + 0.7), cy + 7 * math.sin(a + 0.7))
        d = f"M{l1[0]:.1f} {l1[1]:.1f} Q{tip[0]-2:.1f} {tip[1]+4:.1f} {tip[0]:.1f} {tip[1]:.1f} Q{tip[0]+3:.1f} {tip[1]+5:.1f} {r1[0]:.1f} {r1[1]:.1f} Z"
        o.append(f'<path d="{d}" fill="{CANELA if i % 2 else FUR}"/>' + ln(d, 2.6))
    sp = []
    for t in range(0, 40):
        a = t * 0.32; r = 1 + t * 0.36
        sp.append((cx + r * math.cos(a), cy + 2 + r * math.sin(a) * 0.8))
    o.append(ln(cr(sp, False), 2.4))
    # cara: hocico, nariz, dientes
    mo = m["mouth"]
    nose = P.blob([(115,160),(127,160),(121,168)], 0.5)
    o.append(f'<path d="{nose}" fill="{PINK}"/>' + ln(nose, 2.4))
    if mo in ("teeth", "chew", "small", "wobble"):
        if mo == "wobble": o.append(ln("M106 176 q4 -4 8 0 q4 4 7 0 q4 -4 7 0 q4 4 8 0", 2.6))
        else: o.append(ln("M121 168 v5 M110 174 q5 6 11 -1 q6 7 11 1", 2.6))
        if mo in ("teeth", "chew"):
            t = P.blob([(115,177),(127,177),(127,186),(115,186)], 0.4)
            o.append(f'<path d="{t}" fill="#FFFFFF"/>' + ln(t, 2.2) + ln("M121 177 v8", 1.6))
    elif mo == "open":
        d = P.blob([(108,172),(134,172),(128,186),(114,186)], 0.8)
        o.append(f'<path d="{d}" fill="#C9564A"/>' + ln(d, 2.6))
        o.append(f'<path d="M115 172 h12 v6 h-12 Z" fill="#FFF" stroke="{INK}" stroke-width="1.8"/>')
    elif mo == "wheek":
        d = P.blob([(113,172),(129,172),(126,190),(116,190)], 0.6)
        o.append(f'<path d="{d}" fill="#C9564A"/>' + ln(d, 2.6))
        o.append(f'<path d="M116 172 h10 v6 h-10 Z" fill="#FFF" stroke="{INK}" stroke-width="1.8"/>')
    # rubor rayado irregular
    for bx in (54, 188):
        for k in range(4):
            x = bx - 9 + k * 6 + P.r.uniform(-1, 1)
            o.append(ln(f"M{x:.1f} {176 + P.r.uniform(-1,1):.1f} l{-3 + P.r.uniform(-1,1):.1f} {6 + P.r.uniform(-1,1):.1f}", 2, "#E8776A"))
    # ojos
    ey = m["eyes"]; E = [(82, 130), (160, 130)]
    if ey == "peek": E = [(84, 116), (158, 116)]
    for (x, y) in E:
        if ey in ("dot", "peek"):
            o.append(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="8.5" fill="{INK}"/><circle cx="{x+2.5}" cy="{y-3.5}" r="2.6" fill="#FFF"/>')
        elif ey == "big":
            o.append(f'<circle cx="{x}" cy="{y}" r="9" fill="{INK}"/><circle cx="{x+3}" cy="{y-3}" r="3" fill="#FFF"/>')
        elif ey == "down": o.append(ln(f"M{x-7} {y+2} q7 6 14 0", 3))
        elif ey == "happy": o.append(ln(f"M{x-8} {y+3} q8 -11 16 0", 3.2))
        elif ey == "closed": o.append(ln(f"M{x-8} {y} q8 7 16 0", 3))
    # lentes
    g = m["glasses"]
    if g[0] == "top": tr = "translate(0 -62) rotate(-8 121 128) scale(1)"
    else: tr = f"translate(0 {g[0]}) rotate({g[1]} 121 128)"
    o.append(f'<g transform="{tr}">')
    for lx in (80, 162):
        L = P.j(rrect(lx, 128, 74, 62), 0.5)
        o.append(f'<path d="{cr(L)}" fill="#FFFFFF" fill-opacity="{0.55 if g[0]=="top" else 0.28}"/>')
        o.append(f'<path d="{cr(L)}" fill="none" stroke="{FRAME}" stroke-width="7.5" stroke-linejoin="round"/>')
        o.append(nib(cr(L), 2.4))
        o.append(f'<path d="M{lx-24} {124} q4 -12 16 -15" fill="none" stroke="#FFFFFF" stroke-width="4.5" stroke-linecap="round" opacity=".9"/>')
    # patillas hacia las orejas
    o.append(ln("M43 124 l-12 -6", 6, FRAME) + ln("M197 124 l12 -6", 6, FRAME))
    # puente roto y arreglado con cinta
    o.append(ln("M116 126 q5 -4 10 0", 6, FRAME))
    tp = P.blob([(110,117),(132,115),(133,134),(111,136)], 0.7)
    o.append(f'<path d="{tp}" fill="{TAPE}" transform="rotate(-9 121 126)"/>' + ln(tp, 2.2, INK, 'transform="rotate(-9 121 126)"'))
    o.append(ln("M115 121 l3 10 M121 120 l3 11 M127 119 l3 11", 1.4, "#C9B47A", 'transform="rotate(-9 121 126)"'))
    o.append('</g>')
    # brazos / patitas delanteras + lápiz mordido
    pw = m["paws"]; pc = m["pencil"]
    def pencil(x1, y1, x2, y2):
        ang = math.degrees(math.atan2(y2 - y1, x2 - x1)); L = math.hypot(x2 - x1, y2 - y1)
        body = f"M0 -6 L{L-16} -6 L{L} 0 L{L-16} 6 L0 6 Z"
        bite = "M0 -6 l-3 2 l2 2 l-3 2 l2 2 l-2 2 l4 2"
        return (f'<g transform="translate({x1} {y1}) rotate({ang:.1f})">'
                f'<path d="{body}" fill="{PENCIL}"/><path d="M{L-16} -6 L{L} 0 L{L-16} 6 Z" fill="#F7E1BF"/><path d="M{L-5} -2 L{L} 0 L{L-5} 2 Z" fill="{INK}"/>'
                + ln(body, 2.4) + ln(f"M2 0 L{L-18} 0", 1.4, "#D9A632") + ln(bite, 2.2) + ln("M4 -6 l1 3 M8 6 l1 -3", 1.6) + '</g>')
    paws = {"wave": [(88, 198, 0), (40, 150, 1)], "hold": [(98, 194, 0), (146, 192, 0)], "pencil": [(104, 186, 0), (140, 184, 0)],
            "up": [(40, 170, 1), (200, 170, 1)], "rest": [(96, 200, 0), (146, 200, 0)], "out": [(64, 178, 1), (178, 178, 1)]}[pw]
    if pc == "hold": o.append(pencil(168, 146, 177, 224))
    if pc == "chew": o.append(pencil(176, 206, 128, 182))
    for (x, y, up) in paws:
        d = P.blob([(x-8, y-4), (x, y-8), (x+8, y-4), (x+7, y+5), (x, y+7), (x-7, y+5)], 0.6)
        o.append(f'<path d="{d}" fill="{WHITE}"/>' + nib(d, 2.6) + ln(f"M{x-3} {y+6} v-3 M{x+3} {y+6} v-3", 1.6))
    if pw == "wave": o.append(ln("M28 134 q-6 -6 -4 -14 M22 146 q-10 -2 -12 -10", 2.4))
    if m.get("sweat"): o.append(f'<path d="M198 96 q8 12 2 18 q-8 4 -9 -4 q1 -6 7 -14 Z" fill="#BFE6F2"/>' + ln("M198 96 q8 12 2 18 q-8 4 -9 -4 q1 -6 7 -14 Z", 2.2))
    if m.get("zz"):
        o.append(ln("M182 36 h12 l-12 12 h12 M202 18 h9 l-9 9 h9", 2.8))
    if m.get("wheek"):
        o.append(f'<g transform="rotate(-12 196 54)">' + ln("M168 44 l4 14 l4 -10 l4 10 l4 -14 M190 44 v14 M190 51 h8 M198 44 v14 M204 44 v14 h7 M204 44 h7 M204 51 h5 M215 44 v14 h7 M215 44 h7 M215 51 h5 M226 44 v14 M226 52 l8 -8 M228 50 l6 8", 2.6) + '</g>')
    o.append('</g>')
    return "".join(o)

def side(uid="s", seed=11):
    P = Pen(seed); Q = Pen(seed + 7); o = [f'<ellipse cx="120" cy="224" rx="96" ry="6" fill="{SHADOW}"/>']
    B = [(168,90),(196,102),(214,124),(222,148),(214,174),(196,204),(150,216),(80,216),(36,208),(18,184),(20,150),(36,118),(70,96),(120,86)]
    for x in (64, 168):
        d = P.blob([(x-12,212),(x+2,208),(x+14,214),(x+10,223),(x-10,223)], 0.8); o.append(f'<path d="{d}" fill="{PINK}"/>' + nib(d, 2.6))
    bf = Q.blob(B, 1.6)
    o.append(f'<clipPath id="{uid}c"><path d="{bf}"/></clipPath><path d="{bf}" fill="{FUR}" transform="translate(1.6 1.8)"/>')
    o.append(f'<g clip-path="url(#{uid}c)" transform="translate(1.6 1.8)"><path d="{Q.blob([(150,150),(222,120),(228,220),(120,226),(110,190)],2)}" fill="{WHITE}"/>'
             f'<path d="{Q.blob([(30,110),(90,90),(110,140),(60,170),(14,160)],2)}" fill="{CANELA}" opacity=".5"/></g>')
    o.append(nib(P.blob(B, 1.2), 3.6))
    # oreja y remolino
    d = P.blob([(150,92),(136,74),(124,82),(130,100)], 0.8); o.append(f'<path d="{d}" fill="{CANELA}"/>' + nib(d, 3))
    for ang in (-150, -115, -80, -45):
        a = math.radians(ang); tip = (118 + 17 * math.cos(a), 84 + 17 * math.sin(a))
        d = f"M112 88 Q{tip[0]-2:.0f} {tip[1]+4:.0f} {tip[0]:.0f} {tip[1]:.0f} Q{tip[0]+3:.0f} {tip[1]+5:.0f} 124 88 Z"
        o.append(f'<path d="{d}" fill="{FUR}"/>' + ln(d, 2.4))
    # nariz, boca, diente
    o.append(f'<path d="M216 142 l8 3 l-5 6 Z" fill="{PINK}"/>' + ln("M216 142 l8 3 l-5 6 Z", 2.2) + ln("M219 151 q-1 8 -9 9", 2.4))
    o.append(f'<path d="M208 160 h7 v9 h-7 Z" fill="#FFF"/>' + ln("M208 160 h7 v9 h-7 Z", 2))
    o.append(f'<ellipse cx="190" cy="126" rx="6.5" ry="8" fill="{INK}"/><circle cx="192" cy="122" r="2.3" fill="#FFF"/>')
    for k in range(3): o.append(ln(f"M{178+k*6} 156 l-3 6", 2, "#E8776A"))
    # lentes de perfil: un aro que sobresale por delante + patilla a la oreja
    L = P.j(rrect(194, 126, 26, 56), 0.4)
    o.append(f'<path d="{cr(L)}" fill="#FFF" fill-opacity=".3"/><path d="{cr(L)}" fill="none" stroke="{FRAME}" stroke-width="7"/>' + nib(cr(L), 2.2))
    o.append(ln("M181 114 L142 96", 6, FRAME) + ln("M181 114 L142 96", 2, INK, 'transform="translate(0 3.5)"'))
    d = P.blob([(176,196),(190,192),(196,202),(186,208),(174,204)], 0.6); o.append(f'<path d="{d}" fill="{WHITE}"/>' + nib(d, 2.6))
    o.append(ln("M14 170 l-6 2 M16 182 l-7 4", 2.2))
    return "".join(o)

def back(uid="b", seed=19):
    P = Pen(seed); Q = Pen(seed + 3); o = [f'<ellipse cx="121" cy="224" rx="70" ry="6" fill="{SHADOW}"/>']
    for x in (92, 150):
        d = P.blob([(x-13,214),(x,208),(x+13,214),(x+11,222),(x,225),(x-11,222)], 0.8); o.append(f'<path d="{d}" fill="{PINK}"/>' + nib(d, 2.6))
    for s in (0, 1):
        pts = [(240 - x if s else x, y) for x, y in [(66,80),(44,68),(28,78),(34,96),(56,96)]]
        d = P.blob(pts, 1); o.append(f'<path d="{d}" fill="{CANELA}"/>' + nib(d, 3.2))
    bf = Q.blob(BODY, 1.6)
    o.append(f'<clipPath id="{uid}c"><path d="{bf}"/></clipPath><path d="{bf}" fill="{FUR}" transform="translate(1.6 1.8)"/>')
    o.append(f'<g clip-path="url(#{uid}c)" transform="translate(1.6 1.8)"><path d="{Q.blob([(86,60),(158,60),(150,110),(122,130),(94,110)],2)}" fill="{CANELA}" opacity=".55"/>'
             f'<path d="{Q.blob([(60,190),(120,176),(182,190),(190,230),(50,230)],2)}" fill="{WHITE}"/></g>')
    o.append(nib(P.blob(BODY, 1.2), 3.6))
    # patillas de los lentes asomando por detrás de las orejas
    o.append(ln("M36 118 l-10 -4", 6, FRAME) + ln("M204 118 l10 -4", 6, FRAME))
    # remolino de espaldas + otro remolino en la grupa (los abisinios tienen varios)
    for (cx, cy, r0) in ((122, 60, 1), (122, 170, 0.8)):
        sp = [(cx + (1 + t * 0.3 * r0) * math.cos(t * 0.33), cy + (1 + t * 0.3 * r0) * math.sin(t * 0.33) * 0.8) for t in range(34)]
        o.append(ln(cr(sp, False), 2.4))
    # sin cola: solo un pliegue
    o.append(ln("M112 206 q9 6 18 0", 2.4))
    return "".join(o)

def svg(inner, w=240, h=240, vb="0 0 240 240", extra=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}" style="display:block;overflow:visible" {extra}>{inner}</svg>'
