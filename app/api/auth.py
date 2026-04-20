"""
认证API路由
类比 Java: AuthController.java
"""
from fastapi import APIRouter, Depends, Request, Header
from sqlalchemy.orm import Session
from typing import Optional

from app.core.database import get_db
from app.core.exceptions import BusinessException, UnauthorizedException
from app.core.security import decode_token, get_user_id_from_token
from app.core.tenant import TenantContext
from app.schemas.response import ApiResponse
from app.services.auth_service import auth_service
from app.services.captcha_service import captcha_service

router = APIRouter(prefix="/auth", tags=["auth"])


@router.get("/captcha", summary="获取验证码")
async def get_captcha():
    """
    获取验证码

    类比 Java:
    @GetMapping("/auth/captcha")
    public ApiResponse<Map<String, Object>> captcha() { ... }
    """
    result = captcha_service.generate_captcha()
    return ApiResponse.ok(result)


@router.get("/login/config", summary="获取登录配置")
async def get_login_config():
    """
    获取登录配置

    类比 Java:
    @GetMapping("/auth/login/config")
    public ApiResponse<Map<String, Object>> loginConfig() { ... }
    """
    result = auth_service.get_login_config()
    return ApiResponse.ok(result)


@router.post("/login", summary="用户登录")
async def login(
    body: dict,
    db: Session = Depends(get_db)
):
    """
    用户登录

    类比 Java:
    @PostMapping("/auth/login")
    public ApiResponse<Map<String, Object>> login(@RequestBody Map<String, Object> body) { ... }
    """
    result = auth_service.login(db, body)
    return ApiResponse.ok("login success", result)


@router.post("/logout", summary="用户登出")
async def logout(
    authorization: Optional[str] = Header(None)
):
    """
    用户登出

    类比 Java:
    @PostMapping("/auth/logout")
    public ApiResponse<Void> logout() {
        StpUtil.logout();
        return ApiResponse.ok("logout success");
    }
    """
    if authorization:
        token = authorization.replace("Bearer ", "") if authorization.startswith("Bearer ") else authorization
        auth_service.logout(token)
    return ApiResponse.ok("logout success")


@router.get("/permissions", summary="获取权限信息")
async def get_permissions(
    authorization: Optional[str] = Header(None)
):
    """
    获取权限信息

    类比 Java:
    @GetMapping("/auth/permissions")
    public ApiResponse<Map<String, Object>> permissions() { ... }
    """
    if not authorization:
        raise UnauthorizedException()

    token = authorization.replace("Bearer ", "") if authorization.startswith("Bearer ") else authorization
    user_id = get_user_id_from_token(token)

    if not user_id:
        raise UnauthorizedException()

    # 简化处理，返回默认权限
    result = {
        "superAdmin": True,
        "roles": ["admin", "super-admin"],
        "permissions": ["*:*:*", "*"]
    }
    return ApiResponse.ok(result)


@router.get("/me", summary="获取当前用户信息")
async def get_me(
    request: Request,
    authorization: Optional[str] = Header(None),
    x_tenant_id: Optional[str] = Header(None, alias="X-Tenant-Id"),
    db: Session = Depends(get_db)
):
    """
    获取当前用户信息

    类比 Java:
    @GetMapping("/auth/me")
    public ApiResponse<Map<String, Object>> me(HttpServletRequest request) { ... }
    """
    if not authorization:
        raise UnauthorizedException()

    token = authorization.replace("Bearer ", "") if authorization.startswith("Bearer ") else authorization
    user_id = get_user_id_from_token(token)

    if not user_id:
        raise UnauthorizedException()

    # 获取租户ID
    tenant_id = TenantContext.get_tenant_id() or "000001"

    # 查询用户
    user = auth_service.find_user_by_id(db, tenant_id, user_id)
    if not user:
        raise BusinessException("用户不存在")

    result = {
        "userId": user.id,
        "tenantId": tenant_id,
        "username": user.username,
        "nickName": user.nick_name,
        "deptId": user.dept_id,
        "phone": user.mobile,
        "email": user.email,
        "status": user.status,
        "roleKey": "admin",
        "superAdmin": True,
        "roles": ["admin", "super-admin"],
        "permissions": ["*:*:*", "*"]
    }
    return ApiResponse.ok(result)
