"""
全局异常处理器
类比 Java: @RestControllerAdvice GlobalExceptionHandler
"""
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
import logging

from app.core.exceptions import BusinessException, UnauthorizedException
from app.schemas.response import ApiResponse

logger = logging.getLogger(__name__)


async def business_exception_handler(request: Request, exc: BusinessException):
    """
    业务异常处理

    类比 Java:
    @ExceptionHandler(BusinessException.class)
    public ApiResponse<Void> handleBusinessException(BusinessException e) {
        return ApiResponse.fail(e.getMessage());
    }
    """
    logger.warning(f"业务异常: {exc.message}")
    return JSONResponse(
        status_code=200,
        content=ApiResponse.fail(exc.message).model_dump()
    )


async def unauthorized_exception_handler(request: Request, exc: UnauthorizedException):
    """
    未授权异常处理

    类比 Java:
    @ExceptionHandler(NotLoginException.class)
    public ApiResponse<Void> handleNotLoginException(NotLoginException e) {
        return ApiResponse.fail("登录状态已失效，请重新登录");
    }
    """
    logger.warning(f"认证异常: {exc.detail}")
    return JSONResponse(
        status_code=200,
        content=ApiResponse.fail(exc.detail).model_dump()
    )


async def http_exception_handler(request: Request, exc: HTTPException):
    """HTTP异常处理"""
    logger.warning(f"HTTP异常: {exc.detail}")
    return JSONResponse(
        status_code=200,
        content=ApiResponse.fail(str(exc.detail), code=exc.status_code).model_dump()
    )


async def generic_exception_handler(request: Request, exc: Exception):
    """
    通用异常处理

    类比 Java:
    @ExceptionHandler(Exception.class)
    public ApiResponse<Void> handleException(Exception e) {
        return ApiResponse.fail("系统异常，请稍后重试");
    }
    """
    logger.error(f"系统异常: {exc}", exc_info=True)
    return JSONResponse(
        status_code=200,
        content=ApiResponse.fail("系统异常，请稍后重试").model_dump()
    )
