# OA-Backend Python版

基于FastAPI的OA办公自动化系统后端，从Java Spring Boot项目迁移而来。

## 项目结构

```
PythonProject/
├── app/
│   ├── api/                 # API路由层 (类比 Java Controller)
│   │   ├── auth.py          # 认证接口
│   │   ├── system.py        # 系统管理接口
│   │   ├── oa.py            # OA业务接口
│   │   ├── workflow.py      # 工作流接口
│   │   └── home.py          # 首页接口
│   ├── core/                # 核心配置
│   │   ├── config.py        # 配置管理 (类比 application.yml)
│   │   ├── database.py      # 数据库配置
│   │   ├── redis_client.py  # Redis配置
│   │   ├── security.py      # 安全认证 (类比 Sa-Token)
│   │   ├── tenant.py        # 租户上下文
│   │   ├── exceptions.py    # 异常定义
│   │   └── middleware.py    # 中间件
│   ├── models/              # 数据模型 (类比 Java Entity)
│   │   ├── user.py          # 用户、角色、菜单等
│   │   ├── oa.py            # OA业务模型
│   │   └── workflow.py      # 工作流模型
│   ├── schemas/             # 数据传输对象
│   │   └── response.py      # 统一响应模型
│   ├── services/            # 业务服务层
│   │   ├── auth_service.py
│   │   ├── system_service.py
│   │   ├── oa_service.py
│   │   ├── workflow_service.py
│   │   └── captcha_service.py
│   └── main.py              # 应用入口
├── sql/
│   └── init.sql             # 数据库初始化脚本
├── .env                     # 环境配置
├── requirements.txt         # 依赖包
└── README.md
```

## 技术栈对比

| 功能 | Java版 | Python版 |
|------|--------|----------|
| Web框架 | Spring Boot 3.5.7 | FastAPI 0.100+ |
| ORM | MyBatis-Plus | SQLAlchemy |
| 数据库 | MySQL | MySQL (pymysql) |
| 缓存 | Redis | Redis (redis-py) |
| 认证 | Sa-Token | JWT (python-jose) |
| 密码加密 | BCryptPasswordEncoder | bcrypt |
| 验证码 | AWT Graphics | Pillow |

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置环境

修改 `.env` 文件：

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=1234qwer
DB_NAME=oa

REDIS_HOST=localhost
REDIS_PORT=6379
```

### 3. 初始化数据库

```bash
mysql -u root -p oa < sql/init.sql
```

### 4. 启动服务

```bash
# 开发模式
python -m app.main

# 或使用 uvicorn
uvicorn app.main:app --reload --host 127.0.0.1 --port 9988
```

### 5. 访问API文档

- Swagger UI: http://localhost:9988/docs
- ReDoc: http://localhost:9988/redoc

## API接口

### 认证模块 `/auth`

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /auth/captcha | 获取验证码 |
| GET | /auth/login/config | 获取登录配置 |
| POST | /auth/login | 用户登录 |
| POST | /auth/logout | 用户登出 |
| GET | /auth/me | 获取当前用户信息 |
| GET | /auth/permissions | 获取权限信息 |

### 系统管理 `/system`

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /system/tenants | 获取租户列表 |
| GET | /system/users | 获取用户列表 |
| GET | /system/users/{id} | 获取用户详情 |
| POST | /system/users | 创建用户 |
| PUT | /system/users/{id} | 更新用户 |
| DELETE | /system/users/{id} | 删除用户 |

### OA业务 `/oa`

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /oa/reports | 获取日报列表 |
| POST | /oa/reports | 创建日报 |
| GET | /oa/leaves | 获取请假列表 |
| POST | /oa/leaves | 创建请假申请 |

### 工作流 `/workflow`

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /workflow/definitions | 获取流程定义列表 |
| GET | /workflow/tasks/todo | 获取待办任务 |
| POST | /workflow/tasks/action | 处理任务 |

### 首页 `/home`

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /home/dashboard | 获取首页仪表盘数据 |

## 登录示例

```bash
# 获取验证码
curl http://localhost:9988/auth/captcha

# 登录 (需要先获取验证码)
curl -X POST http://localhost:9988/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "password": "123456",
    "captchaKey": "xxx",
    "captchaCode": "1234"
  }'

# 获取用户列表 (需要Token)
curl http://localhost:9988/system/users \
  -H "Authorization: Bearer <your_token>"
```

## 默认账号

- 用户名: admin
- 密码: 123456
"# pythonProject" 
# pythonProject
