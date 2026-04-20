"""
工作流API路由
类比 Java: WorkflowController.java

Java原版:
@RestController
@RequestMapping("/workflow")
public class WorkflowController {
    @GetMapping("/definitions")
    public ApiResponse<?> definitions() { ... }

    @GetMapping("/tasks/todo")
    public ApiResponse<?> todoTasks() { ... }

    @PostMapping("/tasks/action")
    public ApiResponse<?> action(@RequestBody WorkflowActionRequest request) { ... }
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
from app.services.workflow_service import workflow_service

router = APIRouter(prefix="/workflow", tags=["workflow"])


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


@router.get("/definitions", summary="获取工作流定义列表")
async def get_definitions(
    db: Session = Depends(get_db),
    authorization: Optional[str] = Header(None)
):
    """
    获取工作流定义列表

    类比 Java:
    @GetMapping("/workflow/definitions")
    public ApiResponse<?> definitions() { ... }
    """
    user_id, tenant_id = get_current_user(authorization)
    definitions = workflow_service.list_definitions(db, tenant_id)
    return ApiResponse.ok(definitions)


@router.get("/tasks/todo", summary="获取待办任务列表")
async def get_todo_tasks(
    db: Session = Depends(get_db),
    authorization: Optional[str] = Header(None)
):
    """
    获取待办任务列表

    类比 Java:
    @GetMapping("/workflow/tasks/todo")
    public ApiResponse<?> todoTasks() { ... }
    """
    user_id, tenant_id = get_current_user(authorization)
    tasks = workflow_service.list_todo_tasks(db, tenant_id, user_id)
    return ApiResponse.ok(tasks)


@router.post("/tasks/action", summary="处理任务")
async def handle_task(
    body: dict,
    db: Session = Depends(get_db),
    authorization: Optional[str] = Header(None)
):
    """
    处理任务

    类比 Java:
    @PostMapping("/workflow/tasks/action")
    public ApiResponse<?> action(@RequestBody WorkflowActionRequest request) { ... }
    """
    user_id, tenant_id = get_current_user(authorization)
    result = workflow_service.handle_task(db, tenant_id, user_id, body)
    return ApiResponse.ok(result)
