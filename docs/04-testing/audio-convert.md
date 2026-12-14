# 音频格式转换 · 测试册

| ID | 步骤 | 期望 | 结果 |
|---|---|---|---|
| P0-1 | Web：选一个小 `.m4a`，点开始转换并下载 | 得到可播放的 `.mp3` | |
| P0-2 | CLI：`python -m app audio convert sample.m4a -o out.mp3` | 退出 0，产出文件体积 > 0 | |
| P0-3 | CLI：对 `.txt` 跑 convert（`--lang en`） | 退出非 0，提示 unsupported audio | |
| P0-4 | Web：拖入非 m4a | 页面提示请选 m4a，不发起成功转换 | |

验收必须打用户正在用的那个端口（常见 8765）。
