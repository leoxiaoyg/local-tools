# 音频格式转换说明书

面向要把录音或下载的 M4A 转成更通用 MP3 的人。文件只在本机处理。

网页入口：`/audio-convert.html`。命令行见 `docs/01-product/cli.md`。

## 1. 能做什么 / 不能做什么

| 做 | 不做 |
|---|---|
| M4A → MP3 | 其它音频互转（后续按需再加） |
| 单文件转换 | 批量 zip（首刀不做） |
| 本机 ffmpeg 转码 | 云端上传、在线转码 |

## 2. 网页怎么用

1. 打开 `/audio-convert.html`。
2. 拖入或选择 `.m4a` 文件。
3. 导出格式目前固定为 MP3。
4. 点「开始转换」，完成后下载。

## 3. 上限

| 类型 | 上限 |
|---|---|
| 单文件 | 100MB |
| 输入扩展名 | `.m4a` |
| 导出 | `mp3` |

## 4. 命令行

```bash
python -m app audio convert song.m4a -o song.mp3
```

## 5. 文档索引

- 冒烟：`docs/04-testing/audio-convert.md`
- CLI：`docs/01-product/cli.md`
