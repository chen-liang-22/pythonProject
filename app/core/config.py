"""
应用配置模块
类比 Java Spring 的 application.yml 配置
"""
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """
    应用配置类
    类比 Java Spring 的 @ConfigurationProperties(prefix = "oa")
    """

    # 应用基础配置
    app_name: str = "OA-Backend"
    app_version: str = "1.0.0"
    debug: bool = True

    # 服务器配置
    host: str = "127.0.0.1"
    port: int = 9988

    # 数据库配置
    # 类比 Spring: spring.datasource.*
    db_host: str = "localhost"
    db_port: int = 3306
    db_user: str = "root"
    db_password: str = "1234qwer"
    db_name: str = "oa"

    # Redis配置
    # 类比 Spring: spring.data.redis.*
    redis_host: str = "localhost"
    redis_port: int = 6379
    redis_db: int = 0

    # JWT配置
    # 类比 sa-token: sa-token.token-name, timeout
    secret_key: str = "your-super-secret-key-change-in-production"
    algorithm: str = "HS256"
    access_token_expire_seconds: int = 2592000  # 30天

    # 验证码配置
    # 类比 oa.captcha.*
    captcha_enabled: bool = True
    captcha_expire_seconds: int = 300
    captcha_length: int = 4
    captcha_width: int = 120
    captcha_height: int = 40

    # 缓存配置
    cache_default_ttl_seconds: int = 3600

    class Config:
        env_file = ".env"


@lru_cache
def get_settings() -> Settings:
    """
    获取配置单例
    类比 Spring 的 @Bean 单例模式
    """
    return Settings()
