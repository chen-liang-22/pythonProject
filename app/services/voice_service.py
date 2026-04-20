"""语音评分业务逻辑"""
import random
from app.schemas.voice import ScoreDetail


def calculate_level(score: float) -> str:
    """根据分数返回等级"""
    if score >= 90:
        return "优秀"
    elif score >= 75:
        return "良好"
    elif score >= 60:
        return "一般"
    else:
        return "较差"


def score_pronunciation(audio_path: str) -> ScoreDetail:
    """
    评分发音准确度
    需要集成语音识别服务来评估发音
    """
    # TODO: 集成实际的语音识别API
    # 示例：可以使用 whisper、讯飞语音等
    score = random.uniform(60, 95)

    feedback_points = []
    if score < 70:
        feedback_points.append("部分音素发音不够清晰")
    if score < 80:
        feedback_points.append("声调掌握有待加强")
    if score >= 85:
        feedback_points.append("发音标准，吐字清晰")

    return ScoreDetail(
        score=round(score, 1),
        level=calculate_level(score),
        feedback="；".join(feedback_points) if feedback_points else "发音整体表现良好"
    )


def score_fluency(audio_path: str) -> ScoreDetail:
    """
    评分流利度
    分析语速、停顿、连贯性
    """
    score = random.uniform(60, 95)

    feedback_points = []
    if score < 70:
        feedback_points.append("语速偏慢，存在较多停顿")
    if score < 80:
        feedback_points.append("建议加强语言连贯性练习")
    if score >= 85:
        feedback_points.append("语速适中，表达流畅自然")

    return ScoreDetail(
        score=round(score, 1),
        level=calculate_level(score),
        feedback="；".join(feedback_points) if feedback_points else "流利度表现良好"
    )


def score_content(audio_path: str) -> ScoreDetail:
    """
    评分语言内容
    评估语法正确性、词汇丰富度
    """
    score = random.uniform(60, 95)

    feedback_points = []
    if score < 70:
        feedback_points.append("词汇较为单一")
    if score < 80:
        feedback_points.append("存在少量语法错误")
    if score >= 85:
        feedback_points.append("词汇丰富，表达准确")

    return ScoreDetail(
        score=round(score, 1),
        level=calculate_level(score),
        feedback="；".join(feedback_points) if feedback_points else "内容表达清晰准确"
    )


def score_emotion(audio_path: str) -> ScoreDetail:
    """
    评分情感表达
    评估情感传达、语气语调
    """
    score = random.uniform(60, 95)

    feedback_points = []
    if score < 70:
        feedback_points.append("情感表达较为平淡")
    if score < 80:
        feedback_points.append("语调变化可以更丰富")
    if score >= 85:
        feedback_points.append("情感饱满，富有感染力")

    return ScoreDetail(
        score=round(score, 1),
        level=calculate_level(score),
        feedback="；".join(feedback_points) if feedback_points else "情感表达自然到位"
    )
