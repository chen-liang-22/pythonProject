"""
系统管理API路由
类比 Java: SystemController.java

Java原版:
@RestController
@RequestMapping("/system")
public class SystemController {
    @GetMapping("/tenants")
    public ApiResponse<?> tenants() { ... }

    @GetMapping("/users")
    public ApiResponse<PageResult<User>> users(UserPageQuery query) { ... }
    ...
}
"""
from fastapi import APIRouter, Depends, Header
from sqlalchemy.orm import Session
from typing import Optional

from app.core.database import get_db
from app.core.security import get_user_id_from_token
from app.core.exceptions import UnauthorizedException
from app.core.tenant import TenantContext
from app.schemas.response import ApiResponse, PageResult
from app.services.system_service import system_service

router = APIRouter(prefix="/system", tags=["system"])


def get_current_user_id(authorization: Optional[str] = Header(None)) -> int:
    """从Token获取当前用户ID"""
    if not authorization:
        raise UnauthorizedException()
    token = authorization.replace("Bearer ", "") if authorization.startswith("Bearer ") else authorization
    user_id = get_user_id_from_token(token)
    if not user_id:
        raise UnauthorizedException()
    return user_id


@router.get("/tenants", summary="获取租户列表")
async def get_tenants():
    """
    获取租户列表

    类比 Java:
    @GetMapping("/system/tenants")
    public ApiResponse<?> tenants() { ... }
    """
    tenants = system_service.list_tenants()
    return ApiResponse.ok(tenants)


@router.get("/users", summary="获取用户列表")
async def get_users(
    pageNum: int = 1,
    pageSize: int = 10,
    username: Optional[str] = None,
    nickName: Optional[str] = None,
    phone: Optional[str] = None,
    status: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    获取用户列表

    类比 Java:
    @GetMapping("/system/users")
    public ApiResponse<PageResult<User>> users(UserPageQuery query) { ... }
    """
    query = {
        "pageNum": pageNum,
        "pageSize": pageSize,
        "username": username,
        "nickName": nickName,
        "phone": phone,
        "status": status
    }
    result = system_service.list_users(db, query)
    return ApiResponse.ok(result)


@router.get("/users/{user_id}", summary="获取用户详情")
async def get_user_detail(
    user_id: int,
    db: Session = Depends(get_db)
):
    """
    获取用户详情

    类比 Java:
    @GetMapping("/system/users/{id}")
    public ApiResponse<User> userDetail(@PathVariable Long id) { ... }
    """
    user = system_service.get_user_detail(db, user_id)
    return ApiResponse.ok(user)


@router.post("/users", summary="创建用户")
async def create_user(
    body: dict,
    db: Session = Depends(get_db)
):
    """
    创建用户

    类比 Java:
    @PostMapping("/system/users")
    public ApiResponse<User> createUser(@RequestBody Map<String, Object> body) { ... }
    """
    user = system_service.create_user(db, body)
    return ApiResponse.ok("创建成功", user)


@router.put("/users/{user_id}", summary="更新用户")
async def update_user(
    user_id: int,
    body: dict,
    db: Session = Depends(get_db)
):
    """
    更新用户

    类比 Java:
    @PutMapping("/system/users/{id}")
    public ApiResponse<User> updateUser(@PathVariable Long id, @RequestBody Map<String, Object> body) { ... }
    """
    user = system_service.update_user(db, user_id, body)
    return ApiResponse.ok("更新成功", user)


@router.delete("/users/{user_id}", summary="删除用户")
async def delete_user(
    user_id: int,
    db: Session = Depends(get_db)
):
    """
    删除用户

    类比 Java:
    @DeleteMapping("/system/users/{id}")
    public ApiResponse<Void> deleteUser(@PathVariable Long id) { ... }
    """
    system_service.delete_user(db, user_id)
    return ApiResponse.ok("删除成功")
