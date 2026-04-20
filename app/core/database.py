"""
数据库配置模块
类比 Java Spring 的 DataSource + MyBatis-Plus 配置
"""
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

from app.core.config import get_settings

settings = get_settings()

# 数据库连接URL
# 类比 Spring: spring.datasource.url
DATABASE_URL = f"mysql+pymysql://{settings.db_user}:{settings.db_password}@{settings.db_host}:{settings.db_port}/{settings.db_name}?charset=utf8mb4"

# 创建数据库引擎
# 类比 Spring 的 DataSource Bean
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_recycle=3600,
    echo=settings.debug
)

# 会话工厂
# 类比 MyBatis 的 SqlSession
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 声明式基类
# 类比 MyBatis-Plus 的 BaseEntity
Base = declarative_base()


def get_db():
    """
    获取数据库会话的依赖注入

    类比 Java: @Transactional
    使用方式:
        def endpoint(db: Session = Depends(get_db)):
            ...
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
