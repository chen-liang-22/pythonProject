"""
首页API路由
类比 Java: HomeController.java

Java原版:
@RestController
@RequestMapping("/home")
public class HomeController {
    @GetMapping("/dashboard")
    public ApiResponse<Map<String, Object>> dashboard() { ... }
}
"""
from fastapi import APIRouter, Depends, Header
from sqlalchemy.orm import Session
from typing import Optional

from app.core.database import get_db
from app.core.security import get_user_id_from_token
from app.core.exceptions import UnauthorizedException
from app.core.tenant import TenantContext
from app.schemas.response import ApiResponse

router = APIRouter(prefix="/home", tags=["home"])


def get_current_user(authorization: Optional[str] = Header(None)) -> tuple:
    """获取当前用户信息"""
    if not authorization:
        raise UnauthorizedException()
    token = authorization.replace("Bearer ", "") if authorization.startswith("Bearer ") else authorization
    user_id = get_user_id_from_token(token)
    if not user_id:
        raise UnauthorizedException()
    tenant_id = TenantContext.get_tenant_id() or "000001"
    return user_id, tenant_id


@router.get("/dashboard", summary="获取首页仪表盘数据")
async def get_dashboard(
    db: Session = Depends(get_db),
    authorization: Optional[str] = Header(None)
):
    """
    获取首页仪表盘数据

    类比 Java:
    @GetMapping("/home/dashboard")
    public ApiResponse<Map<String, Object>> dashboard() {
        Map<String, Object> result = new LinkedHashMap<>();
        result.put("todoCount", 8);
        result.put("finishedCount", 15);
        result.put("reportCount", 6);
        result.put("leaveCount", 3);
        return ApiResponse.ok(result);
    }
    """
    user_id, tenant_id = get_current_user(authorization)

    # 简化处理，返回模拟数据
    # 实际项目中可以查询数据库统计
    result = {
        "todoCount": 8,
        "finishedCount": 15,
        "reportCount": 6,
        "leaveCount": 3
    }
    return ApiResponse.ok(result)
