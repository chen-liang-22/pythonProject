"""语音评分相关的 Pydantic 模型"""
from pydantic import BaseModel


class ScoreDetail(BaseModel):
    """单个维度的评分详情"""
    score: float  # 0-100分
    level: str    # 优秀/良好/一般/较差
    feedback: str # 具体反馈


class VoiceScoreResponse(BaseModel):
    """语音评分响应"""
    success: bool
    overall_score: float
    details: dict
    summary: str
    processing_time_ms: float
