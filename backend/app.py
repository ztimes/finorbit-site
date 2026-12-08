"""FINORBIT 星轨金融科技展平台后端：FastAPI + SQLite（标准库 sqlite3，零 ORM 依赖）"""
import os
import secrets
import sqlite3
import time
from datetime import datetime
from pathlib import Path

from fastapi import FastAPI, Depends, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "finorbit.db"
DIST_DIR = BASE_DIR.parent / "frontend" / "dist"

ADMIN_USER = os.getenv("ADMIN_USER", "admin")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "orbit2026")
TOKEN_TTL = int(os.getenv("ADMIN_TOKEN_TTL", "28800"))  # 默认 8 小时
# 登录时随机签发 token，进程内保存；重启后所有会话自动失效
_active_tokens: dict[str, float] = {}

app = FastAPI(title="FINORBIT API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------------------------------------------------------------- DB helpers
def connect():
    conn = sqlite3.connect(DB_PATH, timeout=10)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def rows_to_list(rows):
    return [dict(row) for row in rows]


SCHEMA = """
CREATE TABLE IF NOT EXISTS events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    en_title TEXT DEFAULT '',
    country TEXT DEFAULT '',
    city TEXT NOT NULL,
    date TEXT NOT NULL,
    type TEXT DEFAULT '峰会',
    status TEXT DEFAULT '期待中',
    theme TEXT DEFAULT 'ocean',
    summary TEXT DEFAULT '',
    description TEXT DEFAULT '',
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS news (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    summary TEXT DEFAULT '',
    content TEXT DEFAULT '',
    category TEXT DEFAULT '展商新闻',
    date TEXT NOT NULL,
    theme TEXT DEFAULT 'ocean',
    views INTEGER DEFAULT 0,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS exhibitors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    en_name TEXT DEFAULT '',
    country TEXT DEFAULT '',
    industry TEXT DEFAULT '金融科技',
    event TEXT DEFAULT '',
    description TEXT DEFAULT '',
    theme TEXT DEFAULT 'ocean',
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS registrations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    event_id INTEGER,
    event_title TEXT DEFAULT '',
    name TEXT NOT NULL,
    company TEXT DEFAULT '',
    email TEXT NOT NULL,
    phone TEXT DEFAULT '',
    role TEXT DEFAULT '',
    message TEXT DEFAULT '',
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
"""

# 以下全部为演示用虚构数据，不对应任何真实机构、人物或活动
EVENTS_SEED = [
    ("FINORBIT 上海峰会 2027", "FINORBIT SHANGHAI 2027", "中国", "上海", "2027-03-18", "峰会", "报名中", "aurora",
     "连接亚洲与全球金融科技决策者的年度峰会。",
     "FINORBIT 上海峰会 2027 将于 2027 年 3 月 18 日举行。峰会把支付创新、数字资产、智能风控与开放银行放在同一张议程表上，邀请来自二十多个市场的创业者、投资机构与技术团队，共同寻找金融科技的下一条增长轨道。"),
    ("FINORBIT Singapore 2027", "FINORBIT SINGAPORE 2027", "新加坡", "新加坡", "2027-05-12", "峰会", "期待中", "ocean",
     "东南亚金融科技生态的连接枢纽。",
     "FINORBIT Singapore 2027 聚焦东南亚数字金融的下一个十年。一天的紧凑议程涵盖跨境支付、嵌入式金融与普惠理财，并为参展团队安排一对一商务对接。"),
    ("FINORBIT Dubai 2027", "FINORBIT DUBAI 2027", "阿联酋", "迪拜", "2027-06-03", "峰会", "期待中", "desert",
     "面向中东与非洲市场的金融科技前沿。",
     "FINORBIT Dubai 2027 以「新市场的连接力」为主题，邀请区域银行、支付服务商与科技团队，讨论跨境结算、数字身份与新兴市场的用户增长。"),
    ("FINORBIT 中国香港论坛 2027", "FINORBIT HONG KONG FORUM 2027", "中国香港", "中国香港", "2027-09-16 ~ 2027-09-17", "峰会", "期待中", "violet",
     "两天高密度议程，连接亚洲与国际资本。",
     "FINORBIT 中国香港论坛 2027 将于 9 月 16 至 17 日举行，围绕数字资产托管、财富科技与跨境合规展开讨论，为亚洲与国际市场搭建对话桥梁。"),
    ("FINORBIT London 2027", "FINORBIT LONDON 2027", "英国", "伦敦", "2027-10-21", "峰会", "期待中", "midnight",
     "欧洲金融科技创新与监管对话的年度现场。",
     "FINORBIT London 2027 把监管科技、开放金融与可持续金融放在聚光灯下，面向行业人士与公众开放部分议程，呈现欧洲市场的最新实验。"),
    ("FINORBIT Frankfurt 2026", "FINORBIT FRANKFURT 2026", "德国", "法兰克福", "2026-11-12", "峰会", "精彩回顾", "azure",
     "以「信任的基础设施」为主题，回顾欧洲金融科技的一年。",
     "FINORBIT Frankfurt 2026 在法兰克福圆满落幕。来自支付、清算、资产管理领域的团队围绕合规科技与数据信任展开讨论，并发布了年度「星轨指数」欧洲部分。"),
    ("Orbit Night · 纽约", "ORBIT NIGHT NEW YORK", "美国", "纽约", "2026-10-08", "沙龙", "精彩回顾", "sunset",
     "华尔街之外的金融科技轻松社交之夜。",
     "Orbit Night 纽约站以轻松的社交形式连接创始人、投资人与产品团队，围绕新市场进入与团队建设进行了开放式交流。"),
    ("FINORBIT Tokyo Salon", "FINORBIT TOKYO SALON", "日本", "东京", "2026-09-19", "沙龙", "精彩回顾", "aurora",
     "聚焦支付体验与零售金融创新的小型闭门交流。",
     "FINORBIT Tokyo Salon 邀请本地银行科技团队与创业公司，就钱包互联互通、无感支付与用户隐私保护交换了实践经验。"),
    ("FINORBIT Sydney Salon", "FINORBIT SYDNEY SALON", "澳大利亚", "悉尼", "2026-08-07", "沙龙", "精彩回顾", "ocean",
     "澳洲金融科技社区的海边聚会。",
     "FINORBIT Sydney Salon 在海边举办，话题从嵌入式理财延伸到气候金融数据，为本地生态创造了一次自由的交流机会。"),
    ("FINORBIT 深圳创投日", "FINORBIT SHENZHEN INVESTOR DAY", "中国", "深圳", "2026-07-11", "沙龙", "精彩回顾", "midnight",
     "早期金融科技项目与投资机构的面对面。",
     "FINORBIT 深圳创投日安排了二十场精简路演与自由交流，覆盖智能风控、企业财资与小微金融工具等方向。"),
    ("FINORBIT São Paulo 2026", "FINORBIT SAO PAULO 2026", "巴西", "圣保罗", "2026-05-28", "峰会", "精彩回顾", "desert",
     "拉美数字金融生态的首次年度聚会。",
     "FINORBIT São Paulo 2026 聚焦即时支付、信贷科技与普惠金融，展示了拉美市场在用户增长与风险控制上的独特路径。"),
    ("FINORBIT Nairobi Forum", "FINORBIT NAIROBI FORUM", "肯尼亚", "内罗毕", "2026-03-06", "沙龙", "精彩回顾", "violet",
     "移动支付与小微金融的本地实践交流。",
     "FINORBIT Nairobi Forum 汇集本地金融科技公司与合作机构，讨论移动钱包生态、代理网络与小微商户的数字化工具。"),
]

NEWS_SEED = [
    ("FINORBIT 2026 法兰克福站圆满落幕", "为期一天的峰会在法兰克福举行，围绕信任基础设施展开多场讨论。", "展商新闻", "2026-11-15", "azure",
     "FINORBIT 2026 法兰克福站于 11 月 12 日圆满落幕。本届峰会以「信任的基础设施」为主题，设置了支付架构、合规科技、数据与隐私三场主论坛。\n\n来自欧洲与亚洲的团队共同发布了「星轨指数」欧洲部分，指出跨境结算的标准化与可解释风控正在成为下一阶段的共同议题。"),
    ("《轨道对话》专访 NovaPay 首席执行官 Mira Chen", "谈跨境支付网络、团队全球化与产品本地化。", "高端访谈", "2026-11-03", "violet",
     "《轨道对话》是 FINORBIT 推出的系列访谈，记录金融科技从业者对市场变化的真实判断。\n\n本期邀请虚构企业 NovaPay 首席执行官 Mira Chen，她是本站为演示内容虚构的人物。她分享了支付网络如何在不同市场之间建立可信连接，以及团队在全球化过程中遇到的产品本地化挑战。"),
    ("新一代清算网络如何重塑跨境结算", "对话 Aster Digital 技术负责人，解析清算架构的演进。", "高端访谈", "2026-10-21", "aurora",
     "在跨境交易日益频繁的背景下，清算网络的效率与透明度成为行业焦点。\n\n本期《轨道对话》邀请虚构企业 Aster Digital 的技术负责人（演示人物），从架构设计、对账效率与异常处置三个角度，解释新一代清算网络如何降低结算摩擦。"),
    ("FINORBIT 上海峰会 2027 报名通道开启", "年度首站将于 2027 年 3 月 18 日在上海举行。", "展会公告", "2026-10-09", "midnight",
     "FINORBIT 上海峰会 2027 报名通道现已开启。峰会将于 2027 年 3 月 18 日举行，面向支付、数字资产、财富科技与风控领域的团队开放报名。\n\n首批确认的议题包括开放银行接口实践、智能风控模型治理与跨境产品本地化。"),
    ("2026 星轨指数：全球金融科技信心回升", "年度调研显示，企业在合规科技与跨境连接上的投入明显增加。", "行业观察", "2026-09-28", "ocean",
     "FINORBIT 研究团队发布的年度「星轨指数」显示，受访企业在合规科技、跨境连接与数据基础设施上的投入意愿较上一年度明显回升。\n\n报告同时指出，产品透明度与用户教育正在成为金融科技公司建立长期信任的关键因素。本报告为本站演示内容，数据均为虚构。"),
]

EXHIBITORS_SEED = [
    ("NovaPay", "诺瓦支付", "中国香港", "跨境支付", "FINORBIT Frankfurt 2026", "一家虚构的支付科技公司，专注于为中小商户提供多币种收款与结算工具。其演示产品强调清晰的费率结构与可追踪的资金路径。", "aurora"),
    ("Orbit Markets", "轨道市场", "英国", "多资产交易", "FINORBIT Frankfurt 2026", "虚构的多资产交易平台，提供跨市场的订单管理与风险监控工具。团队在演示案例中展示了如何把复杂的市场数据转化为可读的决策面板。", "azure"),
    ("Lumen Trading", "流明交易", "新加坡", "数字资产做市", "FINORBIT Singapore 2027", "虚构的数字资产做市团队，关注流动性与价格发现机制。其分享重点是如何用自动化策略在不同市场环境下维持稳定的报价质量。", "violet"),
    ("Vertex Capital", "顶点资本", "阿联酋", "资产管理", "FINORBIT Dubai 2027", "虚构的资产管理机构，演示了面向不同风险偏好的组合构建流程，以及用可视化方式向客户解释投资逻辑的方法。", "midnight"),
    ("QuantaFX", "量子外汇", "毛里求斯", "外汇科技", "FINORBIT Shanghai 2027", "虚构的外汇科技企业，专注交易基础设施与低延迟执行。其展示重点是把复杂的系统指标转化为运营团队可以直接使用的监控视图。", "ocean"),
    ("Solstice Bank", "日落银行", "德国", "数字银行", "FINORBIT Frankfurt 2026", "虚构的数字银行，强调账户体验与透明的费用说明。在产品演示中，团队介绍了如何用清晰的信息架构降低用户理解成本。", "desert"),
    ("Aster Digital", "星数字", "中国", "区块链基础设施", "FINORBIT Shenzhen Investor Day", "虚构的区块链基础设施团队，提供账本工具与数据校验服务。其案例关注如何在不牺牲可审计性的前提下提升系统吞吐。", "sunset"),
    ("Helio Clearing", "赫利欧清算", "荷兰", "清算与结算", "FINORBIT Frankfurt 2026", "虚构的清算服务商，演示多机构之间的对账流程与异常处理机制。其方案强调可解释的状态流转与清晰的责任边界。", "aurora"),
]


def seed_data():
    conn = connect()
    try:
        if conn.execute("SELECT COUNT(*) FROM events").fetchone()[0] == 0:
            conn.executemany(
                "INSERT INTO events (title,en_title,country,city,date,type,status,theme,summary,description) "
                "VALUES (?,?,?,?,?,?,?,?,?,?)", EVENTS_SEED)
        if conn.execute("SELECT COUNT(*) FROM news").fetchone()[0] == 0:
            conn.executemany(
                "INSERT INTO news (title,summary,category,date,theme,content) VALUES (?,?,?,?,?,?)",
                [(n[0], n[1], n[2], n[3], n[4], n[5]) for n in NEWS_SEED])
        if conn.execute("SELECT COUNT(*) FROM exhibitors").fetchone()[0] == 0:
            conn.executemany(
                "INSERT INTO exhibitors (name,en_name,country,industry,event,description,theme) "
                "VALUES (?,?,?,?,?,?,?)", EXHIBITORS_SEED)
        conn.commit()
    finally:
        conn.close()


@app.on_event("startup")
def startup():
    conn = connect()
    try:
        conn.executescript(SCHEMA)
        conn.commit()
    finally:
        conn.close()
    seed_data()


# ---------------------------------------------------------------- Auth
def _clean_expired_tokens():
    now = time.time()
    for token, expires in list(_active_tokens.items()):
        if expires <= now:
            _active_tokens.pop(token, None)


def require_admin(authorization: str | None = Header(default=None)):
    _clean_expired_tokens()
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="请先登录后台")
    token = authorization[7:].strip()
    if not _active_tokens.get(token):
        raise HTTPException(status_code=401, detail="登录状态已失效，请重新登录")
    return token


@app.post("/api/admin/login")
def admin_login(payload: dict):
    if payload.get("username") != ADMIN_USER or payload.get("password") != ADMIN_PASSWORD:
        raise HTTPException(status_code=401, detail="账号或密码错误")
    _clean_expired_tokens()
    token = secrets.token_urlsafe(32)
    _active_tokens[token] = time.time() + TOKEN_TTL
    return {"token": token, "username": ADMIN_USER, "expires_in": TOKEN_TTL}


@app.post("/api/admin/logout")
def admin_logout(token: str = Depends(require_admin)):
    _active_tokens.pop(token, None)
    return {"message": "已退出登录"}


@app.get("/api/admin/me")
def admin_me(_=Depends(require_admin)):
    return {"username": ADMIN_USER}


# ---------------------------------------------------------------- Public API
@app.get("/api/events")
def list_events(status: str | None = None, type: str | None = None, keyword: str | None = None):
    sql = "SELECT * FROM events WHERE 1=1"
    args = []
    if status:
        sql += " AND status = ?"
        args.append(status)
    if type:
        sql += " AND type = ?"
        args.append(type)
    if keyword:
        sql += " AND (title LIKE ? OR city LIKE ? OR country LIKE ? OR en_title LIKE ?)"
        args += [f"%{keyword}%"] * 4
    sql += " ORDER BY date DESC"
    conn = connect()
    try:
        return rows_to_list(conn.execute(sql, args).fetchall())
    finally:
        conn.close()


@app.get("/api/events/{event_id}")
def get_event(event_id: int):
    conn = connect()
    try:
        row = conn.execute("SELECT * FROM events WHERE id=?", (event_id,)).fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="活动不存在")
        return dict(row)
    finally:
        conn.close()


@app.get("/api/news")
def list_news(category: str | None = None, limit: int = 20):
    sql = "SELECT * FROM news WHERE 1=1"
    args = []
    if category:
        sql += " AND category = ?"
        args.append(category)
    sql += " ORDER BY date DESC LIMIT ?"
    args.append(limit)
    conn = connect()
    try:
        return rows_to_list(conn.execute(sql, args).fetchall())
    finally:
        conn.close()


@app.get("/api/news/{news_id}")
def get_news(news_id: int):
    conn = connect()
    try:
        row = conn.execute("SELECT * FROM news WHERE id=?", (news_id,)).fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="资讯不存在")
        conn.execute("UPDATE news SET views=views+1 WHERE id=?", (news_id,))
        conn.commit()
        return dict(row)
    finally:
        conn.close()


@app.get("/api/exhibitors")
def list_exhibitors(keyword: str | None = None):
    conn = connect()
    try:
        if keyword:
            rows = conn.execute(
                "SELECT * FROM exhibitors WHERE name LIKE ? OR industry LIKE ? OR description LIKE ? ORDER BY id",
                (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%")).fetchall()
        else:
            rows = conn.execute("SELECT * FROM exhibitors ORDER BY id").fetchall()
        return rows_to_list(rows)
    finally:
        conn.close()


@app.post("/api/registrations")
def create_registration(payload: dict):
    name = (payload.get("name") or "").strip()
    email = (payload.get("email") or "").strip()
    if not name or not email:
        raise HTTPException(status_code=400, detail="姓名和邮箱为必填项")
    event_title = ""
    if payload.get("event_id"):
        conn = connect()
        try:
            row = conn.execute("SELECT title FROM events WHERE id=?", (payload["event_id"],)).fetchone()
            event_title = row["title"] if row else ""
        finally:
            conn.close()
    conn = connect()
    try:
        cur = conn.execute(
            "INSERT INTO registrations (event_id,event_title,name,company,email,phone,role,message,created_at) "
            "VALUES (?,?,?,?,?,?,?,?,?)",
            (payload.get("event_id"), event_title, name, payload.get("company", ""), email,
             payload.get("phone", ""), payload.get("role", ""), payload.get("message", ""),
             datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
        conn.commit()
        return {"id": cur.lastrowid, "message": "报名提交成功"}
    finally:
        conn.close()


# ---------------------------------------------------------------- Admin CRUD
def generic_list(table, order="id DESC"):
    conn = connect()
    try:
        return rows_to_list(conn.execute(f"SELECT * FROM {table} ORDER BY {order}").fetchall())
    finally:
        conn.close()


def generic_create(table, fields, payload):
    cols = [f for f in fields if f in payload]
    if not cols:
        raise HTTPException(status_code=400, detail="没有可保存的字段")
    values = [payload[f] for f in cols]
    sql = f"INSERT INTO {table} ({','.join(cols)}) VALUES ({','.join('?' for _ in cols)})"
    conn = connect()
    try:
        cur = conn.execute(sql, values)
        conn.commit()
        return {"id": cur.lastrowid, "message": "创建成功"}
    finally:
        conn.close()


def generic_update(table, fields, item_id, payload):
    cols = [f for f in fields if f in payload]
    if not cols:
        raise HTTPException(status_code=400, detail="没有可更新的字段")
    values = [payload[f] for f in cols] + [item_id]
    sql = f"UPDATE {table} SET {','.join(f + '=?' for f in cols)} WHERE id=?"
    conn = connect()
    try:
        cur = conn.execute(sql, values)
        conn.commit()
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail="记录不存在")
        return {"message": "更新成功"}
    finally:
        conn.close()


def generic_delete(table, item_id):
    conn = connect()
    try:
        cur = conn.execute(f"DELETE FROM {table} WHERE id=?", (item_id,))
        conn.commit()
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail="记录不存在")
        return {"message": "删除成功"}
    finally:
        conn.close()


EVENT_FIELDS = ["title", "en_title", "country", "city", "date", "type", "status", "theme", "summary", "description"]
NEWS_FIELDS = ["title", "summary", "content", "category", "date", "theme", "views"]
EXHIBITOR_FIELDS = ["name", "en_name", "country", "industry", "event", "description", "theme"]


@app.get("/api/admin/events")
def admin_events(_=Depends(require_admin)):
    return generic_list("events", "date DESC")


@app.post("/api/admin/events")
def admin_create_event(payload: dict, _=Depends(require_admin)):
    if not payload.get("title"):
        raise HTTPException(status_code=400, detail="请填写活动名称")
    return generic_create("events", EVENT_FIELDS, payload)


@app.put("/api/admin/events/{item_id}")
def admin_update_event(item_id: int, payload: dict, _=Depends(require_admin)):
    return generic_update("events", EVENT_FIELDS, item_id, payload)


@app.delete("/api/admin/events/{item_id}")
def admin_delete_event(item_id: int, _=Depends(require_admin)):
    return generic_delete("events", item_id)


@app.get("/api/admin/news")
def admin_news(_=Depends(require_admin)):
    return generic_list("news", "date DESC")


@app.post("/api/admin/news")
def admin_create_news(payload: dict, _=Depends(require_admin)):
    if not payload.get("title"):
        raise HTTPException(status_code=400, detail="请填写资讯标题")
    return generic_create("news", NEWS_FIELDS, payload)


@app.put("/api/admin/news/{item_id}")
def admin_update_news(item_id: int, payload: dict, _=Depends(require_admin)):
    return generic_update("news", NEWS_FIELDS, item_id, payload)


@app.delete("/api/admin/news/{item_id}")
def admin_delete_news(item_id: int, _=Depends(require_admin)):
    return generic_delete("news", item_id)


@app.get("/api/admin/exhibitors")
def admin_exhibitors(_=Depends(require_admin)):
    return generic_list("exhibitors", "id")


@app.post("/api/admin/exhibitors")
def admin_create_exhibitor(payload: dict, _=Depends(require_admin)):
    if not payload.get("name"):
        raise HTTPException(status_code=400, detail="请填写展商名称")
    return generic_create("exhibitors", EXHIBITOR_FIELDS, payload)


@app.put("/api/admin/exhibitors/{item_id}")
def admin_update_exhibitor(item_id: int, payload: dict, _=Depends(require_admin)):
    return generic_update("exhibitors", EXHIBITOR_FIELDS, item_id, payload)


@app.delete("/api/admin/exhibitors/{item_id}")
def admin_delete_exhibitor(item_id: int, _=Depends(require_admin)):
    return generic_delete("exhibitors", item_id)


@app.get("/api/admin/registrations")
def admin_registrations(_=Depends(require_admin)):
    return generic_list("registrations", "id DESC")


@app.delete("/api/admin/registrations/{item_id}")
def admin_delete_registration(item_id: int, _=Depends(require_admin)):
    return generic_delete("registrations", item_id)


@app.get("/api/admin/stats")
def admin_stats(_=Depends(require_admin)):
    conn = connect()
    try:
        counts = {}
        for table in ("events", "news", "exhibitors", "registrations"):
            counts[table] = conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
        recent = rows_to_list(conn.execute(
            "SELECT id,name,company,event_title,created_at FROM registrations ORDER BY id DESC LIMIT 5").fetchall())
        cities = conn.execute("SELECT COUNT(DISTINCT city) FROM events").fetchone()[0]
        countries = conn.execute("SELECT COUNT(DISTINCT country) FROM events WHERE country!=''").fetchone()[0]
        return {
            "counts": counts,
            "recent_registrations": recent,
            "cities": cities,
            "countries": countries,
            "attendees": 138000 + counts["registrations"],
            "exhibitor_total": 2600 + counts["exhibitors"],
        }
    finally:
        conn.close()


# ---------------------------------------------------------------- Static SPA
if DIST_DIR.exists():
    app.mount("/assets", StaticFiles(directory=DIST_DIR / "assets"), name="assets")

    @app.get("/{full_path:path}", include_in_schema=False)
    def spa_fallback(full_path: str):
        target = (DIST_DIR / full_path).resolve()
        if target.is_file() and target.is_relative_to(DIST_DIR.resolve()):
            return FileResponse(target)
        return FileResponse(DIST_DIR / "index.html")
else:
    @app.get("/")
    def dev_hint():
        return JSONResponse({"message": "前端未构建。开发模式请访问 Vite：http://localhost:5173；或执行 npm run build 后刷新本页面。"})
