from phone_ui import *

PHONE_POS = RIGHT * 3.45 + UP * 0.05
FAKE = "https://sub.example.com/api/v1/client/subscribe?token=7f3a9c2e5b"
FAKE_SHORT = "https://sub.example.com/api/v1/cl…"
NODES = [("港", "香港 01", "86ms", GREEN), ("日", "日本 02", "112ms", GREEN), ("新", "新加坡 03", "148ms", ORANGE), ("美", "美国 04", "超时", RED), ("港", "香港 05", "95ms", GREEN)]


def flag(k, h=0.3):
    return emoji(FLAG[k], h)


class PhoneBase(Base):
    scr = None
    frame = None

    def _wrap(self, s, n=26):
        return Base._wrap(self, s, 17 if self.frame is not None else n)

    def _show_sub(self, lines):
        Base._show_sub(self, lines)
        if self.frame is not None:
            self.sub.move_to([-3.55, self.sub.get_center()[1], 0])

    def put(self, scr, run=0.35, anim=True):
        scr.g.move_to(PHONE_POS)
        if self.frame is None:
            self.frame = phone_frame(scr)
            self.frame.move_to(PHONE_POS)
            self.play(FadeIn(self.frame, shift=UP * 0.3), FadeIn(scr.g, shift=UP * 0.3), run_time=0.5)
        elif anim:
            self.play(FadeOut(self.scr.g), FadeIn(scr.g), run_time=run)
        else:
            self.remove(self.scr.g)
            self.add(scr.g)
        self.scr = scr
        return scr

    def swap(self, scr):
        """Animations that replace the current screen, for use inside say(seq=...)."""
        scr.g.move_to(PHONE_POS)
        old = self.scr
        self.scr = scr
        return [FadeOut(old.g), FadeIn(scr.g)]

    def tap_at(self, mob):
        an, g = tap_anims(mob.get_center())
        self._taps = getattr(self, "_taps", [])
        self._taps.append(g)
        return an

    def clear_taps(self):
        t = getattr(self, "_taps", [])
        self._taps = []
        return [FadeOut(x) for x in t]

    def note(self, n, lines, color=PURPLE, w=6.0):
        sn = side_note(lines, color=color, w=w, size=30)
        b = step_badge(n, color) if n else None
        if b is not None:
            g = VGroup(b, sn).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        else:
            g = sn
        g.move_to(LEFT * 3.6 + UP * 1.75)
        if g.get_top()[1] > 3.9:
            g.shift(DOWN * (g.get_top()[1] - 3.9))
        return g

    def zband(self, src, y0, y1, scale=2.3, to=None):
        top = self.scr.p(0, y0)[1] if self.scr else 0
        sc = self._zs
        a = sc.p(0, y0)[1]
        b = sc.p(0, y1)[1]
        pick = [m for m in src.family_members_with_points() if False]
        items = Group(*[m.copy() for m in src if b <= m.get_center()[1] <= a and m is not sc.base])
        bg = Rectangle(width=sc.w, height=a - b, stroke_width=0).set_fill(sc.base.get_fill_color(), 1).move_to([sc.base.get_center()[0], (a + b) / 2, 0])
        g = Group(bg, items).copy().scale(scale)
        c = card(g.width + 0.3, g.height + 0.3)
        c.move_to(g)
        z = Group(c, g, tag("放大看", MUTED, size=20).next_to(c, UP, buff=0.08, aligned_edge=LEFT))
        if z.width > 6.2:
            z.set_width(6.2)
        if z.height > 2.2:
            z.set_height(2.2)
        if to is not None:
            z.move_to(to)
        else:
            z.move_to(LEFT * 3.6).align_to(UP * -0.35, UP)
        return z

    def zfor(self, scr, y0, y1, extra=None, only=None, **kw):
        self._zs = scr
        scr.g.move_to(PHONE_POS)
        if only is not None:
            src = Group(*only)
        elif getattr(scr, "ov", None) is not None:
            src = Group(*list(scr.g)[scr.ov:])
        else:
            src = Group(*scr.g) if extra is None else Group(*scr.g, *extra)
        return self.zband(src, y0, y1, **kw)

    def box(self, mob, color=RED):
        r = SurroundingRectangle(mob, color=color, buff=0.05, corner_radius=0.06, stroke_width=5).set_z_index(10)
        return r

    def zoom_mob(self, mob, scale=2.4, to=None, label="放大看"):
        c = mob.copy()
        c.scale(scale)
        bg = card(c.width + 0.5, c.height + 0.5)
        c.move_to(bg)
        g = Group(bg, c)
        if label:
            g.add(tag(label, MUTED, size=20).next_to(bg, UP, buff=0.1, aligned_edge=LEFT))
        g.move_to(to if to is not None else LEFT * 3.6 + DOWN * 0.9)
        return g


    def clean_extras(self):
        keep = {id(self.sub), id(self.bgdots)}
        if self.frame is not None:
            keep.add(id(self.frame))
        if self.scr is not None:
            keep.add(id(self.scr.g))
        mobs = [m for m in self.mobjects if id(m) not in keep]
        self._taps = []
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=0.3)


# ---------------------------------------------------------------- iOS screens

def ios_web(copied=False):
    s = Scr(bg="#FFFFFF")
    s.statusbar()
    s.rect(14, 30, PW - 28, 30, "#EEEEF2", r=9)
    s.text("sub.example.com", PW / 2, 45, 12, MUTED, anchor="c")
    s.text("示例机场 · 用户中心", 18, 84, 16, INK, bold=True)
    s.rect(14, 104, PW - 28, 60, "#F4F7FC", r=10)
    s.text("套餐：月付 100GB", 28, 124, 13)
    s.text("剩余 23 天 · 已用 12.6GB", 28, 146, 12, MUTED)
    s.text("订阅", 18, 192, 15, INK, bold=True)
    s.rect(14, 208, PW - 28, 48, "#F8F8FA", r=8, stroke="#E0E0E6")
    s.text("https://sub.example.com/api/v1/", 24, 224, 11, "#3C4350")
    s.text("client/subscribe?token=7f3a9c2e5b", 24, 242, 11, "#3C4350")
    h = {}
    h["copy"] = s.rect(14, 270, PW - 28, 40, SR_BLUE, r=8)
    s.text("复制订阅链接", PW / 2, 290, 14, WHITE, bold=True, anchor="c")
    h["one"] = s.rect(14, 320, PW - 28, 40, WHITE, r=8, stroke=SR_BLUE)
    s.text("一键导入 Shadowrocket", PW / 2, 340, 14, SR_BLUE, bold=True, anchor="c")
    s.rect(14, 370, PW - 28, 40, WHITE, r=8, stroke="#C9CED8")
    s.text("Clash / 通用订阅 …", PW / 2, 390, 13, MUTED, anchor="c")
    h["link"] = s.g[-1]
    if copied:
        s.rect(PW / 2 - 60, 470, 120, 36, "#2B2F36", r=18, op=0.92)
        s.text("已复制", PW / 2, 488, 13, WHITE, anchor="c")
    return s, h


def ios_home(sub=False, tested=False, sel=None, on=False, vpn=False):
    s = Scr(bg=IOS_BG)
    s.rect(0, 0, PW, 88, SR_BLUE)
    s.statusbar(dark=True, vpn=vpn)
    h = s.ios_nav("Shadowrocket", left="scan", right="+")
    y = 100
    s.rect(0, y, PW, 132, WHITE)
    s.img(icon("rocket", SR_BLUE, 1.0), 27, y + 22, 18)
    h["state"] = s.text("已连接" if on else "未连接", 48, y + 22, 15)
    h["toggle"] = s.toggle(PW - 40, y + 22, on)
    s.line(48, y + 44, PW)
    s.img(icon("world", SR_BLUE, 1.0), 27, y + 66, 18)
    h["route"] = s.text("全局路由", 48, y + 66, 15)
    s.text("配置", PW - 30, y + 66, 15, "#8E8E93", anchor="r")
    s.chev(PW - 16, y + 66)
    s.line(48, y + 88, PW)
    s.img(icon("antenna-bars-5", SR_BLUE, 1.0), 27, y + 110, 18)
    h["test"] = s.text("连通性测试", 48, y + 110, 15)
    s.chev(PW - 16, y + 110)
    y = 252
    if not sub:
        s.section(y, "服务器节点")
        s.row(y + 14, "添加节点")
        s.text("圆点表示当前选中的节点", PW / 2, y + 80, 10.5, "#8E8E93", anchor="c")
    else:
        h["subhdr"] = s.section(y, "示例机场")
        ic = s.add(VGroup(Circle(radius=7 * s.k, stroke_color=SR_BLUE, stroke_width=2), Text("i", font=FONT, font_size=s.fs(11), color=SR_BLUE, weight=BOLD)).move_to(s.p(PW - 22, y)))
        h["info"] = ic
        h["nodes"] = []
        for i, (fk, nm, dl, col) in enumerate(NODES):
            yy = y + 14 + i * 48
            s.rect(0, yy, PW, 48, WHITE)
            s.img(flag(fk), 36, yy + 24, 18)
            t = s.text(nm, 54, yy + 17, 14.5)
            s.text("Trojan", 54, yy + 34, 10, "#8E8E93")
            if tested:
                s.text(dl, PW - 16, yy + 24, 13, col, bold=True, anchor="r")
            if sel == i:
                s.add(Dot(s.p(16, yy + 24), radius=4 * s.k, color=ORANGE))
            s.line(54, yy + 48, PW)
            h["nodes"].append(t)
    h["tabs"] = s.ios_tabs(0)
    return s, h


def ios_add(kind="Shadowsocks", url=False, note=False, title="添加节点", right="保存"):
    s = Scr(bg=IOS_BG)
    h = s.ios_nav(title, left="back", right=right)
    y = 104
    h["type"], _ = s.row(y, "类型", kind)
    y += 60
    if kind == "Shadowsocks":
        for lab in ["地址", "端口", "密码", "加密方法"]:
            s.row(y, lab, None, chev=False)
            s.text("必填", 110, y + 22, 14, "#C4C4C8")
            y += 44
    else:
        s.rect(0, y, PW, 88, WHITE)
        h["url"] = s.text("URL", 16, y + 22, 15)
        if url:
            h["urlv"] = s.text("https://sub.example.com/a…", 78, y + 22, 13, INK)
        else:
            h["urlv"] = s.text("必填", 78, y + 22, 14, "#C4C4C8")
        s.line(16, y + 44, PW)
        s.text("备注", 16, y + 66, 15)
        h["note"] = s.text("示例机场" if note else "可选", 78, y + 66, 14, INK if note else "#C4C4C8")
    h["tabs"] = s.ios_tabs(0)
    return s, h


def ios_types():
    s = Scr(bg=IOS_BG)
    s.ios_nav("类型", left="back")
    s.section(108, "选择类型")
    h = {}
    for i, n in enumerate(["Shadowsocks", "ShadowsocksR", "Subscribe", "VMess", "VLESS", "Trojan", "Socks5", "HTTP", "Hysteria2", "TUIC"]):
        t, _ = s.row(122 + i * 42, n, chev=False, h=42)
        if i == 0:
            s.text("✓", PW - 18, 122 + 21, 15, "#0A7AFF", bold=True, anchor="r")
        h[n] = t
    s.ios_tabs(0)
    return s, h


def ios_routing():
    s = Scr(bg=IOS_BG)
    s.ios_nav("全局路由", left="back")
    h = {}
    for i, (n, d) in enumerate([("配置", "按规则分流：国内直连、国外代理"), ("代理", "所有流量都走代理"), ("直连", "所有流量都不走代理")]):
        t, _ = s.row(112 + i * 56, n, chev=False, h=56, sub=d)
        h[n] = t
    s.text("✓", PW - 18, 112 + 28, 16, "#0A7AFF", bold=True, anchor="r")
    s.ios_tabs(0)
    return s, h


def ios_settings(method="CONNECT", scrolled=False):
    s = Scr(bg=IOS_BG)
    s.ios_nav("设置")
    h = {}
    y = 100
    if not scrolled:
        s.row(y, "语言", "简体中文")
        y += 62
        s.section(y - 8, "高级")
        h["method"], h["mv"] = s.row(y + 6, "延迟测试方法", method)
        for i, n in enumerate(["今日小组件", "按需连接", "诊断", "颜色"]):
            s.row(y + 50 + i * 44, n)
        y += 50 + 4 * 44 + 22
        s.section(y - 8, "隧道")
        for i, n in enumerate(["代理", "TCP", "UDP"]):
            t, _ = s.row(y + 6 + i * 44, n)
            h[n] = t
    else:
        s.section(y + 8, "隧道")
        for i, n in enumerate(["代理", "TCP", "UDP"]):
            s.row(y + 22 + i * 44, n)
        y += 22 + 3 * 44 + 22
        s.section(y, "订阅")
        h["subs"], _ = s.row(y + 14, "服务器订阅")
        s.section(y + 80, "其他")
        for i, n in enumerate(["提醒", "备份", "关于"]):
            s.row(y + 94 + i * 44, n)
    h["tab"] = s.ios_tabs(3)[3]
    return s, h


def ios_subs(on=False):
    s = Scr(bg=IOS_BG)
    s.ios_nav("服务器订阅", left="back")
    h = {}
    h["open"], _ = s.row(110, "打开时更新", chev=False)
    h["tg"] = s.toggle(PW - 40, 132, on)
    s.row(154, "自动后台更新", chev=False)
    s.toggle(PW - 40, 176, False)
    s.text("打开小火箭时自动刷新订阅里的节点", 16, 220, 11, "#6D6D72")
    s.ios_tabs(3)
    return s, h


def ios_passcode():
    s = Scr(bg="#3A4A63")
    s.statusbar(dark=True)
    s.text("输入密码", PW / 2, 170, 17, WHITE, anchor="c")
    for i in range(6):
        s.add(Circle(radius=6 * s.k, stroke_color=WHITE, stroke_width=2).move_to(s.p(PW / 2 + (i - 2.5) * 26, 210)))
    keys = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "", "0", ""]
    for i, k in enumerate(keys):
        if not k:
            continue
        cx = PW / 2 + (i % 3 - 1) * 84
        cy = 300 + (i // 3) * 82
        s.add(Circle(radius=32 * s.k, stroke_width=0).set_fill(WHITE, 0.18).move_to(s.p(cx, cy)))
        s.text(k, cx, cy, 24, WHITE, anchor="c")
    return s, {}


def ios_cc():
    s = Scr(bg="#5D6C84")
    s.text("9:41", 22, 14, 13, WHITE, bold=True)
    v = s.rect(PW - 112, 7, 28, 14, WHITE, r=3, op=0.95)
    s.text("VPN", PW - 98, 14, 8.5, "#5D6C84", bold=True, anchor="c")
    for r in range(3):
        for c in range(2):
            s.rect(20 + c * 146, 60 + r * 146, 134, 134, WHITE, r=26, op=0.2)
    s.text("控制中心（示意）", PW / 2, 520, 13, WHITE, anchor="c")
    return s, {"vpn": v}


# ---------------------------------------------------------------- iOS video

class PhoneIOS(PhoneBase):
    def construct(self):
        # i01 title
        t = B("苹果篇 · 小火箭实操", size=72, color=SR_BLUE).shift(UP * 1.6)
        sub = T("从下载、导入订阅到连上，一步步演示", size=36, color=MUTED).next_to(t, DOWN, buff=0.3)
        a = Group(logo("shadowrocket", 1.3), T("+", size=60, color=MUTED), icon("link", BLUE, 1.0)).arrange(RIGHT, buff=0.5).next_to(sub, DOWN, buff=0.6)
        la = VGroup(T("小火箭", size=28, color=INK).next_to(a[0], DOWN, buff=0.2), T("订阅链接", size=28, color=INK).next_to(a[2], DOWN, buff=0.2))
        shi = T("画面是按官方截图重画的示意图，以实际界面为准", size=24, color=MUTED).to_edge(UP, buff=0.45)
        self.sfx("whoosh", -8)
        self.say("i01", FadeIn(t, scale=1.1), FadeIn(sub, shift=UP * 0.2), after=[FadeIn(a, shift=UP * 0.3), FadeIn(la), FadeIn(shi)])
        self.clear()

        # i02 Apple ID warning
        c1 = card(5.6, 3.6)
        c2 = card(5.6, 3.6)
        g1 = Group(c1, logo("apple", 0.9).move_to(c1).shift(UP * 0.9), B("App Store 里登录", size=34).move_to(c1).shift(DOWN * 0.15), T("下载完就换回自己的账号", size=26, color=MUTED).move_to(c1).shift(DOWN * 0.85))
        g2 = Group(c2, icon("lock", RED, 0.9).move_to(c2).shift(UP * 0.9), B("设置 › iCloud 别登", size=34, color=RED).move_to(c2).shift(DOWN * 0.15), T("登进去可能被锁机", size=26, color=MUTED).move_to(c2).shift(DOWN * 0.85))
        row = Group(g1, g2).arrange(RIGHT, buff=0.8).shift(UP * 0.5)
        ck = check(GREEN, 0.7).move_to(c1[1].get_corner(UR) + LEFT * 0.2 + DOWN * 0.2)
        xm = xmark(RED, 0.7).move_to(c2[1].get_corner(UR) + LEFT * 0.2 + DOWN * 0.2)
        ttl = B("小火箭要用外区 Apple ID 下载（国区搜不到）", size=34).to_edge(UP, buff=0.6)
        self.say("i02", FadeIn(ttl), FadeIn(g1, shift=UP * 0.3), seq=[(3.0, [FadeIn(g2, shift=UP * 0.3)]), (5.0, [FadeIn(ck, scale=0.4), FadeIn(xm, scale=0.4)]), (6.5, [xm.animate.scale(1.3)])])
        self.clear()

        # i03 copy link
        s, h = ios_web()
        self.put(s)
        n = self.note(1, ["复制订阅链接", "机场官网 → 订阅", "点「复制订阅链接」"])
        s2, h2 = ios_web(copied=True)
        z1 = self.zfor(s, 200, 365, scale=1.9)
        demo = tag("示例链接 · 是假的，不能用", RED, size=22)
        lk = VGroup(T("https://sub.example.com/api/v1/", size=24, color="#3C4350"), T("client/subscribe?token=7f3a9c2e5b", size=24, color="#3C4350")).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        dl = VGroup(demo, lk).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(LEFT * 3.6 + DOWN * 1.0)
        self.say("i03", FadeIn(n, shift=RIGHT * 0.3), after=self.tap_at(h["copy"]),
                 seq=[(1.0, [FadeIn(z1)]), (2.6, self.swap(s2) + self.clear_taps()), (5.0, [Create(self.box(h2["one"], ORANGE))]), (7.0, [FadeOut(z1), FadeIn(dl)])])
        self.clean_extras()

        # i04 data permission
        s, h = ios_home()
        self.play(*self.swap(s), run_time=0.35)
        al, bt = ios_alert(s, "允许“Shadowrocket”使用无线数据？", "关闭后，App 可能无法正常联网。", ["不允许", "无线局域网与蜂窝网络"], primary=1)
        al.move_to(s.base)
        n = self.note(None, ["国行 iPhone 第一次打开会问", "选「无线局域网与蜂窝网络」", "点了「不允许」就连不上"], color=ORANGE)
        bx = self.box(bt[1], GREEN)
        z = self.zfor(s, 280, 400, only=al[1:], scale=1.9)
        self.say("i04", FadeIn(al), FadeIn(n, shift=RIGHT * 0.3), seq=[(1.2, [FadeIn(z)]), (2.5, [Create(bx)])])
        self.clean_extras()

        # i05 + -> 类型 -> Subscribe
        n = self.note(2, ["添加订阅", "首页右上角「+」", "点「类型」→ 选 Subscribe"])
        sa, ha = ios_add()
        st, ht = ios_types()
        z1 = self.zfor(s, 40, 90, scale=2.2)
        z2 = self.zfor(st, 120, 270, scale=1.9)
        self.say("i05", FadeIn(n, shift=RIGHT * 0.3), *self.tap_at(h["right"]),
                 seq=[(0.7, [FadeIn(z1)]), (1.6, self.swap(sa) + self.clear_taps()), (2.6, self.tap_at(ha["type"])), (3.4, self.swap(st) + self.clear_taps() + [FadeOut(z1)]), (4.0, [FadeIn(z2)] + self.tap_at(ht["Subscribe"]))])
        self.clean_extras()
        off = pic("sr/shot3.png", 4.6)
        offg = Group(framed(off), tag("官方截图：Type 列表里的 Subscribe", MUTED, size=20)).arrange(DOWN, buff=0.12).move_to(LEFT * 3.4 + DOWN * 0.2)
        self.play(FadeIn(offg, shift=UP * 0.2), run_time=0.4)
        self.wait(1.4)
        self.play(FadeOut(offg), run_time=0.3)

        # i06 paste URL, note, save
        s1, h1 = ios_add("Subscribe")
        self.play(*self.swap(s1), run_time=0.35)
        n = self.note(None, ["URL：长按 → 粘贴", "备注：随便写，比如机场名", "右上角「保存」（英文 Done）"])
        bub = VGroup(RoundedRectangle(corner_radius=0.08, width=0.9, height=0.4, stroke_width=0).set_fill("#2B2F36", 1), T("粘贴", size=20, color=WHITE))
        bub[1].move_to(bub[0])
        bub.next_to(h1["urlv"], UP, buff=0.08)
        s2, h2 = ios_add("Subscribe", url=True)
        s3, h3 = ios_add("Subscribe", url=True, note=True)
        z1 = self.zfor(s3, 160, 256, scale=1.9)
        z2 = self.zfor(s3, 40, 90, scale=2.2)
        self.say("i06", FadeIn(n, shift=RIGHT * 0.3), *self.tap_at(h1["urlv"]),
                 seq=[(1.0, [FadeIn(bub, scale=0.5)]), (2.0, self.swap(s2) + [FadeOut(bub)] + self.clear_taps()), (4.0, self.swap(s3) + [FadeIn(z1)]), (6.0, self.tap_at(h3["right"]) + [FadeOut(z1), FadeIn(z2)])])
        self.clean_extras()

        # i07 subscription appears
        s, h = ios_home(sub=True)
        n = self.note(None, ["首页出现订阅和节点", "空的？", "· 链接没复制完整", "· 换个网络再试"], color=BLUE)
        z = self.zfor(s, 240, 360, scale=1.9)
        self.say("i07", *self.swap(s), FadeIn(n, shift=RIGHT * 0.3), after=[FadeIn(z)])
        self.clean_extras()

        # i08 connectivity test + select
        n = self.note(3, ["点「连通性测试」", "数字越小越快", "超时的不要选", "点节点 → 出现小圆点"])
        s2, h2 = ios_home(sub=True, tested=True)
        s3, h3 = ios_home(sub=True, tested=True, sel=0)
        z1 = self.zfor(s2, 262, 410, scale=1.7)
        z2 = self.zfor(s3, 262, 314, scale=2.3)
        self.say("i08", FadeIn(n, shift=RIGHT * 0.3), *self.tap_at(h["test"]),
                 seq=[(2.0, self.swap(s2) + self.clear_taps()), (2.8, [FadeIn(z1)]), (6.5, self.tap_at(h3["nodes"][0])), (7.2, self.swap(s3) + [FadeOut(z1), FadeIn(z2)])])
        self.clean_extras()

        # i09 routing
        n = self.note(4, ["「全局路由」默认是「配置」", "不用改"])
        sr, hr = ios_routing()
        z = self.zfor(sr, 108, 284, scale=1.7)
        self.say("i09", FadeIn(n, shift=RIGHT * 0.3), *self.tap_at(h3["route"]),
                 seq=[(1.2, self.swap(sr) + self.clear_taps()), (2.2, [FadeIn(z)])])
        self.clean_extras()

        # i10 toggle -> VPN alert -> passcode
        s, h = ios_home(sub=True, tested=True, sel=0)
        n = self.note(5, ["打开最上面的开关", "「想添加 VPN 配置」→ 允许", "再输一次锁屏密码"])
        al, bt = ios_alert(s, "“Shadowrocket”想添加VPN配置", "使用 VPN 时，iPhone 上的所有网络活动可能被过滤或监视。", ["不允许", "允许"], primary=1)
        al.move_to(PHONE_POS)
        sp, _ = ios_passcode()
        z = self.zfor(s, 280, 400, only=al[1:], scale=1.9)
        self.say("i10", *self.swap(s), FadeIn(n, shift=RIGHT * 0.3), seq=[(1.4, self.tap_at(h["toggle"])), (2.4, [FadeIn(al), FadeIn(z)] + self.clear_taps()), (4.0, self.tap_at(bt[1])), (5.0, [FadeOut(al)] + self.swap(sp) + self.clear_taps())])
        self.clean_extras()

        # i11 connected
        s, h = ios_home(sub=True, tested=True, sel=0, on=True)
        scc, hcc = ios_cc()
        n = self.note(None, ["开关变绿 = 连上了", "全面屏：右上角下拉", "控制中心顶上有 VPN", "不用时把开关关掉"], color=GREEN)
        z = self.zfor(s, 96, 150, scale=2.3)
        yt = Group(logo("youtube-icon", 0.9), logo("google-icon", 0.9), check(GREEN, 0.6)).arrange(RIGHT, buff=0.35).move_to(LEFT * 3.6 + DOWN * 1.3)
        self.say("i11", *self.swap(s), FadeIn(n, shift=RIGHT * 0.3), seq=[(0.6, [FadeIn(z)]), (2.4, self.swap(scc) + [FadeOut(z)]), (3.4, [Create(self.box(hcc["vpn"], GREEN))]), (5.4, self.swap(ios_home(sub=True, tested=True, sel=0, on=True)[0]) + [FadeIn(yt)])])
        self.clean_extras()

        # i12 settings intro
        s, h = ios_settings()
        c = VGroup(pill("设置", PURPLE, size=30), T("绝大部分保持默认，只看两处", size=34, weight=BOLD)).arrange(RIGHT, buff=0.3).move_to(LEFT * 3.6 + UP * 1.2)
        if c.width > 6.4:
            c.set_width(6.4)
        self.say("i12", *self.swap(s), FadeIn(c, shift=RIGHT * 0.3), after=self.tap_at(h["tab"]))
        self.clean_extras()

        # i13 delay test method
        n = self.note(1, ["「延迟测试方法」", "不少机场建议选 CONNECT", "不改也能用"], color=PURPLE)
        z = self.zfor(s, 145, 215, scale=2.2)
        offz = zoom("sr/shot8.png", (0, 560, 1242, 960), 5.6, "sr_testmethod")
        offg = Group(offz, tag("官方截图（英文：Test Method）", MUTED, size=20)).arrange(DOWN, buff=0.1).move_to(LEFT * 3.6)
        offg.align_to(UP * -0.35, UP)
        self.say("i13", FadeIn(n, shift=RIGHT * 0.3), after=[FadeIn(z), Create(self.box(VGroup(h["method"], h["mv"]), GREEN))], seq=[(4.2, [FadeOut(z), FadeIn(offg, shift=UP * 0.2)])])
        self.clean_extras()

        # i14 server subscription
        s2, h2 = ios_settings(scrolled=True)
        s3, h3 = ios_subs(False)
        s4, h4 = ios_subs(True)
        n = self.note(2, ["设置往下翻 →「服务器订阅」", "打开「打开时更新」", "节点会自动刷新"], color=PURPLE)
        z = self.zfor(s4, 104, 200, scale=2.0)
        self.say("i14", *self.swap(s2), FadeIn(n, shift=RIGHT * 0.3), seq=[(1.6, self.tap_at(h2["subs"])), (2.6, self.swap(s3) + self.clear_taps()), (3.8, self.tap_at(h3["tg"])), (4.4, self.swap(s4) + [FadeIn(z)])])
        self.clean_extras()

        # i15 manual update via (i)
        s, h = ios_home(sub=True, tested=True, sel=0)
        se, he = ios_add("Subscribe", url=True, note=True, title="编辑订阅", right="完成")
        n = self.note(None, ["手动更新：", "点订阅右边的 ⓘ → 「完成」", "代理、隧道等高级选项不用动"], color=BLUE)
        z = self.zfor(s, 240, 275, scale=2.4)
        self.say("i15", *self.swap(s), FadeIn(n, shift=RIGHT * 0.3), seq=[(0.6, [FadeIn(z)]), (0.8, self.tap_at(h["info"])), (1.8, self.swap(se) + self.clear_taps()), (3.0, self.tap_at(he["right"])), (4.2, self.swap(ios_home(sub=True, tested=True, sel=0)[0]) + self.clear_taps())])
        self.clean_extras()
        self.play(FadeOut(self.scr.g), FadeOut(self.frame), run_time=0.4)
        self.scr = None
        self.frame = None

        # i16 troubleshooting
        ttl = B("连不上？按顺序排查", size=48).to_edge(UP, buff=0.8)
        items = ["换一个节点", "更新一次订阅", "机场后台：套餐到期了吗？流量用完了吗？"]
        rows = VGroup(*[VGroup(step_badge(i + 1, BLUE), T(x, size=36)).arrange(RIGHT, buff=0.35) for i, x in enumerate(items)]).arrange(DOWN, aligned_edge=LEFT, buff=0.5).next_to(ttl, DOWN, buff=0.7)
        self.say("i16", FadeIn(ttl), seq=[(1.6 + i * 1.6, [FadeIn(rows[i], shift=RIGHT * 0.3)]) for i in range(3)])
        self.clear()

        # i17 keep link private
        k = icon("key", ORANGE, 1.4)
        lk = T("https://sub.example.com/…token=███████", size=30, color=INK)
        g = Group(k, VGroup(B("订阅链接 = 账号密码", size=44, color=ORANGE), lk, T("别发给别人，发截图也要打码", size=32, color=MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.3)).arrange(RIGHT, buff=0.6).shift(UP * 0.6)
        self.say("i17", FadeIn(g, shift=UP * 0.3))
        self.wait(0.5)
        self.clear()
