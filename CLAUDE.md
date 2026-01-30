# STT 项目说明

## 项目概述

这是一个本地语音转文字 (Speech-to-Text) 工具，基于 faster-whisper 实现。

## 开发环境

- 包管理: uv
- Python: >= 3.10

## 常用命令

```bash
# 安装依赖
uv sync

# 运行 STT
uv run stt.py <音频文件>

# 使用大模型获得更好效果
uv run stt.py <音频文件> --model large-v3
```

## 文件结构

- `stt.py` - 主要的语音转文字模块
- `main.py` - 入口文件
- `pyproject.toml` - 项目配置和依赖

## 模型说明

模型大小: tiny < base < small < medium < large-v3

默认使用 `base` 模型，平衡速度和质量。
