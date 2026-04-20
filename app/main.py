"""
FastAPI 应用入口
类比 Java Spring Boot 的 OaApplication.java

Java原版:
@SpringBootApplication(scanBasePackages = "com.easybiz.oa")
public class OaApplication {
    public static void main(String[] args) {
        SpringApplication.run(OaApplication.class, args);
    }
}
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import time
import logging

from app.core.config import get_settings
from app.core.database import engine, Base
from app.core.middleware import (
    business_exception_handler,
    unauthorized_exception_handler,
    http_exception_handler,
    generic_exception_handler
)
from app.core.exceptions import BusinessException, UnauthorizedException
from app.core.tenant import TenantContext

# 导入所有模型，确保表创建
from app.models.user import User, Role, Menu, Dept, UserRole, RoleMenu, Tenant
from app.models.oa import DailyReport, LeaveRequest
from app.models.workflow import WorkflowDefinition, WorkflowInstance, WorkflowTask

# 导入路由
from app.api import auth, system, oa, workflow, home

settings = get_settings()

# 配置日志
logging.basicConfig(
    level=logging.INFO if settings.debug else logging.WARNING,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    应用生命周期管理

    类比 Java Spring:
    @PostConstruct
    public void init() { ... }
    """
    # 启动时
    logger.info(f"[START] {settings.app_name} v{settings.app_version} starting...")
    logger.info(f"[INFO] API docs: http://{settings.host}:{settings.port}/docs")

    # 创建数据库表
    # 类比 Spring Boot: spring.jpa.hibernate.ddl-auto=update
    Base.metadata.create_all(bind=engine)
    logger.info("[INFO] Database tables created/verified")

    yield

    # 关闭时
    logger.info("[STOP] Application shutting down...")


# 创建FastAPI应用实例
# 类比 Java: @SpringBootApplication
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="""
    OA办公自动化系统后端API

    ## 功能模块
    * 认证管理 - 登录、验证码、登出
    * 系统管理 - 用户、角色、菜单管理
    * OA办公 - 日报、请假管理
    * 工作流 - 流程定义、任务审批
    """,
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)


# CORS中间件配置
# 类比 Java: CorsFilter
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# 租户中间件
# 类比 Java: TenantWebFilter
@app.middleware("http")
async def tenant_middleware(request: Request, call_next):
    """
    租户上下文中间件

    类比 Java:
    @Component
    public class TenantWebFilter extends OncePerRequestFilter {
        @Override
        protected void doFilterInternal(...) { ... }
    }
    """
    # 从Header或参数获取租户ID
    tenant_id = request.headers.get("X-Tenant-Id") or request.query_params.get("tenantId")
    if not tenant_id:
        tenant_id = "000001"  # 默认租户

    TenantContext.set_tenant_id(tenant_id)

    start_time = time.time()
    try:
        response = await call_next(request)
    finally:
        # 记录请求日志
        cost_ms = int((time.time() - start_time) * 1000)
        logger.info(f"[REQ] {request.method} {request.url.path} tenant={tenant_id} status={response.status_code} cost={cost_ms}ms")
        TenantContext.clear()

    return response


# 注册异常处理器
# 类比 Java: @RestControllerAdvice
app.add_exception_handler(BusinessException, business_exception_handler)
app.add_exception_handler(UnauthorizedException, unauthorized_exception_handler)
app.add_exception_handler(Exception, generic_exception_handler)


# 注册路由
# 类比 Java: @Import 或 ComponentScan
app.include_router(auth.router)
app.include_router(system.router)
app.include_router(oa.router)
app.include_router(workflow.router)
app.include_router(home.router)


# 根路径健康检查
@app.get("/", tags=["root"])
async def root():
    """
    根路径 - 健康检查

    类比 Java:
    @GetMapping("/")
    public Map<String, String> root() { ... }
    """
    return {
        "message": f"Welcome to {settings.app_name}",
        "version": settings.app_version,
        "docs": "/docs"
    }


@app.get("/health", tags=["root"])
async def health_check():
    """健康检查端点"""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug
    )
