"""Draws the "Map of descriptors" that opens Detour No. 9, as two SVGs: wide and phone.
Redrawn from Aline's January 2022 class diagram. Run from anywhere: python map-of-descriptors.py"""
from pathlib import Path

INK, CARD, ORANGE, BLUE, CREAM = "#161310", "#fffaf2", "#ff6b1a", "#1f4fd8", "#f4e9d8"
HEAD = "Anton, Impact, sans-serif"
BODY = "Nunito, system-ui, sans-serif"
MATH = "Georgia, serif"
DESC = ("Flowchart. Take each value minus a reference, square it, add up, and divide by n. "
        "If the reference is the mean you get the variance; its square root is the standard deviation. "
        "The standard deviation divided by the mean is the coefficient of variation, and divided by the square root of n "
        "it is the standard error of the mean. 1.96 standard errors is the margin of error, and the mean plus or minus "
        "the margin is the 95% confidence interval. If the reference is a prediction you get the mean squared error, "
        "and its square root is the root mean squared error. If you always predict the mean, the two branches are equal.")


class Map:
    def __init__(self, w, h, key):
        self.w, self.h, self.key, self.out = w, h, key, []

    def add(self, s):
        self.out.append(s)

    def text(self, x, y, s, size=14, font=BODY, fill=INK, weight=700, style="", anchor="middle"):
        self.add(f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" '
                 f'fill="{fill}" text-anchor="{anchor}"{style}>{s}</text>')

    def node(self, cx, cy, w, h, title, lines, fill=CARD, color=INK, tsize=21, lsize=14):
        x, y = cx - w / 2, cy - h / 2
        self.add(f'<rect x="{x + 5}" y="{y + 5}" width="{w}" height="{h}" rx="14" fill="{INK}"/>')
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{fill}" stroke="{INK}" stroke-width="3"/>')
        titles = title if isinstance(title, list) else [title]
        th, lh = tsize * 1.18, lsize * 1.28
        ty = cy - (len(titles) * th + len(lines) * lh) / 2 + tsize * .98
        for t in titles:
            self.text(cx, round(ty, 1), t.upper(), tsize, HEAD, color, 400)
            ty += th
        ty += lsize * .98 - tsize * .98 + 2
        for l in lines:
            self.text(cx, round(ty, 1), l, lsize, BODY, color)
            ty += lh

    def arrow(self, d, both=False, dash=False):
        k = self.key
        start = f' marker-start="url(#{k}-tail)"' if both else ""
        da = ' stroke-dasharray="7 6"' if dash else ""
        self.add(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="3"{da}{start} marker-end="url(#{k}-tip)"/>')

    def op(self, cx, cy, s, w, size=18):
        """An operation, in a pill that sits on its arrow."""
        self.add(f'<rect x="{cx - w / 2}" y="{cy - 15}" width="{w}" height="30" rx="15" fill="{CREAM}" stroke="{INK}" stroke-width="2"/>')
        self.text(cx, cy + 6, s, size, MATH, "#b23510", 700, ' font-style="italic"')

    def tag(self, cx, cy, s, w, fill, color):
        self.add(f'<rect x="{cx - w / 2}" y="{cy - 16}" width="{w}" height="32" rx="6" fill="{fill}" stroke="{INK}" stroke-width="2"/>')
        self.text(cx, cy + 5.5, s, 15.5, BODY, color, 800)

    def svg(self):
        k = self.key
        tri = 'markerUnits="userSpaceOnUse" markerWidth="14" markerHeight="14"'
        defs = (f'<defs><marker id="{k}-tip" viewBox="0 0 10 10" refX="9" refY="5" {tri} orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker>'
                f'<marker id="{k}-tail" viewBox="0 0 10 10" refX="1" refY="5" {tri} orient="auto"><path d="M10,0 L0,5 L10,10 z" fill="{INK}"/></marker></defs>')
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img" aria-labelledby="{k}-d">'
                f'<title id="{k}-d">{DESC}</title>{defs}' + "\n".join(self.out) + "</svg>\n")


def wide():
    m = Map(1160, 660, "mapw")
    # the part that is inference, not description
    m.add(f'<rect x="882" y="104" width="270" height="548" rx="26" fill="#fffaf2" opacity=".75" stroke="{INK}" stroke-width="2" stroke-dasharray="3 7" stroke-linecap="round"/>')
    m.text(1017, 132, "From describing to inferring", 15, weight=800)
    # shared trunk
    m.arrow("M130,140 V233"); m.op(130, 184, "square it", 100)
    m.arrow("M130,316 V411"); m.op(130, 361, "add them up", 128)
    m.node(130, 85, 236, 110, "Deviation", ["each value − a reference", "(an error, or a residual)"], INK, CREAM, 24)
    m.node(130, 275, 210, 80, "Squared errors", ["no more minus signs"])
    m.node(130, 453, 210, 80, "Sum of squares", ["one total"])
    # fork
    m.arrow("M235,453 H312 V250 H396"); m.arrow("M312,453 V560 H396")
    m.op(276, 453, "÷ n", 54)
    m.tag(312, 350, "from the mean ȳ", 150, ORANGE, INK)
    m.tag(308, 526, "from a prediction ŷ", 172, BLUE, "#fff")
    # mean branch
    m.arrow("M574,250 H650"); m.op(610, 250, "√", 42)
    m.arrow("M740,202 V123"); m.op(740, 166, "÷ mean", 86)
    m.arrow("M828,250 H913"); m.op(868, 250, "÷ √n", 58)
    m.node(486, 250, 176, 96, "Variance", ["average squared", "deviation from the mean"], ORANGE, INK, 24)
    m.node(740, 250, 176, 96, ["Standard", "deviation"], ["in the original units"], ORANGE, INK, 21)
    m.node(740, 70, 236, 100, "Coefficient of variation", ["spread relative to the mean", "(positive amounts only)"])
    m.text(486, 168, "Working from a sample?", 14, weight=800)
    m.text(486, 187, "Divide by n − 1 instead.", 14)
    # inference
    m.arrow("M1017,300 V391"); m.op(1017, 343, "× 1.96", 80)
    m.arrow("M1017,476 V543"); m.op(1017, 506, "mean ±", 82)
    m.node(1017, 250, 204, 96, ["Standard error", "of the mean"], ["how much averages wobble"])
    m.node(1017, 435, 204, 80, "Margin of error", ["large samples; else use t"])
    m.node(1017, 590, 204, 88, ["95% confidence", "interval"], ["(approximate)"])
    # prediction branch
    m.arrow("M574,560 H650"); m.op(610, 560, "√", 42)
    m.node(486, 560, 176, 96, ["Mean squared", "error (MSE)"], ["average squared miss"], BLUE, "#fff")
    m.node(740, 560, 176, 96, ["Root mean squared", "error (RMSE)"], ["in the original units"], BLUE, "#fff", 19)
    # the bridge
    m.arrow("M486,305 V507", True, True); m.arrow("M740,305 V507", True, True)
    m.add(f'<rect x="423" y="371" width="380" height="68" rx="14" fill="{CREAM}" stroke="{INK}" stroke-width="2" stroke-dasharray="7 6"/>')
    m.text(613, 400, "Same recipe, different reference.", 16.5, weight=800)
    m.text(613, 423, "Always predict the mean, and MSE = variance.", 15.5)
    return m.svg()


def phone():
    m = Map(360, 1276, "mapp")
    L, R = 89, 271
    # the part that is inference, not description
    m.add(f'<rect x="2" y="930" width="356" height="344" rx="22" fill="#fffaf2" opacity=".75" stroke="{INK}" stroke-width="2" stroke-dasharray="3 7" stroke-linecap="round"/>')
    m.arrow("M180,92 V139"); m.op(180, 114, "square it", 96)
    m.arrow("M180,208 V255"); m.op(180, 230, "add them up", 124)
    m.node(180, 48, 250, 88, "Deviation", ["each value − a reference", "(an error, or a residual)"], INK, CREAM, 23)
    m.node(180, 175, 220, 66, "Squared errors", ["no more minus signs"])
    m.node(180, 291, 220, 66, "Sum of squares", ["one total"])
    m.arrow(f"M180,324 V366 H{L} V435"); m.arrow(f"M180,366 H{R} V435")
    m.op(180, 352, "÷ n", 60)
    m.tag(L, 400, "from the mean ȳ", 146, ORANGE, INK)
    m.tag(R, 400, "from a prediction ŷ", 164, BLUE, "#fff")
    for x in (L, R):
        m.arrow(f"M{x},546 V667")
        m.op(x, 638, "√", 42)
    m.node(L, 494, 164, 112, "Variance", ["average squared", "deviation", "sample: ÷ (n − 1)"], ORANGE, INK, 23)
    m.node(R, 494, 164, 112, ["Mean squared", "error (MSE)"], ["average squared miss"], BLUE, "#fff", 20)
    m.add(f'<rect x="12" y="564" width="336" height="52" rx="12" fill="{CREAM}" stroke="{INK}" stroke-width="2" stroke-dasharray="7 6"/>')
    m.text(180, 585, "Same recipe, different reference.", 15, weight=800)
    m.text(180, 605, "Always predict the mean: MSE = variance.", 14.5)
    m.node(L, 716, 164, 92, ["Standard", "deviation"], ["in the original units"], ORANGE, INK, 21)
    m.node(R, 716, 164, 92, ["Root mean squared", "error (RMSE)"], ["in the original units"], BLUE, "#fff", 18)
    m.arrow(f"M{L + 45},764 V786 H{R} V823"); m.op(R, 796, "÷ mean", 86)
    m.node(R, 872, 164, 92, ["Coefficient", "of variation"], ["positive amounts only"], tsize=19)
    m.arrow(f"M{L},764 V963"); m.op(L, 872, "÷ √n", 64)
    m.node(180, 1000, 320, 68, "Standard error of the mean", ["how much averages wobble"])
    m.arrow("M180,1036 V1083"); m.op(180, 1058, "× 1.96", 80)
    m.node(180, 1119, 320, 66, "Margin of error", ["for large samples; small ones need t"])
    m.arrow("M180,1154 V1203"); m.op(180, 1175, "mean ±", 82)
    m.node(180, 1236, 320, 62, "95% confidence interval", ["(approximate)"])
    return m.svg()


here = Path(__file__).parent
(here / "map-wide.svg").write_text(wide())
(here / "map-phone.svg").write_text(phone())
