from series import *


def rack(n=5, w=2.6, color="#2B3245"):
    box = RoundedRectangle(corner_radius=0.12, width=w + 0.3, height=n * 0.62 + 0.4, stroke_width=0).set_fill(color, 1)
    units = VGroup()
    for i in range(n):
        u = RoundedRectangle(corner_radius=0.05, width=w, height=0.5, stroke_width=0).set_fill("#3D4660", 1)
        leds = VGroup(*[Circle(radius=0.045, stroke_width=0).set_fill(GREEN if k != 2 else ORANGE, 1) for k in range(3)]).arrange(RIGHT, buff=0.08)
        slots = VGroup(*[RoundedRectangle(corner_radius=0.02, width=0.32, height=0.1, stroke_width=0).set_fill("#5A6584", 1) for _ in range(4)]).arrange(RIGHT, buff=0.08)
        leds.move_to(u.get_left() + RIGHT * 0.3)
        slots.move_to(u.get_right() + LEFT * 0.95)
        units.add(VGroup(u, leds, slots))
    units.arrange(DOWN, buff=0.12).move_to(box)
    return VGroup(box, units)


def vm_box(i, w=1.55, h=1.15, col=BLUE):
    c = RoundedRectangle(corner_radius=0.12, width=w, height=h, stroke_color=col, stroke_width=3).set_fill(WHITE, 1)
    t = B(f"虚拟机 {i}", size=20, color=col).move_to(c.get_top() + DOWN * 0.25)
    bits = VGroup(*[T(s, size=15, color=MUTED) for s in ("CPU · 内存", "硬盘 · 公网 IP")]).arrange(DOWN, buff=0.06).next_to(t, DOWN, buff=0.1)
    return VGroup(c, t, bits)


def col_card(title, color, rows, w=3.9):
    c = card(w, 3.9)
    head = pill(title, color, size=32).next_to(c[1].get_top(), DOWN, buff=0.3)
    items = VGroup()
    for lab, val in rows:
        l = T(lab, size=20, color=MUTED)
        v = B(val, size=24, color=INK)
        if v.width > w - 0.5:
            v.set_width(w - 0.5)
        items.add(VGroup(l, v).arrange(DOWN, buff=0.08))
    items.arrange(DOWN, buff=0.22).next_to(head, DOWN, buff=0.25)
    return VGroup(c, head, items)


class PrincipleVid(Base):
    def construct(self):
        # title card
        bg = Rectangle(width=16, height=9.2, stroke_width=0).set_fill(BLUE, 1)
        num = B("① 底层原理", size=46, color=WHITE).set_opacity(0.85).shift(UP * 1.0)
        ttl = B("服务器、VPS 和三种用法", size=70, color=WHITE).shift(DOWN * 0.15)
        sub = T("先看这个，后面的都好懂", size=32, color=WHITE).set_opacity(0.85).shift(DOWN * 1.2)
        self.sfx("whoosh", -8)
        self.play(FadeIn(bg, shift=LEFT * 2), FadeIn(num), FadeIn(ttl, shift=LEFT * 0.5), FadeIn(sub), run_time=0.5)
        self.wait(1.4)
        self.play(FadeOut(VGroup(bg, num, ttl, sub), shift=LEFT * 2), run_time=0.35)

        # p01: three names -> one server
        self.header("", "三个名字，一样东西", BLUE)
        names = VGroup(pill("VPN", PURPLE, size=34), pill("机场", GREEN, size=34), pill("自建节点", ORANGE, size=34)).arrange(DOWN, buff=0.6).shift(LEFT * 4.2 + DOWN * 0.3)
        srv = icon("server-2", INK, 2.2).shift(RIGHT * 3.2 + DOWN * 0.1)
        sl = B("境外机房里的服务器", size=32).next_to(srv, DOWN, buff=0.3)
        arrows = VGroup(*[arr(n.get_right(), srv.get_left() + LEFT * 0.2, BLUE, sw=6) for n in names])
        self.say("p01", LaggedStart(*[FadeIn(n, shift=RIGHT * 0.3) for n in names], lag_ratio=0.2), at=1.2,
                 after=[LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.1), FadeIn(srv, scale=0.6), FadeIn(sl)])
        self.clear()

        # p02: what is a server
        self.header("", "服务器是什么", BLUE)
        rk = rack(5).shift(LEFT * 3.6 + UP * 0.35)
        rl = T("数据中心的机柜", size=24, color=MUTED).next_to(rk, DOWN, buff=0.2)
        note = side_note(["一直开着、一直连着网的电脑", "没有屏幕和键盘", "机房供电、空调、高速网线"], BLUE, w=6.4, size=30).shift(RIGHT * 2.6 + UP * 0.35)
        self.say("p02", FadeIn(rk, shift=UP * 0.3), FadeIn(rl), at=1.0, after=[FadeIn(note, shift=LEFT * 0.3)])
        self.clear()

        # p03: physical server
        self.header("", "物理服务器（独立服务器）", BLUE)
        big = rack(4, 3.2).shift(LEFT * 3.0 + DOWN * 0.3)
        one = node("user", "只给你一个人用", BLUE, 1.4, 28).shift(RIGHT * 2.8 + UP * 0.6)
        a1 = arr(big.get_right(), one.get_left(), BLUE)
        price = tag("通常几百元起 / 月", RED, size=32).next_to(one, DOWN, buff=0.6)
        self.say("p03", FadeIn(big, shift=UP * 0.3), at=0.8, after=[GrowArrow(a1), FadeIn(one), FadeIn(price, scale=1.2)])
        self.clear()

        # p04: virtualization -> VMs
        self.header("", "一台切成很多台：虚拟机", BLUE)
        host = RoundedRectangle(corner_radius=0.2, width=6.0, height=3.9, stroke_color=INK, stroke_width=4).set_fill("#EEF2F9", 1).shift(DOWN * 0.45)
        hl_ = T("一台物理服务器", size=24, color=MUTED).next_to(host, UP, buff=0.12)
        vms = VGroup(*[vm_box(i + 1) for i in range(6)]).arrange_in_grid(2, 3, buff=(0.25, 0.3)).move_to(host)
        knife = pill("虚拟化软件", PURPLE, size=26).next_to(host, LEFT, buff=0.45)
        self.say("p04", FadeIn(host), FadeIn(hl_), at=0.8,
                 after=[FadeIn(knife, shift=RIGHT * 0.3), LaggedStart(*[FadeIn(v, scale=0.7) for v in vms], lag_ratio=0.12)])

        # p05: VPS = cloud server
        pick = vms[0]
        ring = SurroundingRectangle(pick, color=ORANGE, stroke_width=7, buff=0.06, corner_radius=0.14)
        defs = VGroup(
            B("VPS = 虚拟专用服务器", size=34, color=ORANGE),
            T("大厂叫“云服务器”“云主机”", size=28),
            T("本质：机房里的一台虚拟机", size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        pr = tag("便宜的几十元 / 月", GREEN, size=30)
        right = VGroup(defs, pr).arrange(DOWN, aligned_edge=LEFT, buff=0.35).shift(RIGHT * 3.3 + DOWN * 0.3)
        self.say("p05", Create(ring), FadeOut(knife), VGroup(host, vms, ring, hl_).animate.scale(0.72).shift(LEFT * 3.6), at=1.0,
                 after=[FadeIn(right, shift=LEFT * 0.3)])
        self.clear()

        # p06: where the servers are
        self.header("", "放在哪里，就是哪里的 IP", BLUE)
        places = Group()
        for k, nm in zip("港日新美", ["香港", "日本", "新加坡", "美国"]):
            f = emoji(FLAG[k], 0.75)
            s = icon("server-2", INK, 1.2)
            t = T(nm, size=28)
            places.add(Group(f, s, t).arrange(DOWN, buff=0.2))
        places.arrange(RIGHT, buff=1.1).shift(UP * 0.1)
        cap = B("翻墙用的服务器，大多数是租来的 VPS", size=32).next_to(places, DOWN, buff=0.6)
        self.say("p06", LaggedStart(*[FadeIn(p, shift=UP * 0.3) for p in places], lag_ratio=0.15), at=1.5, after=[FadeIn(cap)])
        self.clear()

        # p07: VPS as middleman
        self.header("", "VPS 装上代理程序，就是中间人", BLUE)
        ph = img("device-mobile", 1.9).shift(LEFT * 5.6 + DOWN * 0.3)
        wall = brick_wall(3.6).shift(LEFT * 2.6 + DOWN * 0.3)
        vps = node("server-2", "境外 VPS", INK, 1.5, 26).shift(RIGHT * 0.9 + DOWN * 0.3)
        sites = Group(logo("google-icon", 0.8), logo("youtube-icon", 0.8)).arrange(DOWN, buff=0.5).shift(RIGHT * 5.0 + DOWN * 0.3)
        lk = img("lock", 0.7).move_to(LEFT * 2.6 + UP * 1.95)
        a_ = arr(ph.get_right(), vps.get_left(), GREEN)
        b_ = arr(vps.get_right(), sites.get_left(), BLUE)
        seen = tag("墙只看到：在和境外服务器通信", RED, size=24).shift(LEFT * 1.0 + DOWN * 1.95)
        self.say("p07", FadeIn(ph), FadeIn(wall), FadeIn(vps), FadeIn(sites), at=1.0,
                 after=[GrowArrow(a_), FadeIn(lk, scale=0.5), GrowArrow(b_), FadeIn(seen)])
        self.clear()

        # p08-p12: comparison table
        self.header("", "原理一样，区别只在三件事", BLUE)
        three = VGroup(*[pill(s, c, size=30) for s, c in (("谁来搭", BLUE), ("多少人用", GREEN), ("怎么收费", ORANGE))]).arrange(RIGHT, buff=0.6).shift(UP * 0.3)
        self.say("p08", LaggedStart(*[FadeIn(x, scale=0.6) for x in three], lag_ratio=0.25), at=2.5)
        self.play(FadeOut(three), run_time=0.3)
        cols = VGroup(
            col_card("VPN", PURPLE, [("谁来搭", "公司搭好，装 App 就用"), ("多少人用", "很多人"), ("缺点", "老协议，容易被封")]),
            col_card("机场", GREEN, [("谁来搭", "服务商租几十上百台"), ("多少人用", "成千上万人分摊"), ("价格", "十几到几十元 / 月")]),
            col_card("自建", ORANGE, [("谁来搭", "自己租 VPS 自己装"), ("多少人用", "只有你一个人"), ("价格", "几十元起 / 月，要动手")]),
        ).arrange(RIGHT, buff=0.35).shift(UP * 0.05)
        self.say("p09", FadeIn(cols[0], shift=UP * 0.3), at=0.6)
        self.say("p10", FadeIn(cols[1], shift=UP * 0.3), at=0.6)
        self.say("p11", FadeIn(cols[2], shift=UP * 0.3), at=0.6)
        cheap = tag("最便宜", GREEN, size=28).next_to(cols[1], UP, buff=0.12)
        dear = tag("单价更高", ORANGE, size=28).next_to(cols[2], UP, buff=0.12)
        self.say("p12", FadeIn(cheap, scale=1.3), at=1.5, after=[FadeIn(dear, scale=1.3)])
        best = SurroundingRectangle(cols[1], color=GREEN, stroke_width=8, buff=0.08, corner_radius=0.3)
        self.say("p13", Create(best), cols[0].animate.set_opacity(0.35), cols[2].animate.set_opacity(0.35), at=1.0)
        self.clear()

        # p14: free VPN as backup
        self.header("", "免费 VPN：只当备用", PURPLE)
        steps = VGroup(*[VGroup(step_badge(i + 1, PURPLE), T(s, size=30)).arrange(RIGHT, buff=0.3) for i, s in enumerate(
            ["机场忘了续费、或者临时出问题", "临时开免费 VPN 连出去", "登录机场官网，把订阅续上", "关掉免费 VPN"])]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).shift(LEFT * 1.6 + DOWN * 0.2)
        warn = tag("别用它登录重要账号", RED, size=28).next_to(steps, RIGHT, buff=0.6).align_to(steps, DOWN)
        self.say("p14", LaggedStart(*[FadeIn(s, shift=RIGHT * 0.3) for s in steps[:2]], lag_ratio=0.3), at=1.6,
                 after=[LaggedStart(*[FadeIn(s, shift=RIGHT * 0.3) for s in steps[2:]], lag_ratio=0.3), FadeIn(warn)])
        self.clear()

        # p15: real-world stability
        self.header("", "实际用起来", GREEN)
        days = VGroup()
        for i in range(30):
            bad = i in (11, 23)
            days.add(RoundedRectangle(corner_radius=0.05, width=0.3, height=0.62, stroke_width=0).set_fill(ORANGE if bad else GREEN, 1))
        days.arrange(RIGHT, buff=0.08).shift(UP * 0.7)
        dl = T("一个月里每一天", size=22, color=MUTED).next_to(days, UP, buff=0.15)
        ok = tag("平时很稳：很多网友几个月不出问题", GREEN, size=26).next_to(days, DOWN, buff=0.45)
        peak = VGroup(T("晚高峰偶尔几分钟：", size=28), mono("-1", 34, RED), T(" / 超时", size=28)).arrange(RIGHT, buff=0.1)
        fix = T("→ 换个节点，或者等几分钟", size=28, color=GREEN)
        pk = VGroup(peak, fix).arrange(RIGHT, buff=0.3).next_to(ok, DOWN, buff=0.45)
        self.say("p15", FadeIn(dl), LaggedStart(*[FadeIn(d, shift=UP * 0.1) for d in days], lag_ratio=0.03), at=1.5,
                 after=[FadeIn(ok), FadeIn(pk, shift=UP * 0.2)])
        self.clear()

        # p16: next video
        c = card(9.6, 3.0)
        lab = pill("下一个视频", BLUE, size=30).next_to(c[1].get_top(), DOWN, buff=0.35)
        tt = B("② 看懂篇：IP、墙、机场线路", size=40)
        row = Group(img("house", 1.0), tt).arrange(RIGHT, buff=0.35).next_to(lab, DOWN, buff=0.35)
        g = Group(c, lab, row).shift(UP * 0.4)
        self.sfx("pop", -8)
        self.say("p16", FadeIn(g, shift=UP * 0.4), at=0.6)
        self.wait(0.6)
        self.clear()
