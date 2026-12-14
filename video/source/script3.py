import json
import os
import re

from manim import *

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = "Noto Sans CJK SC"
BG = "#F6F7FB"
INK = "#1F2430"
MUTED = "#6B7385"
RED = "#E53935"
GREEN = "#22A06B"
BLUE = "#1E6FD9"
ORANGE = "#F08C00"
PURPLE = "#7B3FE4"
BRICK = "#B23A3A"
config.background_color = BG

NARR = dict(json.load(open(os.path.join(HERE, "narration.json"), encoding="utf-8")))
_d = os.path.join(HERE, "durations.json")
DUR = json.load(open(_d)) if os.path.exists(_d) else {}


def dur(sid):
    return DUR.get(sid, len(NARR[sid]) / 4.6 + 0.4)


def T(s, size=36, color=INK, weight=NORMAL, **kw):
    return Text(s, font=FONT, font_size=size, color=color, weight=weight, **kw)


def B(s, size=40, color=INK):
    return T(s, size=size, color=color, weight=BOLD)


FL = os.path.join(HERE, "fluent")


def icon(name, color=INK, h=1.0, sw=None):
    if name == "server-2":
        f = "server_purple" if color == PURPLE else "server"
        return ImageMobject(os.path.join(FL, f + ".png")).set_height(h * 1.2)
    if name == "user":
        return ImageMobject(os.path.join(FL, "person.png")).set_height(h * 1.2)
    if os.path.exists(os.path.join(FL, name + ".png")) and name != "cloud":
        k = 1.0 if name == "device-desktop" else 1.3
        return ImageMobject(os.path.join(FL, name + ".png")).set_height(h * k)
    src = open(os.path.join(HERE, "icons", name + ".svg")).read().replace("currentColor", color)
    src = re.sub(r'<path stroke="none" d="M0 0h24v24H0z" fill="none"\s*/>', "", src)
    path = os.path.join(HERE, "icons", "_c_" + name + color.strip("#") + ".svg")
    open(path, "w").write(src)
    m = SVGMobject(path, height=h)
    m.set_stroke(color, width=sw if sw else 4.5 * h)
    m.set_fill(opacity=0)
    return m


def logo(name, h=1.0):
    return ImageMobject(os.path.join(HERE, "logos", name + ".png")).set_height(h)


def emoji(code, h=0.6):
    if os.path.exists(os.path.join(FL, "f_" + code + ".png")):
        return ImageMobject(os.path.join(FL, "f_" + code + ".png")).set_height(h)
    return SVGMobject(os.path.join(HERE, "icons", "e_" + code + ".svg"), height=h)


FLAG = {"港": "1f1ed-1f1f0", "日": "1f1ef-1f1f5", "新": "1f1f8-1f1ec", "美": "1f1fa-1f1f8"}


def node(name, label, color=INK, h=1.1, size=26, lc=None):
    i = icon(name, color, h)
    t = T(label, size=size, color=lc or INK).next_to(i, DOWN, buff=0.15)
    return Group(i, t)


def card(w, h, color=WHITE, stroke="#E3E8F1", r=0.26):
    c = RoundedRectangle(corner_radius=r, width=w, height=h, stroke_color=stroke, stroke_width=1.5)
    c.set_fill(color, 1)
    sh = VGroup(*[RoundedRectangle(corner_radius=r + k * 0.03, width=w + k * 0.06, height=h + k * 0.06, stroke_width=0).set_fill("#1F2A44", 0.035).move_to(c).shift(DOWN * (0.05 + k * 0.02)) for k in range(4)])
    return VGroup(sh, c)


def pill(s, color=BLUE, size=24, tc=WHITE):
    t = T(s, size=size, color=tc, weight=BOLD)
    r = RoundedRectangle(corner_radius=0.22, width=t.width + 0.5, height=t.height + 0.3, stroke_width=0).set_fill(color, 1)
    t.move_to(r)
    return VGroup(r, t)


def brick_wall(h=4.2, w=0.75):
    rows = int(h / 0.32)
    g = VGroup()
    for r in range(rows):
        off = 0 if r % 2 == 0 else w / 4
        x = -w / 2 - off
        while x < w / 2:
            x0, x1 = max(x, -w / 2), min(x + w / 2, w / 2)
            if x1 - x0 > 0.05:
                b = Rectangle(width=x1 - x0 - 0.04, height=0.28, stroke_width=0).set_fill(BRICK, 1)
                b.move_to([(x0 + x1) / 2, h / 2 - 0.16 - r * 0.32, 0])
                g.add(b)
            x += w / 2
    lab = VGroup(*[T(c, size=22, color=WHITE, weight=BOLD) for c in "GFW"]).arrange(DOWN, buff=0.08)
    bg = RoundedRectangle(corner_radius=0.08, width=0.42, height=lab.height + 0.25, stroke_width=0).set_fill("#7A1F1F", 1)
    lab.move_to(bg)
    return VGroup(g, VGroup(bg, lab))


def arr(a, b, color=GREEN, sw=7, buff=0.15, **kw):
    return Arrow(a, b, color=color, stroke_width=sw, buff=buff, max_tip_length_to_length_ratio=0.12, tip_length=0.28, **kw)


def tag(s, color, size=24):
    t = T(s, size=size, color=color, weight=BOLD)
    bg = RoundedRectangle(corner_radius=0.1, width=t.width + 0.25, height=t.height + 0.16, stroke_color=color, stroke_width=2).set_fill(WHITE, 1)
    t.move_to(bg)
    return VGroup(bg, t)


def xmark(color=RED, s=0.5):
    c = Circle(radius=s / 2, color=color, stroke_width=0).set_fill(color, 1)
    l1 = Line(UL * s * 0.18, DR * s * 0.18, color=WHITE, stroke_width=6)
    l2 = Line(UR * s * 0.18, DL * s * 0.18, color=WHITE, stroke_width=6)
    return VGroup(c, l1, l2)


def check(color=GREEN, s=0.5):
    c = Circle(radius=s / 2, color=color, stroke_width=0).set_fill(color, 1)
    m = VMobject(color=WHITE, stroke_width=6).set_points_as_corners([LEFT * s * 0.2, DOWN * s * 0.12 + LEFT * 0.02, UR * s * 0.2 + RIGHT * 0.02])
    return VGroup(c, m)


class Base(Scene):
    sub = None
    chapter = None

    def setup(self):
        self.bgdots = ImageMobject(os.path.join(FL, "bg.png")).set_height(config.frame_height).set_z_index(-100)
        self.add(self.bgdots)

    def sfx(self, name, gain=-6):
        self.add_sound(os.path.join(HERE, "sfx", name + ".wav"), gain=gain)

    def header(self, num, title, color=BLUE):
        p = pill(num, color, size=24)
        if os.environ.get("SERIES"):
            p = RoundedRectangle(corner_radius=0.06, width=0.16, height=0.62, stroke_width=0).set_fill(color, 1)
        t = B(title, size=40)
        g = VGroup(p, t).arrange(RIGHT, buff=0.3).to_corner(UL, buff=0.45)
        self.play(FadeIn(p, shift=RIGHT * 0.3), Write(t), run_time=0.7)
        self.chapter = g
        return g

    def chapter_card(self, num, title, color=BLUE):
        if os.environ.get("SERIES"):
            num = ""
        bg = Rectangle(width=16, height=9.2, stroke_width=0).set_fill(color, 1)
        n = T(num, size=120, color=WHITE, weight=BOLD).set_opacity(0.25).shift(UP * 0.9)
        t = B(title, size=72, color=WHITE).shift(DOWN * 0.2)
        self.sfx("whoosh", -8)
        self.play(FadeIn(bg, shift=LEFT * 2), run_time=0.35)
        self.play(FadeIn(n, scale=0.8), Write(t), run_time=0.6)
        self.wait(0.6)
        self.play(FadeOut(VGroup(bg, n, t), shift=LEFT * 2), run_time=0.35)

    def _wrap(self, s, n=26):
        lines = []
        while len(s) > n:
            cut = max((i + 1 for i, c in enumerate(s[:n]) if c in "，。；：、 ？！"), default=n)
            if cut < n * 0.45:
                cut = n
            lines.append(s[:cut].strip())
            s = s[cut:]
        lines.append(s)
        return lines

    def say(self, sid, *anims, at=None, after=None, after_at=None, seq=()):
        d = dur(sid)
        lines = self._wrap(NARR[sid])
        chunks = [lines[i:i + 2] for i in range(0, len(lines), 2)]
        total = sum(len("".join(c)) for c in chunks)
        ev, t0 = [], 0.0
        for c in chunks:
            ev.append((t0, 0, c))
            t0 += d * len("".join(c)) / total
        a = 0.0
        if anims:
            a = min(at if at else min(1.4, max(0.6, d * 0.3)), d * 0.55)
            ev.append((0.0, 1, (anims, a)))
        if after:
            ta = after_at if after_at is not None else max(a + 0.15, d * 0.42)
            ta = min(ta, d - 0.6)
            ev.append((ta, 1, (after, min(1.0, d - ta - 0.1))))
        for tq, aq in seq:
            ev.append((min(tq, d - 0.5), 1, (aq, 0.6)))
        ev.sort(key=lambda e: (e[0], e[1]))
        self.add_subcaption(NARR[sid], duration=d)
        t = 0.0
        for tm, kind, x in ev:
            if tm > t + 0.01:
                self.wait(tm - t)
                t = tm
            if kind == 0:
                self._show_sub(x)
            else:
                rt = max(0.3, x[1])
                self.play(*x[0], run_time=rt)
                t += rt
        if d > t + 0.01:
            self.wait(d - t)

    def _show_sub(self, lines):
        txt = VGroup(*[T(l, size=30, color=WHITE) for l in lines]).arrange(DOWN, buff=0.1)
        bg = RoundedRectangle(corner_radius=0.16, width=txt.width + 0.6, height=txt.height + 0.3, stroke_width=0).set_fill("#141922", 0.86)
        txt.move_to(bg)
        g = VGroup(bg, txt).to_edge(DOWN, buff=0.3).set_z_index(50)
        if self.sub is not None:
            self.remove(self.sub)
        self.add(g)
        self.sub = g

    def clear(self, keep_header=False):
        keep = {id(self.sub), id(self.bgdots)}
        if keep_header and self.chapter is not None:
            keep.add(id(self.chapter))
        mobs = [m for m in self.mobjects if id(m) not in keep]
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=0.4)
        if not keep_header:
            self.chapter = None


class A0Intro(Base):
    def construct(self):
        t1 = B("科学上网入门", size=100, color=INK).shift(UP * 1.4)
        t2 = T("零基础 · 一次讲明白", size=44, color=MUTED).next_to(t1, DOWN, buff=0.3)
        chips = Group(*[pill(s, c, size=30) for s, c in [("VPN", PURPLE), ("机场", BLUE), ("订阅", GREEN), ("中转", ORANGE), ("专线", RED)]]).arrange(RIGHT, buff=0.35).next_to(t2, DOWN, buff=0.6)
        self.sfx("pop")
        self.play(FadeIn(t1, scale=1.2), run_time=0.6)
        self.say("a0_01", FadeIn(t2, shift=UP * 0.2), LaggedStart(*[FadeIn(c, scale=0.6) for c in chips], lag_ratio=0.25), at=2.0)
        self.clear()


class A1Wall(Base):
    def construct(self):
        self.chapter_card("01", "为什么打不开谷歌")
        self.header("01", "墙是什么")
        phone = node("device-mobile", "你的手机", INK, h=1.4).shift(LEFT * 5 + UP * 0.4)
        yt = logo("youtube-icon", 0.85)
        gg = logo("google-icon", 1.0)
        sites = Group(yt, gg).arrange(RIGHT, buff=0.45)
        sl = T("国外网站", size=26).next_to(sites, DOWN, buff=0.15)
        site = Group(sites, sl).shift(RIGHT * 5 + UP * 0.4)
        self.say("a1_01", FadeIn(phone, shift=RIGHT * 0.3), FadeIn(site, shift=LEFT * 0.3))
        wall = brick_wall(4.0).shift(UP * 0.4)
        ex = T("国际出口", size=24, color=MUTED).next_to(wall, UP, buff=0.1)
        self.sfx("thud", -10)
        self.say("a1_02", GrowFromEdge(wall, DOWN), FadeIn(ex), at=1.0)
        pkg = emoji("1f4e6", 0.6).move_to(phone[0].get_right() + RIGHT * 0.5)
        line = DashedLine(phone[0].get_right(), wall.get_left(), color=BLUE, stroke_width=5)
        spin = Arc(radius=0.35, angle=PI * 1.4, color=MUTED, stroke_width=6).next_to(site, DOWN, buff=0.3)
        to = T("连接超时", size=24, color=RED).next_to(spin, DOWN, buff=0.1)
        x = xmark().move_to(wall.get_left() + LEFT * 0.35 + UP * 0.0)
        self.add(pkg)
        self.sfx("whoosh", -10)
        self.play(Create(line), pkg.animate.move_to(wall.get_left() + LEFT * 0.4), run_time=0.9)
        self.sfx("thud", -4)
        self.play(FadeIn(x, scale=2), pkg.animate.shift(LEFT * 1.2).set_opacity(0.3), Wiggle(wall), run_time=0.6)
        self.say("a1_03", FadeIn(spin), FadeIn(to), yt.animate.set_opacity(0.3), gg.animate.set_opacity(0.3), at=0.6, after=[Rotate(spin, -2 * PI)])
        self.clear()


class A2Proxy(Base):
    def construct(self):
        self.chapter_card("02", "翻墙的原理")
        self.header("02", "找一个“中间人”", GREEN)
        phone = node("device-mobile", "你的手机", INK, h=1.3).shift(LEFT * 5.4 + DOWN * 0.3)
        wall = brick_wall(4.0).shift(LEFT * 1.6 + DOWN * 0.2)
        srv = icon("server-2", INK, 1.3)
        fl = emoji(FLAG["日"], 0.45).next_to(srv, UR, buff=-0.15)
        srvg = Group(srv, fl, T("国外服务器", size=26).next_to(srv, DOWN, buff=0.15)).shift(RIGHT * 1.9 + UP * 0.6)
        yt = logo("youtube-icon", 0.8)
        site = Group(yt, T("网站", size=26).next_to(yt, DOWN, buff=0.15)).shift(RIGHT * 5.4 + DOWN * 0.3)
        self.add(phone, wall)
        self.say("a2_01", FadeIn(srvg, scale=0.7), FadeIn(site))
        lock = icon("lock", GREEN, 0.55)
        pkg = Group(emoji("1f4e6", 0.55), lock.copy().scale(0.7)).arrange(RIGHT, buff=0.05).move_to(phone[0].get_right() + RIGHT * 0.5)
        p1 = arr(phone[0].get_right(), srv.get_left(), GREEN)
        p2 = arr(srv.get_right(), yt.get_left(), GREEN)
        q = T("？？", size=40, color=BRICK, weight=BOLD).next_to(wall, UP, buff=0.1)
        self.sfx("whoosh", -10)
        self.say("a2_02", GrowArrow(p1), MoveAlongPath(pkg, Line(pkg.get_center(), srv.get_left() + LEFT * 0.4)), at=1.4,
                 after=[GrowArrow(p2), FadeIn(q, shift=UP * 0.2)])
        self.clear(keep_header=True)
        old = card(5.2, 3.4)
        oldt = B("普通 VPN 协议", size=32).next_to(old.get_top(), DOWN, buff=0.3)
        oldl = Group(*[T(s, size=28, color=MUTED) for s in ["OpenVPN", "L2TP / IPSec", "PPTP"]]).arrange(DOWN, buff=0.2).next_to(oldt, DOWN, buff=0.3)
        oldx = tag("特征明显 · 一眼识别", RED).next_to(old.get_bottom(), UP, buff=0.25)
        newc = card(5.2, 3.4)
        newt = B("伪装型协议", size=32).next_to(newc.get_top(), DOWN, buff=0.3)
        newl = Group(*[T(s, size=28, color=INK) for s in ["VLESS + REALITY", "Trojan", "Hysteria2"]]).arrange(DOWN, buff=0.2).next_to(newt, DOWN, buff=0.3)
        newx = tag("像正常网页访问", GREEN).next_to(newc.get_bottom(), UP, buff=0.25)
        L = Group(old, oldt, oldl, oldx).shift(LEFT * 3.2 + UP * 0.3)
        R = Group(newc, newt, newl, newx).shift(RIGHT * 3.2 + UP * 0.3)
        vs = B("VS", size=44, color=MUTED).shift(UP * 0.3)
        self.say("a2_03", FadeIn(L, shift=RIGHT * 0.4), FadeIn(vs), FadeIn(R, shift=LEFT * 0.4), at=1.4)
        self.clear(keep_header=True)
        warn = pill("免费 VPN / 加速器", RED, size=34).shift(UP * 2.0)
        risks = Group(
            node("eye", "后台监控", RED, h=1.1),
            node("fish-hook", "钓鱼盗号", RED, h=1.1),
            node("bug", "植入木马", RED, h=1.1),
            node("coin", "卖你的数据", RED, h=1.1),
        ).arrange(RIGHT, buff=1.1).shift(UP * 0.2)
        big = B("免费的东西，你就是商品", size=44, color=RED).shift(DOWN * 1.6)
        self.sfx("thud", -8)
        self.say("a2_04", FadeIn(warn, scale=1.2), LaggedStart(*[FadeIn(r, shift=UP * 0.3) for r in risks], lag_ratio=0.3), at=2.2,
                 after=[FadeIn(big, scale=1.1)])
        self.clear()


class A3Airport(Base):
    def construct(self):
        self.chapter_card("03", "机场与订阅", BLUE)
        self.header("03", "“机场”是什么")
        plane = emoji("1f6eb", 1.6)
        self.say("a3_01", FadeIn(plane, scale=0.5))
        self.play(plane.animate.scale(0.45).to_corner(UR, buff=0.6), run_time=0.4)
        cloud = icon("cloud", BLUE, 3.4, sw=5).set_width(6.0).set_fill("#E6F0FF", 1).set_stroke(BLUE, 5).shift(UP * 0.4 + LEFT * 2.4)
        ct = B("某机场", size=28, color=BLUE).move_to(cloud.get_center() + UP * 0.9)
        srvs = Group()
        for k in ["港", "日", "新", "美"]:
            s = icon("server-2", INK, 0.7)
            f = emoji(FLAG[k], 0.3).next_to(s, UR, buff=-0.1)
            srvs.add(Group(s, f))
        srvs.arrange(RIGHT, buff=0.35).move_to(cloud.get_center() + DOWN * 0.25)
        self.say("a3_02", FadeIn(cloud), FadeIn(ct), LaggedStart(*[FadeIn(s, scale=0.4) for s in srvs], lag_ratio=0.3), at=2.2)
        link = pill("订阅链接", ORANGE, size=28).next_to(cloud, DOWN, buff=0.1)
        win = card(4.4, 4.2).shift(RIGHT * 4.2 + UP * 0.2)
        bar = Rectangle(width=4.4, height=0.5, stroke_width=0).set_fill("#E9EDF5", 1).move_to(win.get_top() + DOWN * 0.25)
        wt = T("客户端", size=22, color=MUTED).move_to(bar)
        rows = Group()
        for k, ms in [("港", 42), ("日", 68), ("新", 75), ("美", 160)]:
            f = emoji(FLAG[k], 0.32)
            n = T({"港": "香港 01", "日": "日本 02", "新": "新加坡 01", "美": "美国 03"}[k], size=24)
            m = T(f"{ms} ms", size=22, color=GREEN)
            r = Group(f, n).arrange(RIGHT, buff=0.2)
            row = Group(r, m)
            m.move_to(r.get_center() + RIGHT * 2.6)
            rows.add(row)
        rows.arrange(DOWN, buff=0.35, aligned_edge=LEFT).next_to(bar, DOWN, buff=0.35).shift(LEFT * 0.4)
        self.say("a3_03", FadeIn(link, scale=0.6), FadeIn(Group(win, bar, wt)), at=1.0,
                 after=[link.animate.move_to(win.get_center()).scale(0.6).set_opacity(0), LaggedStart(*[FadeIn(r, shift=LEFT * 0.2) for r in rows], lag_ratio=0.2)])
        self.clear(keep_header=True)
        users = Group(*[icon("user", MUTED if i != 5 else BLUE, 0.55) for i in range(12)]).arrange_in_grid(3, 4, buff=0.35).shift(LEFT * 4.6 + UP * 0.3)
        ring = Circle(radius=0.36, color=BLUE, stroke_width=5).move_to(users[5])
        me = T("你", size=22, color=BLUE, weight=BOLD).next_to(users[5], DOWN, buff=0.02)
        nd = icon("server-2", INK, 1.2).shift(UP * 0.3)
        ndl = T("同一个节点", size=24).next_to(nd, DOWN, buff=0.15)
        yt = logo("youtube-icon", 0.8).shift(RIGHT * 4.6 + UP * 0.3)
        lines = VGroup(*[Line(u.get_right(), nd.get_left(), color="#C9D1DE", stroke_width=2) for u in users])
        a = arr(nd.get_right(), yt.get_left(), GREEN)
        see = T("网站只看到：节点 IP", size=26, color=GREEN, weight=BOLD).next_to(a, UP, buff=0.2)
        qq = T("谁是谁？", size=30, color=MUTED).next_to(yt, DOWN, buff=0.3)
        eye = Group(icon("eye", ORANGE, 0.6), T("但机场老板能看到流量信息；运营商也知道你连了哪台服务器", size=24, color=ORANGE)).arrange(RIGHT, buff=0.2).shift(DOWN * 1.9)
        self.say("a3_04", LaggedStart(*[FadeIn(u) for u in users], lag_ratio=0.05), FadeIn(me), Create(ring), Create(lines), FadeIn(nd), FadeIn(ndl), at=1.6,
                 after=[GrowArrow(a), FadeIn(see), FadeIn(yt), FadeIn(qq), FadeIn(eye)])
        self.clear()


class A4Routes(Base):
    def user(self, label, face):
        m = icon("device-desktop", INK, 0.8)
        e = emoji(face, 0.4).move_to(m.get_corner(UR) + LEFT * 0.02 + DOWN * 0.02)
        t = T(label, size=20).next_to(m, DOWN, buff=0.04)
        return Group(m, e, t)

    def construct(self):
        self.chapter_card("04", "直连 · 中转 · 专线", ORANGE)
        hdr = self.header("04", "同样是香港节点，为什么差这么多？", ORANGE)
        wall = brick_wall(4.6).shift(RIGHT * 1.6 + DOWN * 0.1)
        hk = Group(icon("server-2", INK, 1.3), emoji(FLAG["港"], 0.4)).shift(RIGHT * 5.4 + DOWN * 0.1)
        hk[1].next_to(hk[0], UR, buff=-0.12)
        hkl = T("香港落地机", size=24).next_to(hk, DOWN, buff=0.12)
        u1 = self.user("电信用户", "1f600").shift(LEFT * 5.6 + UP * 1.3)
        u2 = self.user("联通用户", "1f600").shift(LEFT * 5.6 + DOWN * 1.4)
        self.say("a4_01", FadeIn(wall), FadeIn(hk), FadeIn(hkl), FadeIn(u1), FadeIn(u2), at=1.2)
        st = pill("直连", ORANGE, size=26).next_to(hdr, DOWN, buff=0.3).align_to(hdr, LEFT)
        a1 = arr(u1[0].get_right(), hk.get_left() + UP * 0.2, RED)
        a2 = arr(u2[0].get_right(), hk.get_left() + DOWN * 0.2, GREEN)
        t1 = tag("144P 卡", RED).move_to(a1.point_from_proportion(0.3) + UP * 0.35)
        t2 = tag("4K 秒开", GREEN).move_to(a2.point_from_proportion(0.3) + DOWN * 0.35)
        angry = emoji("1f621", 0.4).move_to(u1[1])
        self.sfx("whoosh", -10)
        err = Group(xmark(s=0.6), T("IP 被封", size=24, color=RED, weight=BOLD)).arrange(RIGHT, buff=0.15).move_to(wall.get_center() + UP * 2.6)
        self.say("a4_02", FadeIn(st), GrowArrow(a1), GrowArrow(a2), FadeIn(t1), FadeIn(t2), FadeOut(u1[1]), FadeIn(angry), at=1.6,
                 after=[FadeIn(err, scale=1.5), Flash(wall.get_center(), color=RED, flash_radius=1.2)])
        self.play(FadeOut(Group(a1, a2, t1, t2, err)), run_time=0.4)
        u3 = self.user("移动用户", "1f600").shift(LEFT * 5.6 + DOWN * 0.05)
        happy = emoji("1f600", 0.4).move_to(u1[1])
        relay = Group(icon("server-2", PURPLE, 1.3), T("BGP 中转机", size=24, color=PURPLE, weight=BOLD)).arrange(DOWN, buff=0.12).shift(LEFT * 1.5 + DOWN * 0.1)
        st2 = pill("中转", PURPLE, size=26).move_to(st)
        b1 = arr(u1[0].get_right(), relay[0].get_left() + UP * 0.2, GREEN, sw=6)
        b2 = arr(u3[0].get_right(), relay[0].get_left(), GREEN, sw=6)
        b3 = arr(u2[0].get_right(), relay[0].get_left() + DOWN * 0.2, GREEN, sw=6)
        b4 = arr(relay[0].get_right(), hk.get_left(), GREEN, sw=7)
        dom = T("国内骨干网", size=22, color=GREEN).next_to(relay, UP, buff=0.25)
        self.sfx("pop")
        self.say("a4_03", Transform(st, st2), FadeIn(relay, scale=0.6), FadeIn(u3), FadeIn(dom), FadeOut(angry), FadeIn(happy), at=1.4,
                 after=[GrowArrow(b1), GrowArrow(b2), GrowArrow(b3), GrowArrow(b4)])
        warn = Group(icon("alert-triangle" if os.path.exists(os.path.join(HERE, "icons", "alert-triangle.svg")) else "bug", ORANGE, 0.5), T("公网过墙，仍可能被干扰", size=24, color=ORANGE, weight=BOLD)).arrange(RIGHT, buff=0.15).next_to(wall, UP, buff=0.1)
        self.say("a4_04", b4.animate.set_color(ORANGE), FadeIn(warn, shift=DOWN * 0.2), Wiggle(b4), at=1.2)
        st3 = pill("专线 IPLC / IEPL", BLUE, size=26).move_to(st, aligned_edge=LEFT)
        bridge = ArcBetweenPoints(relay[0].get_right() + UP * 0.2, hk.get_left() + UP * 0.2, angle=-PI / 2.2, color=BLUE, stroke_width=14)
        bl = T("专用线路 · 不走公网出口", size=24, color=BLUE, weight=BOLD).next_to(bridge, UP, buff=0.05)
        bl.set_y(max(bl.get_y(), wall.get_top()[1] + 0.3))
        bl.add_to_back(SurroundingRectangle(bl, buff=0.06, stroke_width=0).set_fill(BG, 0.95))
        gui = B("贵", size=100, color=RED).move_to(hk.get_center() + DOWN * 2.0 + LEFT * 0.3).set_z_index(30)
        gbg = Circle(radius=0.75, stroke_width=0).set_fill(WHITE, 0.9).move_to(gui).set_z_index(29)
        self.say("a4_05", Transform(st, st3), FadeOut(warn), FadeOut(b4), Create(bridge), FadeIn(bl), at=1.6,
                 after=[FadeIn(Group(gbg, gui), scale=2.5)])
        self.clear()
        r = Group(icon("server-2", PURPLE, 1.6), B("中转机", size=36, color=PURPLE)).arrange(DOWN, buff=0.2)
        l = Group(Group(icon("server-2", INK, 1.6), emoji(FLAG["美"], 0.5)), B("落地机", size=36)).arrange(DOWN, buff=0.2)
        l[0][1].next_to(l[0][0], UR, buff=-0.15)
        Group(r, l).arrange(RIGHT, buff=4).shift(UP * 1.25)
        ar = arr(r.get_right(), l.get_left(), MUTED)
        rr = tag("决定：快不快、稳不稳", PURPLE, 28).next_to(r, DOWN, buff=0.4)
        ll = tag("决定：出口国家、能否解锁", GREEN, 28).next_to(l, DOWN, buff=0.4)
        self.sfx("ding")
        svc = Group(*[logo(n, 0.6) for n in ["netflix-icon", "openai-icon", "claude-icon"]]).arrange(RIGHT, buff=0.4).next_to(ll, DOWN, buff=0.3)
        self.say("a4_06", FadeIn(r), FadeIn(l), GrowArrow(ar), FadeIn(rr), FadeIn(ll), LaggedStart(*[FadeIn(x, scale=0.6) for x in svc], lag_ratio=0.3), at=2.2)
        self.clear()


class A5Choose(Base):
    def construct(self):
        self.chapter_card("05", "怎么选机场", GREEN)
        self.header("05", "不可能三角", GREEN)
        c1 = Circle(radius=1.55, stroke_width=0).set_fill(RED, 0.35).shift(UP * 0.85)
        c2 = Circle(radius=1.55, stroke_width=0).set_fill(ORANGE, 0.35).shift(LEFT * 1.0 + DOWN * 0.75)
        c3 = Circle(radius=1.55, stroke_width=0).set_fill(BLUE, 0.35).shift(RIGHT * 1.0 + DOWN * 0.75)
        l1 = B("稳定", size=34).move_to(c1.get_center() + UP * 0.6)
        l2 = B("快", size=34).move_to(c2.get_center() + LEFT * 0.6 + DOWN * 0.3)
        l3 = B("便宜", size=34).move_to(c3.get_center() + RIGHT * 0.6 + DOWN * 0.3)
        no = Group(xmark(s=0.6)).move_to(DOWN * 0.15)
        V = Group(c1, c2, c3, l1, l2, l3, no).shift(DOWN * 0.1)
        self.say("a5_01", LaggedStart(FadeIn(c1, scale=0.5), FadeIn(c2, scale=0.5), FadeIn(c3, scale=0.5), lag_ratio=0.3), FadeIn(l1), FadeIn(l2), FadeIn(l3), at=1.6,
                 after=[FadeIn(no, scale=2)])
        self.play(V.animate.scale(0.6).to_edge(LEFT, buff=0.8), run_time=0.5)
        rules = Group()
        for s in ["只买月付，不买年付和“永久”", "先试用，再续费", "看运营了几年", "搜：机场名 + 跑路 / 晚高峰"]:
            row = Group(check(), T(s, size=30)).arrange(RIGHT, buff=0.3)
            c = card(6.6, 0.85)
            row.move_to(c).align_to(c, LEFT).shift(RIGHT * 0.3)
            rules.add(Group(c, row))
        rules.arrange(DOWN, buff=0.22).shift(RIGHT * 2.4 + UP * 0.1)
        self.say("a5_02", LaggedStart(*[FadeIn(r, shift=LEFT * 0.4) for r in rules], lag_ratio=0.6), at=4.0)
        self.clear(keep_header=True)
        br = card(8.6, 4.0).shift(UP * 0.3)
        bar = Rectangle(width=8.6, height=0.55, stroke_width=0).set_fill("#E9EDF5", 1).move_to(br.get_top() + DOWN * 0.275)
        dots = Group(*[Dot(radius=0.07, color=c) for c in [RED, ORANGE, GREEN]]).arrange(RIGHT, buff=0.12).move_to(bar).align_to(bar, LEFT).shift(RIGHT * 0.3)
        url = T("教程第 3 章 · 常见机场名字（仅供参考）", size=22, color=MUTED).move_to(bar)
        items = Group(*[Group(icon("plane-departure" if os.path.exists(os.path.join(HERE, "icons", "plane-departure.svg")) else "rocket", BLUE, 0.45), T(s, size=26)).arrange(RIGHT, buff=0.2) for s in ["机场 A · 中转 · 月付", "机场 B · 专线 · 月付", "机场 C · 直连 · 低价"]]).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(br).shift(DOWN * 0.2 + LEFT * 1.2)
        pay = pill("国内可直接打开 · 支持支付宝", GREEN, size=24).next_to(br, UP, buff=-0.1).shift(RIGHT * 2.2 + UP * 0.25)
        aff = tag("推荐 ≠ 好用（很多带返利）", ORANGE, 26).next_to(br, DOWN, buff=0.25)
        self.say("a5_03", FadeIn(Group(br, bar, dots, url)), LaggedStart(*[FadeIn(i, shift=RIGHT * 0.2) for i in items], lag_ratio=0.3), FadeIn(pay), at=2.0,
                 after=[FadeIn(aff, scale=1.1)])
        self.clear()


class A6Start(Base):
    def construct(self):
        self.chapter_card("06", "三步上手", PURPLE)
        self.header("06", "三步上手", PURPLE)
        steps = Group()
        for i, (ic, t, s) in enumerate([("download", "下载客户端", "官方 GitHub · 外区商店"), ("clipboard-check", "导入订阅", "复制 → 粘贴"), ("power", "选节点 · 开开关", "延迟低的优先")]):
            c = card(3.9, 3.3)
            n = pill(str(i + 1), PURPLE, size=26).next_to(c.get_top(), DOWN, buff=0.25)
            ico = icon(ic, PURPLE, 1.0).next_to(n, DOWN, buff=0.25)
            tt = B(t, size=30).next_to(ico, DOWN, buff=0.2)
            ss = T(s, size=22, color=MUTED).next_to(tt, DOWN, buff=0.1)
            steps.add(Group(c, n, ico, tt, ss))
        steps.arrange(RIGHT, buff=0.6).shift(UP * 0.5)
        ars = Group(*[arr(steps[i].get_right(), steps[i + 1].get_left(), MUTED, sw=5, buff=0.05) for i in range(2)])
        self.say("a6_01", FadeIn(steps[0], shift=UP * 0.3))
        apps = Group(*[Group(logo(lg, 0.55), T(s, size=28, color=INK)).arrange(RIGHT, buff=0.25) for lg, s in [("clashverge", "电脑：Clash Verge Rev"), ("flclash", "安卓：FlClash"), ("apple", "iPhone：小火箭（Shadowrocket）")]]).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        appc = card(apps.width + 0.6, apps.height + 0.5, "#F1ECFF", PURPLE).next_to(steps[0], RIGHT, buff=0.5)
        apps.move_to(appc)
        self.say("a6_02", FadeIn(appc, shift=UP * 0.2), FadeIn(apps, shift=UP * 0.2))
        sw_bg = RoundedRectangle(corner_radius=0.25, width=1.1, height=0.5, stroke_width=0).set_fill("#C9D1DE", 1).next_to(steps[2], DOWN, buff=0.3)
        knob = Circle(radius=0.2, stroke_width=0).set_fill(WHITE, 1).move_to(sw_bg.get_left() + RIGHT * 0.27)
        self.say("a6_03", FadeOut(appc), FadeOut(apps), GrowArrow(ars[0]), FadeIn(steps[1], shift=UP * 0.3), GrowArrow(ars[1]), FadeIn(steps[2], shift=UP * 0.3), FadeIn(sw_bg), FadeIn(knob), at=2.0,
                 after=[knob.animate.move_to(sw_bg.get_right() + LEFT * 0.27), sw_bg.animate.set_fill(GREEN, 1)])
        self.clear()


class A7Safe(Base):
    def construct(self):
        self.chapter_card("07", "翻出去之后：防骗", RED)
        self.header("07", "防骗", RED)
        tg = logo("telegram", 1.6)
        self.say("a7_01", FadeIn(tg, scale=0.5))
        self.play(tg.animate.scale(0.5).next_to(self.chapter, RIGHT, buff=0.4), run_time=0.4)
        cards = Group()
        for ic, t in [("message-circle-exclamation", "假客服私聊"), ("coin", "投资 / 刷单"), ("gift", "领空投"), ("download", "假中文版安装包")]:
            c = card(3.2, 2.6)
            i = icon(ic, RED, 0.9).move_to(c.get_center() + UP * 0.35)
            tt = B(t, size=26).next_to(i, DOWN, buff=0.25)
            st = pill("骗局", RED, size=20).move_to(c.get_corner(UR) + LEFT * 0.5 + DOWN * 0.3).rotate(-0.25)
            cards.add(Group(c, i, tt, st))
        cards.arrange(RIGHT, buff=0.35).scale_to_fit_width(min(cards.width, 12.6)).move_to(UP * 0.4)
        self.sfx("thud", -10)
        self.say("a7_02", LaggedStart(*[FadeIn(c, scale=1.15) for c in cards], lag_ratio=0.35), at=3.0)
        self.play(FadeOut(cards), run_time=0.4)
        five = Group(*[Group(card(2.2, 1.3, "#FFF1F0", RED), B(s, size=30)) for s in ["钱", "验证码", "助记词", "订阅链接", "账号密码"]])
        for f in five:
            f[1].move_to(f[0])
        five.arrange(RIGHT, buff=0.25).shift(UP * 0.5)
        slash = Group(*[Line(f.get_corner(DL) + UR * 0.15, f.get_corner(UR) + DL * 0.15, color=RED, stroke_width=6) for f in five])
        no = B("陌生人一律不给", size=48, color=RED).next_to(five, DOWN, buff=0.6)
        self.sfx("ding")
        self.say("a7_03", LaggedStart(*[FadeIn(f, shift=UP * 0.2) for f in five], lag_ratio=0.2), at=2.2,
                 after=[LaggedStart(*[Create(s) for s in slash], lag_ratio=0.15), FadeIn(no, scale=1.2)])
        self.clear()


class A9Learn(Base):
    def construct(self):
        self.chapter_card("08", "新手学习路线", BLUE)
        self.header("08", "新手学习路线", BLUE)
        path = Group()
        for i, (t, s, col) in enumerate([("看懂原理", "本系列 + 图文教程", BLUE), ("翻出去一次", "月付机场 + 客户端", GREEN), ("系统学习", "油管博主", ORANGE)]):
            c = Circle(radius=0.45, stroke_width=0).set_fill(col, 1)
            n = B(str(i + 1), size=36, color=WHITE).move_to(c)
            tt = B(t, size=30).next_to(c, DOWN, buff=0.2)
            ss = T(s, size=22, color=MUTED).next_to(tt, DOWN, buff=0.08)
            path.add(Group(c, n, tt, ss))
        path.arrange(RIGHT, buff=2.6).shift(UP * 2.05)
        lines = VGroup(*[DashedLine(path[i][0].get_right(), path[i + 1][0].get_left(), color=MUTED, stroke_width=4) for i in range(2)])
        self.say("a9_01", FadeIn(path[0], scale=0.6), Create(lines[0]), FadeIn(path[1], scale=0.6), at=2.0)
        rows = Group()
        for name, what, col in [("不良林", "机场科普 · 代理模式 · DNS 系列", RED), ("InfiCheesy", "零基础自建节点", BLUE), ("科技lion", "服务器维护与安全", GREEN), ("會功夫的韭菜", "电报骗局揭秘", ORANGE)]:
            yt = logo("youtube-icon", 0.36)
            n = B(name, size=28, color=col)
            w = T(what, size=24, color=MUTED)
            rows.add(Group(yt, n, w).arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, buff=0.16, aligned_edge=LEFT).move_to(LEFT * 1.6 + DOWN * 0.8)
        bg = card(rows.width + 0.8, rows.height + 0.5).move_to(rows)
        self.say("a9_02", Create(lines[1]), FadeIn(path[2], scale=0.6), FadeIn(bg), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in rows], lag_ratio=0.5), at=4.0)
        tag9 = tag("链接在教程第 9 章", BLUE, 28).next_to(bg, RIGHT, buff=0.3)
        self.sfx("ding")
        self.say("a9_03", FadeIn(tag9, scale=1.2))
        self.clear()


class A8End(Base):
    def construct(self):
        gh = logo("github-icon", 1.3).shift(UP * 2.3)
        t = B("完整图文教程", size=50).next_to(gh, DOWN, buff=0.3)
        url = pill("github.com/Human1-12/kexue-shangwang-rumen", INK, size=30).next_to(t, DOWN, buff=0.35)
        self.say("a8_01", FadeIn(gh, scale=0.5), FadeIn(t), FadeIn(url, shift=UP * 0.2), at=1.6)
        yt = Group(logo("youtube-icon", 0.42), T("进阶：油管 @bulianglin（不良林）", size=30)).arrange(RIGHT, buff=0.25).next_to(url, DOWN, buff=0.5)
        law = T("请遵守当地法律 · 注意安全", size=26, color=ORANGE).next_to(yt, DOWN, buff=0.35)
        self.say("a8_02", FadeIn(yt), FadeIn(law))
        self.wait(1.2)
