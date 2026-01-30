#!/usr/bin/env python3
"""
语音转文字 (Speech-to-Text)

基于 OpenAI Whisper 开源模型，本地运行，完全免费。

用法:
    uv run stt.py <音频文件>
    uv run stt.py /tmp/voice.ogg
    uv run stt.py recording.mp3 --model large-v3
"""

import sys
from pathlib import Path
from faster_whisper import WhisperModel

# 模型大小: tiny < base < small < medium < large-v3
# 越大越准，但越慢。base 是速度和质量的平衡点。
DEFAULT_MODEL = "base"

_model_cache: dict[str, WhisperModel] = {}


def get_model(size: str = DEFAULT_MODEL) -> WhisperModel:
    """获取或缓存模型"""
    if size not in _model_cache:
        _model_cache[size] = WhisperModel(size, device="cpu", compute_type="int8")
    return _model_cache[size]


def transcribe(audio_path: str, model_size: str = DEFAULT_MODEL) -> str:
    """
    转录音频文件
    
    Args:
        audio_path: 音频文件路径 (支持 mp3, wav, ogg, m4a 等)
        model_size: 模型大小 (tiny/base/small/medium/large-v3)
    
    Returns:
        转录的文字
    """
    model = get_model(model_size)
    segments, info = model.transcribe(audio_path, language="zh")
    return "".join(seg.text for seg in segments).strip()


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="语音转文字")
    parser.add_argument("audio", help="音频文件路径")
    parser.add_argument("-m", "--model", default=DEFAULT_MODEL,
                        choices=["tiny", "base", "small", "medium", "large-v3"],
                        help="模型大小 (默认: base)")
    args = parser.parse_args()
    
    if not Path(args.audio).exists():
        print(f"文件不存在: {args.audio}", file=sys.stderr)
        sys.exit(1)
    
    text = transcribe(args.audio, args.model)
    print(text)


if __name__ == "__main__":
    main()
