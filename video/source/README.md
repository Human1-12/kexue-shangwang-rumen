# 讲解视频源码

- `narration.json`：配音稿（每段一个编号）。
- `script.py`：Manim 动画脚本，8 个场景，按 `durations.json`（各段配音时长）对齐。
- `compose.sh`：按 Manim 输出的字幕时间点放置各段配音，拼接成片。

重新生成：用 edge-tts（声音 zh-CN-YunxiNeural）为每段生成 `audio/<编号>.mp3` → 计算时长写入 `durations.json` → `manim -qh script.py S1Wall S2Proxy S3Airport S4Routes S5Choose S6Start S7Safe S8End` → `bash compose.sh`。
