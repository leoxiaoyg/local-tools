"""音频格式转换。首刀：M4A → MP3。"""

from __future__ import annotations

import subprocess
import tempfile
from pathlib import Path

import imageio_ffmpeg

from app.converter import AUDIO_FORMATS

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
MAX_AUDIO_BYTES = 100 * 1024 * 1024
AUDIO_INPUT_EXTENSIONS = {".m4a"}
SUPPORTED_OUTPUT = ("mp3",)


def convert_audio_file(file_bytes: bytes, original_name: str, fmt: str = "mp3") -> tuple[Path, dict]:
    if not file_bytes:
        raise ValueError("文件为空")
    if len(file_bytes) > MAX_AUDIO_BYTES:
        raise ValueError("文件过大，最大支持 100MB")

    fmt = (fmt or "mp3").lower().strip()
    if fmt not in SUPPORTED_OUTPUT:
        raise ValueError(f"暂不支持导出为 {fmt}，当前仅支持 MP3")

    suffix = Path(original_name).suffix.lower()
    if suffix not in AUDIO_INPUT_EXTENSIONS:
        raise ValueError(f"不支持的音频格式: {suffix or '(无扩展名)'}。当前仅支持 M4A → MP3")

    info = AUDIO_FORMATS[fmt]
    stem = Path(original_name).stem or "audio"

    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp_in:
        tmp_in.write(file_bytes)
        input_path = Path(tmp_in.name)

    output_path = input_path.parent / f"{stem}.{info['ext']}"

    try:
        _run_ffmpeg(input_path, output_path, info["args"])
    finally:
        input_path.unlink(missing_ok=True)

    if not output_path.exists() or output_path.stat().st_size < 1:
        raise RuntimeError("转换完成但未生成输出文件")

    return output_path, {**info, "filename": output_path.name}


def _run_ffmpeg(input_path: Path, output_path: Path, codec_args: list[str]) -> None:
    cmd = [
        FFMPEG,
        "-y",
        "-i", str(input_path),
        "-vn",
        *codec_args,
        str(output_path),
    ]
    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if result.returncode != 0:
        stderr = result.stderr.strip() or "未知错误"
        raise RuntimeError(f"音频转换失败: {stderr[-500:]}")
