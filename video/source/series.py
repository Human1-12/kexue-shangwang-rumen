from ep1 import *

SH = os.path.join(HERE, "shots")
EPS = [
    ("网络基础：IP 是什么", "house"),
    ("墙和代理：为什么打不开", "brick"),
    ("机场、订阅和线路", "f_1f6eb"),
    ("怎么选机场 · 三步上手", "coin"),
    ("电脑：Clash Verge Rev", "L:clashverge"),
    ("电脑：v2rayN", "L:v2rayn"),
    ("手机：FlClash 和小火箭", "L:flclash"),
    ("防骗和学习路线", "lightbulb"),
]
EPC = [BLUE, RED, GREEN, ORANGE, PURPLE, BLUE, GREEN, RED]


def pic(name, h):
    return ImageMobject(os.path.join(SH, name)).set_height(h)


def ep_icon(spec, h):
    return logo(spec[2:], h) if spec.startswith("L:") else img(spec, h)


def framed(im, pad=0.08):
    c = card(im.width + pad * 2, im.height + pad * 2, WHITE, "#D5DCE8", r=0.18).move_to(im)
    return Group(c, im)


def px(im, W, H, x, y):
    return im.get_corner(UL) + RIGHT * (x / W * im.width) + DOWN * (y / H * im.height)


def hl(im, W, H, box, color=RED, sw=6):
    a = px(im, W, H, box[0], box[1])
    b = px(im, W, H, box[2], box[3])
    r = RoundedRectangle(corner_radius=0.08, width=abs(b[0] - a[0]) + 0.08, height=abs(a[1] - b[1]) + 0.08, stroke_color=color, stroke_width=sw)
    return r.move_to((a + b) / 2).set_z_index(10)


def tap(p, color=RED):
    dot = Circle(radius=0.16, stroke_width=0).set_fill(color, 0.55).move_to(p).set_z_index(11)
    ring = Circle(radius=0.16, stroke_color=color, stroke_width=4).move_to(p).set_z_index(11)
    return dot, ring


def tap_anims(p, color=RED):
    dot, ring = tap(p, color)
    return [FadeIn(dot, scale=0.4), ring.animate.scale(2.6).set_stroke(opacity=0)], VGroup(dot, ring)


def step_badge(n, color=PURPLE):
    c = Circle(radius=0.3, stroke_width=0).set_fill(color, 1)
    t = B(str(n), size=30, color=WHITE).move_to(c)
    return VGroup(c, t)


def side_note(lines, color=PURPLE, w=5.6, size=28):
    txt = VGroup(*[T(s, size=size, color=INK) for s in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
    if txt.width > w - 0.9:
        txt.scale((w - 0.9) / txt.width)
    c = card(w, txt.height + 0.7)
    bar = RoundedRectangle(corner_radius=0.05, width=0.12, height=txt.height + 0.3, stroke_width=0).set_fill(color, 1)
    bar.move_to(c[1].get_left() + RIGHT * 0.3)
    txt.next_to(bar, RIGHT, buff=0.3)
    return VGroup(c, bar, txt)


def toggle(on=False, color=GREEN, s=1.0):
    bg = RoundedRectangle(corner_radius=0.25 * s, width=1.1 * s, height=0.5 * s, stroke_width=0).set_fill(color if on else "#C9D1DE", 1)
    k = Circle(radius=0.2 * s, stroke_width=0).set_fill(WHITE, 1).move_to(bg.get_right() + LEFT * 0.27 * s if on else bg.get_left() + RIGHT * 0.27 * s)
    return VGroup(bg, k)


def flip_on(tg, color=GREEN):
    return [tg[1].animate.move_to(tg[0].get_right() + LEFT * (tg[0].height * 0.54)), tg[0].animate.set_fill(color, 1)]


def zoom(src, box, w, name):
    from PIL import Image
    out = os.path.join(SH, "zoom_" + name + ".png")
    Image.open(os.path.join(SH, src)).crop(box).save(out)
    im = ImageMobject(out).set_width(w)
    return framed(im, 0.06)


def demo_tag():
    return tag("示意图 · 以实际界面为准", MUTED, size=20)


class SeriesOpen(Base):
    def construct(self):
        names = ["youtube-icon", "google-icon", "openai-icon", "claude-icon", "telegram", "github-icon", "netflix-icon", "chrome"]
        ring = Group(*[logo(n, 0.95) for n in names])
        for i, m in enumerate(ring):
            ang = PI / 2 + i * TAU / len(names)
            m.move_to(np.array([np.cos(ang) * 5.2, np.sin(ang) * 2.9, 0]))
        title = B("科学上网入门", size=96).shift(UP * 0.35)
        sub = T("看懂篇 + 动手篇 · 从零到会用", size=40, color=MUTED).next_to(title, DOWN, buff=0.3)
        self.sfx("whoosh", -8)
        self.play(LaggedStart(*[FadeIn(m, scale=0.3) for m in ring], lag_ratio=0.08), FadeIn(title, scale=1.15), run_time=1.3)
        self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.5)
        self.wait(0.5)
        self.play(FadeOut(ring, scale=1.3), FadeOut(sub), title.animate.scale(0.5).to_edge(UP, buff=0.4), run_time=0.6)

        cap = T("跟着做完，你也能用上这些", size=34, color=INK).next_to(title, DOWN, buff=0.2)
        a = framed(pic("cv_light.png", 4.8)).shift(LEFT * 4.75 + DOWN * 0.7)
        b = framed(pic("fl_desktop.png", 3.4)).shift(RIGHT * 0.05 + DOWN * 0.7)
        c = framed(pic("sr/shot1.png", 5.0)).shift(RIGHT * 5.1 + DOWN * 0.7)
        self.sfx("pop", -8)
        self.play(FadeIn(cap), FadeIn(a, shift=UP * 0.6), run_time=0.6)
        self.play(FadeIn(b, shift=UP * 0.6), run_time=0.5)
        self.play(FadeIn(c, shift=UP * 0.6), run_time=0.5)
        self.wait(0.9)
        self.play(FadeOut(Group(a, b, c, cap)), run_time=0.4)

        cards = Group()
        for i, ((t, ic), col) in enumerate(zip(EPS, EPC)):
            cd = card(3.15, 2.3)
            n = pill(("看懂篇 " if i < 4 else "动手篇 ") + str(i % 4 + 1), BLUE if i < 4 else PURPLE, size=20).next_to(cd[1].get_top(), DOWN, buff=0.18)
            ico = ep_icon(ic, 0.85).next_to(n, DOWN, buff=0.15)
            tt = T(t, size=19, color=INK, weight=BOLD).next_to(ico, DOWN, buff=0.15)
            if tt.width > 2.9:
                tt.set_width(2.9)
            cards.add(Group(cd, n, ico, tt))
        cards.arrange_in_grid(2, 4, buff=(0.3, 0.35)).shift(DOWN * 0.55)
        self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.3) for x in cards], lag_ratio=0.08), run_time=1.2)
        self.wait(0.4)
        box = SurroundingRectangle(Group(*cards[:4]), color=BLUE, stroke_width=7, buff=0.1, corner_radius=0.3)
        self.sfx("ding", -8)
        self.play(Create(box), run_time=0.6)
        self.wait(0.4)
        self.play(FadeOut(Group(cards, box, title)), run_time=0.4)


def make_open(n):
    class EpOpen(Base):
        def construct(self):
            col = EPC[n - 1]
            bg = Rectangle(width=16, height=9.2, stroke_width=0).set_fill(col, 1)
            num = B(f"第 {n} 集", size=54, color=WHITE).set_opacity(0.85).shift(UP * 1.5)
            ttl = B(EPS[n - 1][0], size=70, color=WHITE).shift(UP * 0.3)
            if ttl.width > 13:
                ttl.set_width(13)
            dots = VGroup(*[Circle(radius=0.13, stroke_color=WHITE, stroke_width=3).set_fill(WHITE, 1 if i < n else 0.15) for i in range(8)]).arrange(RIGHT, buff=0.35).shift(DOWN * 1.1)
            prev = T(f"上一集：{EPS[n - 2][0]}", size=28, color=WHITE).set_opacity(0.8).shift(DOWN * 1.9) if n > 1 else T("系列共 8 集，按顺序看", size=28, color=WHITE).set_opacity(0.8).shift(DOWN * 1.9)
            self.sfx("whoosh", -8)
            self.play(FadeIn(bg, shift=LEFT * 2), run_time=0.35)
            self.play(FadeIn(num, shift=DOWN * 0.2), Write(ttl), LaggedStart(*[FadeIn(d, scale=0.3) for d in dots], lag_ratio=0.06), FadeIn(prev), run_time=0.9)
            self.wait(1.3)
            self.play(FadeOut(VGroup(bg, num, ttl, dots, prev), shift=LEFT * 2), run_time=0.35)
    EpOpen.__name__ = f"Ep{n}Open"
    return EpOpen


def make_next(n):
    class EpNext(Base):
        def construct(self):
            col = EPC[n]
            c = card(9.4, 3.0)
            lab = pill("下一集", col, size=30).next_to(c[1].get_top(), DOWN, buff=0.35)
            ico = ep_icon(EPS[n][1], 1.1)
            tt = B(f"第 {n + 1} 集：{EPS[n][0]}", size=40)
            row = Group(ico, tt).arrange(RIGHT, buff=0.35).next_to(lab, DOWN, buff=0.35)
            g = Group(c, lab, row).shift(UP * 0.3)
            self.sfx("pop", -8)
            self.play(FadeIn(g, shift=UP * 0.4), run_time=0.5)
            self.wait(1.8)
            self.play(FadeOut(g), run_time=0.4)
    EpNext.__name__ = f"Ep{n}Next"
    return EpNext


SECS = {"A": [0, 1, 2, 3], "B": [4, 5, 6, 7]}


def make_sec(part, k):
    class Sec(Base):
        def construct(self):
            i = SECS[part][k]
            col = EPC[i]
            bg = Rectangle(width=16, height=9.2, stroke_width=0).set_fill(col, 1)
            num = B(f"第 {k + 1} 节", size=46, color=WHITE).set_opacity(0.85).shift(UP * 0.9)
            ttl = B(EPS[i][0], size=68, color=WHITE).shift(DOWN * 0.2)
            if ttl.width > 13:
                ttl.set_width(13)
            self.sfx("whoosh", -10)
            self.play(FadeIn(bg, shift=LEFT * 2), FadeIn(num), FadeIn(ttl, shift=LEFT * 0.5), run_time=0.35)
            self.wait(0.8)
            self.play(FadeOut(VGroup(bg, num, ttl), shift=LEFT * 2), run_time=0.3)
    Sec.__name__ = f"Sec{part}{k + 1}"
    return Sec


for _p in "AB":
    for _k in range(4):
        _c = make_sec(_p, _k)
        _c.__module__ = __name__
        globals()[_c.__name__] = _c


class PartB(Base):
    def construct(self):
        t = B("动手篇", size=96, color=PURPLE).shift(UP * 0.6)
        s2 = T("电脑、手机一步步装好", size=44, color=MUTED).next_to(t, DOWN, buff=0.3)
        logos_ = Group(logo("clashverge", 0.9), logo("v2rayn", 0.9), logo("flclash", 0.9), logo("shadowrocket", 0.9)).arrange(RIGHT, buff=0.6).next_to(s2, DOWN, buff=0.6)
        self.sfx("whoosh", -8)
        self.play(FadeIn(t, scale=1.15), FadeIn(s2, shift=UP * 0.2), LaggedStart(*[FadeIn(x, scale=0.4) for x in logos_], lag_ratio=0.12), run_time=1.0)
        self.wait(1.2)
        self.play(FadeOut(Group(t, s2, logos_)), run_time=0.4)


class NextPartB(Base):
    def construct(self):
        c = card(9.4, 3.0)
        lab = pill("下一个视频", PURPLE, size=30).next_to(c[1].get_top(), DOWN, buff=0.35)
        tt = B("动手篇：电脑手机一步步装好", size=40)
        row = Group(logo("clashverge", 1.0), tt).arrange(RIGHT, buff=0.35).next_to(lab, DOWN, buff=0.35)
        g = Group(c, lab, row).shift(UP * 0.3)
        self.sfx("pop", -8)
        self.play(FadeIn(g, shift=UP * 0.4), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(g), run_time=0.4)


CVW, CVH = 1862, 1200


class C5Clash(Base):
    def construct(self):
        lg = logo("clashverge", 2.0).shift(LEFT * 3.4 + UP * 0.3)
        nm = B("Clash Verge Rev", size=54).next_to(lg, RIGHT, buff=0.5).shift(UP * 0.35)
        chips = VGroup(pill("开源免费", GREEN, 24), pill("Windows", BLUE, 24), pill("苹果电脑", INK, 24)).arrange(RIGHT, buff=0.25).next_to(nm, DOWN, buff=0.3, aligned_edge=LEFT)
        self.say("c5_01", FadeIn(lg, scale=0.6), Write(nm), at=1.2, after=[LaggedStart(*[FadeIn(c, scale=0.7) for c in chips], lag_ratio=0.2)])
        self.clear()

        gh = Group(logo("github-icon", 0.7), B("GitHub 官方发布页 · Releases", size=32)).arrange(RIGHT, buff=0.3).to_edge(UP, buff=0.5)
        rows = []
        for fn, who, col in [("Clash.Verge_2.5.10_x64-setup.exe", "Windows 电脑", BLUE),
                             ("Clash.Verge_2.5.10_aarch64.dmg", "苹果 M 芯片", INK),
                             ("Clash.Verge_2.5.10_x64.dmg", "苹果 Intel 芯片", MUTED)]:
            f = mono(fn, 28, INK)
            w = pill(who, col, 22)
            rows.append(VGroup(f, w))
        lst = card(11.6, 3.6).shift(UP * 0.6)
        for i, r in enumerate(rows):
            r[0].move_to(lst[1].get_left() + RIGHT * 0.45 + UP * (1.05 - i * 1.05), aligned_edge=LEFT)
            r[1].move_to(lst[1].get_right() + LEFT * 1.4 + UP * (1.05 - i * 1.05))
        dl = img("download", 0.6).next_to(rows[0][0], LEFT, buff=0.15)
        ver = T("版本号会更新，以发布页为准", size=22, color=MUTED).next_to(lst, DOWN, buff=0.15).align_to(lst, RIGHT)
        bad = Group(xmark(RED, 0.55), B("“中文版”“破解版”不要下", size=30, color=RED)).arrange(RIGHT, buff=0.25).next_to(ver, LEFT, buff=0.6)
        self.say("c5_02", FadeIn(gh, shift=DOWN * 0.2), FadeIn(lst), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in rows], lag_ratio=0.3), FadeIn(dl), FadeIn(ver), at=2.6, after_at=dur("c5_02") * 0.72, after=[FadeIn(bad, scale=0.8)])
        self.clear()

        sc = pic("cv_top.png", 5.4)
        sc.move_to(RIGHT * 2.75 + UP * 0.45)
        fr = framed(sc)
        LX = -4.45

        def note(n, lines):
            nt = side_note(lines, PURPLE, w=4.6, size=26)
            bd = step_badge(n)
            g = VGroup(bd, nt).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
            return g.to_edge(UP, buff=0.55).set_x(LX)

        def inset(box, name, note_g, w=4.4):
            z = zoom("cv_top.png", box, w, name)
            lab = T("放大看", size=20, color=MUTED)
            g = Group(lab, z).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
            return g.move_to([LX, 0, 0]).next_to(note_g, DOWN, buff=0.3).align_to(note_g, LEFT)

        n1 = note(2, ["左边点「订阅」", "粘贴订阅链接，点「导入」", "卡片没选中就点一下"])
        z1 = inset((0, 390, 420, 515), "sub", n1, 3.0)
        h1 = hl(sc, CVW, CVH, (22, 406, 377, 499))
        ta, tg = tap_anims(px(sc, CVW, CVH, 200, 452))
        box = card(4.8, 1.0, WHITE, PURPLE).move_to(sc.get_center() + UP * 0.9 + RIGHT * 0.6)
        inp = T("https://机场订阅链接……", size=22, color=MUTED).move_to(box).shift(LEFT * 0.6)
        btn = pill("导入", PURPLE, 22).move_to(box[1].get_right() + LEFT * 0.6)
        dmo = demo_tag().next_to(box, DOWN, buff=0.1)
        D3 = dur("c5_03")
        self.say("c5_03", FadeIn(fr, shift=LEFT * 0.5), FadeIn(n1, shift=RIGHT * 0.3), at=1.2,
                 seq=[(D3 * 0.42, [Create(h1), *ta, FadeIn(z1, shift=UP * 0.2)]),
                      (D3 * 0.62, [FadeIn(box, scale=0.8), FadeIn(inp), FadeIn(btn), FadeIn(dmo)])])
        self.play(FadeOut(Group(box, inp, btn, dmo, h1, tg, n1, z1)), run_time=0.4)

        n2 = note(3, ["点「代理」", "右上角选「规则」", "测速，选延迟低的节点"])
        z2 = inset((1330, 40, 1850, 170), "mode", n2)
        h2 = hl(sc, CVW, CVH, (22, 293, 377, 388))
        h3 = hl(sc, CVW, CVH, (1554, 75, 1643, 135), ORANGE)
        h4 = hl(sc, CVW, CVH, (417, 625, 1831, 754), GREEN)
        ta2, tg2 = tap_anims(px(sc, CVW, CVH, 1120, 690), GREEN)
        D4 = dur("c5_04")
        self.say("c5_04", FadeIn(n2, shift=RIGHT * 0.3), Create(h2), at=1.0,
                 seq=[(D4 * 0.32, [Create(h3), FadeIn(z2, shift=UP * 0.2)]), (D4 * 0.62, [Create(h4), *ta2])])
        self.play(FadeOut(Group(h2, h3, h4, tg2, n2, z2)), run_time=0.4)

        n3 = note(4, ["「设置」→ 打开「系统代理」", "油管能放视频 = 成功", "个别软件：试「虚拟网卡模式」", "不用时把开关关掉"])
        h5 = hl(sc, CVW, CVH, (22, 966, 377, 1060))
        sp = card(4.6, 1.0).move_to(sc.get_center() + DOWN * 0.2 + RIGHT * 0.6)
        spt = B("系统代理", size=30).move_to(sp[1].get_left() + RIGHT * 1.2)
        tgl = toggle(False).move_to(sp[1].get_right() + LEFT * 0.9)
        sp2 = card(4.6, 1.0).next_to(sp, DOWN, buff=0.15)
        spt2 = B("虚拟网卡模式", size=28, color=MUTED).move_to(sp2[1].get_left() + RIGHT * 1.5)
        tgl2 = toggle(False).move_to(sp2[1].get_right() + LEFT * 0.9)
        yt = Group(logo("youtube-icon", 0.8), check(GREEN, 0.6)).arrange(RIGHT, buff=0.2).next_to(sp, UP, buff=0.25)
        dmo2 = demo_tag().next_to(sp2, DOWN, buff=0.1)
        D5 = dur("c5_05")
        self.say("c5_05", FadeIn(n3, shift=RIGHT * 0.3), Create(h5), FadeIn(sp, scale=0.8), FadeIn(spt), FadeIn(tgl), FadeIn(dmo2), at=1.4,
                 seq=[(D5 * 0.18, flip_on(tgl)), (D5 * 0.32, [FadeIn(yt, scale=0.6)]),
                      (D5 * 0.55, [FadeIn(sp2), FadeIn(spt2), FadeIn(tgl2)])])
        self.clear()


def win_v2(w=8.2, h=5.6):
    body = card(w, h)
    bar = RoundedRectangle(corner_radius=0.18, width=w, height=0.6, stroke_width=0).set_fill("#2B5D8C", 1).align_to(body[1], UP)
    lg = logo("v2rayn", 0.42).move_to(bar.get_left() + RIGHT * 0.4)
    tt = T("v2rayN", size=22, color=WHITE, weight=BOLD).next_to(lg, RIGHT, buff=0.15)
    menus = VGroup(*[T(s, size=22, color=INK) for s in ["配置项", "订阅分组", "设置"]]).arrange(RIGHT, buff=0.55)
    menus.next_to(bar, DOWN, buff=0.18).align_to(bar, LEFT).shift(RIGHT * 0.35)
    hdr = VGroup(T("别名", size=20, color=MUTED), T("地址", size=20, color=MUTED), T("延迟 (ms)", size=20, color=MUTED))
    top = menus.get_bottom()[1] - 0.45
    xl = body[1].get_left()[0]
    for m, x in zip(hdr, (0.5, 3.1, 6.0)):
        m.move_to([xl + x, top, 0], aligned_edge=LEFT)
    rows = VGroup()
    for i, (nm, lat) in enumerate([("香港 01", "86"), ("日本 02", "112"), ("新加坡 03", "135"), ("美国 04", "208")]):
        y = top - 0.6 - i * 0.55
        r = VGroup(T(nm, size=22, color=INK).move_to([xl + 0.5, y, 0], aligned_edge=LEFT),
                   RoundedRectangle(corner_radius=0.05, width=2.2, height=0.14, stroke_width=0).set_fill("#D5DCE8", 1).move_to([xl + 3.1, y, 0], aligned_edge=LEFT),
                   T(lat, size=22, color=GREEN if int(lat) < 120 else ORANGE).move_to([xl + 6.0, y, 0], aligned_edge=LEFT))
        r.lat = r[2]
        r[2].set_opacity(0)
        rows.add(r)
    status = RoundedRectangle(corner_radius=0.0, width=w - 0.1, height=0.62, stroke_width=0).set_fill("#EEF2F8", 1).align_to(body[1], DOWN).shift(UP * 0.05)
    g = Group(body, bar, lg, tt, menus, hdr, rows, status)
    g.menus, g.rows, g.status = menus, rows, status
    return g


class C6V2rayN(Base):
    def construct(self):
        lg = logo("v2rayn", 2.0).shift(LEFT * 3.2 + UP * 0.3)
        nm = B("v2rayN", size=60).next_to(lg, RIGHT, buff=0.5).shift(UP * 0.35)
        chips = VGroup(pill("功能多", BLUE, 24), pill("更新快", GREEN, 24), pill("Windows · 苹果 · Linux", INK, 24)).arrange(RIGHT, buff=0.25).next_to(nm, DOWN, buff=0.3, aligned_edge=LEFT)
        self.say("c6_01", FadeIn(lg, scale=0.6), Write(nm), at=1.2, after=[LaggedStart(*[FadeIn(c, scale=0.7) for c in chips], lag_ratio=0.2)])
        self.clear()

        gh = Group(logo("github-icon", 0.7), B("GitHub 官方发布页 · Releases", size=32)).arrange(RIGHT, buff=0.3).to_edge(UP, buff=0.5)
        zipc = card(8.4, 1.3, "#EEF5FF", BLUE).shift(UP * 1.2)
        zt = mono("v2rayN-windows-64.zip", 36, BLUE).move_to(zipc)
        flow = Group(
            Group(img("download", 1.0), T("下载 zip", size=26)).arrange(DOWN, buff=0.15),
            Group(img("puzzle", 1.0), T("解压到固定文件夹", size=26)).arrange(DOWN, buff=0.15),
            Group(logo("v2rayn", 1.0), T("双击 v2rayN", size=26)).arrange(DOWN, buff=0.15),
        ).arrange(RIGHT, buff=1.6).shift(DOWN * 1.25)
        fa = [arr(flow[i].get_right(), flow[i + 1].get_left(), MUTED, sw=5) for i in range(2)]
        port = tag("免安装 · 便携版", GREEN, 24).next_to(zipc, DOWN, buff=0.2)
        self.say("c6_02", FadeIn(gh, shift=DOWN * 0.2), FadeIn(zipc), FadeIn(zt), FadeIn(port), at=1.6,
                 after=[FadeIn(flow[0]), GrowArrow(fa[0]), FadeIn(flow[1]), GrowArrow(fa[1]), FadeIn(flow[2])], after_at=dur("c6_02") * 0.45)
        self.clear()

        wv = win_v2().shift(RIGHT * 2.75 + UP * 0.35)
        dmo = demo_tag().next_to(wv, UP, buff=0.08).align_to(wv, RIGHT)
        sub = wv.menus[1]
        hs = SurroundingRectangle(sub, color=RED, stroke_width=5, buff=0.08)
        dd = VGroup(*[T(s, size=22, color=INK) for s in ["订阅分组设置", "更新全部订阅 (不通过代理)", "更新全部订阅 (通过代理)"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        ddc = card(dd.width + 0.5, dd.height + 0.45).set_z_index(5)
        dd.move_to(ddc).set_z_index(6)
        Group(ddc, dd).next_to(sub, DOWN, buff=0.1, aligned_edge=LEFT)
        hd1 = SurroundingRectangle(dd[0], color=RED, stroke_width=4, buff=0.06).set_z_index(7)
        dlg = card(6.6, 2.9, WHITE, BLUE).move_to(wv).shift(DOWN * 0.3).set_z_index(8)
        dt = B("添加订阅", size=26).next_to(dlg[1].get_top(), DOWN, buff=0.25).set_z_index(9)
        f1 = VGroup(T("别名", size=22, color=MUTED), card(3.4, 0.5, WHITE, "#C9D1DE", r=0.08), T("我的机场", size=22)).set_z_index(9)
        f2 = VGroup(T("可选地址 (Url)", size=22, color=MUTED), card(3.4, 0.5, WHITE, "#C9D1DE", r=0.08), T("https://订阅链接……", size=20, color=MUTED)).set_z_index(9)
        for k, f in enumerate((f1, f2)):
            f[1].move_to(dlg[1].get_center() + RIGHT * 1.2 + UP * (0.35 - k * 0.75))
            f[0].next_to(f[1], LEFT, buff=0.2)
            f[2].move_to(f[1]).align_to(f[1][1], LEFT).shift(RIGHT * 0.15)
        ok = pill("确定", BLUE, 22).move_to(dlg[1].get_bottom() + UP * 0.45 + RIGHT * 2.4).set_z_index(9)
        n1 = side_note(["「订阅分组」", "→「订阅分组设置」", "→「添加」，粘贴订阅链接"], BLUE, w=5.0, size=26).move_to(LEFT * 4.25 + UP * 0.6)
        D3 = dur("c6_03")
        self.say("c6_03", FadeIn(wv, shift=LEFT * 0.4), FadeIn(dmo), FadeIn(n1, shift=RIGHT * 0.3), Create(hs), at=1.4,
                 seq=[(D3 * 0.2, [FadeIn(ddc), FadeIn(dd), Create(hd1)]),
                      (D3 * 0.5, [FadeOut(Group(ddc, dd, hd1)), FadeIn(dlg, scale=0.9), FadeIn(dt), FadeIn(f1), FadeIn(f2), FadeIn(ok)])])
        self.play(FadeOut(Group(dlg, dt, f1, f2, ok, n1)), run_time=0.4)

        n2 = side_note(["「更新全部订阅 (不通过代理)」", "全选 → 右键「测试真连接延迟」", "选延迟低的，按回车设为活动"], BLUE, w=5.0, size=24).move_to(LEFT * 4.25 + UP * 0.6)
        Group(ddc, dd).next_to(sub, DOWN, buff=0.1, aligned_edge=LEFT)
        hd2 = SurroundingRectangle(dd[1], color=RED, stroke_width=4, buff=0.06).set_z_index(7)
        self.say("c6_04", FadeIn(n2, shift=RIGHT * 0.3), FadeIn(ddc), FadeIn(dd), Create(hd2), at=1.2,
                 after=[FadeOut(Group(ddc, dd, hd2, hs)), LaggedStart(*[r.lat.animate.set_opacity(1) for r in wv.rows], lag_ratio=0.2)], after_at=dur("c6_04") * 0.35)
        ctx = VGroup(*[T(x, size=20, color=INK) for x in ["测试真连接延迟 (多选)", "设为活动 (Enter)"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        ctc = card(ctx.width + 0.45, ctx.height + 0.4).set_z_index(5)
        ctx.move_to(ctc).set_z_index(6)
        ctg = Group(ctc, ctx).move_to(wv.rows[1].get_center() + RIGHT * 1.6 + DOWN * 0.2)
        self.play(FadeIn(ctg, scale=0.9), run_time=0.3)
        self.wait(0.5)
        self.play(FadeOut(ctg), run_time=0.3)
        sel = SurroundingRectangle(wv.rows[0], color=GREEN, stroke_width=5, buff=0.1)
        self.play(Create(sel), wv.rows[0].animate.set_color(GREEN), run_time=0.5)
        self.wait(0.3)
        self.play(FadeOut(n2), run_time=0.3)

        st = wv.status
        s1 = VGroup(T("系统代理", size=20, color=MUTED), tag("自动配置系统代理", BLUE, 20)).arrange(RIGHT, buff=0.15)
        s2 = VGroup(T("路由", size=20, color=MUTED), tag("绕过大陆", GREEN, 20)).arrange(RIGHT, buff=0.15)
        VGroup(s1, s2).arrange(RIGHT, buff=0.6).move_to(st)
        n3 = side_note(["窗口最下面：", "系统代理 → 自动配置系统代理", "路由 → 绕过大陆"], BLUE, w=5.0, size=24).move_to(LEFT * 4.25 + UP * 0.6)
        hb = SurroundingRectangle(VGroup(s1, s2), color=RED, stroke_width=5, buff=0.08)
        cn = Group(T("国内网站 → 直连", size=26, color=GREEN, weight=BOLD), T("国外网站 → 代理", size=26, color=BLUE, weight=BOLD)).arrange(DOWN, buff=0.15, aligned_edge=LEFT).next_to(n3, DOWN, buff=0.35)
        self.say("c6_05", FadeIn(n3, shift=RIGHT * 0.3), FadeIn(s1), FadeIn(s2), Create(hb), at=1.6, after=[FadeIn(cn, shift=UP * 0.2)], after_at=dur("c6_05") * 0.55)
        self.clear()


FPW, FPH = 526, 1080
SRW, SRH = 1242, 2688


class C7Mobile(Base):
    def construct(self):
        fl = logo("flclash", 1.7).shift(LEFT * 4.6 + UP * 2.0)
        an = logo("android-icon", 0.9).next_to(fl, RIGHT, buff=0.35)
        nm = B("安卓：FlClash", size=48).next_to(an, RIGHT, buff=0.4)
        fc = card(9.6, 1.2, "#ECFBF3", GREEN).shift(UP * 0.1 + RIGHT * 0.5)
        ft = mono("FlClash-0.9.5-android-arm64.apk", 32, GREEN).move_to(fc)
        most = pill("大多数手机选这个", GREEN, 24).next_to(fc, DOWN, buff=0.25)
        ver = T("版本号以 GitHub 发布页为准", size=22, color=MUTED).next_to(most, DOWN, buff=0.15)
        self.say("c7_01", FadeIn(fl, scale=0.6), FadeIn(an), Write(nm), at=1.4, after=[FadeIn(fc), FadeIn(ft), FadeIn(most, scale=0.8), FadeIn(ver)], after_at=dur("c7_01") * 0.5)
        self.clear()

        ph = pic("fl_phone.png", 5.9).move_to(RIGHT * 3.0 + UP * 0.55)
        n1 = side_note(["「配置 Profiles」→ 右下角 ＋ → URL", "粘贴 Clash 订阅链接，确定", "「代理 Proxies」页选节点", "「仪表盘 Dashboard」点启动", "允许创建 VPN 连接"], GREEN, w=6.2, size=28).move_to(LEFT * 3.4 + UP * 0.5)
        hp = hl(ph, FPW, FPH, (272, 960, 352, 1027))
        hx = hl(ph, FPW, FPH, (166, 960, 254, 1027), ORANGE)
        hs = hl(ph, FPW, FPH, (352, 235, 459, 342), GREEN)
        hv = hl(ph, FPW, FPH, (387, 886, 462, 939), GREEN)
        ta, tg = tap_anims(px(ph, FPW, FPH, 312, 993))
        self.say("c7_02", FadeIn(ph, shift=LEFT * 0.4), FadeIn(n1, shift=RIGHT * 0.3), Create(hp), *ta, at=1.4,
                 after=[FadeOut(tg), Create(hx), Create(hs), Create(hv)], after_at=dur("c7_02") * 0.55)
        self.clear()

        sr = logo("shadowrocket", 1.8).shift(LEFT * 4.6 + UP * 1.3)
        nm2 = Group(B("苹果手机：小火箭", size=48), T("Shadowrocket", size=30, color=MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).next_to(sr, RIGHT, buff=0.45)
        cn = Group(xmark(RED, 0.5), T("中国区 App Store 搜不到", size=30)).arrange(RIGHT, buff=0.25)
        us = Group(check(GREEN, 0.5), T("外区 Apple ID（如美区）登录 App Store", size=30)).arrange(RIGHT, buff=0.25)
        pay = Group(logo("apple", 0.5), T("付费下载，价格以商店页面为准", size=30)).arrange(RIGHT, buff=0.25)
        lst = Group(cn, us, pay).arrange(DOWN, aligned_edge=LEFT, buff=0.35).shift(DOWN * 0.9 + LEFT * 0.4)
        self.say("c7_03", FadeIn(sr, scale=0.6), FadeIn(nm2, shift=RIGHT * 0.3), at=1.2,
                 after=[LaggedStart(*[FadeIn(x, shift=RIGHT * 0.3) for x in lst], lag_ratio=0.35)], after_at=1.6)
        self.clear()

        bad = card(5.6, 3.4, "#FFF1F1", RED).shift(LEFT * 3.3 + UP * 0.4)
        bi = Group(img("users", 1.1), img("lock", 1.1)).arrange(RIGHT, buff=0.4).move_to(bad[1].get_top() + DOWN * 0.9)
        bt = B("陌生人的“共享 Apple ID”", size=28, color=RED).next_to(bi, DOWN, buff=0.25)
        bs = T("容易被锁机", size=26, color=INK).next_to(bt, DOWN, buff=0.12)
        bx = xmark(RED, 0.7).move_to(bad[1].get_corner(UR) + DL * 0.15)
        good = card(5.6, 3.4, "#ECFBF3", GREEN).shift(RIGHT * 3.3 + UP * 0.4)
        gi = Group(img("person", 1.1), img("key", 1.1)).arrange(RIGHT, buff=0.4).move_to(good[1].get_top() + DOWN * 0.9)
        gt = B("自己注册外区账号", size=28, color=GREEN).next_to(gi, DOWN, buff=0.25)
        gs = T("或问身边信得过的人", size=26, color=INK).next_to(gt, DOWN, buff=0.12)
        gx = check(GREEN, 0.7).move_to(good[1].get_corner(UR) + DL * 0.15)
        self.sfx("thud", -12)
        self.say("c7_04", FadeIn(bad, shift=UP * 0.3), FadeIn(bi), FadeIn(bt), FadeIn(bs), FadeIn(bx, scale=1.5), at=1.4,
                 after=[FadeIn(good, shift=UP * 0.3), FadeIn(gi), FadeIn(gt), FadeIn(gs), FadeIn(gx, scale=1.5)])
        self.clear()

        TW, TH = 1242, 1100
        p1 = pic("sr/top1.png", 5.0).move_to(LEFT * 3.4 + UP * 0.3)
        p3 = pic("sr/top3.png", 5.0).move_to(RIGHT * 3.4 + UP * 0.3)
        f1, f3 = framed(p1), framed(p3)
        c1 = pill("① 右上角点 ＋", GREEN, 28).next_to(f1, UP, buff=0.25)
        c3 = pill("② 类型选 Subscribe", GREEN, 28).next_to(f3, UP, buff=0.25)
        h1 = hl(p1, TW, TH, (1080, 140, 1200, 260))
        h2 = hl(p3, TW, TH, (0, 661, 1242, 781))
        urlc = card(5.4, 2.4, WHITE, GREEN).move_to(p3).set_z_index(12)
        ut = Group(B("③ URL 一栏", size=30), T("粘贴订阅链接 → 点 Done", size=26, color=MUTED)).arrange(DOWN, buff=0.2).move_to(urlc).set_z_index(13)
        h3 = hl(p1, TW, TH, (0, 461, 1242, 576), ORANGE)
        h4 = hl(p1, TW, TH, (1010, 320, 1200, 445), GREEN)
        c4 = pill("④ 首页选节点，Global Routing 选 Config", ORANGE, 24).move_to(c1)
        c5 = pill("⑤ 打开开关，允许添加 VPN 配置", GREEN, 26).move_to(c1)
        ta, tg = tap_anims(px(p1, TW, TH, 1105, 383), GREEN)
        D = dur("c7_05")
        zi = zoom("sr/top1.png", (0, 300, 1242, 620), 5.8, "sr_rows").move_to(RIGHT * 3.4 + UP * 0.3)
        zimg = zi[1]
        zh3 = hl(zimg, 1242, 320, (0, 161, 1242, 276), ORANGE)
        zh4 = hl(zimg, 1242, 320, (1010, 20, 1200, 145), GREEN)
        zi.add(zh3)
        self.say("c7_05", FadeIn(f1, shift=UP * 0.3), FadeIn(c1), Create(h1), at=1.2,
                 seq=[(D * 0.17, [FadeIn(f3, shift=UP * 0.3), FadeIn(c3), Create(h2)]),
                      (D * 0.36, [FadeIn(urlc, scale=0.9), FadeIn(ut)]),
                      (D * 0.55, [FadeOut(h1), Create(h3), FadeOut(c1), FadeIn(c4), FadeOut(Group(f3, c3, h2, urlc, ut)), FadeIn(zi, shift=LEFT * 0.3)]),
                      (D * 0.78, [FadeOut(c4), FadeIn(c5), Create(h4), *ta, Create(zh4)])])
        self.wait(0.6)
        self.clear()


for _nm in ["E1Basics", "A1Wall", "A2Proxy", "A3Airport", "A4Routes", "A5Choose", "A6Start", "A7Safe", "A9Learn", "A8End"]:
    globals()[_nm] = type(_nm, (globals()[_nm],), {"__module__": __name__})
