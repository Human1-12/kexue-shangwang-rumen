from series import *

PW = 320.0
PH = 668.0
SR_BLUE = "#2E6FC0"
IOS_BG = "#F2F2F7"
SEP = "#D8D8DE"
NG_BG = "#FBF8FD"
NG_PRI = "#4F5BA8"


class Scr:
    """A phone screen laid out in points (PW x PH), mapped onto a rect of width w."""

    def __init__(self, w=3.4, bg=WHITE):
        self.w = w
        self.k = w / PW
        self.h = PH * self.k
        self.base = Rectangle(width=self.w, height=self.h, stroke_width=0).set_fill(bg, 1)
        self.g = Group(self.base)

    def p(self, x, y):
        return self.base.get_corner(UL) + RIGHT * x * self.k + DOWN * y * self.k

    def fs(self, pt):
        return pt * self.k * 80

    def add(self, *m):
        self.g.add(*m)
        return m[0] if len(m) == 1 else m

    def rect(self, x, y, w, h, fill, r=0, stroke=None, sw=1.5, op=1):
        if r:
            m = RoundedRectangle(corner_radius=r * self.k, width=w * self.k, height=h * self.k, stroke_width=sw if stroke else 0)
        else:
            m = Rectangle(width=w * self.k, height=h * self.k, stroke_width=sw if stroke else 0)
        if stroke:
            m.set_stroke(stroke, sw)
        m.set_fill(fill, op)
        m.move_to(self.p(x + w / 2, y + h / 2))
        return self.add(m)

    def text(self, s, x, y, pt=15, color=INK, bold=False, anchor="l"):
        t = Text(s, font=FONT, font_size=self.fs(pt), color=color, weight=BOLD if bold else NORMAL)
        if anchor == "l":
            t.move_to(self.p(x, y), aligned_edge=LEFT)
        elif anchor == "r":
            t.move_to(self.p(x, y), aligned_edge=RIGHT)
        else:
            t.move_to(self.p(x, y))
        return self.add(t)

    def img(self, mob, x, y, h):
        mob.set_height(h * self.k).move_to(self.p(x, y))
        return self.add(mob)

    def line(self, x0, y, x1, color=SEP, sw=1.2):
        return self.add(Line(self.p(x0, y), self.p(x1, y), color=color, stroke_width=sw))

    def chev(self, x, y, color="#B8B8C0"):
        a = self.p(x - 3, y - 5)
        b = self.p(x + 2, y)
        c = self.p(x - 3, y + 5)
        return self.add(VMobject(stroke_color=color, stroke_width=2.6).set_points_as_corners([a, b, c]))

    def toggle(self, x, y, on=False, color="#34C759"):
        tg = toggle(on, color, s=self.k * 44)
        tg.move_to(self.p(x, y))
        return self.add(tg)

    def statusbar(self, dark=False, time="9:41", vpn=False, android=False):
        c = WHITE if dark else INK
        self.text(time, 22 if not android else 16, 14, 13, c, bold=True)
        bx = PW - 22
        bat = self.rect(bx - 22, 9, 22, 10, c, r=3, op=0.9)
        for i in range(4):
            self.rect(bx - 52 + i * 5, 17 - (i + 1) * 2.4, 3.4, (i + 1) * 2.4, c)
        if vpn:
            v = self.rect(bx - 86, 7, 26, 14, c, r=3, op=0.9)
            self.text("VPN", bx - 73, 14, 8.5, SR_BLUE if dark else WHITE, bold=True, anchor="c")
            return v
        return bat

    def ios_nav(self, title, left=None, right=None, color=SR_BLUE, h=88):
        self.rect(0, 0, PW, h, color)
        self.statusbar(dark=True)
        self.text(title, PW / 2, 64, 17, WHITE, bold=True, anchor="c")
        out = {}
        if left == "back":
            a = self.p(22, 56)
            b = self.p(14, 64)
            c = self.p(22, 72)
            out["left"] = self.add(VMobject(stroke_color=WHITE, stroke_width=3).set_points_as_corners([a, b, c]))
        elif left == "scan":
            out["left"] = self.rect(12, 55, 18, 18, color, r=2, stroke=WHITE, sw=2.2)
        if right == "+":
            out["right"] = self.add(VGroup(Line(self.p(PW - 30, 64), self.p(PW - 12, 64), color=WHITE, stroke_width=3), Line(self.p(PW - 21, 55), self.p(PW - 21, 73), color=WHITE, stroke_width=3)))
        elif right:
            out["right"] = self.text(right, PW - 14, 64, 16, WHITE, anchor="r")
        return out

    def ios_tabs(self, active=0, names=("首页", "配置", "数据", "设置")):
        y = PH - 58
        self.rect(0, y, PW, 58, "#F9F9FB")
        self.line(0, y, PW)
        res = []
        for i, n in enumerate(names):
            cx = PW / 8 * (2 * i + 1)
            col = SR_BLUE if i == active else "#8E8E93"
            self.rect(cx - 8, y + 10, 16, 14, WHITE, r=3, stroke=col, sw=2)
            res.append(self.text(n, cx, y + 36, 10, col, anchor="c"))
        return res

    def row(self, y, label, value=None, chev=True, h=44, icon=None, sub=None, x0=16):
        self.rect(0, y, PW, h, WHITE)
        tx = x0
        if icon is not None:
            self.img(icon, x0 + 11, y + h / 2, 22)
            tx = x0 + 32
        t = self.text(label, tx, y + h / 2 - (6 if sub else 0), 15)
        if sub:
            self.text(sub, tx, y + h / 2 + 10, 10.5, "#8E8E93")
        v = None
        if value:
            v = self.text(value, PW - (30 if chev else 16), y + h / 2, 15, "#8E8E93", anchor="r")
        if chev:
            self.chev(PW - 16, y + h / 2)
        self.line(tx, y + h, PW)
        return t, v

    def section(self, y, s):
        return self.text(s, 16, y, 11.5, "#6D6D72")


def phone_frame(scr, color="#1C1E24"):
    b = RoundedRectangle(corner_radius=0.42, width=scr.w + 0.26, height=scr.h + 0.26, stroke_width=0).set_fill(color, 1)
    b.move_to(scr.base)
    sh = VGroup(*[RoundedRectangle(corner_radius=0.44 + k * 0.03, width=b.width + k * 0.08, height=b.height + k * 0.08, stroke_width=0).set_fill("#1F2A44", 0.05).move_to(b).shift(DOWN * (0.07 + k * 0.03)) for k in range(4)])
    return VGroup(sh, b)


def round_mask(scr):
    """Corners of the screen are covered by the bezel colour so screens look rounded."""
    return VGroup()


def ios_alert(scr, title, body, buttons, primary=0):
    w = 250
    lines = []
    s = body
    while s:
        lines.append(s[:16])
        s = s[16:]
    h = 74 + 16 * len(lines) + 44 * (len(buttons) if len(buttons) > 2 else 1)
    x = (PW - w) / 2
    y = (PH - h) / 2
    dim = Rectangle(width=scr.w, height=scr.h, stroke_width=0).set_fill(BLACK, 0.35).move_to(scr.base)
    g = Group(dim)
    box = RoundedRectangle(corner_radius=14 * scr.k, width=w * scr.k, height=h * scr.k, stroke_width=0).set_fill("#F4F4F6", 1).move_to(scr.p(x + w / 2, y + h / 2))
    g.add(box)

    def T_(s_, yy, pt, bold=False, color=INK):
        t = Text(s_, font=FONT, font_size=scr.fs(pt), color=color, weight=BOLD if bold else NORMAL).move_to(scr.p(PW / 2, yy))
        g.add(t)
        return t

    T_(title, y + 26, 15, True)
    for i, l in enumerate(lines):
        T_(l, y + 50 + i * 16, 11.5)
    by = y + 74 + 16 * len(lines)
    btns = []
    g.add(Line(scr.p(x, by - 6), scr.p(x + w, by - 6), color="#C8C8CC", stroke_width=1.2))
    if len(buttons) == 2:
        g.add(Line(scr.p(PW / 2, by - 6), scr.p(PW / 2, by + 38), color="#C8C8CC", stroke_width=1.2))
        for i, bt in enumerate(buttons):
            btns.append(T_(bt, by + 16, 15, i == primary, "#0A7AFF") .shift(RIGHT * ((i - 0.5) * w / 2 * scr.k)))
    else:
        for i, bt in enumerate(buttons):
            btns.append(T_(bt, by + 16 + i * 44, 15, i == primary, "#0A7AFF"))
            if i < len(buttons) - 1:
                g.add(Line(scr.p(x, by + 38 + i * 44), scr.p(x + w, by + 38 + i * 44), color="#C8C8CC", stroke_width=1.2))
    return g, btns


def md_dialog(scr, title, body, buttons):
    w = 270
    lines = []
    s = body
    while s:
        lines.append(s[:17])
        s = s[17:]
    h = 92 + 17 * len(lines)
    x = (PW - w) / 2
    y = (PH - h) / 2
    dim = Rectangle(width=scr.w, height=scr.h, stroke_width=0).set_fill(BLACK, 0.4).move_to(scr.base)
    g = Group(dim)
    box = RoundedRectangle(corner_radius=22 * scr.k, width=w * scr.k, height=h * scr.k, stroke_width=0).set_fill("#F3EFF7", 1).move_to(scr.p(x + w / 2, y + h / 2))
    g.add(box)
    t = Text(title, font=FONT, font_size=scr.fs(17), color=INK, weight=BOLD)
    t.move_to(scr.p(x + 22, y + 30), aligned_edge=LEFT)
    g.add(t)
    for i, l in enumerate(lines):
        tt = Text(l, font=FONT, font_size=scr.fs(12), color="#44474F").move_to(scr.p(x + 22, y + 56 + i * 17), aligned_edge=LEFT)
        g.add(tt)
    btns = []
    bx = x + w - 22
    for bt in reversed(buttons):
        tt = Text(bt, font=FONT, font_size=scr.fs(14), color=NG_PRI, weight=BOLD).move_to(scr.p(bx, y + h - 24), aligned_edge=RIGHT)
        g.add(tt)
        btns.insert(0, tt)
        bx -= tt.width / scr.k + 26
    return g, btns
