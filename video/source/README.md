# 讲解视频源码（底层原理 + 看懂篇 + 动手篇 + 苹果篇 + 安卓篇）

- `narration.json`：全部配音稿，每段一个编号（e1=网络基础，a1–a9=概念部分，c5–c7=客户端实操，p01–p16=底层原理，i01–i17=苹果篇，g01–g17=安卓篇）。
- `script3.py`：共用的画面样式和概念部分场景（A1Wall…A8End）；`ep1.py`：网络基础（E1Basics）；`series.py`：系列片头、各小节卡（SecA1–A4、SecB1–B4）、动手篇标题、三段客户端实操（C5Clash、C6V2rayN、C7Mobile）。
- `examples.py`：看图例题篇（ExamplesVid），截图在 `shots/ex/`，来自 NodeSeek 网友公开帖子（出处见第 10 章），版权归原作者。
- `principle.py`：底层原理篇（PrincipleVid：服务器、虚拟机、VPS，VPN / 机场 / 自建对比）。
- `phone_ui.py`：手机界面画法（状态栏、列表行、开关、弹窗等）；`phone_ios.py`：苹果篇（PhoneIOS，小火箭界面按 App Store 官方截图和机场教程里的中文界面重画）；`phone_ng.py`：安卓篇（PhoneNG，v2rayNG 界面文字取自其 2.4.6 版源码的中文字符串）。视频里的订阅链接、机场和节点都是假的示例。
- `durations.json`：各段配音（变速后）的时长 + 0.3 秒，画面按它对齐。
- `shots/`：真实截图。Clash Verge Rev、FlClash 来自各自官方 GitHub 仓库；小火箭来自其美区 App Store 页面。版权归各自所有者，仅用于教学指认。v2rayN 官方没有截图，视频里是按其源码中的菜单名画的示意图。
- `logos/`、`fluent/`、`icons/`：品牌图标（SVG Logos，CC0；各应用图标归其所有者）、微软 Fluent Emoji（MIT）、Tabler Icons（MIT）、Twemoji（CC BY 4.0）。
- `sfx/`、`bgm/make_bgm.py`：程序合成的音效和背景音乐。
- `compose_ep.py`：按字幕时间点放置配音，混入音效和背景音乐（说话时自动压低），拼成一个视频。

重新生成：

1. 用 edge-tts（zh-CN-YunxiNeural，语速 +8%）为每段生成 `audio/<编号>.mp3`；再用 ffmpeg `atempo` 变速放进 `audio_fast/`（概念部分 1.12 倍，客户端实操 1.05 倍），把时长写入 `durations.json`；
2. `cd bgm && python3 make_bgm.py && cd ..`；
3. `SERIES=1 manim -r 1920,1080 --fps 30 series.py <场景名>`；
4. 拼成两个视频：
   - 看懂篇：`python3 compose_ep.py out/kandong media/videos/series/1080p30 SeriesOpen SecA1 E1Basics SecA2 A1Wall A2Proxy SecA3 A3Airport A4Routes SecA4 A5Choose A6Start NextPartB`
   - 动手篇：`python3 compose_ep.py out/dongshou media/videos/series/1080p30 PartB SecB1 C5Clash SecB2 C6V2rayN SecB3 C7Mobile SecB4 A7Safe A9Learn A8End`
   - 苹果篇 / 安卓篇：`SERIES=1 manim -r 1920,1080 --fps 30 phone_ios.py PhoneIOS`（或 `phone_ng.py PhoneNG`），再 `python3 compose_ep.py out/ios media/videos/phone_ios/1080p30 PhoneIOS`（手机篇配音变速 1.05 倍）；
5. 首页能直接播放的版本要小于 10MB：720p、libx264 两遍编码（veryslow、tune animation），音频 AAC 48k 单声道。

需要 Noto Sans CJK SC 字体、ffmpeg、Manim Community 0.22、Pillow。
