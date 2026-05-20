# ISAS 智能知识系统

ISAS 是一个面向知识管理、语义向量检索、知识图谱关联和 AI 问答的桌面系统。项目由 FastAPI 后端、Tkinter 桌面前端、关系数据库和 Gemini API 组成，支持知识录入、摘要生成、向量化任务、图谱关系管理、审计日志和 RAG 问答。

## 功能特性

- 用户管理：支持管理员和普通用户角色。
- 知识管理：录入、查看、更新和删除知识内容。
- AI 摘要：上传知识时调用 Gemini 生成摘要。
- 语义向量：后台任务自动生成知识向量。
- 知识图谱：根据语义相似度建立知识关联。
- RAG 问答：基于已有知识进行 AI 问答。
- 任务监控：查看向量化和关联分析任务状态。
- 审计日志：记录关键操作和任务状态变化。
- 桌面客户端：使用 Tkinter 提供可视化操作界面。
- 可执行文件打包：支持使用 PyInstaller 打包后端和前端。

## 项目结构

```text
ISAS/
├─ ISAS/
│  ├─ main.py                 # FastAPI 后端入口
│  ├─ script.sql              # 数据库初始化脚本
│  ├─ app/
│  │  ├─ agents/              # LLM、RAG、任务执行和后台 worker
│  │  ├─ db/                  # SQLAlchemy 模型、数据库连接和 CRUD
│  │  ├─ routers/             # API 路由
│  │  └─ static/              # 静态资源
│  └─ gui/
│     ├─ app.py               # Tkinter 前端入口
│     ├─ api_client.py        # 前端 API 客户端
│     └─ pages/               # 前端页面
├─ build_exe.py               # 一键打包脚本
├─ pyproject.toml             # Python 项目依赖
└─ uv.lock                    # 依赖锁定文件
```

## 环境要求

### 运行打包版

如果只运行已经打包好的 `dist` 目录，新电脑通常不需要安装 Python。

| 环境 | 要求 |
|---|---|
| 操作系统 | Windows 10/11 64 位 |
| 后端端口 | 默认 `8000` |
| 数据库 | openGauss 或兼容 PostgreSQL 协议的数据库 |
| AI 服务 | 可用的 Gemini API Key |
| 网络 | 后端需要能够访问 Gemini API |

### 源码运行或重新打包

| 环境 | 推荐版本 |
|---|---|
| Python | 3.12+ |
| FastAPI | `>=0.136.1` |
| SQLAlchemy | `>=2.0.0` |
| Uvicorn | `>=0.30.0` |
| PyInstaller | `>=6.0.0` |
| 其他依赖 | 见 `pyproject.toml` |

## 数据库初始化

1. 创建一个数据库。
2. 执行初始化脚本：

```sql
-- 文件位置
ISAS/script.sql
```

脚本会创建以下核心表：

- `users`
- `raw_knowledge`
- `semantic_vectors`
- `logic_connections`
- `agent_tasks`
- `action_audit`
- `knowledge_clusters`

默认管理员账号：

| 字段 | 值 |
|---|---|
| 用户名 | `Admin` |
| 密码 | `Admin123` |
| 角色 | `admin` |

> 首次部署后建议立即修改默认管理员密码。

## 运行打包版

打包产物位于 `dist` 目录时，需要保留完整目录结构，不要只复制单个 exe。

```text
dist/
├─ ISAS_Backend/
│  ├─ ISAS_Backend.exe
│  └─ _internal/
└─ ISAS_Frontend/
   ├─ ISAS_Frontend.exe
   └─ _internal/
```

运行顺序：

1. 启动后端：

```powershell
.\dist\ISAS_Backend\ISAS_Backend.exe
```

2. 验证后端：

```text
http://127.0.0.1:8000/health
```

3. 启动前端：

```powershell
.\dist\ISAS_Frontend\ISAS_Frontend.exe
```

4. 在登录页填写：

- 数据库主机
- 数据库端口
- 数据库名
- 数据库用户名
- 数据库密码
- Gemini API Key
- ISAS 用户名和密码

## 源码运行

安装依赖后，可以分别运行后端和前端。

### 后端

```powershell
cd ISAS
python main.py
```

后端默认监听：

```text
http://127.0.0.1:8000
```

### 前端

```powershell
cd ISAS\gui
python app.py
```

## 重新打包

项目提供一键打包脚本：

```powershell
.\.venv\Scripts\python.exe build_exe.py
```

打包完成后会生成：

```text
dist/ISAS_Backend/ISAS_Backend.exe
dist/ISAS_Frontend/ISAS_Frontend.exe
```

`build_exe.py` 会清理旧的 `dist` 和 `build` 目录，并重新生成后端、前端两个可执行程序。

## 配置说明

系统支持两种配置方式：

1. 登录页输入配置：推荐用于打包版和演示部署。
2. 环境变量：适合开发或服务器环境。

可用环境变量：

| 变量名 | 说明 |
|---|---|
| `ISAS_DB_USER` | 数据库用户名 |
| `ISAS_DB_PASSWORD` | 数据库密码 |
| `ISAS_DB_HOST` | 数据库主机 |
| `ISAS_DB_PORT` | 数据库端口，默认 `5432` |
| `ISAS_DB_NAME` | 数据库名 |
| `GEMINI_API_KEY` | Gemini API Key |

安全建议：

- 不要将 `.env` 提交到 GitHub。
- 不要将 Gemini API Key、数据库密码等敏感信息写进 README、代码或截图。
- 如果曾经把 `.env` 打入旧包，删除 `.env` 后请重新打包。

## 常见问题

### 前端提示连接失败

确认后端 `ISAS_Backend.exe` 已经启动，并且端口 `8000` 未被占用。

### 登录时报数据库连接错误

检查数据库主机、端口、库名、用户名和密码是否正确；确认数据库允许当前电脑连接。

### AI 功能不可用

检查 Gemini API Key 是否正确、是否过期，以及当前网络是否能访问 Gemini API。

### 知识上传后没有生成图谱

确认后台 worker 正常运行，数据库中 `agent_tasks` 是否生成任务，Gemini API 是否可用。

### 打包后程序缺文件

复制或发布时必须保留对应 exe 同级的 `_internal` 目录。`_internal` 不是缓存，不能删除。

## 发布到 GitHub 前建议

建议不要提交以下内容：

```text
.venv/
dist/
build/
__pycache__/
*.spec
.env
*.pyc
```

可以保留并提交：

```text
ISAS/
build_exe.py
pyproject.toml
uv.lock
README.md
```

## 许可证

如需开源发布，请在仓库中补充 `LICENSE` 文件，并在此处说明许可证类型。
