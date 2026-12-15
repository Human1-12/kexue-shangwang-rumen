from phone_ios import *

NG_NODES = [("港", "香港 01", "86 ms", GREEN), ("日", "日本 02", "112 ms", GREEN), ("新", "新加坡 03", "148 ms", ORANGE), ("美", "美国 04", "-1 ms", RED), ("港", "香港 05", "95 ms", GREEN)]
NG_BAR = "#ECE6F0"


def ng_status(s, key=False):
    s.rect(0, 0, PW, 28, NG_BG)
    s.text("9:41", 16, 14, 12, INK, bold=True)
    bx = PW - 18
    s.rect(bx - 20, 9, 20, 10, INK, r=2, op=0.85)
    for i in range(4):
        s.rect(bx - 48 + i * 5, 17 - (i + 1) * 2.4, 3.4, (i + 1) * 2.4, INK)
    if key:
        return s.img(icon("key", INK, 1.0), 60, 14, 12)


def ng_topbar(s, title, left="menu", actions=("search", "+", "more")):
    s.rect(0, 28, PW, 56, NG_BG)
    h = {}
    if left == "menu":
        h["left"] = s.add(VGroup(*[Line(s.p(14, 49 + i * 6), s.p(30, 49 + i * 6), color=INK, stroke_width=2.6) for i in range(3)]))
        tx = 48
    elif left == "back":
        h["left"] = s.add(VMobject(stroke_color=INK, stroke_width=2.6).set_points_as_corners([s.p(24, 48), s.p(16, 56), s.p(24, 64)]))
        tx = 48
    else:
        tx = 16
    h["title"] = s.text(title, tx, 56, 18, INK)
    x = PW - 18
    for a in reversed(actions):
        if a == "more":
            h["more"] = s.add(VGroup(*[Dot(s.p(x, 49 + i * 7), radius=1.8 * s.k, color=INK) for i in range(3)]))
        elif a == "+":
            h["+"] = s.add(VGroup(Line(s.p(x - 8, 56), s.p(x + 8, 56), color=INK, stroke_width=2.6), Line(s.p(x, 48), s.p(x, 64), color=INK, stroke_width=2.6)))
        elif a == "search":
            h["search"] = s.add(VGroup(Circle(radius=5.5 * s.k, stroke_color=INK, stroke_width=2.4).move_to(s.p(x - 1, 55)), Line(s.p(x + 3, 59), s.p(x + 8, 64), color=INK, stroke_width=2.4)))
        elif a == "check":
            h["check"] = s.add(VMobject(stroke_color=INK, stroke_width=2.8).set_points_as_corners([s.p(x - 8, 56), s.p(x - 3, 62), s.p(x + 8, 49)]))
        elif a == "del":
            h["del"] = s.rect(x - 6, 48, 12, 15, NG_BG, r=2, stroke=INK, sw=2.2)
        x -= 40
    return h


def ng_main(sub=False, tested=False, sel=None, state="off"):
    s = Scr(bg=NG_BG)
    key = state != "off"
    ng_status(s, key)
    h = ng_topbar(s, "配置项")
    y = 92
    h["nodes"] = []
    if sub:
        h["tab"] = s.text("示例机场", 26, y + 12, 13, NG_PRI, bold=True)
        s.rect(16, y + 26, 70, 3, NG_PRI)
        s.line(0, y + 29, PW, "#DAD4E0")
        y += 40
        for i, (fk, nm, dl, col) in enumerate(NG_NODES):
            yy = y + i * 64
            s.rect(10, yy, PW - 20, 56, WHITE, r=12)
            if sel == i:
                s.rect(10, yy + 8, 5, 40, NG_PRI, r=2)
            s.img(flag(fk), 34, yy + 18, 15)
            t = s.text(nm, 48, yy + 18, 14.5, INK)
            s.text("Trojan · 103.***.***.12", 24, yy + 40, 10.5, MUTED)
            if tested:
                s.text(dl, PW - 24, yy + 18, 12.5, col, bold=True, anchor="r")
            h["nodes"].append(t)
    else:
        s.text("暂无配置，点右上角「+」或侧边菜单「订阅分组」", PW / 2, 300, 11, MUTED, anchor="c")
    by = PH - 64
    s.rect(0, by, PW, 64, NG_BAR)
    msg = {"off": "未连接", "on": "已连接。点击检查连接。", "ok": "连接成功：延时 238 ms"}[state]
    h["status"] = s.text(msg, 18, by + 32, 13, INK)
    fab = s.rect(PW - 76, by + 6, 56, 52, NG_PRI if state == "off" else "#B3261E", r=16)
    if state == "off":
        tri = Polygon(s.p(PW - 54, by + 20), s.p(PW - 54, by + 44), s.p(PW - 36, by + 32), stroke_width=0).set_fill(WHITE, 1)
    else:
        tri = Square(side_length=16 * s.k, stroke_width=0).set_fill(WHITE, 1).move_to(s.p(PW - 48, by + 32))
    s.add(tri)
    h["fab"] = fab
    return s, h


def ng_drawer(base):
    s, h = base
    dim = Rectangle(width=s.w, height=s.h, stroke_width=0).set_fill(BLACK, 0.35).move_to(s.base)
    s.add(dim)
    s.ov = len(s.g)
    s.rect(0, 0, PW * 0.78, PH, "#F7F2FA", r=0)
    s.img(logo("v2rayng", 1.0), 40, 60, 40)
    s.text("v2rayNG", 70, 60, 17, INK, bold=True)
    items = ["订阅分组", "分应用设置", "路由设置", "资源文件", "设置", None, "推广", "Logcat", "检查更新", "备份 & 还原", "关于"]
    y = 110
    hh = {}
    for it in items:
        if it is None:
            s.line(16, y + 6, PW * 0.78 - 16, "#CAC4D0")
            y += 14
            continue
        s.rect(28, y + 8, 14, 14, "#F7F2FA", r=3, stroke="#49454F", sw=1.8)
        hh[it] = s.text(it, 56, y + 15, 14, INK)
        y += 42
    return s, hh


def ng_subs(has=False):
    s = Scr(bg=NG_BG)
    ng_status(s)
    h = ng_topbar(s, "订阅分组", left="back", actions=("+",))
    if has:
        s.rect(10, 96, PW - 20, 70, WHITE, r=12)
        h["item"] = s.text("示例机场", 26, 116, 15, INK, bold=True)
        s.text("https://sub.example.com/api/v1/…", 26, 140, 11, MUTED)
    return s, h


def ng_subedit(url=False, note=False, auto=False):
    s = Scr(bg=NG_BG)
    ng_status(s)
    h = ng_topbar(s, "订阅分组", left="back", actions=("del", "check"))
    y = 96
    fields = [("备注", "示例机场" if note else ""), ("URL（可选）", "https://sub.example.com/api/v1/cl…" if url else ""), ("User Agent", ""), ("请求头（JSON 格式）", ""), ("别名正则过滤", "")]
    for lab, val in fields:
        s.rect(14, y, PW - 28, 44, NG_BG, r=6, stroke="#79747E", sw=1.4)
        if val:
            s.rect(22, y - 6, len(lab) * 11 + 8, 12, NG_BG)
            s.text(lab, 26, y, 10, "#49454F")
            t = s.text(val, 26, y + 23, 13, INK)
        else:
            t = s.text(lab, 26, y + 22, 13, "#49454F")
        h[lab] = t
        y += 54
    h["en"], _ = s.text("启用更新", 16, y + 18, 14, INK), None
    s.toggle(PW - 40, y + 18, True, NG_PRI)
    y += 44
    h["auto"] = s.text("启用自动更新", 16, y + 18, 14, INK)
    h["autotg"] = s.toggle(PW - 40, y + 18, auto, NG_PRI)
    y += 44
    s.rect(14, y + 4, PW - 28, 44, NG_BG, r=6, stroke="#79747E", sw=1.4)
    s.rect(22, y - 2, 196, 12, NG_BG)
    s.text("自动更新间隔（分钟，最小值 15）", 26, y + 4, 10, "#49454F")
    h["interval"] = s.text("1440", 26, y + 27, 13, INK)
    return s, h


def ng_menu(base):
    s, h = base
    w = 210
    x = PW - w - 8
    s.ov = len(s.g)
    items = ["服务重启", "删除配置", "删除重复配置", "删除无效配置", "将配置导出至剪贴板", "定位所选配置", "按测试结果排序", "测试 TCP 延迟（TCPing）", "测试真连接延迟", "更新订阅", "更新订阅（更多）"]
    s.rect(x, 40, w, 20 + len(items) * 38, "#F3EDF7", r=8)
    hh = {}
    for i, it in enumerate(items):
        hh[it] = s.text(it, x + 16, 60 + i * 38 + 8, 13.5, INK)
    return s, hh


def ng_routing():
    s = Scr(bg=NG_BG)
    ng_status(s)
    ng_topbar(s, "路由设置", left="back", actions=("+", "more"))
    s.text("域名策略：IPIfNonMatch", 16, 104, 12, MUTED)
    rules = [("阻断udp443", "block"), ("代理Google", "proxy"), ("绕过局域网IP", "direct"), ("绕过局域网域名", "direct"), ("绕过中国公共DNSIP", "direct"), ("绕过中国公共DNS域名", "direct"), ("绕过中国IP", "direct"), ("绕过中国域名", "direct")]
    h = {}
    for i, (r, tg) in enumerate(rules):
        y = 122 + i * 56
        s.rect(10, y, PW - 20, 48, WHITE, r=10)
        h[r] = s.text(r, 24, y + 24, 13.5, INK)
        col = {"block": RED, "proxy": BLUE, "direct": GREEN}[tg]
        s.text(tg, PW - 24, y + 24, 12, col, bold=True, anchor="r")
    return s, h


def ng_perapp():
    s = Scr(bg=NG_BG)
    ng_status(s)
    ng_topbar(s, "分应用设置", left="back", actions=("search", "more"))
    h = {}
    h["en"] = s.text("启用分应用", 16, 110, 14, INK)
    h["tg"] = s.toggle(PW - 40, 110, False, NG_PRI)
    s.text("绕行模式", 16, 152, 14, INK)
    s.toggle(PW - 40, 152, False, NG_PRI)
    for i, n in enumerate(["浏览器", "微信", "支付宝", "银行", "地图"]):
        y = 188 + i * 48
        s.rect(16, y + 8, 30, 30, "#D8D2E8", r=8)
        s.text(n, 58, y + 23, 13.5, "#9A96A3")
        s.rect(PW - 36, y + 15, 16, 16, NG_BG, r=3, stroke="#B0ACB8", sw=1.6)
    return s, h


def ng_web():
    s = Scr(bg=WHITE)
    ng_status(s)
    s.rect(12, 34, PW - 24, 32, "#EEEEF2", r=16)
    s.text("sub.example.com", PW / 2, 50, 12, MUTED, anchor="c")
    s.text("示例机场 · 一键订阅", 18, 92, 16, INK, bold=True)
    h = {}
    opts = [("通用订阅 / V2Ray 订阅", True), ("Clash / Clash Meta 订阅", False), ("Shadowrocket 订阅", False)]
    for i, (o, good) in enumerate(opts):
        y = 118 + i * 54
        r = s.rect(14, y, PW - 28, 44, "#EAF1FE" if good else WHITE, r=8, stroke=BLUE if good else "#C9CED8")
        s.text(o, 28, y + 22, 13.5, BLUE if good else INK, bold=good)
        s.text("复制", PW - 28, y + 22, 13, BLUE, anchor="r")
        h[i] = r
    return s, h


def gh_release(expanded=False):
    s = Scr(bg=WHITE)
    ng_status(s)
    s.rect(12, 34, PW - 24, 32, "#EEEEF2", r=16)
    s.text("github.com/2dust/v2rayNG/releases", PW / 2, 50, 11, MUTED, anchor="c")
    s.rect(0, 74, PW, 44, "#F6F8FA")
    s.img(logo("github-icon", 1.0), 26, 96, 20)
    s.text("2dust / v2rayNG", 44, 96, 14, INK, bold=True)
    s.text("Releases", 16, 140, 16, INK, bold=True)
    s.text("v2rayNG 2.4.6", 16, 172, 15, INK, bold=True)
    s.rect(130, 163, 48, 18, WHITE, r=9, stroke=GREEN, sw=1.4)
    s.text("Latest", 154, 172, 10, GREEN, anchor="c")
    h = {}
    h["assets"] = s.text("▸ Assets" if not expanded else "▾ Assets", 16, 212, 14, INK, bold=True)
    if expanded:
        files = ["v2rayNG_2.4.6_arm64-v8a.apk", "v2rayNG_2.4.6_armeabi-v7a.apk", "v2rayNG_2.4.6_universal.apk", "v2rayNG_2.4.6_x86.apk", "v2rayNG_2.4.6_x86_64.apk", "Source code (zip)"]
        for i, f in enumerate(files):
            y = 232 + i * 40
            s.rect(10, y, PW - 20, 36, "#F6F8FA", r=6)
            h[i] = s.text(f, 20, y + 18, 11.5, BLUE if i < 5 else MUTED)
    return s, h


def and_install(step=0):
    s = Scr(bg="#F3F3F3")
    ng_status(s)
    h = {}
    if step == 0:
        dim = s.rect(0, 0, PW, PH, BLACK, op=0.25)
        s.ov = len(s.g)
        s.rect(20, 230, PW - 40, 170, WHITE, r=18)
        s.text("v2rayNG_2.4.6_arm64-v8a.apk", PW / 2, 262, 13, INK, bold=True, anchor="c")
        s.text("出于安全考虑，已禁止你的手机", PW / 2, 300, 12, "#44474F", anchor="c")
        s.text("安装来自此来源的未知应用", PW / 2, 320, 12, "#44474F", anchor="c")
        s.text("取消", 120, 370, 14, NG_PRI, bold=True, anchor="c")
        h["set"] = s.text("设置", 230, 370, 14, NG_PRI, bold=True, anchor="c")
    elif step == 1:
        s.text("安装未知应用", 20, 64, 18, INK)
        s.img(logo("chrome", 1.0), 40, 120, 30)
        s.text("浏览器", 66, 120, 15, INK)
        s.text("允许来自此来源的应用", 20, 178, 14, INK)
        h["tg"] = s.toggle(PW - 40, 178, True, NG_PRI)
    else:
        s.img(logo("v2rayng", 1.0), PW / 2, 200, 72)
        s.text("v2rayNG", PW / 2, 260, 17, INK, bold=True, anchor="c")
        s.text("要安装此应用吗？", PW / 2, 300, 13, "#44474F", anchor="c")
        h["ok"] = s.text("安装", 240, 560, 15, NG_PRI, bold=True, anchor="c")
        s.text("取消", 100, 560, 15, NG_PRI, bold=True, anchor="c")
    return s, h


def and_battery(step=0):
    s = Scr(bg="#F3F3F3")
    ng_status(s)
    h = {}
    if step == 0:
        s.text("应用信息", 20, 64, 18, INK)
        s.img(logo("v2rayng", 1.0), PW / 2, 120, 50)
        s.text("v2rayNG", PW / 2, 166, 15, INK, anchor="c")
        for i, n in enumerate(["通知", "权限", "存储和缓存", "电池", "打开方式"]):
            y = 196 + i * 52
            s.rect(14, y, PW - 28, 46, WHITE, r=10)
            t = s.text(n, 30, y + 23, 14, INK)
            h[n] = t
    else:
        s.text("电池", 20, 64, 18, INK)
        for i, (n, d) in enumerate([("无限制", "后台运行不受限制，可能更耗电"), ("优化", "根据使用情况优化（默认）"), ("受限", "后台运行受限")]):
            y = 100 + i * 64
            s.rect(14, y, PW - 28, 56, WHITE, r=10)
            s.add(Circle(radius=8 * s.k, stroke_color=NG_PRI, stroke_width=2).set_fill(NG_PRI, 1 if i == 0 else 0).move_to(s.p(34, y + 28)))
            t = s.text(n, 52, y + 20, 14, INK)
            s.text(d, 52, y + 39, 10.5, MUTED)
            h[n] = t
    return s, h


class PhoneNG(PhoneBase):
    def construct(self):
        # g01 title
        t = B("安卓篇 · v2rayNG 实操", size=68, color=NG_PRI).shift(UP * 1.6)
        sub = T("免费、开源、中文界面 · 从下载到连上一步步演示", size=34, color=MUTED).next_to(t, DOWN, buff=0.3)
        a = Group(logo("v2rayng", 1.4), T("+", size=60, color=MUTED), icon("link", BLUE, 1.0)).arrange(RIGHT, buff=0.5).next_to(sub, DOWN, buff=0.6)
        la = VGroup(T("v2rayNG", size=28).next_to(a[0], DOWN, buff=0.2), T("订阅链接（示例）", size=28).next_to(a[2], DOWN, buff=0.2))
        shi = T("画面是按官方截图重画的示意图，以实际界面为准", size=24, color=MUTED).to_edge(UP, buff=0.45)
        self.sfx("whoosh", -8)
        self.say("g01", FadeIn(t, scale=1.1), FadeIn(sub, shift=UP * 0.2), after=[FadeIn(a, shift=UP * 0.3), FadeIn(la), FadeIn(shi)])
        self.clear()

        # g02 GitHub release page
        s, h = gh_release()
        self.put(s)
        n = self.note(1, ["下载：GitHub 发布页", "github.com/2dust/v2rayNG", "Releases → 最新版 → Assets"], color=NG_PRI)
        s2, h2 = gh_release(True)
        z = self.zfor(s, 76, 225, scale=1.8)
        self.say("g02", FadeIn(n, shift=RIGHT * 0.3), seq=[(1.5, [FadeIn(z)]), (5.0, self.tap_at(h["assets"])), (5.8, self.swap(s2) + self.clear_taps())])
        self.clean_extras()

        # g03 which apk
        n = self.note(None, ["认准 apk 结尾", "大多数手机：arm64-v8a", "分不清：universal（通用，大一点）"], color=GREEN)
        z = self.zfor(s2, 228, 352, scale=1.6)
        b1 = self.box(h2[0], GREEN)
        b2 = self.box(h2[2], BLUE)
        self.say("g03", FadeIn(n, shift=RIGHT * 0.3), FadeIn(z), seq=[(1.2, [Create(b1)]), (3.8, [Create(b2)])])
        self.clean_extras()

        # g04 install
        si, hi = and_install(0)
        si1, hi1 = and_install(1)
        si2, hi2 = and_install(2)
        n = self.note(None, ["GitHub 打不开：多刷新几次", "别去来路不明的网站下载", "提示禁止安装 → 设置 → 允许", "再回来点「安装」"], color=ORANGE)
        self.say("g04", FadeIn(n, shift=RIGHT * 0.3), seq=[(3.6, self.swap(si)), (4.2, [FadeIn(self.zfor(si, 225, 405, scale=1.6))]), (5.0, self.tap_at(hi["set"])), (5.8, self.swap(si1) + self.clear_taps()), (7.2, self.swap(si2)), (8.2, self.tap_at(hi2["ok"]))])
        self.clean_extras()

        # g05 copy V2Ray subscription
        s, h = ng_web()
        n = self.note(2, ["复制订阅链接", "选「通用订阅 / V2Ray 订阅」", "别选 Clash 的（读不了）"], color=NG_PRI)
        z = self.zfor(s, 112, 280, scale=1.6)
        x1 = xmark(RED, 0.4)
        self.say("g05", *self.swap(s), FadeIn(n, shift=RIGHT * 0.3), seq=[(1.0, [FadeIn(z)]), (2.6, self.tap_at(h[0])), (4.6, [FadeIn(x1.move_to(z.get_right() + LEFT * 0.4 + DOWN * 0.05))])])
        self.clean_extras()

        # g06 open drawer -> 订阅分组
        sm, hm = ng_main()
        sd, hd = ng_drawer(ng_main())
        n = self.note(3, ["打开 v2rayNG", "左上角三条横线 → 侧边菜单", "选「订阅分组」"], color=NG_PRI)
        z = self.zfor(sd, 96, 240, scale=1.8)
        self.say("g06", *self.swap(sm), FadeIn(n, shift=RIGHT * 0.3), seq=[(1.4, self.tap_at(hm["left"])), (2.2, self.swap(sd) + self.clear_taps()), (2.8, [FadeIn(z)]), (3.6, self.tap_at(hd["订阅分组"]))])
        self.clean_extras()

        # g07 add subscription
        ss, hs = ng_subs()
        se0, he0 = ng_subedit()
        se1, he1 = ng_subedit(url=True)
        se2, he2 = ng_subedit(url=True, note=True)
        n = self.note(None, ["右上角「+」", "备注：随便写", "URL：长按粘贴订阅链接", "「启用更新」保持打开 → 右上角 ✓"], color=NG_PRI)
        z = self.zfor(se2, 88, 210, scale=1.7)
        z2 = self.zfor(se2, 360, 404, scale=2.2)
        self.say("g07", *self.swap(ss), FadeIn(n, shift=RIGHT * 0.3), seq=[(0.8, self.tap_at(hs["+"])), (1.5, self.swap(se0) + self.clear_taps()), (2.8, self.swap(se1)), (4.2, self.swap(se2) + [FadeIn(z)]), (6.6, [FadeOut(z), FadeIn(z2)]), (8.2, self.tap_at(he2["check"]))])
        self.clean_extras()

        # g08 update subscription
        sm, hm = ng_main()
        smm, hmm = ng_menu(ng_main())
        s3, h3 = ng_main(sub=True)
        n = self.note(None, ["返回主界面", "右上角三个点 →「更新订阅」", "出现一排节点"], color=NG_PRI)
        z = self.zfor(smm, 350, 450, scale=1.8)
        self.say("g08", *self.swap(sm), FadeIn(n, shift=RIGHT * 0.3), seq=[(1.4, self.tap_at(hm["more"])), (2.0, self.swap(smm) + self.clear_taps() + [FadeIn(z)]), (3.0, self.tap_at(hmm["更新订阅"])), (4.0, self.swap(s3) + self.clear_taps() + [FadeOut(z)])])
        self.clean_extras()

        # g09 real delay test, select
        smm, hmm = ng_menu(ng_main(sub=True))
        s4, h4 = ng_main(sub=True, tested=True)
        s5, h5 = ng_main(sub=True, tested=True, sel=0)
        n = self.note(4, ["三个点 →「测试真连接延迟」", "毫秒数越小越快", "-1 ms = 不通，别选", "点一下节点 = 选中"], color=NG_PRI)
        z1 = self.zfor(smm, 355, 392, scale=2.0)
        z2 = self.zfor(s5, 130, 330, scale=1.4)
        self.say("g09", FadeIn(n, shift=RIGHT * 0.3), *self.tap_at(h3["more"]), seq=[(0.8, self.swap(smm) + self.clear_taps() + [FadeIn(z1)]), (1.8, self.tap_at(hmm["测试真连接延迟"])), (2.6, self.swap(s4) + self.clear_taps() + [FadeOut(z1)]), (6.4, self.tap_at(h4["nodes"][0])), (7.0, self.swap(s5) + [FadeIn(z2)])])
        self.clean_extras()

        # g10 start -> VPN request
        n = self.note(5, ["点右下角圆形按钮", "「连接请求」→ 确定"], color=NG_PRI)
        dlg, bt = md_dialog(s5, "连接请求", "v2rayNG 想要设置一个 VPN 连接，以便监控网络流量。请只在您信任该来源的情况下才接受。", ["取消", "确定"])
        dlg.move_to(PHONE_POS)
        z = self.zfor(s5, 270, 420, only=dlg[1:], scale=1.7)
        self.say("g10", FadeIn(n, shift=RIGHT * 0.3), seq=[(1.0, self.tap_at(h5["fab"])), (2.0, [FadeIn(dlg), FadeIn(z)] + self.clear_taps()), (4.8, self.tap_at(bt[1]))])
        self.clean_extras()

        # g11 connected + check
        s6, h6 = ng_main(sub=True, tested=True, sel=0, state="on")
        s7, h7 = ng_main(sub=True, tested=True, sel=0, state="ok")
        n = self.note(None, ["底部显示「已连接」", "状态栏出现钥匙 / VPN 图标", "点底部那行字 → 连接成功", "再点圆形按钮 = 断开"], color=GREEN)
        z1 = self.zfor(s6, PH - 66, PH, scale=1.9)
        z2 = self.zfor(s7, PH - 66, PH, scale=1.9)
        zk = self.zfor(s6, 0, 28, scale=3.0)
        self.say("g11", *self.swap(s6), FadeIn(n, shift=RIGHT * 0.3), seq=[(0.6, [FadeIn(z1)]), (2.4, [FadeOut(z1), FadeIn(zk)]), (4.4, self.tap_at(h6["status"]) + [FadeOut(zk)]), (5.2, self.swap(s7) + self.clear_taps() + [FadeIn(z2)])])
        self.clean_extras()

        # g12 settings intro
        c = VGroup(pill("设置", PURPLE, size=30), T("大部分保持默认，了解三处", size=34, weight=BOLD)).arrange(RIGHT, buff=0.3).move_to(LEFT * 3.6 + UP * 1.6)
        self.say("g12", FadeIn(c, shift=RIGHT * 0.3))
        self.clean_extras()

        # g13 routing default
        sd, hd = ng_drawer(ng_main(sub=True, tested=True, sel=0, state="on"))
        sr, hr = ng_routing()
        n = self.note(1, ["侧边菜单 →「路由设置」", "默认就是「绕过大陆」", "国内直连、国外代理，不用改"], color=PURPLE)
        z = self.zfor(sr, 96, 290, scale=1.5)
        self.say("g13", *self.swap(sd), FadeIn(n, shift=RIGHT * 0.3), seq=[(0.8, self.tap_at(hd["路由设置"])), (1.6, self.swap(sr) + self.clear_taps()), (2.6, [FadeIn(z)])])
        self.clean_extras()

        # g14 auto update
        ss, hs = ng_subs(True)
        se, he = ng_subedit(url=True, note=True, auto=False)
        se2, he2 = ng_subedit(url=True, note=True, auto=True)
        n = self.note(2, ["「订阅分组」→ 点开你的订阅", "打开「启用自动更新」", "间隔默认 1440 分钟 = 1 天", "不开也行：隔段时间手动更新"], color=PURPLE)
        z = self.zfor(se2, 360, 460, scale=1.8)
        self.say("g14", *self.swap(ss), FadeIn(n, shift=RIGHT * 0.3), seq=[(1.0, self.tap_at(hs["item"])), (1.8, self.swap(se) + self.clear_taps()), (3.0, self.tap_at(he["autotg"])), (3.6, self.swap(se2) + self.clear_taps() + [FadeIn(z)])])
        self.clean_extras()

        # g15 per-app proxy
        sp, hp = ng_perapp()
        n = self.note(3, ["侧边菜单 →「分应用设置」", "默认关着", "新手用不上，保持关闭"], color=PURPLE)
        z = self.zfor(sp, 90, 170, scale=2.0)
        self.say("g15", *self.swap(sp), FadeIn(n, shift=RIGHT * 0.3), after=[FadeIn(z)])
        self.clean_extras()

        # g16 battery
        sb, hb = and_battery(0)
        sb1, hb1 = and_battery(1)
        n = self.note(None, ["国产手机容易杀后台", "应用信息 → 电池 →「无限制」", "并允许后台运行", "各品牌叫法不一样"], color=ORANGE)
        z = self.zfor(sb1, 96, 170, scale=2.0)
        self.say("g16", *self.swap(sb), FadeIn(n, shift=RIGHT * 0.3), seq=[(2.2, self.tap_at(hb["电池"])), (3.0, self.swap(sb1) + self.clear_taps()), (4.0, [FadeIn(z)])])
        self.clean_extras()
        self.play(FadeOut(self.scr.g), FadeOut(self.frame), run_time=0.4)
        self.scr = None
        self.frame = None

        # g17 troubleshooting + privacy
        ttl = B("连不上？按顺序排查", size=48).to_edge(UP, buff=0.7)
        items = ["换个节点", "更新一次订阅", "看看套餐到期没有", "别同时开两个 VPN 软件"]
        rows = VGroup(*[VGroup(step_badge(i + 1, NG_PRI), T(x, size=34)).arrange(RIGHT, buff=0.35) for i, x in enumerate(items)]).arrange(DOWN, aligned_edge=LEFT, buff=0.38).next_to(ttl, DOWN, buff=0.5)
        k = Group(icon("key", ORANGE, 0.8), B("订阅链接 = 账号密码，别发给别人", size=34, color=ORANGE)).arrange(RIGHT, buff=0.3).next_to(rows, DOWN, buff=0.5)
        self.say("g17", FadeIn(ttl), seq=[(0.8 + i * 1.2, [FadeIn(rows[i], shift=RIGHT * 0.3)]) for i in range(4)] + [(6.5, [FadeIn(k, shift=UP * 0.2)])])
        self.wait(0.6)
        self.clear()
