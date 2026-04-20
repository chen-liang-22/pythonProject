"""
OA业务API路由
类比 Java: OaController.java

Java原版:
@RestController
@RequestMapping("/oa")
public class OaController {
    @GetMapping("/reports")
    public ApiResponse<?> reports() { ... }

    @GetMapping("/leaves")
    public ApiResponse<?> leaves() { ... }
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
from app.services.oa_service import oa_service

router = APIRouter(prefix="/oa", tags=["oa"])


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


@router.get("/reports", summary="获取日报列表")
async def get_reports(
    db: Session = Depends(get_db),
    authorization: Optional[str] = Header(None)
):
    """
    获取日报列表

    类比 Java:
    @GetMapping("/oa/reports")
    public ApiResponse<?> reports() { ... }
    """
    user_id, tenant_id = get_current_user(authorization)
    reports = oa_service.list_reports(db, tenant_id)
    return ApiResponse.ok(reports)


@router.post("/reports", summary="创建日报")
async def create_report(
    body: dict,
    db: Session = Depends(get_db),
    authorization: Optional[str] = Header(None)
):
    """创建日报"""
    user_id, tenant_id = get_current_user(authorization)
    report = oa_service.create_report(db, tenant_id, user_id, body)
    return ApiResponse.ok("创建成功", report)


@router.get("/leaves", summary="获取请假列表")
async def get_leaves(
    db: Session = Depends(get_db),
    authorization: Optional[str] = Header(None)
):
    """
    获取请假列表

    类比 Java:
    @GetMapping("/oa/leaves")
    public ApiResponse<?> leaves() { ... }
    """
    user_id, tenant_id = get_current_user(authorization)
    leaves = oa_service.list_leaves(db, tenant_id)
    return ApiResponse.ok(leaves)


@router.post("/leaves", summary="创建请假申请")
async def create_leave(
    body: dict,
    db: Session = Depends(get_db),
    authorization: Optional[str] = Header(None)
):
    """创建请假申请"""
    user_id, tenant_id = get_current_user(authorization)
    leave = oa_service.create_leave(db, tenant_id, user_id, body)
    return ApiResponse.ok("创建成功", leave)
