# 语音评分 API

FastAPI 接口，用于对语音文件进行多维度评分。

## 安装依赖

```bash
pip install fastapi uvicorn python-multipart
```

## 运行服务

```bash
python voice_score_api.py
```

或使用 uvicorn：

```bash
uvicorn voice_score_api:app --reload --port 8000
```

## API 文档

启动后访问：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 接口说明

### POST /api/voice/score

上传音频文件进行评分。

**请求：**
- Content-Type: `multipart/form-data`
- 参数: `file` - 音频文件 (支持 MP3/WAV/M4A/OGG)

**响应示例：**

```json
{
  "success": true,
  "overall_score": 82.5,
  "details": {
    "pronunciation": {
      "score": 85.0,
      "level": "良好",
      "feedback": "发音标准，吐字清晰"
    },
    "fluency": {
      "score": 78.5,
      "level": "良好",
      "feedback": "语速适中，表达流畅自然"
    },
    "content": {
      "score": 82.0,
      "level": "良好",
      "feedback": "词汇丰富，表达准确"
    },
    "emotion": {
      "score": 84.5,
      "level": "良好",
      "feedback": "情感饱满，富有感染力"
    }
  },
  "summary": "综合评分 82.5 分，等级：良好。发音良好，流利度良好，内容良好，情感良好。",
  "processing_time_ms": 156.78
}
```

## 调用示例

### Python

```python
import requests

url = "http://localhost:8000/api/voice/score"
files = {"file": open("test.mp3", "rb")}
response = requests.post(url, files=files)
print(response.json())
```

### cURL

```bash
curl -X POST "http://localhost:8000/api/voice/score" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@test.mp3"
```

## 扩展说明

当前版本使用模拟评分。要实现真实评分，需要集成：

1. **语音识别服务** - 如 OpenAI Whisper、讯飞语音
2. **语音分析服务** - 提取音高、语速等特征
3. **AI 评估服务** - 如 Claude API 进行内容分析

如需集成 Claude API 进行智能评分，请告知。
