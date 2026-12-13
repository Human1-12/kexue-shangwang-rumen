import json
import os

from manim import *

FONT = "WenQuanYi Zen Hei"
BG = "#0f1720"
ACC = "#2fbf8f"
WARN = "#e0a43a"
BAD = "#e05a4f"
SOFT = "#9fb3c8"
config.background_color = BG

HERE = os.path.dirname(os.path.abspath(__file__))
NARR = dict(json.load(open(os.path.join(HERE, "narration.json"), encoding="utf-8")))
_dpath = os.path.join(HERE, "durations.json")
DUR = json.load(open(_dpath)) if os.path.exists(_dpath) else {}


def dur(sid):
    return DUR.get(sid, len(NARR[sid]) / 4.3 + 0.4)


def T(s, size=36, color=WHITE, **kw):
    return Text(s, font=FONT, font_size=size, color=color, **kw)


def lab(s, size=24, color=WHITE):
    t = T(s, size=size, color=color)
    b = BackgroundRectangle(t, color=BG, fill_opacity=1, buff=0.08)
    return VGroup(b, t).set_z_index(5)


def box(label, color=SOFT, w=2.6, h=1.1, size=28):
    r = RoundedRectangle(corner_radius=0.18, width=w, height=h, color=color, stroke_width=3)
    r.set_fill(color, opacity=0.12)
    t = T(label, size=size, color=WHITE).move_to(r)
    return VGroup(r, t)


class Base(Scene):
    sub = None

    def say(self, sid, *anims, anim_time=None):
        d = dur(sid)
        new = T(NARR[sid], size=26, color="#dde6ee")
        if new.width > 12.6:
            new = self._wrap(NARR[sid])
        new.to_edge(DOWN, buff=0.35)
        bg = BackgroundRectangle(new, color=BLACK, fill_opacity=0.55, buff=0.15)
        grp = VGroup(bg, new)
        if self.sub is not None:
            self.remove(self.sub)
        self.add(grp)
        self.sub = grp
        self.add_subcaption(NARR[sid], duration=d)
        used = 0.0
        if anims:
            at = anim_time if anim_time else min(1.6, max(0.6, d * 0.35))
            self.play(*anims, run_time=at)
            used = at
        if d - used > 0:
            self.wait(d - used)

    def _wrap(self, s, n=30):
        lines = []
        while len(s) > n:
            cut = max((i + 1 for i, c in enumerate(s[:n]) if c in "，。；：、 ？！"), default=n)
            if cut < n * 0.5:
                cut = n
            lines.append(s[:cut].strip())
            s = s[cut:]
        lines.append(s)
        return VGroup(*[T(l, size=26, color="#dde6ee") for l in lines]).arrange(DOWN, buff=0.12)

    def title(self, s):
        t = T(s, size=44, color=ACC).to_edge(UP, buff=0.5)
        return t

    def clear_all(self):
        mobs = [m for m in self.mobjects if m is not self.sub]
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=0.5)


class S1Wall(Base):
    def construct(self):
        title = self.title("为什么打不开谷歌和油管？")
        me = box("你的手机/电脑", w=3.2)
        site = box("谷歌 / YouTube", color=ACC, w=3.2)
        me.shift(LEFT * 4.5 + UP * 0.6)
        site.shift(RIGHT * 4.5 + UP * 0.6)
        arrow = Arrow(me.get_right(), site.get_left(), buff=0.2, color=SOFT)
        self.say("s1_01", Write(title), FadeIn(me), FadeIn(site), GrowArrow(arrow))
        wall = Rectangle(width=0.5, height=2.4, color=BAD).set_fill(BAD, opacity=0.8).shift(UP * 0.6)
        wl = T("墙 GFW", size=28, color=BAD).next_to(wall, UP, buff=0.15)
        cross = Cross(scale_factor=0.35, stroke_color=BAD).move_to(arrow.get_center() + RIGHT * 0.9)
        self.say("s1_02", FadeIn(wall), FadeIn(wl), Create(cross))
        tags = VGroup(
            T("DNS 污染：地址改错", size=26, color=WARN),
            T("IP 封锁：服务器拉黑", size=26, color=WARN),
            T("特征识别：看像不像翻墙", size=26, color=WARN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(wall, DOWN, buff=0.3)
        self.say("s1_03", LaggedStart(*[FadeIn(t, shift=RIGHT * 0.3) for t in tags], lag_ratio=0.4), anim_time=2.0)
        self.clear_all()


class S2Proxy(Base):
    def construct(self):
        title = self.title("翻墙原理：像寄快递")
        me = box("你", w=1.8).shift(LEFT * 5.2 + UP * 0.6)
        site = box("国外网站", color=ACC, w=2.4).shift(RIGHT * 5 + UP * 0.6)
        wall = Rectangle(width=0.4, height=2.4, color=BAD).set_fill(BAD, opacity=0.8).shift(UP * 0.6 + LEFT * 1.6)
        self.say("s2_01", Write(title), FadeIn(me), FadeIn(site), FadeIn(wall))
        pkg = Square(0.35, color=WARN).set_fill(WARN, 1).move_to(me.get_right() + RIGHT * 0.3)
        self.add(pkg)
        self.say("s2_02", pkg.animate.move_to(wall.get_left() + LEFT * 0.25), anim_time=1.2)
        self.play(FadeOut(pkg), Flash(wall.get_left(), color=BAD), run_time=0.5)
        proxy = box("国外的朋友\n（代理服务器）", color=ACC, w=2.8, h=1.3, size=24).shift(RIGHT * 1.6 + DOWN * 1.2)
        p1 = Line(me.get_right(), proxy.get_left(), color=ACC)
        p2 = Line(proxy.get_right(), site.get_bottom(), color=ACC)
        dot = Dot(color=WARN, radius=0.12).move_to(me.get_right())
        self.say("s2_03", FadeIn(proxy), Create(p1), Create(p2), anim_time=1.2)
        self.play(MoveAlongPath(dot, p1), run_time=0.8)
        self.play(MoveAlongPath(dot, p2), run_time=0.6)
        self.remove(dot)
        self.clear_all()
        t2 = self.title("为什么普通 VPN 不好用？")
        old = VGroup(T("OpenVPN", size=34), T("WireGuard", size=34), T("IPSec", size=34)).arrange(DOWN, buff=0.35)
        old.shift(LEFT * 3.2 + UP * 0.4)
        lab_old = T("特征明显 → 一眼被认出", size=28, color=BAD).next_to(old, DOWN, buff=0.4)
        self.say("s2_04", Write(t2), FadeIn(old), FadeIn(lab_old))
        new = VGroup(T("VLESS + REALITY", size=34, color=ACC), T("Trojan", size=34, color=ACC), T("Hysteria2", size=34, color=ACC)).arrange(DOWN, buff=0.35)
        new.shift(RIGHT * 3.2 + UP * 0.4)
        lab_new = T("专为伪装设计", size=28, color=ACC).next_to(new, DOWN, buff=0.4)
        self.say("s2_05", FadeIn(new, shift=LEFT * 0.3), FadeIn(lab_new))
        self.clear_all()


class S3Airport(Base):
    def construct(self):
        title = self.title("“机场”是什么？")
        self.say("s3_01", Write(title))
        hub = box("机场（服务商）", color=ACC, w=3.4).shift(UP * 0.9)
        nodes = VGroup(*[box(n, w=1.7, h=0.8, size=24) for n in ["香港", "日本", "新加坡", "美国", "台湾"]]).arrange(RIGHT, buff=0.3).shift(DOWN * 0.9)
        lines = VGroup(*[Line(hub.get_bottom(), n.get_top(), color=SOFT, stroke_width=2) for n in nodes])
        self.say("s3_02", FadeIn(hub), LaggedStart(*[FadeIn(n) for n in nodes], lag_ratio=0.15), Create(lines), anim_time=1.8)
        self.play(FadeOut(nodes), FadeOut(lines), run_time=0.4)
        link = T("https://机场/subscribe?token=••••••", size=26, color=WARN).shift(DOWN * 0.4)
        client = box("客户端", w=2.2).shift(DOWN * 1.7 + RIGHT * 3)
        arr = Arrow(link.get_right() + DOWN * 0.1, client.get_top(), color=WARN, buff=0.1)
        self.say("s3_03", FadeIn(link), FadeIn(client), GrowArrow(arr))
        card = VGroup(
            RoundedRectangle(corner_radius=0.2, width=6.6, height=1.2, color=BAD).set_fill(BAD, 0.12),
            T("订阅链接 = 会员卡号，别外传！", size=30, color=BAD),
        ).shift(DOWN * 1.7 + LEFT * 2.6)
        card[1].move_to(card[0])
        self.say("s3_04", FadeIn(card, scale=1.1))
        self.clear_all()


class S4Routes(Base):
    def construct(self):
        title = self.title("直连 · 中转 · 专线")
        self.say("s4_01", Write(title))
        you = box("你", w=1.4, h=0.8, size=26).shift(LEFT * 5.6 + UP * 1.2)
        land = box("落地机（国外）", color=ACC, w=2.9, h=0.8, size=24).shift(RIGHT * 4.6 + UP * 1.2)
        wall = DashedLine(UP * 2.2, DOWN * 1.6, color=BAD).shift(RIGHT * 0.6)
        wl = T("墙", size=24, color=BAD).next_to(wall, UP, buff=0.05)
        direct = Line(you.get_right(), land.get_left(), color=WARN, stroke_width=4)
        tag1 = lab("直连：便宜，晚高峰易卡、易被封", color=WARN).next_to(direct, DOWN, buff=0.15)
        dot = Dot(color=WARN).move_to(you.get_right())
        self.say("s4_02", FadeIn(you), FadeIn(land), Create(wall), FadeIn(wl), Create(direct), FadeIn(tag1))
        self.play(MoveAlongPath(dot, direct), run_time=1.0, rate_func=there_and_back_with_pause)
        self.remove(dot)
        you2 = you.copy().shift(DOWN * 1.9)
        relay = box("中转机（国内）", color=WARN, w=2.6, h=0.8, size=24).shift(LEFT * 2.6 + DOWN * 0.7)
        land2 = land.copy().shift(DOWN * 1.9)
        l1 = Line(you2.get_right(), relay.get_left(), color=ACC, stroke_width=4)
        l2 = Line(relay.get_right(), land2.get_left(), color=SOFT, stroke_width=4)
        tag2 = lab("中转：国内段稳，不易被识别", size=22, color=ACC).next_to(l2, DOWN, buff=0.15).shift(RIGHT * 0.4)
        self.say("s4_03", FadeIn(you2), FadeIn(relay), FadeIn(land2), Create(l1), Create(l2), FadeIn(tag2))
        d2 = Dot(color=ACC).move_to(you2.get_right())
        self.play(MoveAlongPath(d2, l1), run_time=0.5)
        self.play(MoveAlongPath(d2, l2), run_time=0.7)
        self.remove(d2)
        l3 = Line(relay.get_right(), land2.get_left(), color="#4fa3ff", stroke_width=9, buff=0.08)
        tag3 = lab("专线 IPLC / IEPL：不走公网出口，最稳最贵", size=22, color="#4fa3ff").move_to(RIGHT * 0.9 + DOWN * 0.05)
        self.say("s4_04", Transform(l2, l3), FadeIn(tag3))
        self.clear_all()
        r = box("中转机", color=WARN, w=3, h=1.2)
        l = box("落地机", color=ACC, w=3, h=1.2)
        VGroup(r, l).arrange(RIGHT, buff=2.4).shift(UP * 0.7)
        rr = T("决定：快不快、稳不稳", size=28, color=WARN).next_to(r, DOWN, buff=0.35)
        ll = T("决定：出口国家、能否解锁", size=28, color=ACC).next_to(l, DOWN, buff=0.35)
        ar = Arrow(r.get_right(), l.get_left(), color=SOFT)
        self.say("s4_05", FadeIn(r), FadeIn(l), GrowArrow(ar), FadeIn(rr), FadeIn(ll))
        self.clear_all()


class S5Choose(Base):
    def construct(self):
        title = self.title("选机场：四个“不”")
        self.say("s5_01", Write(title))
        items = VGroup(
            T("① 不买年付、不买“永久”，只买月付", size=32),
            T("② 不只看价格", size=32),
            T("③ 不信“绝对不跑路”", size=32),
            T("④ 刚需不只靠一家", size=32),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).shift(UP * 0.4)
        self.say("s5_02", LaggedStart(*[FadeIn(i, shift=RIGHT * 0.3) for i in items], lag_ratio=0.5), anim_time=3.0)
        self.play(items.animate.scale(0.75).shift(UP * 0.6), run_time=0.5)
        hint = VGroup(T("搜：机场名 + 跑路", size=30, color=WARN), T("搜：机场名 + 晚高峰", size=30, color=WARN)).arrange(RIGHT, buff=0.8).shift(DOWN * 1.4)
        self.say("s5_03", FadeIn(hint))
        self.clear_all()


class S6Start(Base):
    def construct(self):
        title = self.title("三步上手")
        self.say("s6_01", Write(title))
        steps = VGroup(box("① 下载客户端", w=3.4), box("② 导入订阅", w=3.4), box("③ 选节点 · 开开关", w=3.4)).arrange(RIGHT, buff=0.6).shift(UP * 0.8)
        arrows = VGroup(Arrow(steps[0].get_right(), steps[1].get_left(), buff=0.05, color=SOFT), Arrow(steps[1].get_right(), steps[2].get_left(), buff=0.05, color=SOFT))
        apps = VGroup(T("电脑：Clash Verge Rev", size=24, color=ACC), T("安卓：FlClash", size=24, color=ACC), T("iPhone：小火箭", size=24, color=ACC)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(steps[0], DOWN, buff=0.35)
        self.say("s6_02", FadeIn(steps[0]), FadeIn(apps))
        self.say("s6_03", GrowArrow(arrows[0]), FadeIn(steps[1]), GrowArrow(arrows[1]), FadeIn(steps[2]))
        rule = VGroup(T("规则模式", size=32, color=WARN), T("国内 → 直连    国外 → 代理", size=30)).arrange(DOWN, buff=0.2).shift(DOWN * 1.3 + RIGHT * 2.2)
        self.say("s6_04", FadeIn(rule))
        self.clear_all()


class S7Safe(Base):
    def construct(self):
        title = self.title("翻出去之后：防骗")
        self.say("s7_01", Write(title))
        scams = VGroup(*[box(s, color=BAD, w=2.6, h=0.9, size=26) for s in ["假客服私聊", "投资带单群", "刷单兼职", "假空投"]]).arrange(RIGHT, buff=0.3).shift(UP * 0.6)
        self.say("s7_02", LaggedStart(*[FadeIn(s, scale=1.1) for s in scams], lag_ratio=0.3), anim_time=2.0)
        self.play(FadeOut(scams), run_time=0.4)
        five = VGroup(*[box(s, color=WARN, w=2.0, h=1.0, size=28) for s in ["钱", "验证码", "助记词", "订阅链接", "账号密码"]]).arrange(RIGHT, buff=0.25).shift(UP * 0.5)
        no = T("陌生人一律不给", size=36, color=BAD).next_to(five, DOWN, buff=0.5)
        self.say("s7_03", LaggedStart(*[FadeIn(f) for f in five], lag_ratio=0.2), FadeIn(no), anim_time=2.0)
        self.clear_all()


class S8End(Base):
    def construct(self):
        t = T("完整图文教程", size=40, color=ACC).shift(UP * 1.6)
        repo = T("github.com/Human1-12/kexue-shangwang-rumen", size=30).next_to(t, DOWN, buff=0.35)
        self.say("s8_01", FadeIn(t), FadeIn(repo))
        more = T("继续学：YouTube @bulianglin（不良林）等", size=30, color=SOFT).next_to(repo, DOWN, buff=0.6)
        law = T("请遵守当地法律 · 注意安全", size=26, color=WARN).next_to(more, DOWN, buff=0.4)
        self.say("s8_02", FadeIn(more), FadeIn(law))
        self.wait(1.0)
