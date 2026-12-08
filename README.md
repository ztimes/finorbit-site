# FINORBIT · 星轨金融科技展

> 一个自创品牌的金融科技展会全栈演示站点 —— 从前端展示到后台管理，从接口设计到数据库落库，完整可运行。

**所有活动、资讯、展商、人物与数据均为虚构**，仅用于技术演示，不对应任何真实机构或事件。封面与头图全部使用 CSS 渐变实现，不依赖任何外部图片资源。

---

## 项目亮点

- **完整的前后端闭环**：前台浏览与报名 → 数据写入 SQLite → 后台登录、审核与管理，链路可实际操作。
- **双端界面**：面向访客的展会官网 + 面向管理员的 CRUD 后台，共用一套设计语言。
- **轻量后端**：FastAPI + 标准库 `sqlite3`，零 ORM、零数据库服务依赖，克隆即可启动。
- **单次构建单端口托管**：Vite 构建产物由 FastAPI 直接托管，一个端口同时提供页面与 API。
- **可用的鉴权流程**：登录签发随机 Token、8 小时有效、退出即撤销，前端路由守卫做服务端校验。
- **响应式布局**：Element Plus 栅格与 flex 布局，适配桌面与常见平板尺寸。

---

## 技术栈

| 层 | 技术 |
| --- | --- |
| 前端框架 | Vue 3（`<script setup>`）+ Vite |
| UI 组件 | Element Plus |
| 路由 / HTTP | Vue Router 4 / Axios |
| 后端框架 | Python FastAPI |
| 数据库 | SQLite（标准库 `sqlite3`，无 ORM） |
| 部署形态 | FastAPI 静态托管前端构建产物，单端口 8000 |

---

## 功能一览

### 前台
- 首页：Hero、数据统计、活动卡片、资讯速览、展商展示
- 全球峰会：列表筛选（关键词 / 状态 / 类型）、活动详情、侧栏报名
- 资讯中心：分类筛选、文章详情、相关推荐
- 参展企业：列表搜索、企业详情弹窗
- 报名参会：表单校验、提交反馈

### 后台（`/admin`）
- 登录鉴权：随机 Token、有效期与撤销机制
- 数据看板：关键指标统计、最近报名线索
- 内容管理：峰会 / 资讯 / 展商 / 报名线索的增删改查与搜索

---

## 截图

> 建议在此处放入 3–4 张页面截图，GitHub 会直接渲染。例如：

```markdown
![首页](docs/screenshots/home.png)
![峰会列表](docs/screenshots/events.png)
![后台看板](docs/screenshots/dashboard.png)
```

---

## 本地运行

### 环境要求
- Node.js 18+
- Python 3.9+

### 一键启动（Windows）

```bat
start.bat
```

脚本会自动完成：安装前端依赖 → 构建前端 → 创建 Python 虚拟环境并安装依赖 → 启动服务。

### 手动启动

```bash
# 1) 前端
cd frontend
npm install
npm run build

# 2) 后端（项目内虚拟环境）
cd ../backend
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m uvicorn app:app --host 127.0.0.1 --port 8000
```

浏览器打开：

| 入口 | 地址 |
| --- | --- |
| 前台首页 | <http://127.0.0.1:8000/> |
| 后台管理 | <http://127.0.0.1:8000/admin> |
| API 文档 | <http://127.0.0.1:8000/docs> |

**演示账号：`admin` / `orbit2026`**

> 该密码为本地演示默认值。生产环境请通过环境变量 `ADMIN_USER`、`ADMIN_PASSWORD`、`ADMIN_TOKEN_TTL` 覆盖，切勿使用默认凭据上线。

---

## 目录结构

```
finorbit-site/
├── start.bat                    # 一键启动脚本（自动装依赖、构建、启动）
├── README.md
├── backend/
│   ├── app.py                   # 全部后端逻辑：接口、鉴权、种子数据
│   ├── requirements.txt
│   └── finorbit.db              # 运行时自动生成（已加入 .gitignore）
└── frontend/
    ├── src/
    │   ├── api/index.js         # Axios 封装与拦截器
    │   ├── router/index.js      # 路由与鉴权守卫
    │   ├── layouts/             # 前台 / 后台布局
    │   ├── components/          # 通用 CRUD 管理组件
    │   ├── views/front/         # 前台页面
    │   ├── views/admin/         # 后台页面
    │   └── styles/              # 全局样式与渐变主题
    ├── index.html
    ├── package.json
    ├── vite.config.js
    └── dist/                    # 构建产物（已加入 .gitignore）
```

---

## API 设计

**公开接口**

| 方法 | 路径 | 说明 |
| --- | --- | --- |
| GET | `/api/events` | 活动列表（支持状态 / 类型 / 关键词筛选） |
| GET | `/api/events/{id}` | 活动详情 |
| GET | `/api/news` | 资讯列表（支持分类与数量限制） |
| GET | `/api/news/{id}` | 资讯详情（自动累加阅读数） |
| GET | `/api/exhibitors` | 展商列表（支持关键词搜索） |
| POST | `/api/registrations` | 提交报名 |

**后台接口**（需 `Authorization: Bearer <token>`）

| 方法 | 路径 | 说明 |
| --- | --- | --- |
| POST | `/api/admin/login` | 登录，签发随机 Token |
| POST | `/api/admin/logout` | 退出，撤销 Token |
| GET | `/api/admin/me` | 校验当前登录态 |
| GET | `/api/admin/stats` | 数据统计 |
| GET / POST / PUT / DELETE | `/api/admin/{resource}` | 资源 CRUD |

`resource` 取值为 `events` / `news` / `exhibitors` / `registrations`。

---

## 说明

- `.gitignore` 已排除 `node_modules`、`.venv`、`dist`、`*.db` 等可复现或含本地路径的内容。
- 删除 `backend/finorbit.db` 后重启服务，会自动重建数据库并写入种子数据。
- 前端开发模式：`cd frontend && npm run dev`（5173 端口，`/api` 已代理到 8000）。
