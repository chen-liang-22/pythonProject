"""
租户上下文模块
类比 Java: TenantContext (ThreadLocal存储)
"""
import contextvars
from typing import Optional

# 使用 contextvars 替代 ThreadLocal
# contextvars 在异步环境中更安全
_tenant_id: contextvars.ContextVar[Optional[str]] = contextvars.ContextVar('tenant_id', default=None)


class TenantContext:
    """
    租户上下文管理类

    类比 Java: TenantContext (ThreadLocal<String> TENANT_HOLDER)

    用法:
        TenantContext.set_tenant_id("000001")
        tenant_id = TenantContext.get_tenant_id()
        TenantContext.clear()
    """

    @staticmethod
    def set_tenant_id(tenant_id: str) -> None:
        """
        设置当前租户ID
        类比 Java: TENANT_HOLDER.set(tenantId)
        """
        _tenant_id.set(tenant_id)

    @staticmethod
    def get_tenant_id() -> Optional[str]:
        """
        获取当前租户ID
        类比 Java: TENANT_HOLDER.get()
        """
        return _tenant_id.get()

    @staticmethod
    def clear() -> None:
        """
        清除租户上下文
        类比 Java: TENANT_HOLDER.remove()
        """
        _tenant_id.set(None)
