from script3 import *


def img(name, h):
    return ImageMobject(os.path.join(FL, name + ".png")).set_height(h)


def mono(s, size=30, color=INK):
    return Text(s, font="Noto Sans Mono CJK SC", font_size=size, color=color, weight=BOLD)


def label(obj, s, size=24, color=INK, buff=0.12):
    return T(s, size=size, color=color).next_to(obj, DOWN, buff=buff)


class E1Basics(Base):
    def construct(self):
        hdr = self.header("01", "点开网页时，发生了什么？", BLUE)

        phone = img("device-mobile", 2.8).shift(LEFT * 4.6 + DOWN * 0.3)
        page = card(3.6, 2.4).shift(LEFT * 0.6 + DOWN * 0.2)
        bar = RoundedRectangle(corner_radius=0.08, width=3.2, height=0.36, stroke_width=0).set_fill("#E9EDF5", 1).move_to(page[1].get_top() + DOWN * 0.3)
        lines = VGroup(*[RoundedRectangle(corner_radius=0.05, width=w, height=0.12, stroke_width=0).set_fill("#CBD3E1", 1) for w in (2.8, 2.2, 2.5)]).arrange(DOWN, buff=0.24, aligned_edge=LEFT).next_to(bar, DOWN, buff=0.22)
        web = Group(page, bar, lines)
        think = img("thinking", 1.6).next_to(web, RIGHT, buff=0.7)
        truck = img("truck", 1.9).next_to(think, RIGHT, buff=0.5)
        self.say("e1_01", FadeIn(phone, shift=RIGHT * 0.3), FadeIn(web, scale=0.8), at=1.2,
                 after=[FadeIn(think, scale=0.5), FadeIn(truck, shift=LEFT * 0.4)])
        self.clear(keep_header=True)

        # IP = address
        house = img("house", 2.0).shift(LEFT * 3.6 + UP * 1.1)
        plate = Group(card(3.2, 0.9, "#FFF7E6", ORANGE), mono("203.0.113.25", 30, ORANGE))
        plate[1].move_to(plate[0])
        plate.next_to(house, DOWN, buff=0.25)
        ipl = pill("IP 地址", ORANGE, size=26).next_to(plate, DOWN, buff=0.2)
        pkg = img("f_1f4e6", 1.5).shift(RIGHT * 3.0 + UP * 1.1)
        to = Group(card(3.6, 0.8), T("收件：203.0.113.25", size=26))
        to[1].move_to(to[0])
        to.next_to(pkg, DOWN, buff=0.25)
        self.sfx("pop")
        self.say("e1_02", FadeIn(house, shift=UP * 0.3), FadeIn(plate), FadeIn(ipl, scale=1.2), at=1.6,
                 after=[FadeIn(pkg, shift=LEFT * 0.5), FadeIn(to)])
        self.clear(keep_header=True)

        # IPv4 structure
        parts = ["203", "0", "113", "25"]
        cols = [BLUE, GREEN, ORANGE, PURPLE]
        boxes = Group()
        for i, (p, c) in enumerate(zip(parts, cols)):
            b = Group(card(1.7, 1.2, WHITE, c), mono(p, 52, c))
            b[1].move_to(b[0])
            boxes.add(b)
            if i < 3:
                boxes.add(mono(".", 60, MUTED))
        boxes.arrange(RIGHT, buff=0.18).shift(UP * 1.2)
        rng = VGroup(*[T("0～255", size=22, color=MUTED).next_to(boxes[i * 2], DOWN, buff=0.15) for i in range(4)])
        cnt = Group(img("1234", 0.9), B("IPv4 只有约 43 亿个", size=36, color=RED)).arrange(RIGHT, buff=0.3).shift(DOWN * 0.7)
        v6 = Group(pill("IPv6", PURPLE, size=26), mono("2001:db8:85a3::8a2e:370:7334", 30, PURPLE)).arrange(RIGHT, buff=0.3).shift(DOWN * 1.75)
        self.say("e1_03", LaggedStart(*[FadeIn(b, shift=UP * 0.3) for b in boxes], lag_ratio=0.15), FadeIn(rng), at=2.4,
                 after=[FadeIn(cnt, scale=0.8), FadeIn(v6, shift=UP * 0.2)])
        self.clear(keep_header=True)

        # domain + DNS
        dom = Group(logo("google-icon", 0.8), mono("google.com", 48, BLUE)).arrange(RIGHT, buff=0.3).shift(LEFT * 3.2 + UP * 0.8)
        dl = pill("域名", BLUE, size=26).next_to(dom, UP, buff=0.3)
        self.say("e1_04", FadeIn(dom, scale=0.8), FadeIn(dl), at=1.4)
        book = img("book", 1.6).shift(RIGHT * 0.4 + UP * 0.8)
        bl = pill("DNS · 通讯录", GREEN, size=26).next_to(book, UP, buff=0.25)
        ipr = mono("203.0.113.25", 40, ORANGE).shift(RIGHT * 4.6 + UP * 0.8)
        a1 = arr(dom.get_right(), book.get_left(), BLUE, sw=6)
        a2 = arr(book.get_right(), ipr.get_left(), ORANGE, sw=6)
        note = T("你点名字，它帮你查号码", size=30, color=INK).shift(DOWN * 1.0)
        self.say("e1_05", GrowArrow(a1), FadeIn(book, scale=0.6), FadeIn(bl), at=1.6,
                 after=[GrowArrow(a2), FadeIn(ipr, shift=LEFT * 0.3), FadeIn(note)])
        self.clear(keep_header=True)

        # LAN vs public
        home = RoundedRectangle(corner_radius=0.3, width=6.2, height=4.0, stroke_color=BLUE, stroke_width=3).set_fill("#EAF2FF", 0.7).shift(LEFT * 3.75 + DOWN * 0.15)
        hl = pill("你家", BLUE, size=24).next_to(home.get_top(), DOWN, buff=0.15)
        d1 = Group(img("device-mobile", 1.2), mono("192.168.1.5", 24)).arrange(DOWN, buff=0.1)
        d2 = Group(img("device-desktop", 1.2), mono("192.168.1.8", 24)).arrange(DOWN, buff=0.1)
        devs = Group(d1, d2).arrange(RIGHT, buff=0.5).move_to(home).shift(LEFT * 0.95 + DOWN * 0.2)
        rt = img("router_box", 1.3).move_to(home.get_right() + LEFT * 0.85 + DOWN * 0.2)
        inner = T("内网地址", size=22, color=BLUE).next_to(devs, DOWN, buff=0.15)
        pub = Group(card(3.3, 0.8, "#FFF7E6", ORANGE), mono("203.0.113.88", 30, ORANGE))
        pub[1].move_to(pub[0])
        pub.shift(RIGHT * 1.6 + UP * 1.4)
        publ = T("公网地址（运营商给的）", size=22, color=ORANGE).next_to(pub, UP, buff=0.12)
        site = Group(logo("youtube-icon", 0.8), T("网站", size=24)).arrange(DOWN, buff=0.12).shift(RIGHT * 5.4 + DOWN * 0.2)
        ar = arr(rt.get_right(), site.get_left(), GREEN, sw=6)
        see = T("网站只看到 203.0.113.88", size=24, color=GREEN, weight=BOLD).next_to(ar, DOWN, buff=0.2)
        self.say("e1_06", FadeIn(home), FadeIn(hl), FadeIn(devs), FadeIn(inner), FadeIn(rt), at=2.0,
                 after=[FadeIn(pub), FadeIn(publ), GrowArrow(ar), FadeIn(site), FadeIn(see)])
        self.clear(keep_header=True)

        # packets & hops
        src = img("device-mobile", 1.3).shift(LEFT * 6.0 + DOWN * 0.2)
        dst = img("world", 1.3).shift(RIGHT * 6.0 + DOWN * 0.2)
        hops = Group(*[img("router_box", 1.0) for _ in range(3)]).arrange(RIGHT, buff=1.9).shift(DOWN * 0.2)
        path = VGroup(*[DashedLine(a, b, color=MUTED, stroke_width=4) for a, b in [
            (src.get_right(), hops[0].get_left()), (hops[0].get_right(), hops[1].get_left()),
            (hops[1].get_right(), hops[2].get_left()), (hops[2].get_right(), dst.get_left())]])
        env = Group(img("envelope", 0.9), T("从：203.0.113.88\n到：203.0.113.25", size=24, color=INK)).arrange(DOWN, buff=0.05).shift(UP * 1.9 + LEFT * 2.6)
        cut = img("scissors", 0.7).next_to(env, LEFT, buff=0.5)
        self.say("e1_07", FadeIn(src), FadeIn(dst), FadeIn(hops), Create(path), FadeIn(cut), FadeIn(env, scale=0.7), at=2.4)
        pk = [img("envelope", 0.45).move_to(src.get_right()) for _ in range(4)]
        self.add(*pk)
        self.play(LaggedStart(*[MoveAlongPath(p, Line(src.get_right(), dst.get_left())) for p in pk], lag_ratio=0.25), run_time=2.2)
        self.play(*[FadeOut(p) for p in pk], run_time=0.3)
        self.clear(keep_header=True)

        # exit + wall teaser
        src2 = img("device-mobile", 1.2).shift(LEFT * 5.6 + DOWN * 0.2)
        wall = brick_wall(4.2).shift(RIGHT * 1.2 + DOWN * 0.1)
        ex = T("国际出口", size=26, color=MUTED).next_to(wall, UP, buff=0.1)
        far = Group(logo("youtube-icon", 0.7), logo("google-icon", 0.8)).arrange(RIGHT, buff=0.3).shift(RIGHT * 5.2 + DOWN * 0.2)
        pk2 = [img("envelope", 0.45).move_to(src2.get_right()) for _ in range(3)]
        self.say("e1_08", FadeIn(src2), FadeIn(far), GrowFromEdge(wall, DOWN), FadeIn(ex), at=1.6)
        self.add(*pk2)
        self.play(LaggedStart(*[p.animate.move_to(wall.get_left() + LEFT * 0.35 + UP * (i - 1) * 0.6) for i, p in enumerate(pk2)], lag_ratio=0.2), run_time=1.0)
        self.sfx("thud", -10)
        self.play(Wiggle(wall), run_time=0.6)
        nxt = Group(card(6.2, 1.2, "#FFF1F1", RED), B("接下来：墙是怎么拦的？", size=40, color=RED))
        nxt[1].move_to(nxt[0])
        nxt.shift(UP * 2.3)
        self.play(FadeIn(nxt, shift=DOWN * 0.3), run_time=0.6)
        self.wait(1.4)
        self.clear()
