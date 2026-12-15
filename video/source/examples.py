from series import *

EX = os.path.join(SH, "ex")


def shot(name, w=None, h=None):
    im = ImageMobject(os.path.join(EX, name))
    if w:
        im.set_width(w)
    if h:
        im.set_height(h)
    return im


def src_tag(s):
    return T(s, size=18, color=MUTED)


def ex_head(n, title, color):
    p = pill(f"例题{n}", color, size=26)
    t = B(title, size=36)
    return VGroup(p, t).arrange(RIGHT, buff=0.3).to_corner(UL, buff=0.45)


class ExamplesVid(Base):
    def construct(self):
        bg = Rectangle(width=16, height=9.2, stroke_width=0).set_fill(ORANGE, 1)
        num = B("③ 看图例题", size=46, color=WHITE).set_opacity(0.9).shift(UP * 1.0)
        ttl = B("延迟、丢包、线路怎么看", size=70, color=WHITE).shift(DOWN * 0.15)
        sub = T("用网友真实截图，一道一道讲", size=32, color=WHITE).set_opacity(0.9).shift(DOWN * 1.2)
        self.sfx("whoosh", -8)
        self.play(FadeIn(bg, shift=LEFT * 2), FadeIn(num), FadeIn(ttl, shift=LEFT * 0.5), FadeIn(sub), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(VGroup(bg, num, ttl, sub), shift=LEFT * 2), run_time=0.35)

        # intro
        chips = VGroup(*[pill(s, c, size=32) for s, c in (("延迟和丢包", BLUE), ("线路", GREEN), ("客户端测速", PURPLE))]).arrange(RIGHT, buff=0.6).shift(UP * 0.6)
        ns = Group(img("search", 0.9), T("截图来自 NodeSeek 论坛网友分享 · IP 原帖已打码", size=28, color=MUTED)).arrange(RIGHT, buff=0.3).next_to(chips, DOWN, buff=0.7)
        self.say("x01", LaggedStart(*[FadeIn(c, scale=0.6) for c in chips], lag_ratio=0.25), at=1.8, after=[FadeIn(ns)])
        self.clear()

        # ---- example 1: monitor cards
        W1, H1 = 1232, 234
        h1 = ex_head("一", "三家宽带的延迟和丢包", BLUE)
        im1 = shot("monitor_cards.png", w=13).shift(UP * 1.2)
        s1 = src_tag("来源：NodeSeek 网友 k2think，2026 年 6 月").next_to(im1, DOWN, buff=0.12).align_to(im1, RIGHT)
        self.play(FadeIn(h1), run_time=0.4)
        self.say("x02", FadeIn(im1, shift=UP * 0.3), FadeIn(s1), at=1.0)
        lat = [hl(im1, W1, H1, b, BLUE) for b in ((18, 180, 104, 212), (432, 180, 518, 212), (846, 180, 930, 212))]
        n3 = side_note(["第 1 个数：延迟（毫秒），越小越快", "150 / 176 / 199：都能用"], BLUE, w=7.6, size=28).next_to(s1, DOWN, buff=0.35).set_x(0)
        self.say("x03", *[Create(r) for r in lat], at=1.6, after=[FadeIn(n3, shift=UP * 0.2)])
        loss = [hl(im1, W1, H1, b, c) for b, c in (((124, 180, 210, 212), GREEN), ((534, 180, 620, 212), ORANGE), ((944, 180, 1038, 212), RED))]
        n4 = side_note(["第 2 个数：丢包率，越接近 0 越稳", "电信 0%  ·  联通 5%  ·  移动 11.6% → 会卡"], RED, w=7.6, size=28).move_to(n3)
        self.say("x04", *[FadeOut(r) for r in lat], FadeOut(n3), *[Create(r) for r in loss], at=1.2, after=[FadeIn(n4, shift=UP * 0.2)])
        n5 = side_note(["同一台服务器：电信好用，联通、移动会卡", "选机场、选节点，看自己是哪家宽带"], GREEN, w=7.6, size=28).move_to(n4)
        self.say("x05", FadeOut(n4), FadeIn(n5, shift=UP * 0.2), at=1.0)
        self.clear()

        # ---- example 2: 6h latency chart, two panels
        W2, H2 = 1516, 326
        h2 = ex_head("二", "6 小时延迟曲线：稳不稳", GREEN)
        imt = shot("lat_top.png", w=12.6).shift(UP * 0.95)
        s2 = src_tag("来源：NodeSeek 网友 hryen，2026 年 6 月，北京联通测，下午 3:30 到晚上 9:15").next_to(imt, DOWN, buff=0.1).align_to(imt, RIGHT)
        self.play(FadeIn(h2), run_time=0.4)
        self.say("x06", FadeIn(imt, shift=UP * 0.3), FadeIn(s2), at=1.0)
        top = hl(imt, W2, H2, (6, 60, 1500, 232), GREEN, 6)
        topst = hl(imt, W2, H2, (1146, 268, 1502, 318), GREEN, 5)
        ok = tag("曲线平 · 丢包 0% = 稳", GREEN, size=28).next_to(s2, DOWN, buff=0.3).set_x(0)
        self.say("x07", Create(top), at=1.2, after=[Create(topst), FadeIn(ok)])
        imb = shot("lat_bot.png", w=12.6).move_to(imt)
        spikes = [hl(imb, W2, H2, (x0, 54, x1, 228), RED, 5) for x0, x1 in ((99, 127), (856, 938), (1166, 1230))]
        lossst = hl(imb, W2, H2, (1146, 288, 1502, 316), RED, 5)
        self.say("x08", FadeOut(top), FadeOut(topst), FadeOut(ok), FadeOut(imt), FadeIn(imb), at=0.8,
                 after=[*[Create(x) for x in spikes], Create(lossst)])
        mean = tag("平均丢包 0.116% · 短短一下就恢复", ORANGE, size=28).next_to(s2, DOWN, buff=0.3).set_x(0)
        self.say("x09", FadeIn(mean, scale=1.2), at=1.8)
        self.clear()

        # ---- example 3: route
        W3, H3 = 1094, 222
        h3 = ex_head("三", "看线路：有没有走 CN2", PURPLE)
        h3.add(pill("选看 · 买 VPS 才用得上", MUTED, size=24).to_corner(UR, buff=0.5))
        im3 = shot("route_cn2.png", w=11.6).shift(UP * 1.55)
        s3 = src_tag("来源：NodeSeek 网友 kisska213dsaf，2026 年 6 月，NodeQuality 脚本").next_to(im3, DOWN, buff=0.1).align_to(im3, RIGHT)
        self.play(FadeIn(h3), run_time=0.4)
        self.say("x10", FadeIn(im3, shift=UP * 0.3), FadeIn(s3), at=1.0)
        blue = hl(im3, W3, H3, (2, 30, 1092, 54), ORANGE, 5)
        asl = side_note(["地理路径：美国 → 上海 → 北京", "AS 号 = 这段路属于哪张网络的门牌号"], BLUE, w=7.8, size=28).next_to(s3, DOWN, buff=0.35).set_x(0)
        self.say("x11", Create(blue), at=1.0, after=[FadeIn(asl, shift=UP * 0.2)])
        cn2 = hl(im3, W3, H3, (12, 104, 560, 123), GREEN, 6)
        c163 = hl(im3, W3, H3, (12, 128, 560, 147), MUTED, 5)
        tb = VGroup(
            VGroup(pill("AS4809 · 59.43.x", GREEN, size=26), T("电信 CN2 精品网：晚高峰不容易堵", size=28)).arrange(RIGHT, buff=0.3),
            VGroup(pill("AS4134 · 202.97.x", MUTED, size=26), T("电信 163 普通网：便宜，晚上容易堵", size=28)).arrange(RIGHT, buff=0.3),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(s3, DOWN, buff=0.3).set_x(0)
        self.say("x12", FadeOut(blue), FadeOut(asl), Create(cn2), at=0.9, after=[Create(c163), FadeIn(tb, shift=UP * 0.2)])
        grid = VGroup()
        for isp, norm, good, col in (("电信", "AS4134（163）", "AS4809（CN2）", BLUE), ("联通", "AS4837", "AS9929", RED), ("移动", "AS58453（CMI）", "AS58807（CMIN2）", GREEN)):
            grid.add(VGroup(pill(isp, col, size=24), T("普通：" + norm, size=24), B("精品：" + good, size=24, color=col)).arrange(RIGHT, buff=0.35))
        grid.arrange(DOWN, aligned_edge=LEFT, buff=0.14).next_to(s3, DOWN, buff=0.15).set_x(0)
        self.say("x13", FadeOut(tb), LaggedStart(*[FadeIn(g, shift=RIGHT * 0.3) for g in grid], lag_ratio=0.3), at=1.2)
        gia = side_note(["CN2 还分 GIA（更好更贵）和 GT", "脚本标签不一定准，新手先认出 CN2 就够"], PURPLE, w=7.8, size=28).next_to(s3, DOWN, buff=0.3).set_x(0)
        self.say("x14", FadeOut(grid), FadeIn(gia, shift=UP * 0.2), at=1.0)
        self.clear()

        # ---- example 4: client list
        h4 = ex_head("四", "客户端里的测速结果", BLUE)
        rows = [("香港 01", "86 ms", GREEN), ("日本 02", "112 ms", GREEN), ("新加坡 03", "148 ms", ORANGE), ("美国 04", "-1", RED), ("香港 05", "95 ms", GREEN)]
        lst = VGroup()
        for nm, ms, c in rows:
            bgc = RoundedRectangle(corner_radius=0.12, width=5.6, height=0.62, stroke_color="#E3E8F1", stroke_width=1.5).set_fill(WHITE, 1)
            a = T(nm, size=26).move_to(bgc.get_left() + RIGHT * 1.0)
            b = mono(ms, 26, c).move_to(bgc.get_right() + LEFT * 0.9)
            lst.add(VGroup(bgc, a, b))
        lst.arrange(DOWN, buff=0.12).shift(LEFT * 3.4 + DOWN * 0.1)
        demo = demo_tag().next_to(lst, UP, buff=0.15)
        rules = side_note(["几十到两百毫秒：都能用，越小越快", "-1 / 超时：此刻连不上，换一个"], BLUE, w=6.6, size=28).shift(RIGHT * 3.4 + UP * 0.5)
        self.play(FadeIn(h4), run_time=0.4)
        self.say("x15", LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in lst], lag_ratio=0.12), FadeIn(demo), at=1.6,
                 after=[FadeIn(rules), Create(SurroundingRectangle(lst[3], color=RED, stroke_width=6, buff=0.05, corner_radius=0.14))])
        tip = side_note(["数字最小 ≠ 最好用", "稳定的比忽高忽低的舒服"], ORANGE, w=6.6, size=28).next_to(rules, DOWN, buff=0.35)
        self.say("x16", FadeIn(tip, shift=UP * 0.2), at=1.0)
        self.clear()

        # summary
        sm = VGroup(*[VGroup(step_badge(i + 1, c), T(s, size=36)).arrange(RIGHT, buff=0.35) for i, (s, c) in enumerate(
            (("延迟 → 看快慢", BLUE), ("丢包 → 看稳不稳", RED), ("线路 → 看是不是精品网", GREEN)))]).arrange(DOWN, aligned_edge=LEFT, buff=0.45).shift(UP * 0.5)
        self.say("x17", LaggedStart(*[FadeIn(s, shift=RIGHT * 0.3) for s in sm], lag_ratio=0.3), at=2.5)
        self.wait(0.5)
        self.clear()
