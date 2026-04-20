"""
用户模型
类比 Java: User.java

Java原版:
@Data
@EqualsAndHashCode(callSuper = true)
@TableName("oa_user")
public class User extends TenantEntity {
    @TableField("username")
    private String username;
    @TableField("password")
    private String password;
    @TableField("nick_name")
    private String nickName;
    ...
}
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Boolean
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class User(Base):
    """
    用户表模型

    类比 Java:
    @TableName("oa_user")
    public class User extends TenantEntity
    """
    __tablename__ = "oa_user"

    # 基础字段 - 类比 BaseEntity
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    create_by: Mapped[int] = mapped_column(Integer, nullable=True)
    create_time: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, nullable=True)
    update_by: Mapped[int] = mapped_column(Integer, nullable=True)
    update_time: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=True)
    deleted: Mapped[int] = mapped_column(Integer, default=0, nullable=True)
    remark: Mapped[str] = mapped_column(String(500), nullable=True)

    # 租户字段 - 类比 TenantEntity
    tenant_id: Mapped[str] = mapped_column(String(32), nullable=False, index=True)

    # 用户特有字段
    username: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    password: Mapped[str] = mapped_column(String(255), nullable=False)
    nick_name: Mapped[str] = mapped_column(String(50), nullable=True)
    dept_id: Mapped[int] = mapped_column(Integer, nullable=True)
    mobile: Mapped[str] = mapped_column(String(20), nullable=True)
    email: Mapped[str] = mapped_column(String(100), nullable=True)
    status: Mapped[str] = mapped_column(String(10), default="0", nullable=True)  # 0正常 1停用

    def __repr__(self):
        return f"<User(id={self.id}, username='{self.username}')>"


class Role(Base):
    """
    角色表模型

    类比 Java:
    public class Role extends TenantEntity {
        private String roleName;
        private String roleKey;
        private String dataScope;
        ...
    }
    """
    __tablename__ = "oa_role"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    create_by: Mapped[int] = mapped_column(Integer, nullable=True)
    create_time: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, nullable=True)
    update_by: Mapped[int] = mapped_column(Integer, nullable=True)
    update_time: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=True)
    deleted: Mapped[int] = mapped_column(Integer, default=0, nullable=True)
    remark: Mapped[str] = mapped_column(String(500), nullable=True)
    tenant_id: Mapped[str] = mapped_column(String(32), nullable=False, index=True)

    role_name: Mapped[str] = mapped_column(String(50), nullable=True)
    role_key: Mapped[str] = mapped_column(String(50), nullable=True)
    data_scope: Mapped[str] = mapped_column(String(20), nullable=True)  # ALL, DEPT, SELF等
    status: Mapped[str] = mapped_column(String(10), default="0", nullable=True)
    sort_num: Mapped[int] = mapped_column(Integer, default=0, nullable=True)


class Menu(Base):
    """
    菜单表模型

    类比 Java:
    public class Menu extends TenantEntity {
        private Long parentId;
        private String menuName;
        private String menuType;
        ...
    }
    """
    __tablename__ = "oa_menu"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    create_by: Mapped[int] = mapped_column(Integer, nullable=True)
    create_time: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, nullable=True)
    update_by: Mapped[int] = mapped_column(Integer, nullable=True)
    update_time: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=True)
    deleted: Mapped[int] = mapped_column(Integer, default=0, nullable=True)
    remark: Mapped[str] = mapped_column(String(500), nullable=True)
    tenant_id: Mapped[str] = mapped_column(String(32), nullable=False, index=True)

    parent_id: Mapped[int] = mapped_column(Integer, default=0, nullable=True)
    menu_name: Mapped[str] = mapped_column(String(50), nullable=True)
    menu_type: Mapped[str] = mapped_column(String(10), nullable=True)  # M目录, C菜单, F按钮
    route_name: Mapped[str] = mapped_column(String(100), nullable=True)
    path: Mapped[str] = mapped_column(String(200), nullable=True)
    component: Mapped[str] = mapped_column(String(200), nullable=True)
    perms: Mapped[str] = mapped_column(String(100), nullable=True)
    icon: Mapped[str] = mapped_column(String(100), nullable=True)
    visible: Mapped[str] = mapped_column(String(10), default="0", nullable=True)
    status: Mapped[str] = mapped_column(String(10), default="0", nullable=True)
    sort_num: Mapped[int] = mapped_column(Integer, default=0, nullable=True)


class Dept(Base):
    """
    部门表模型

    类比 Java:
    public class Dept extends TenantEntity {
        private Long parentId;
        private String ancestors;
        private String deptName;
        ...
    }
    """
    __tablename__ = "oa_dept"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    create_by: Mapped[int] = mapped_column(Integer, nullable=True)
    create_time: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, nullable=True)
    update_by: Mapped[int] = mapped_column(Integer, nullable=True)
    update_time: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=True)
    deleted: Mapped[int] = mapped_column(Integer, default=0, nullable=True)
    remark: Mapped[str] = mapped_column(String(500), nullable=True)
    tenant_id: Mapped[str] = mapped_column(String(32), nullable=False, index=True)

    parent_id: Mapped[int] = mapped_column(Integer, default=0, nullable=True)
    ancestors: Mapped[str] = mapped_column(String(200), nullable=True)
    dept_name: Mapped[str] = mapped_column(String(50), nullable=True)
    leader_user_id: Mapped[int] = mapped_column(Integer, nullable=True)
    phone: Mapped[str] = mapped_column(String(20), nullable=True)
    email: Mapped[str] = mapped_column(String(100), nullable=True)
    status: Mapped[str] = mapped_column(String(10), default="0", nullable=True)
    sort_num: Mapped[int] = mapped_column(Integer, default=0, nullable=True)


class UserRole(Base):
    """用户-角色关联表"""
    __tablename__ = "oa_user_role"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(Integer, nullable=False, index=True)
    role_id: Mapped[int] = mapped_column(Integer, nullable=False, index=True)


class RoleMenu(Base):
    """角色-菜单关联表"""
    __tablename__ = "oa_role_menu"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    tenant_id: Mapped[str] = mapped_column(String(32), nullable=False, index=True)
    role_id: Mapped[int] = mapped_column(Integer, nullable=False, index=True)
    menu_id: Mapped[int] = mapped_column(Integer, nullable=False, index=True)


class Tenant(Base):
    """租户表"""
    __tablename__ = "oa_tenant"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    tenant_id: Mapped[str] = mapped_column(String(32), unique=True, nullable=False)
    tenant_code: Mapped[str] = mapped_column(String(50), nullable=True)
    tenant_name: Mapped[str] = mapped_column(String(100), nullable=True)
    status: Mapped[str] = mapped_column(String(20), default="ENABLE", nullable=True)
