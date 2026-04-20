"""
用户 API 路由
类比 Java Spring 的 @RestController
定义 HTTP 端点
"""
from typing import List

from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.user import UserCreate, UserResponse
from app.services.user_service import user_service


# 创建路由器 - 类比 Spring 的 @RequestMapping("/users")
router = APIRouter(
    prefix="/users",
    tags=["users"]  # 用于 API 文档分组
)


@router.post(
    "/",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="创建用户"
)
def create_user(
    user: UserCreate,
    db: Session = Depends(get_db)
) -> UserResponse:
    """
    创建用户接口

    类比 Java Spring:
    @PostMapping("/users")
    @ResponseStatus(HttpStatus.CREATED)
    public UserResponse createUser(@RequestBody UserCreate user)
    """
    new_user = user_service.create_user(db, user)
    return new_user


@router.get("/", response_model=List[UserResponse])
def get_users(db: Session = Depends(get_db)) -> List[UserResponse]:
    """
    获取所有用户

    类比 Java Spring:
    @GetMapping("/users")
    public List<UserResponse> getUsers()
    """
    return user_service.get_all_users(db)


@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)) -> UserResponse:
    """
    获取单个用户

    类比 Java Spring:
    @GetMapping("/users/{userId}")
    public UserResponse getUser(@PathVariable Long userId)

    {user_id} 是路径参数，FastAPI 自动解析并类型转换
    """
    user = user_service.get_user(db, user_id)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
    return user


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db)) -> None:
    """
    删除用户

    类比 Java Spring:
    @DeleteMapping("/users/{userId}")
    @ResponseStatus(HttpStatus.NO_CONTENT)
    public void deleteUser(@PathVariable Long userId)
    """
    if not user_service.delete_user(db, user_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
