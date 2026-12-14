# 讲解视频源码

- `narration.json`：配音稿（32 段，每段一个编号）。
- `script.py`：Manim 动画脚本，10 个场景，按 `durations.json`（各段配音时长 + 0.35 秒）对齐。
- `logos/`：油管、谷歌、电报、GitHub 等品牌图标（SVG Logos，CC0），由 SVG 转成 PNG。
- `fluent/`：微软 Fluent Emoji 立体图标（MIT）、背景图 bg.png、服务器图标（mkserver.py 生成）。
- `icons/`：Tabler Icons（MIT）和 Twemoji（CC BY 4.0）图标。
- `sfx/`：程序合成的音效；`bgm/make_bgm.py`：程序合成背景音乐（运行后生成 `bgm/bgm.wav`）。
- `compose.sh`：按 Manim 输出的字幕时间点放置各段配音，混入音效和背景音乐（说话时自动压低），拼接成片。

重新生成：

1. 用 edge-tts（声音 zh-CN-YunxiNeural，语速 +8%）为每段生成 `audio/<编号>.mp3`，计算时长写入 `durations.json`；
2. `cd bgm && python3 make_bgm.py && cd ..`；
3. `manim -qh script.py A0Intro A1Wall A2Proxy A3Airport A4Routes A5Choose A6Start A7Safe A9Learn A8End`；
4. `bash compose.sh`，得到 `final.mp4` 和 `final.srt`。

需要安装 Noto Sans CJK SC 字体、ffmpeg、Manim Community 0.22。
