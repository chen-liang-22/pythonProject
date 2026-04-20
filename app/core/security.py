"""
安全认证模块
类比 Java: BCryptPasswordEncoder + Sa-Token
"""
from datetime import datetime, timedelta
from typing import Optional
import secrets
import bcrypt
from jose import JWTError, jwt

from app.core.config import get_settings

settings = get_settings()


# ==================== 密码哈希 ====================
# 类比 Java: BCryptPasswordEncoder

def hash_password(password: str) -> str:
    """
    密码哈希

    类比 Java:
    BCryptPasswordEncoder encoder = new BCryptPasswordEncoder();
    String encoded = encoder.encode(password);
    """
    password_bytes = password.encode('utf-8')[:72]
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, salt)
    return hashed.decode('utf-8')


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    验证密码

    类比 Java:
    encoder.matches(rawPassword, encodedPassword)
    """
    plain_bytes = plain_password.encode('utf-8')[:72]
    hashed_bytes = hashed_password.encode('utf-8')
    return bcrypt.checkpw(plain_bytes, hashed_bytes)


# ==================== Token管理 ====================
# 类比 Java: Sa-Token (StpUtil)

def create_token(user_id: int) -> str:
    """
    创建Token

    类比 Java Sa-Token:
    StpUtil.login(userId);
    String token = StpUtil.getTokenValue();
    """
    expire = datetime.utcnow() + timedelta(seconds=settings.access_token_expire_seconds)
    payload = {
        "sub": str(user_id),  # subject = user_id
        "exp": expire,
        "iat": datetime.utcnow()
    }
    token = jwt.encode(payload, settings.secret_key, algorithm=settings.algorithm)
    return token


def decode_token(token: str) -> Optional[dict]:
    """
    解码Token

    类比 Java:
    StpUtil.getLoginIdByToken(token)
    """
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])
        return payload
    except JWTError:
        return None


def get_user_id_from_token(token: str) -> Optional[int]:
    """从Token中获取用户ID"""
    payload = decode_token(token)
    if payload:
        try:
            return int(payload.get("sub"))
        except (ValueError, TypeError):
            pass
    return None


def generate_uuid() -> str:
    """生成UUID（用于验证码key等）"""
    return secrets.token_hex(16)
