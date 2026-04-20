---
name: project_structure
description: FastAPI 项目结构和架构决策
type: project
---

这是一个基于 FastAPI 的 Python Web 项目，采用类似 Spring Boot 的分层架构。

**项目结构：**
```
PythonProject/
├── app/
│   ├── __init__.py
│   ├── main.py          # 入口文件（类似 Spring Boot 的 Application.java）
│   ├── api/             # API 路由层（类似 Spring 的 Controller）
│   │   └── users.py     # 用户 CRUD 接口
│   ├── models/          # 数据模型（类似 Java 的 Entity/POJO）
│   │   └── user.py      # 用户模型定义
│   ├── schemas/         # Pydantic 模型（类似 DTO）
│   ├── services/        # 业务逻辑层（类似 Spring 的 Service）
│   │   └── user_service.py  # 用户业务逻辑
│   └── core/            # 配置和工具类
│       └── config.py    # 应用配置（类似 application.yml）
├── tests/               # 测试目录
├── requirements.txt     # 依赖管理（类似 pom.xml）
├── .env                 # 环境变量配置
└── .venv/               # 虚拟环境
```

**已实现功能：**
- 用户 CRUD API（创建、读取、删除）
- 自动 API 文档（Swagger UI: /docs, ReDoc: /redoc）
- 配置管理（pydantic-settings）
- CORS 中间件

**启动方式：**
```bash
uvicorn app.main:app --reload   # 开发模式
uvicorn app.main:app --host 0.0.0.0 --port 8000  # 生产模式
```

**Why:** 清晰的分层架构便于维护和扩展，类比 Spring Boot 架构便于 Java 开发者理解
**How to apply:** 新功能按层次添加到对应目录，API 在 api/，业务逻辑在 services/
