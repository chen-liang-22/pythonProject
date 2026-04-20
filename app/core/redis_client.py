"""
Redis配置模块
类比 Java Spring 的 RedisTemplate
"""
import redis
from app.core.config import get_settings

settings = get_settings()

# Redis连接池
# 类比 Spring: RedisConnectionFactory
redis_pool = redis.ConnectionPool(
    host=settings.redis_host,
    port=settings.redis_port,
    db=settings.redis_db,
    decode_responses=True
)


def get_redis():
    """
    获取Redis连接

    类比 Java: @Autowired StringRedisTemplate
    """
    return redis.Redis(connection_pool=redis_pool)
