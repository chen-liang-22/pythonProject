"""语音评分 API 路由"""
import os
import time
import tempfile
import shutil

from fastapi import APIRouter, File, UploadFile, HTTPException

from app.schemas.voice import VoiceScoreResponse, ScoreDetail
from app.services import voice_service

router = APIRouter(
    prefix="/voice",
    tags=["voice"]
)


@router.post("/score", response_model=VoiceScoreResponse)
async def score_voice(file: UploadFile = File(...)):
    """
    上传语音文件进行评分

    参数:
    file: 上传的MP3/WAV/M4A/OGG音频文件

    返回:
    VoiceScoreResponse: 包含各维度评分和总体评价
    """
    start_time = time.time()

    # 验证文件类型
    if not file.filename.lower().endswith(('.mp3', '.wav', '.m4a', '.ogg')):
        raise HTTPException(
            status_code=400,
            detail="不支持的文件格式，请上传 MP3/WAV/M4A/OGG 格式的音频文件"
        )

    # 保存临时文件
    temp_dir = tempfile.mkdtemp()
    temp_path = os.path.join(temp_dir, file.filename)

    try:
        # 写入临时文件
        with open(temp_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # 执行各维度评分
        pronunciation = voice_service.score_pronunciation(temp_path)
        fluency = voice_service.score_fluency(temp_path)
        content = voice_service.score_content(temp_path)
        emotion = voice_service.score_emotion(temp_path)

        # 计算总分（加权平均）
        weights = {
            "pronunciation": 0.30,
            "fluency": 0.25,
            "content": 0.25,
            "emotion": 0.20
        }

        overall_score = (
            pronunciation.score * weights["pronunciation"] +
            fluency.score * weights["fluency"] +
            content.score * weights["content"] +
            emotion.score * weights["emotion"]
        )

        # 生成总结
        overall_level = voice_service.calculate_level(overall_score)
        summary = (
            f"综合评分 {overall_score:.1f} 分，等级：{overall_level}。"
            f"发音{pronunciation.level}，流利度{fluency.level}，"
            f"内容{content.level}，情感{emotion.level}。"
        )

        processing_time = (time.time() - start_time) * 1000

        return VoiceScoreResponse(
            success=True,
            overall_score=round(overall_score, 1),
            details={
                "pronunciation": pronunciation.model_dump(),
                "fluency": fluency.model_dump(),
                "content": content.model_dump(),
                "emotion": emotion.model_dump()
            },
            summary=summary,
            processing_time_ms=round(processing_time, 2)
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"处理音频文件时出错: {str(e)}")

    finally:
        # 清理临时文件
        shutil.rmtree(temp_dir, ignore_errors=True)


@router.get("/health")
async def health_check():
    """健康检查接口"""
    return {"status": "ok"}
