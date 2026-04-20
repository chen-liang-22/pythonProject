"""
系统管理服务
类比 Java: SystemService.java

Java原版:
@Service
public class SystemService {
    public PageResult<User> listUsers(UserPageQuery query) { ... }
    public User createUser(Map<String, Object> body) { ... }
    ...
}
"""
from typing import Optional
from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import and_

from app.core.exceptions import BusinessException
from app.core.security import hash_password
from app.core.tenant import TenantContext
from app.models.user import User, Role, Tenant
from app.schemas.response import PageResult


class SystemService:
    """系统管理服务"""

    def list_tenants(self) -> list:
        """
        获取租户列表

        类比 Java:
        public List<Tenant> listTenants() { ... }
        """
        # 简化处理，返回默认租户
        tenant = Tenant(
            id=1,
            tenant_id="000001",
            tenant_code="DEFAULT",
            tenant_name="默认租户",
            status="ENABLE"
        )
        return [tenant]

    def list_users(self, db: Session, query: dict) -> PageResult:
        """
        获取用户列表

        类比 Java:
        public PageResult<User> listUsers(UserPageQuery query) { ... }
        """
        tenant_id = TenantContext.get_tenant_id()
        if not tenant_id:
            raise BusinessException("租户信息不存在")

        page_num = max(query.get("pageNum", 1), 1)
        page_size = max(query.get("pageSize", 10), 1)

        # 构建查询
        q = db.query(User).filter(
            User.tenant_id == tenant_id,
            User.deleted == 0
        )

        # 条件过滤
        if query.get("username"):
            q = q.filter(User.username.like(f"%{query['username']}%"))
        if query.get("nickName"):
            q = q.filter(User.nick_name.like(f"%{query['nickName']}%"))
        if query.get("phone"):
            q = q.filter(User.mobile.like(f"%{query['phone']}%"))
        if query.get("status"):
            q = q.filter(User.status == query["status"])

        # 排序
        q = q.order_by(User.create_time.desc())

        # 统计总数
        total = q.count()

        # 分页
        offset = (page_num - 1) * page_size
        rows = q.offset(offset).limit(page_size).all()

        # 隐藏密码
        for user in rows:
            user.password = None

        return PageResult.of(rows, total, page_num, page_size)

    def get_user_detail(self, db: Session, user_id: int) -> User:
        """
        获取用户详情

        类比 Java:
        public User getUserDetail(Long userId) { ... }
        """
        tenant_id = TenantContext.get_tenant_id()
        if not tenant_id:
            raise BusinessException("租户信息不存在")

        user = db.query(User).filter(
            User.tenant_id == tenant_id,
            User.id == user_id,
            User.deleted == 0
        ).first()

        if not user:
            raise BusinessException("用户不存在")

        user.password = None
        return user

    def create_user(self, db: Session, body: dict) -> User:
        """
        创建用户

        类比 Java:
        public User createUser(Map<String, Object> body) { ... }
        """
        tenant_id = TenantContext.get_tenant_id()
        if not tenant_id:
            raise BusinessException("租户信息不存在")

        username = body.get("username", "").strip()
        nick_name = body.get("nickName", "").strip()
        password = body.get("password", "").strip()

        if not username or not nick_name or not password:
            raise BusinessException("账号、姓名和密码不能为空")

        # 检查账号是否存在
        existing = db.query(User).filter(
            User.tenant_id == tenant_id,
            User.username == username,
            User.deleted == 0
        ).first()

        if existing:
            raise BusinessException("账号已存在")

        # 创建用户
        user = User(
            tenant_id=tenant_id,
            username=username,
            nick_name=nick_name,
            password=hash_password(password),
            mobile=body.get("phone", ""),
            email=body.get("email", ""),
            status=body.get("status", "0"),
            deleted=0,
            create_by=1,
            update_by=1,
            create_time=datetime.now(),
            update_time=datetime.now()
        )

        db.add(user)
        db.commit()
        db.refresh(user)

        user.password = None
        return user

    def update_user(self, db: Session, user_id: int, body: dict) -> User:
        """
        更新用户

        类比 Java:
        public User updateUser(Long userId, Map<String, Object> body) { ... }
        """
        tenant_id = TenantContext.get_tenant_id()
        if not tenant_id:
            raise BusinessException("租户信息不存在")

        user = db.query(User).filter(
            User.tenant_id == tenant_id,
            User.id == user_id,
            User.deleted == 0
        ).first()

        if not user:
            raise BusinessException("用户不存在")

        nick_name = body.get("nickName", "").strip()
        if not nick_name:
            raise BusinessException("姓名不能为空")

        user.nick_name = nick_name
        user.mobile = body.get("phone", "")
        user.email = body.get("email", "")
        user.status = body.get("status", "0")
        user.update_by = 1
        user.update_time = datetime.now()

        db.commit()
        db.refresh(user)

        user.password = None
        return user

    def delete_user(self, db: Session, user_id: int) -> None:
        """
        删除用户（软删除）

        类比 Java:
        public void deleteUser(Long userId) { ... }
        """
        tenant_id = TenantContext.get_tenant_id()
        if not tenant_id:
            raise BusinessException("租户信息不存在")

        user = db.query(User).filter(
            User.tenant_id == tenant_id,
            User.id == user_id,
            User.deleted == 0
        ).first()

        if not user:
            raise BusinessException("用户不存在")

        user.deleted = 1
        user.update_by = 1
        user.update_time = datetime.now()

        db.commit()


system_service = SystemService()
