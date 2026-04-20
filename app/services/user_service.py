"""
用户服务层
类比 Java Spring 的 @Service 层
负责业务逻辑处理
"""
from typing import List, Optional

from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.user import User, UserCreate, UserResponse


class UserService:
    """
    用户服务类 - 类比 Spring 的 @Service 注解类

    使用 SQLAlchemy Session 操作数据库
    """

    def get_user(self, db: Session, user_id: int) -> Optional[User]:
        """
        根据ID获取用户
        类比 Java: public Optional<User> getUser(Long userId)
        """
        return db.query(User).filter(User.id == user_id).first()

    def get_user_by_username(self, db: Session, username: str) -> Optional[User]:
        """
        根据用户名获取用户
        类比 Java: public Optional<User> findByUsername(String username)
        """
        return db.query(User).filter(User.username == username).first()

    def get_user_by_email(self, db: Session, email: str) -> Optional[User]:
        """
        根据邮箱获取用户
        类比 Java: public Optional<User> findByEmail(String email)
        """
        return db.query(User).filter(User.email == email).first()

    def get_all_users(self, db: Session) -> List[User]:
        """获取所有用户"""
        return db.query(User).all()

    def create_user(self, db: Session, user_data: UserCreate) -> User:
        """
        创建用户
        类比 Java: public User createUser(UserCreate userData)

        注意：密码哈希逻辑在 auth_service.register 中处理
        """
        # 检查用户名是否已存在
        if self.get_user_by_username(db, user_data.username):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="用户名已存在"
            )

        # 检查邮箱是否已存在
        if self.get_user_by_email(db, user_data.email):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="邮箱已被注册"
            )

        # 创建新用户
        new_user = User(
            username=user_data.username,
            email=user_data.email,
            hashed_password=user_data.password,  # 注意：实际使用时应先哈希
            is_active=True
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return new_user

    def delete_user(self, db: Session, user_id: int) -> bool:
        """删除用户，返回是否成功"""
        user = self.get_user(db, user_id)
        if not user:
            return False

        db.delete(user)
        db.commit()
        return True

    def update_user(self, db: Session, user_id: int, user_data: UserCreate) -> Optional[User]:
        """
        更新用户信息
        类比 Java: public User updateUser(Long userId, UserUpdate data)
        """
        user = self.get_user(db, user_id)
        if not user:
            return None

        # 如果要更新用户名，检查是否冲突
        if user_data.username != user.username:
            existing = self.get_user_by_username(db, user_data.username)
            if existing:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="用户名已存在"
                )
            user.username = user_data.username

        # 如果要更新邮箱，检查是否冲突
        if user_data.email != user.email:
            existing = self.get_user_by_email(db, user_data.email)
            if existing:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="邮箱已被注册"
                )
            user.email = user_data.email

        db.commit()
        db.refresh(user)
        return user


# 单例实例 - 类比 Spring 的 @Bean 单例
user_service = UserService()
