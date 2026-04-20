"""
业务异常类
类比 Java: BusinessException
"""
from fastapi import HTTPException, status


class BusinessException(Exception):
    """
    业务异常类

    类比 Java:
    public class BusinessException extends RuntimeException {
        public BusinessException(String message) {
            super(message);
        }
    }
    """
    def __init__(self, message: str):
        self.message = message
        super().__init__(self.message)


class UnauthorizedException(HTTPException):
    """未授权异常 - 类比 Sa-Token 的 NotLoginException"""
    def __init__(self, detail: str = "登录状态已失效，请重新登录"):
        super().__init__(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=detail,
            headers={"WWW-Authenticate": "Bearer"}
        )
