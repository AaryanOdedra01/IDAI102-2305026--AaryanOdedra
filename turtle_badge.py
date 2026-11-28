"""Aaryan Odedra's botanical Turtle illustrations for ShopImpact."""

FERN = "#285544"
VEIN = "#50705a"
SAGE = "#dce7d3"
PALE_SAGE = "#e9eddb"
MOSS = "#bdd2a9"
OLIVE = "#d1dcbc"
RIM = "#a2b298"
OCHRE = "#a97d3f"


def _curve(pen, start, first, second, end):
    """Sample a cubic curve into short moves that desktop Turtle can follow."""
    for step in range(1, 17):
        t = step / 16
        u = 1 - t
        x = u**3 * start[0] + 3 * u**2 * t * first[0] + 3 * u * t**2 * second[0] + t**3 * end[0]
        y = u**3 * start[1] + 3 * u**2 * t * first[1] + 3 * u * t**2 * second[1] + t**3 * end[1]
        pen.goto(x, y)


def _trace(pen, start, *curves, width=2.5, ink=FERN, fill=None):
    pen.penup()
    pen.goto(*start)
    pen.pencolor(ink)
    pen.pensize(width)
    if fill is not None:
        pen.fillcolor(fill)
        pen.begin_fill()
    pen.pendown()
    for first, second, end in curves:
        _curve(pen, start, first, second, end)
        start = end
    if fill is not None:
        pen.end_fill()
    pen.penup()


def _dot(pen, x, y, diameter, color):
    pen.penup()
    pen.goto(x, y)
    pen.dot(diameter, color)


def _paper(pen, color):
    _dot(pen, 0, 0, 142, RIM)
    _dot(pen, 0, 0, 139, color)


def draw_leaf(pen):
    """Draw a single broad leaf with a curved stem and branching veins."""
    _paper(pen, SAGE)
    _trace(pen, (-34, -35), ((-43, -3), (-23, 34), (45, 45)),
           ((36, 24), (39, -25), (-34, -35)), width=3, fill=MOSS)
    _trace(pen, (-48, -48), ((-30, -28), (1, 0), (33, 34)), width=3)
    for start, first, second, end in (
        ((-26, -25), (-33, -10), (-29, 4), (-23, 12)),
        ((-14, -13), (-2, -16), (10, -12), (18, -8)),
        ((-7, -6), (-14, 6), (-11, 16), (-6, 23)),
        ((2, 4), (14, 2), (23, 6), (28, 10)),
        ((11, 13), (9, 20), (13, 28), (20, 32)),
        ((20, 22), (26, 22), (31, 25), (33, 28)),
    ):
        _trace(pen, start, (first, second, end), width=1.7, ink=VEIN)
    _dot(pen, -39, 32, 5.2, OCHRE)
    _dot(pen, -47, 21, 3.1, OCHRE)
    _dot(pen, 42, -25, 3.5, OCHRE)


def draw_sprout(pen):
    """Draw two young leaves growing from a curved stem above the soil."""
    _paper(pen, PALE_SAGE)
    _trace(pen, (-5, -5), ((-27, -9), (-44, 8), (-44, 32)),
           ((-20, 29), (-4, 18), (-5, -5)), width=2.8, fill=OLIVE)
    _trace(pen, (3, 3), ((-1, 29), (22, 42), (48, 43)),
           ((43, 19), (28, 0), (3, 3)), width=2.8, fill=MOSS)
    _trace(pen, (-3, -42), ((-5, -24), (2, -6), (10, 11)),
           ((14, 18), (24, 28), (36, 34)), width=3)
    _trace(pen, (1, -18), ((-8, -6), (-18, 10), (-35, 24)), width=2.5)
    _trace(pen, (17, 20), ((21, 18), (29, 20), (34, 23)), width=1.7, ink=VEIN)
    _trace(pen, (-20, 9), ((-28, 9), (-32, 13), (-35, 17)), width=1.7, ink=VEIN)
    _trace(pen, (-36, -44), ((-17, -38), (18, -38), (36, -44)), width=2.5)
    _trace(pen, (-19, -51), ((-12, -49), (-2, -49), (4, -50)), width=1.7, ink=VEIN)
    _trace(pen, (13, -52), ((17, -52), (20, -52), (25, -54)), width=1.7, ink=VEIN)
    _dot(pen, -14, 43, 5.2, OCHRE)
    _dot(pen, -23, 47, 3.1, OCHRE)
    _dot(pen, 45, -22, 3.7, OCHRE)


class SvgPen:
    """Record the movements and colours of a Turtle drawing without Tk."""

    def __init__(self):
        self.elements = []
        self.position = (0, 0)
        self.points = None
        self.ink = FERN
        self.width = 2.5
        self.fill = "none"
        self.stroke_fill = "none"

    def penup(self):
        if self.points:
            # SVG's vertical axis points down. Turtle's points up.
            points = " ".join(f"{x:.2f},{-y:.2f}" for x, y in self.points)
            self.elements.append(f'<polyline points="{points}" fill="{self.stroke_fill}" '
                                 f'stroke="{self.ink}" stroke-width="{self.width}"/>')
        self.points = None
        self.stroke_fill = "none"

    def pendown(self):
        self.points = [self.position]

    def goto(self, x, y):
        self.position = (x, y)
        if self.points is not None:
            self.points.append(self.position)

    def pencolor(self, color):
        self.ink = color

    def pensize(self, width):
        self.width = width

    def fillcolor(self, color):
        self.fill = color

    def begin_fill(self):
        self.stroke_fill = "none"

    def end_fill(self):
        self.stroke_fill = self.fill

    def dot(self, diameter, color):
        x, y = self.position
        self.elements.append(f'<circle cx="{x}" cy="{-y}" r="{diameter / 2}" fill="{color}"/>')


def _svg(draw, label):
    pen = SvgPen()
    draw(pen)
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-76 -76 152 152" '
        f'width="152" height="152" role="img" aria-label="{label}">'
        f'<g stroke-linecap="round" stroke-linejoin="round">{"".join(pen.elements)}</g>'
        '</svg>'
    )


def leaf_svg():
    """Return the Eco Saver leaf as a responsive SVG."""
    return _svg(draw_leaf, "Turtle leaf badge")


def sprout_svg():
    """Return the Low Impact Shopper sprout as a responsive SVG."""
    return _svg(draw_sprout, "Turtle sprout badge")


if __name__ == "__main__":
    import argparse
    import turtle

    parser = argparse.ArgumentParser(description="Draw a ShopImpact badge with Turtle.")
    parser.add_argument("motif", nargs="?", default="leaf", choices=("leaf", "sprout"))
    motif = parser.parse_args().motif

    screen = turtle.Screen()
    screen.setup(width=360, height=360)
    screen.title(f"ShopImpact Turtle {motif.title()}")
    screen.bgcolor("#f7f6ef")
    pen = turtle.Turtle(visible=False)
    pen.speed(0)
    draw = draw_leaf if motif == "leaf" else draw_sprout
    draw(pen)
    screen.exitonclick()
