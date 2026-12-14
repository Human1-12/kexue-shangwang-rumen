# 讲解视频源码（8 集系列版）

- `narration.json`：全部配音稿，每段一个编号（e1=第 1 集，a1–a9=概念部分，c5–c7=客户端实操）。
- `script3.py`：共用的画面样式和概念部分场景（A1Wall…A8End）；`ep1.py`：第 1 集网络基础；`series.py`：系列片头、每集片头/“下一集”卡、三集客户端实操（C5Clash、C6V2rayN、C7Mobile）。
- `durations.json`：各段配音（变速后）的时长 + 0.3 秒，画面按它对齐。
- `shots/`：真实截图。Clash Verge Rev、FlClash 来自各自官方 GitHub 仓库；小火箭来自其美区 App Store 页面。版权归各自所有者，仅用于教学指认。v2rayN 官方没有截图，视频里是按其源码中的菜单名画的示意图。
- `logos/`、`fluent/`、`icons/`：品牌图标（SVG Logos，CC0；各应用图标归其所有者）、微软 Fluent Emoji（MIT）、Tabler Icons（MIT）、Twemoji（CC BY 4.0）。
- `sfx/`、`bgm/make_bgm.py`：程序合成的音效和背景音乐。
- `compose_ep.py`：按字幕时间点放置配音，混入音效和背景音乐（说话时自动压低），拼成一集。

重新生成：

1. 用 edge-tts（zh-CN-YunxiNeural，语速 +8%）为每段生成 `audio/<编号>.mp3`；再用 ffmpeg `atempo` 变速放进 `audio_fast/`（概念部分 1.12 倍，客户端实操 1.05 倍），把时长写入 `durations.json`；
2. `cd bgm && python3 make_bgm.py && cd ..`；
3. `SERIES=1 manim -r 1920,1080 --fps 30 series.py <场景名>`；
4. `python3 compose_ep.py out/ep1 media/videos/series/1080p30 SeriesOpen Ep1Open E1Basics`（其余各集的场景顺序见仓库首页的分集表）。

需要 Noto Sans CJK SC 字体、ffmpeg、Manim Community 0.22、Pillow。
