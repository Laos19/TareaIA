"""Quwi v4: entintado limpio del diseño de Adriana (cuy blanco, orejas de nube,
mancha de color sobre el ojo derecho y babero triangular)."""
K = "#1C1716"; W = "#FFFFFF"
COLORES = {"naranja": "#F2B270", "turquesa": "#1FE0EE", "cafe": "#A9744F", "gris": "#B9B6B3",
           "rosa": "#FFB3C7", "lila": "#C6B0F5", "negro": "#3A3433", "miel": "#F7D36B"}
SW = 7  # grosor de línea principal

HEAD = ("M30 80 C10 78 6 54 22 46 C18 26 42 18 54 30 C60 18 76 16 82 24 "
        "C102 14 138 14 158 24 C164 16 180 18 186 30 C198 18 222 26 218 46 "
        "C234 54 230 78 210 80 C220 106 214 136 194 150 C172 166 68 166 46 150 C26 136 20 106 30 80 Z")
PATCH = "M128 4 C118 40 116 72 130 102 C142 126 176 142 240 134 L240 0 Z"
BODY_FILL = "M44 150 C26 176 24 204 32 212 C34 238 48 254 72 258 C104 264 136 264 168 258 C192 254 206 238 210 214 C222 206 220 176 196 150 Z"

def p(d, w=SW, c=K, fill="none", extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'

def eyes(kind, color):
    o = []
    for i, (x, y) in enumerate([(80, 94), (160, 94)]):
        if kind in ("normal", "sparkle", "teary", "angry", "worried", "sad"):
            o.append(f'<circle cx="{x}" cy="{y}" r="19" fill="{K}"/>')
            r1 = 8 if kind == "sparkle" else 6.5
            o.append(f'<circle cx="{x-6}" cy="{y-7}" r="{r1}" fill="{W}"/><circle cx="{x+7}" cy="{y+7}" r="{3.5 if kind=="sparkle" else 2.6}" fill="{W}"/>')
            if kind == "teary":
                o.append(f'<path d="M{x-17} {y+6} Q{x} {y+22} {x+17} {y+6} Q{x} {y+15} {x-17} {y+6} Z" fill="#8FE3FF"/>')
            if kind == "angry":
                s = 1 if i == 0 else -1
                o.append(f'<path d="M{x-24} {y-30} L{x+24} {y-30} L{x+24*s} {y-6} Z" fill="{W if i==0 else color}"/>'.replace("Z\" fill", "Z\" fill"))
                o.append(p(f"M{x-20*s} {y-24} L{x+18*s} {y-10}", 6.5))
            if kind in ("worried", "sad"):
                s = 1 if i == 0 else -1
                o.append(p(f"M{x-16*s} {y-22} L{x+12*s} {y-30}", 5.5))
        elif kind == "half":
            o.append(f'<clipPath id="hc{i}{x}"><rect x="{x-22}" y="{y-2}" width="44" height="30"/></clipPath>'
                     f'<circle cx="{x}" cy="{y}" r="19" fill="{K}" clip-path="url(#hc{i}{x})"/><circle cx="{x-5}" cy="{y+5}" r="3.5" fill="{W}"/>')
            o.append(p(f"M{x-21} {y-2} L{x+21} {y-2}", 6))
        elif kind == "closed": o.append(p(f"M{x-15} {y-2} Q{x} {y+12} {x+15} {y-2}", 6.5))
        elif kind == "happy": o.append(p(f"M{x-15} {y+6} Q{x} {y-14} {x+15} {y+6}", 6.5))
        elif kind == "squeeze":
            s = 1 if i == 0 else -1
            o.append(p(f"M{x-12*s} {y-10} L{x+10*s} {y} L{x-12*s} {y+10}", 6.5))
        elif kind == "shock":
            o.append(f'<circle cx="{x}" cy="{y}" r="21" fill="{W}" stroke="{K}" stroke-width="5"/><circle cx="{x}" cy="{y+2}" r="6" fill="{K}"/>')
        elif kind == "dot": o.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{K}"/>')
        elif kind == "glow":
            o.append(f'<ellipse cx="{x}" cy="{y}" rx="22" ry="16" fill="#FF3B3B" opacity=".35"/>')
            s = 1 if i == 0 else -1
            o.append(f'<path d="M{x-18} {y-8+10*s*0} L{x+18} {y-8} Q{x+14} {y+10} {x} {y+10} Q{x-14} {y+10} {x-18} {y-8} Z" fill="#FF4B4B" transform="rotate({12*s} {x} {y})"/>')
    return "".join(o)

def mouth(kind):
    nose = f'<path d="M113 114 Q120 111 127 114 Q124 120 120 120 Q116 120 113 114 Z" fill="{K}"/>'
    if kind == "none": return ""
    m = {"w": p("M120 119 V124 M108 122 Q114 131 120 124 Q126 131 132 122", 4.5),
         "open": f'<path d="M107 124 Q120 122 133 124 Q132 142 120 142 Q108 142 107 124 Z" fill="#F0626B" stroke="{K}" stroke-width="4.5" stroke-linejoin="round"/>',
         "o": f'<ellipse cx="120" cy="131" rx="6" ry="7.5" fill="{K}"/>',
         "wobble": p("M104 130 Q108 124 112 130 Q116 136 120 130 Q124 124 128 130 Q132 136 136 130", 4.5),
         "frown": p("M120 119 V124 M108 132 Q120 120 132 132", 4.5),
         "flat": p("M110 128 H130", 4.5),
         "grin": p("M120 119 V123 M106 123 Q120 140 134 123", 4.5),
         "bite": p("M120 119 V124 M108 124 Q120 132 132 124", 4.5) + f'<path d="M114 126 Q120 128 126 126 L125 134 L115 134 Z" fill="{W}" stroke="{K}" stroke-width="3.5"/>'}[kind]
    return nose + m

def accesorio(a, color):
    if a == "lentes":
        return "".join(f'<circle cx="{x}" cy="94" r="29" fill="{W}" fill-opacity=".0" stroke="{K}" stroke-width="8"/>' for x in (80, 160)) + p("M109 92 Q120 86 131 92", 7)
    if a == "lentes_cuadrados":
        return "".join(f'<rect x="{x-29}" y="72" width="58" height="42" rx="4" fill="none" stroke="{K}" stroke-width="7"/>' for x in (80, 160)) + p("M52 72 H108", 9) + p("M132 72 H188", 9) + p("M109 88 H131", 6)
    if a == "corbata":
        return (f'<path d="M84 158 L118 168 L104 182 Z M156 158 L122 168 L136 182 Z" fill="{W}" stroke="{K}" stroke-width="4.5" stroke-linejoin="round"/>'
                f'<path d="M113 168 L127 168 L124 178 L132 214 L120 232 L108 214 L116 178 Z" fill="#E0503F" stroke="{K}" stroke-width="4.5" stroke-linejoin="round"/>')
    if a == "casco":
        return (f'<path d="M36 64 C36 -6 204 -6 204 64 Z" fill="{W}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M98 6 L104 -14 L136 -14 L142 6 L136 30 L104 30 Z" fill="{W}" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>'
                + p("M74 18 L86 50 M166 18 L154 50", 5.5)
                + f'<path d="M18 60 Q120 50 222 60 L222 76 Q120 66 18 76 Z" fill="{W}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>')
    if a == "audifonos":
        return (p("M22 74 C14 -6 226 -6 218 74", 8) + p("M30 70 C26 6 214 6 210 70", 4)
                + f'<rect x="4" y="56" width="30" height="52" rx="12" fill="{K}"/><rect x="206" y="56" width="30" height="52" rx="12" fill="{K}"/>'
                + f'<rect x="20" y="60" width="18" height="44" rx="8" fill="{W}" stroke="{K}" stroke-width="4"/><rect x="202" y="60" width="18" height="44" rx="8" fill="{W}" stroke="{K}" stroke-width="4"/>')
    if a == "auriculares":
        return (f'<ellipse cx="30" cy="84" rx="9" ry="11" fill="{K}"/><ellipse cx="210" cy="84" rx="9" ry="11" fill="{K}"/>'
                + p("M28 94 C12 140 40 168 120 166 M212 94 C228 140 200 168 120 166 M120 166 C116 200 130 232 176 222", 3.5)
                + f'<g transform="rotate(28 196 214)"><rect x="182" y="194" width="28" height="44" rx="5" fill="{W}" stroke="{K}" stroke-width="4.5"/>'
                + f'<path d="M193 210 l8 6 l-8 6 Z" fill="{K}"/></g>')
    if a == "vincha":
        return f'<path d="M24 50 Q120 30 216 50 L214 72 Q120 52 26 72 Z" fill="{color}" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>' + p("M60 44 L58 66 M180 44 L182 66", 3)
    if a == "lentes_sol":
        return (f'<path d="M46 80 H114 Q112 116 80 116 Q48 116 46 80 Z M126 80 H194 Q192 116 160 116 Q128 116 126 80 Z" fill="{K}" stroke="{K}" stroke-width="5" stroke-linejoin="round"/>'
                + p("M40 80 H200", 7) + p("M60 88 l14 0 M140 88 l14 0", 4, "#7A7A7A"))
    return ""

def extras(e, color):
    o = []
    if "sudor" in e:
        for (x, y, s) in [(36, 30, 1), (208, 112, .8), (66, 40, .7)]:
            o.append(f'<path d="M{x} {y} q{9*s} {13*s} {3*s} {19*s} q{-9*s} {4*s} {-10*s} {-5*s} q{1*s} {-7*s} {7*s} {-14*s} Z" fill="#9EE7FF" stroke="{K}" stroke-width="3.5" stroke-linejoin="round"/>')
    if "lagrimas" in e:
        o.append('<path d="M66 108 C60 140 54 170 58 200 L74 200 C74 168 76 140 80 110 Z M160 108 C166 140 172 170 168 200 L184 200 C184 168 178 140 174 110 Z" fill="#8FE3FF" opacity=".95"/>')
    if "brillo" in e:
        o.append(p("M120 -16 V-2 M84 -6 L92 6 M156 -6 L148 6", 5))
    if "zzz" in e:
        o.append(p("M196 0 H214 L196 18 H214 M222 -24 H234 L222 -12 H234", 4.5))
    if "notas" in e:
        o.append(f'<g fill="{K}">' + '<ellipse cx="206" cy="20" rx="8" ry="6"/><ellipse cx="226" cy="10" rx="8" ry="6"/></g>' + p("M213 20 V-8 L233 -16 V10", 4.5))
    if "confeti" in e:
        for (x, y, c, r) in [(10, 10, "#FFD84D", 20), (226, 0, "#FF8FB1", -30), (30, -20, color, 45), (200, -24, "#8BE08B", 10), (232, 40, "#FFD84D", 60), (2, 50, "#FF8FB1", -10)]:
            o.append(f'<rect x="{x}" y="{y}" width="12" height="7" rx="2" fill="{c}" stroke="{K}" stroke-width="2.5" transform="rotate({r} {x+6} {y+3})"/>')
    if "rubor" in e:
        o.append('<ellipse cx="52" cy="124" rx="13" ry="7" fill="#FFB3B3" opacity=".9"/><ellipse cx="188" cy="124" rx="13" ry="7" fill="#FFB3B3" opacity=".9"/>')
    return "".join(o)

LLAMA = "M0 -30 C14 -16 22 -4 20 8 C18 22 8 30 0 30 C-12 30 -22 20 -20 6 C-19 -2 -14 -8 -10 -12 C-10 -4 -6 2 -2 2 C-6 -10 -4 -22 0 -30 Z"

def cuy(color="naranja", ojos="normal", boca="w", acc=(), ext=(), pose="pie", uid="a"):
    c = COLORES.get(color, color); o = []
    if pose == "derretido":
        o.append(f'<path d="M-6 268 C-6 232 26 214 60 210 L180 210 C214 214 246 232 246 268 Z" fill="{W}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>')
        o.append(f'<ellipse cx="200" cy="262" rx="18" ry="6" fill="{W}" stroke="{K}" stroke-width="5"/>')
        o.append(f'<path d="M100 214 Q126 212 146 216 Q140 230 124 238 Q108 230 100 214 Z" fill="{c}"/>')
        o.append(f'<path d="M30 226 C30 240 40 244 40 230 M214 228 C214 244 224 244 222 232" fill="{W}" stroke="{K}" stroke-width="5" stroke-linecap="round"/>')
        o.append(f'<g transform="translate(0 64) scale(1 .92)">')
    else:
        for x in (88, 152):
            o.append(f'<ellipse cx="{x}" cy="260" rx="25" ry="10" fill="{W}" stroke="{K}" stroke-width="{SW}"/>')
        o.append(f'<path d="{BODY_FILL if pose != "brazos_arriba" else "M48 150 C40 176 38 196 44 212 C40 238 52 254 72 258 C104 264 136 264 168 258 C188 254 200 238 196 212 C202 196 200 176 192 150 Z"}" fill="{W}"/>')
        o.append(p("M44 210 C36 236 48 252 72 257 C104 263 136 263 168 257 C192 252 204 236 196 210"))
        if pose == "brazos_arriba":
            o.append(p("M44 158 C38 176 38 196 44 210") + p("M196 158 C202 176 202 196 196 210"))
        else:
            o.append(p("M44 158 C26 172 20 200 28 210 C32 216 40 212 42 206") + p("M196 158 C214 172 220 200 212 210 C208 216 200 212 198 206"))
        o.append(f'<path d="M100 170 C116 166 140 166 152 168 C148 180 140 190 128 196 C118 192 106 182 100 170 Z" fill="{c}"/>')
        o.append('<g>')
    if "casco" not in acc and "audifonos" not in acc:
        pass
    o.append(f'<clipPath id="{uid}h"><path d="{HEAD}"/></clipPath>')
    o.append(f'<path d="{HEAD}" fill="{W}"/>')
    o.append(f'<path d="{PATCH}" fill="{c}" clip-path="url(#{uid}h)"/>')
    o.append(p(HEAD))
    o.append(p("M30 62 Q34 50 48 50", 4.5) + p("M210 62 Q206 50 192 50", 4.5))
    o.append(extras([x for x in ext if x == "rubor"], c))
    if "lentes" in acc:
        o.append("".join(f'<circle cx="{x}" cy="94" r="29" fill="{W}"/>' for x in (80, 160)))
    o.append(eyes(ojos, c))
    o.append(mouth(boca))
    for a in acc: o.append(accesorio(a, c))
    o.append(extras([x for x in ext if x != "rubor"], c))
    if pose == "brazos_arriba":
        o.append(f'<path d="M46 156 C22 156 2 138 4 118 C6 108 18 108 20 118 Z" fill="{W}"/>' + p("M46 156 C22 156 2 138 4 118 C6 108 18 108 20 118"))
        o.append(f'<path d="M194 156 C218 156 238 138 236 118 C234 108 222 108 220 118 Z" fill="{W}"/>' + p("M194 156 C218 156 238 138 236 118 C234 108 222 108 220 118"))
    if ojos == "glow":
        o.append(f'<path d="{HEAD}" fill="#1A0C0F" opacity=".9"/><path d="M44 158 C26 172 20 200 28 210 C34 238 48 254 72 258 C104 264 136 264 168 258 C192 254 206 238 212 210 C220 200 214 172 196 158 Z" fill="#1A0C0F" opacity=".9" transform="translate(0 0)"/>' + eyes("glow", c))
    o.append('</g>')
    if "llama" in ext:
        o.append(f'<g transform="translate(214 176) scale(1.7)"><path d="{LLAMA}" fill="#FF9B3D" stroke="{K}" stroke-width="4.5" stroke-linejoin="round"/><path d="M0 -6 C8 2 10 12 4 18 C0 22 -6 20 -7 14 C-8 8 -4 2 0 -6 Z" fill="#FFE07A"/></g>')
    return "".join(o)

def svg(inner, w, h=None, vb="-20 -40 280 320", style="display:block;overflow:visible"):
    h = h or w
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}" style="{style}">{inner}</svg>'
