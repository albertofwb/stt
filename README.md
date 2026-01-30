# STT - 语音转文字

基于 OpenAI Whisper 开源模型的本地语音转文字工具，完全免费，无需联网。

## 特性

- 本地运行，隐私安全
- 支持多种音频格式 (mp3, wav, ogg, m4a 等)
- 多种模型可选，平衡速度与准确度
- 基于 faster-whisper，性能优化

## 安装

```bash
# 使用 uv 安装依赖
uv sync
```

## 使用

```bash
# 基本用法
uv run stt.py <音频文件>

# 示例
uv run stt.py /tmp/voice.ogg
uv run stt.py recording.mp3

# 指定模型 (更大的模型更准确但更慢)
uv run stt.py recording.mp3 --model large-v3
```

## 模型选择

| 模型 | 速度 | 准确度 | 推荐场景 |
|------|------|--------|----------|
| tiny | 最快 | 较低 | 快速预览 |
| base | 快 | 中等 | 日常使用 (默认) |
| small | 中等 | 较高 | 需要更高准确度 |
| medium | 较慢 | 高 | 专业场景 |
| large-v3 | 最慢 | 最高 | 最高质量要求 |

## 依赖

- Python >= 3.10
- faster-whisper >= 1.2.1

## License

MIT
