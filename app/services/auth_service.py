"""
认证服务
类比 Java: AuthController.java + SystemService部分逻辑

Java原版:
@PostMapping("/auth/login")
public ApiResponse<Map<String, Object>> login(@RequestBody Map<String, Object> body)
"""
from typing import Optional
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.exceptions import BusinessException
from app.core.security import hash_password, verify_password, create_token
from app.core.tenant import TenantContext
from app.models.user import User
from app.services.captcha_service import captcha_service

settings = get_settings()

# 默认租户ID
DEFAULT_TENANT_ID = "000001"

# Session常量 - 类比Sa-Token Session
SESSION_TENANT_ID = "tenantId"
SESSION_USERNAME = "username"
SESSION_NICK_NAME = "nickName"
SESSION_ROLE_KEY = "roleKey"
SESSION_SUPER_ADMIN = "superAdmin"
SESSION_ROLES = "roles"
SESSION_PERMISSIONS = "permissions"


class AuthService:
    """认证服务"""

    def login(self, db: Session, body: dict) -> dict:
        """
        用户登录

        类比 Java:
        @PostMapping("/auth/login")
        public ApiResponse<Map<String, Object>> login(@RequestBody Map<String, Object> body) { ... }
        """
        tenant_id = body.get("tenantId", DEFAULT_TENANT_ID) or DEFAULT_TENANT_ID
        username = body.get("username", "")
        password = body.get("password", "")

        if not username or not password:
            raise BusinessException("账号或密码错误")

        # 验证码校验
        if settings.captcha_enabled:
            captcha_key = body.get("captchaKey", "")
            captcha_code = body.get("captchaCode", "")
            if not captcha_service.verify(captcha_key, captcha_code):
                raise BusinessException("验证码错误")

        # 查询用户 - 类比 SystemService.findUser()
        user = db.query(User).filter(
            User.tenant_id == tenant_id,
            User.username == username,
            User.deleted == 0
        ).first()

        if not user:
            raise BusinessException("账号或密码错误")

        # 验证密码 - 类比 passwordEncoder.matches()
        if not verify_password(password, user.password):
            raise BusinessException("账号或密码错误")

        # 创建Token - 类比 StpUtil.login(user.getId())
        token = create_token(user.id)

        # 构建返回数据 - 类比 buildLoginResponse()
        return self._build_login_response(user, tenant_id, token)

    def logout(self, token: str) -> None:
        """
        用户登出

        类比 Java:
        @PostMapping("/auth/logout")
        public ApiResponse<Void> logout() {
            StpUtil.logout();
            return ApiResponse.ok("logout success");
        }
        """
        # 在实际项目中，可以将token加入黑名单
        # 这里简化处理，客户端删除token即可
        pass

    def get_login_config(self) -> dict:
        """
        获取登录配置

        类比 Java:
        @GetMapping("/auth/login/config")
        public ApiResponse<Map<String, Object>> loginConfig() { ... }
        """
        return {"captchaEnabled": settings.captcha_enabled}

    def find_user_by_id(self, db: Session, tenant_id: str, user_id: int) -> Optional[User]:
        """根据ID查询用户"""
        return db.query(User).filter(
            User.tenant_id == tenant_id,
            User.id == user_id,
            User.deleted == 0
        ).first()

    def _build_login_response(self, user: User, tenant_id: str, token: str) -> dict:
        """
        构建登录响应

        类比 Java:
        private Map<String, Object> buildLoginResponse(Long userId, String tenantId, User user) { ... }
        """
        return {
            "userId": user.id,
            "token": token,
            "tenantId": tenant_id,
            "username": user.username,
            "nickName": user.nick_name,
            "roleKey": "admin",
            "superAdmin": True,
            "roles": ["admin", "super-admin"],
            "permissions": ["*:*:*", "*"],
            "captchaEnabled": settings.captcha_enabled
        }


auth_service = AuthService()
