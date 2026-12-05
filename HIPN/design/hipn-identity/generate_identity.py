import json
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAGES = ROOT / "pages"
PAGES.mkdir(parents=True, exist_ok=True)

W, H = 1600, 1000
SANS = "Manrope"
MONO = "IBM Plex Mono"
SERIF = "Oranienbaum"

C = {
    "ink": "#151714",
    "graphite": "#111411",
    "graphite2": "#1A1E1A",
    "paper": "#F1EFE8",
    "paper2": "#E6E0D3",
    "white": "#FAF9F4",
    "muted": "#8C9188",
    "line": "#3B423B",
    "orange": "#FF5A36",
    "red": "#EF3E32",
    "blue": "#3157D5",
    "green": "#173F35",
    "ochre": "#C67C3B",
}


def fill(color):
    return {"type": "solid", "color": color}


def text(eid, x, y, w, h, value, size, color, font=SANS, bold=False,
         align="left", valign="top", spacing=0, line_height=1.0, wrap=False,
         opacity=None):
    el = {
        "elementId": eid,
        "elementType": "text",
        "bounds": [round(x, 2), round(y, 2), round(w, 2), round(h, 2)],
        "content": {
            "text": value,
            "fontSize": round(size, 2),
            "fontFamily": font,
            "color": color,
            "bold": bold,
            "align": [align, valign],
            "letterSpacing": round(spacing, 2),
            "lineHeight": line_height,
            "wrap": wrap,
        },
    }
    if opacity is not None:
        el["opacity"] = opacity
    return el


def rect(eid, x, y, w, h, color, border=None, shadow=None, opacity=None):
    el = {
        "elementId": eid,
        "elementType": "shape",
        "bounds": [round(x, 2), round(y, 2), round(w, 2), round(h, 2)],
        "shapeName": "rect",
        "fill": fill(color),
    }
    if border:
        el["border"] = border
    if shadow:
        el["shadow"] = shadow
    if opacity is not None:
        el["opacity"] = opacity
    return el


def ellipse(eid, cx, cy, r, color=None, border_color=None, border_width=1, opacity=None):
    el = {
        "elementId": eid,
        "elementType": "shape",
        "bounds": [round(cx-r, 2), round(cy-r, 2), round(2*r, 2), round(2*r, 2)],
        "shapeName": "ellipse",
    }
    if color:
        el["fill"] = fill(color)
    if border_color:
        el["border"] = {"style": "solid", "width": border_width, "color": border_color}
    if opacity is not None:
        el["opacity"] = opacity
    return el


def polyline(eid, x, y, w, h, points, color, width=1, curve="sharp", opacity=None,
             style="solid", arrow=None):
    el = {
        "elementId": eid,
        "elementType": "line",
        "bounds": [round(x, 2), round(y, 2), round(max(w, 0.5), 2), round(max(h, 0.5), 2)],
        "viewBox": [round(max(w, 0.5), 2), round(max(h, 0.5), 2)],
        "points": " ".join(f"{round(px,2)},{round(py,2)}" for px, py in points),
        "curve": curve,
        "border": {"style": style, "width": round(width, 2), "color": color},
    }
    if opacity is not None:
        el["opacity"] = opacity
    if arrow:
        el["arrow"] = arrow
    return el


def rule(eid, x, y, w, color, width=1, opacity=None):
    return rect(eid, x, y, w, width, color, opacity=opacity)


def arc_points(cx, cy, r, start, end, steps=40):
    return [
        (cx + r * math.cos(math.radians(start + (end-start)*i/steps)),
         cy + r * math.sin(math.radians(start + (end-start)*i/steps)))
        for i in range(steps+1)
    ]


def arc(eid, cx, cy, r, start, end, color, width=2, opacity=None):
    pts = arc_points(cx, cy, r, start, end)
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    x0, y0 = min(xs), min(ys)
    local = [(x-x0, y-y0) for x, y in pts]
    return polyline(eid, x0, y0, max(xs)-x0, max(ys)-y0, local, color, width, "sharp", opacity)


class Frame:
    def __init__(self, x, y, w, h, prefix, base_w=500, base_h=750):
        self.x, self.y, self.w, self.h = x, y, w, h
        self.sx, self.sy = w/base_w, h/base_h
        self.s = self.sx
        self.prefix = prefix

    def X(self, v): return self.x + v*self.sx
    def Y(self, v): return self.y + v*self.sy
    def S(self, v): return v*self.s

    def text(self, eid, x, y, w, h, value, size, color, **kwargs):
        return text(self.prefix+eid, self.X(x), self.Y(y), self.S(w), self.S(h),
                    value, self.S(size), color, **kwargs)

    def rect(self, eid, x, y, w, h, color, **kwargs):
        return rect(self.prefix+eid, self.X(x), self.Y(y), self.S(w), self.S(h), color, **kwargs)

    def ellipse(self, eid, cx, cy, r, color=None, border_color=None, border_width=1, opacity=None):
        return ellipse(self.prefix+eid, self.X(cx), self.Y(cy), self.S(r), color,
                       border_color, self.S(border_width), opacity)

    def line(self, eid, pts, color, width=1, curve="sharp", opacity=None, style="solid", arrow=None):
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        x0, y0 = min(xs), min(ys)
        local = [(self.S(x-x0), self.S(y-y0)) for x, y in pts]
        return polyline(self.prefix+eid, self.X(x0), self.Y(y0),
                        self.S(max(xs)-x0), self.S(max(ys)-y0), local,
                        color, self.S(width), curve, opacity, style, arrow)

    def arc(self, eid, cx, cy, r, start, end, color, width=2, opacity=None):
        pts = arc_points(cx, cy, r, start, end)
        return self.line(eid, pts, color, width, "sharp", opacity)


def logo_node(x, y, size, prefix, color, accent=None, mono=False):
    """Broken H: the right lower route leaves the expected grid."""
    s = size/180
    accent = color if mono else (accent or color)
    out = []
    def L(name, pts, col, width=8):
        return Frame(x, y, size, size, prefix+name, 180, 180).line("l", pts, col, width)
    out.append(L("left", [(30,20),(30,160)], color))
    out.append(L("right", [(150,20),(150,92),(170,150)], color))
    out.append(L("cross-l", [(30,90),(76,90)], color))
    out.append(L("cross-r", [(104,90),(150,90)], color))
    out.append(ellipse(prefix+"core", x+90*s, y+90*s, 14*s, accent))
    out.append(ellipse(prefix+"exit", x+170*s, y+150*s, 5*s, color))
    return out


def logo_signal(x, y, size, prefix, color, accent=None, mono=False):
    accent = color if mono else (accent or color)
    f = Frame(x, y, size, size, prefix, 180, 180)
    pts = [(5,95),(48,95),(64,95),(78,48),(94,137),(110,72),(124,95),(175,95)]
    out = [f.line("wave", pts, color, 8, "sharp")]
    out.append(f.ellipse("point", 94, 95, 12, accent))
    out.append(f.rect("tick", 90, 16, 8, 22, accent))
    return out


def logo_center(x, y, size, prefix, color, accent=None, mono=False):
    accent = color if mono else (accent or color)
    f = Frame(x, y, size, size, prefix, 180, 180)
    return [
        f.arc("outer", 90, 90, 76, 38, 335, color, 5),
        f.arc("middle", 90, 90, 55, 48, 350, color, 4),
        f.arc("inner", 90, 90, 34, 28, 325, color, 4),
        f.ellipse("point", 90, 90, 10, accent),
    ]


def cover_node(x, y, w, h, prefix, shadow=False):
    f = Frame(x, y, w, h, prefix)
    out = [f.rect("bg", 0, 0, 500, 750, C["graphite"])]
    if shadow:
        out[0]["shadow"] = {"blur": 20, "color": "#00000045", "offset": [0, 12]}

    # Quiet editorial grid.
    out += [
        f.rect("top-rule", 34, 88, 432, 1, "#3C423C"),
        f.text("brand", 34, 28, 190, 42, "HIPN", 31, C["white"], bold=True, spacing=4),
        f.text("wtf", 314, 39, 152, 14, "WAKE TIME FOUNDATION", 7.5, "#A5AAA2", font=MONO, align="right", spacing=0.7),
        f.text("tom", 34, 104, 160, 20, "ТОМ 1 / ИССЛЕДОВАНИЕ", 9, "#A5AAA2", font=MONO, spacing=1.2),
        f.text("index", 400, 104, 66, 20, "01—03", 9, C["orange"], font=MONO, align="right", spacing=1),
    ]

    nodes = [(52,190),(150,146),(248,200),(388,146),(448,245),(72,360),
             (172,305),(350,275),(428,410),(120,510),(305,500),(415,550),(292,365)]
    edges = [(0,1),(1,2),(2,3),(3,4),(0,5),(1,6),(2,6),(2,7),(3,7),(4,7),
             (5,6),(5,9),(6,12),(7,12),(4,8),(8,12),(9,12),(9,10),(10,12),
             (10,11),(8,11),(6,7),(0,6),(4,11)]
    for i, (a,b) in enumerate(edges):
        color = "#4A514A" if i % 4 else "#697169"
        out.append(f.line(f"net-{i}", [nodes[a],nodes[b]], color, 1.1, opacity=0.72))
    for i, (nx,ny) in enumerate(nodes[:-1]):
        out.append(f.ellipse(f"n-{i}", nx, ny, 3.2 if i%3 else 4.2, "#7E867C", opacity=0.78))

    # Incoming automatic route and the deliberately changed outgoing route.
    out.append(f.line("route-in", [(0,391),(82,391),(154,376),(216,389),(292,365)], "#B4BAB0", 2.1, "smooth"))
    out.append(f.line("route-out", [(292,365),(330,335),(354,292),(395,255),(454,225),(500,225)], C["orange"], 3, "sharp", arrow=[None,"stealth"]))
    out.append(f.ellipse("halo", 292, 365, 30, None, C["orange"], 1.2, 0.55))
    out.append(f.ellipse("core", 292, 365, 11, C["orange"]))
    out.append(f.ellipse("core-white", 292, 365, 3, C["white"]))
    out += [
        f.text("signal-label", 34, 402, 85, 13, "ВХОДЯЩИЙ СИГНАЛ", 6.5, "#939B90", font=MONO, spacing=0.5),
        f.text("choice-label", 344, 216, 100, 13, "ВЫБОР МАРШРУТА", 6.5, C["orange"], font=MONO, spacing=0.5),
        f.text("title", 30, 576, 440, 100, "УЗЕЛ", 83, C["white"], bold=True, spacing=-2),
        f.text("subtitle", 36, 677, 360, 42, "Человек как узел\nв многослойной сети", 13, "#C0C5BC", line_height=1.25, wrap=True),
        f.text("foot", 390, 705, 76, 14, "HIPN / WTF", 7, "#7D857A", font=MONO, align="right", spacing=0.7),
    ]
    return out


def cover_signal(x, y, w, h, prefix, shadow=False):
    f = Frame(x, y, w, h, prefix)
    out = [f.rect("bg", 0, 0, 500, 750, C["paper"])]
    if shadow:
        out[0]["shadow"] = {"blur": 20, "color": "#00000035", "offset": [0, 12]}
    out += [
        f.text("brand", 34, 30, 190, 42, "HIPN", 32, C["ink"], bold=True, spacing=2),
        f.text("wtf", 302, 42, 164, 13, "WAKE TIME FOUNDATION", 7.2, "#565952", font=MONO, align="right", spacing=0.6),
        f.rect("top-rule", 34, 90, 432, 2, C["ink"]),
        f.text("tom", 34, 112, 180, 18, "ТОМ 1", 10, C["red"], font=MONO, bold=True, spacing=1.8),
        f.text("title", 28, 145, 445, 108, "УЗЕЛ", 91, C["ink"], bold=True, spacing=-3),
        f.text("subtitle", 38, 266, 330, 42, "Человек как узел\nв многослойной сети", 13, "#3F443E", line_height=1.25, wrap=True),
        f.text("code", 398, 270, 66, 14, "SIG / 01", 7, "#666B63", font=MONO, align="right"),
    ]

    # Baseline and calibrated ticks.
    out.append(f.line("baseline", [(28,456),(472,456)], "#A4A69F", 1))
    for i in range(25):
        xx = 30 + i*18.2
        ht = 10 if i % 5 == 0 else 5
        out.append(f.line(f"tick-{i}", [(xx,456),(xx,456+ht)], "#8B8E87", 0.8))

    random.seed(12)
    noise = []
    for i in range(65):
        xx = 20 + i*3.0
        yy = 442 + random.uniform(-42,42) * (0.35 + 0.65*math.sin(math.pi*i/64)**2)
        noise.append((xx,yy))
    out.append(f.line("noise", noise, "#262A25", 1.8, "sharp", opacity=0.85))
    out.append(f.line("clear-left", [(0,456),(42,456),(92,456)], C["ink"], 3))
    signal = [(172,456),(202,456),(220,410),(241,515),(266,373),(290,456),(319,456),(345,429),(365,456),(405,456),(500,456)]
    out.append(f.line("signal", signal, C["red"], 4.2, "sharp"))
    out.append(f.ellipse("signal-point", 266, 373, 7, C["red"]))
    out += [
        f.text("capture", 182, 542, 150, 15, "МОМЕНТ НАБЛЮДЕНИЯ", 7, C["red"], font=MONO, spacing=0.8),
        f.text("input", 32, 592, 80, 15, "01 / ВХОД", 7, "#555A53", font=MONO, spacing=0.6),
        f.text("state", 194, 592, 110, 15, "02 / СОСТОЯНИЕ", 7, "#555A53", font=MONO, spacing=0.6),
        f.text("choice", 367, 592, 100, 15, "03 / ВЫБОР", 7, "#555A53", font=MONO, align="right", spacing=0.6),
        f.rect("bottom-rule", 34, 664, 432, 1, "#A4A69F"),
        f.text("note", 34, 685, 240, 20, "Внимание. Состояние. Намерение.", 9, C["ink"], font=MONO),
        f.text("foot", 395, 687, 70, 15, "HIPN / WTF", 7, "#555A53", font=MONO, align="right"),
    ]
    return out


def cover_center(x, y, w, h, prefix, shadow=False):
    f = Frame(x, y, w, h, prefix)
    out = [f.rect("bg", 0, 0, 500, 750, C["paper2"])]
    if shadow:
        out[0]["shadow"] = {"blur": 20, "color": "#00000035", "offset": [0, 12]}
    out += [
        f.text("brand", 34, 28, 190, 48, "HIPN", 34, C["green"], font=SERIF, spacing=4),
        f.text("wtf", 310, 43, 156, 13, "WAKE TIME FOUNDATION", 7.1, C["green"], font=MONO, align="right", spacing=0.5),
        f.text("tom", 34, 102, 140, 18, "ТОМ ПЕРВЫЙ", 8.5, C["green"], font=MONO, spacing=1.5),
        f.text("index", 412, 102, 54, 18, "01", 9, C["ochre"], font=MONO, align="right"),
    ]

    # A living field rather than a perfect target: interrupted, offset rings.
    for i, (r, start, end, width) in enumerate([(190,12,332,1.0),(155,35,350,1.2),(120,5,316,1.4),(86,45,344,1.7),(54,25,325,2.0)]):
        out.append(f.arc(f"ring-{i}", 268, 365, r, start, end, C["green"], width, 0.72))
    out.append(f.arc("outer-echo", 284, 350, 205, 105, 250, C["green"], 0.8, 0.25))
    out.append(f.arc("inner-echo", 250, 379, 105, 160, 292, C["ochre"], 1.0, 0.42))
    out.append(f.ellipse("center-halo", 268, 365, 20, None, C["ochre"], 1.0, 0.6))
    out.append(f.ellipse("center", 268, 365, 7.5, C["ochre"]))
    out += [
        f.text("center-note", 301, 350, 110, 14, "ВНУТРЕННИЙ ЦЕНТР", 6.4, C["green"], font=MONO, spacing=0.6),
        f.text("title", 30, 573, 440, 106, "Узел", 92, C["green"], font=SERIF, spacing=-1),
        f.text("subtitle", 38, 680, 320, 42, "Человек как узел\nв многослойной сети", 12.5, C["green"], line_height=1.25, wrap=True),
        f.text("foot", 394, 704, 72, 14, "HIPN / WTF", 7, C["green"], font=MONO, align="right"),
    ]
    return out


def page_base(bg):
    return {"pageType": "content", "background": fill(bg), "elements": []}


def palette(elements, x, y, colors, prefix, dark=False):
    for i, (name, color) in enumerate(colors):
        xx = x + i*112
        elements.append(rect(f"{prefix}-swatch-{i}", xx, y, 72, 20, color,
                             border={"style":"solid","width":1,"color":"#7B7E7666"} if color in [C["paper"],C["white"]] else None))
        elements.append(text(f"{prefix}-name-{i}", xx, y+29, 100, 16, name, 10,
                             "#B5BAB1" if dark else "#5B6058", font=MONO, spacing=0.3))


def direction_page(number, title_str, subtitle, cover_func, logo_func, bg, fg, muted, accent,
                   cover_bg, descriptor, principle, colors, dark=False):
    p = page_base(bg)
    e = p["elements"]
    e += [
        text("eyebrow", 730, 66, 480, 22, f"НАПРАВЛЕНИЕ {number} / HIPN", 13, accent, font=MONO, bold=True, spacing=1.3),
        text("direction-title", 724, 106, 780, 70, title_str, 48, fg, bold=(number!="03"), font=SERIF if number=="03" else SANS, spacing=-1),
        text("direction-subtitle", 730, 181, 690, 28, subtitle, 16, muted, font=SANS),
        rule("head-rule", 730, 229, 770, muted, 1, 0.45),
    ]
    e += cover_func(86, 105, 520, 780, "cover-", shadow=True)
    e += logo_func(735, 294, 180, "logo-main-", fg, accent, mono=False)
    e += [
        text("wordmark", 970, 324, 440, 100, "HIPN", 85, fg, bold=(number!="03"), font=SERIF if number=="03" else SANS, spacing=5 if number!="02" else 2),
        text("descriptor", 974, 428, 480, 30, descriptor, 13, muted, font=MONO, spacing=1.0),
        rule("logo-rule", 730, 503, 770, muted, 1, 0.45),
        text("principle-label", 730, 537, 170, 20, "СМЫСЛ ЗНАКА", 11, accent, font=MONO, bold=True, spacing=1),
        text("principle", 730, 575, 420, 72, principle, 19, fg, line_height=1.35, wrap=True),
        text("small-label", 1230, 537, 250, 20, "ЗНАК / МАЛЫЙ РАЗМЕР", 11, muted, font=MONO, spacing=0.8),
    ]
    e += logo_func(1235, 586, 76, "logo-76-", fg, accent, mono=True)
    e += logo_func(1350, 602, 44, "logo-44-", fg, accent, mono=True)
    e += logo_func(1436, 611, 28, "logo-28-", fg, accent, mono=True)
    e += [
        text("sizes", 1235, 682, 230, 18, "76 px        44 px      28 px", 9, muted, font=MONO),
        rule("bottom-rule", 730, 749, 770, muted, 1, 0.45),
        text("palette-label", 730, 787, 200, 20, "ОСНОВНАЯ ПАЛИТРА", 11, muted, font=MONO, spacing=0.8),
        text("usage", 730, 902, 750, 24, "Основной знак остаётся одноцветным. Акцент работает только в прикладной графике.", 12, muted, font=SANS),
        text("page-num", 1450, 944, 50, 20, number, 11, muted, font=MONO, align="right"),
    ]
    palette(e, 730, 830, colors, "palette", dark)
    return p


# Overview
p0 = page_base("#EAE7DF")
e = p0["elements"]
e += [
    text("kicker", 70, 52, 600, 22, "HIPN / АЙДЕНТИКА И ОБЛОЖКА", 12, "#4E554D", font=MONO, bold=True, spacing=1.2),
    text("title", 64, 92, 1180, 75, "Три визуальных направления", 52, C["ink"], bold=True, spacing=-1.5),
    text("subtitle", 70, 174, 980, 28, "Том 1 «Узел» — обложка, знак и текстовый логотип", 17, "#5C635B"),
    text("edition", 1340, 67, 180, 20, "CONCEPTS / 01—03", 10, "#5C635B", font=MONO, align="right", spacing=0.8),
    rule("top-rule", 70, 215, 1460, "#9C9F96", 1),
]
xs = [95, 590, 1085]
titles = ["Узел среди шума", "Сигнал / шум", "Внутренний центр"]
nums = ["01", "02", "03"]
covers = [cover_node, cover_signal, cover_center]
for i, x in enumerate(xs):
    e.append(text(f"num-{i}", x, 246, 45, 24, nums[i], 12, [C["orange"],C["red"],C["ochre"]][i], font=MONO, bold=True))
    e.append(text(f"cover-title-{i}", x+50, 239, 350, 36, titles[i], 22, C["ink"], bold=True))
    e += covers[i](x, 295, 320, 480, f"overview-cover-{i}-", shadow=True)

# Small identity lockups under the covers.
e += logo_node(98, 824, 58, "ov-logo-1-", C["ink"], C["orange"])
e += logo_signal(593, 824, 58, "ov-logo-2-", C["ink"], C["red"])
e += logo_center(1088, 824, 58, "ov-logo-3-", C["green"], C["ochre"])
for i, x in enumerate(xs):
    font = SERIF if i == 2 else SANS
    color = C["green"] if i == 2 else C["ink"]
    e.append(text(f"ov-word-{i}", x+76, 827, 170, 45, "HIPN", 32, color, font=font, bold=(i!=2), spacing=2))
    desc = ["Сеть + выбранный маршрут", "Шум + момент наблюдения", "Поле + внутренняя опора"][i]
    e.append(text(f"ov-desc-{i}", x, 902, 330, 22, desc, 12, "#646A62", font=MONO))
e += [
    rule("footer-rule", 70, 951, 1460, "#B0B1AA", 1),
    text("footer", 70, 965, 1000, 18, "Концептуальные макеты. Все знаки построены из редактируемых векторных элементов.", 10, "#6D726B", font=MONO),
    text("footer-page", 1470, 965, 60, 18, "00", 10, "#6D726B", font=MONO, align="right"),
]

p1 = direction_page(
    "01", "Узел среди шума", "Графитовая серия с одним сигнальным акцентом",
    cover_node, logo_node, C["graphite"], C["white"], "#9BA297", C["orange"], C["graphite"],
    "ЧЕЛОВЕК / СИГНАЛ / ВЫБОР",
    "Связи остаются, но автоматический\nмаршрут изменён. Точка — центр наблюдения.",
    [("ГРАФИТ",C["graphite2"]),("БЕЛЫЙ",C["white"]),("ОРАНЖ",C["orange"]),("СЕРЫЙ", "#697169")], dark=True)

p2 = direction_page(
    "02", "Сигнал / шум", "Редакционная графика с цифровым ритмом",
    cover_signal, logo_signal, "#F3F1EB", C["ink"], "#646A62", C["red"], C["paper"],
    "ВНИМАНИЕ / СОСТОЯНИЕ / НАМЕРЕНИЕ",
    "Импульс проходит через шум.\nКрасная точка фиксирует момент выбора.",
    [("БУМАГА",C["paper"]),("ЧЁРНЫЙ",C["ink"]),("КРАСНЫЙ",C["red"]),("СИНИЙ",C["blue"])])

p3 = direction_page(
    "03", "Внутренний центр", "Тихая книжная серия с живой геометрией",
    cover_center, logo_center, "#DCD7CA", C["green"], "#53675E", C["ochre"], C["paper2"],
    "НАБЛЮДЕНИЕ / ОПОРА / ЯСНОСТЬ",
    "Разомкнутые контуры показывают среду.\nТочка сохраняет внутреннюю опору.",
    [("БУМАГА",C["paper2"]),("ЗЕЛЁНЫЙ",C["green"]),("ОХРА",C["ochre"]),("МОЛОЧНЫЙ",C["white"])])

pages = [p0,p1,p2,p3]
page_refs = []
for i, page in enumerate(pages):
    name = f"pages/{i:02d}-{'overview' if i==0 else 'direction-'+str(i)}.page"
    page_refs.append(name)
    with (ROOT / name).open("w", encoding="utf-8") as f:
        json.dump(page, f, ensure_ascii=False, indent=2)

main = {
    "version": "v2",
    "title": "HIPN — обложка и логотип: три направления",
    "size": [W,H],
    "customFonts": [
        {"family": SANS, "src": "https://fonts.googleapis.com/css2?family=Manrope"},
        {"family": MONO, "src": "https://fonts.googleapis.com/css2?family=IBM+Plex+Mono"},
        {"family": SERIF, "src": "https://statics.kimi.ai/neo-design-static/p-font/Oranienbaum.ttf"},
    ],
    "theme": {
        "colors": {
            "ink": C["ink"], "paper": C["paper"], "orange": C["orange"],
            "red": C["red"], "green": C["green"], "ochre": C["ochre"]
        }
    },
    "pages": page_refs,
}
with (ROOT / "HIPN_identity.kanva.pptd").open("w", encoding="utf-8") as f:
    json.dump(main, f, ensure_ascii=False, indent=2)

print(ROOT / "HIPN_identity.kanva.pptd")
