# ZJLNG v6 项目状态 (SSOT)

> 单一真实来源文档，所有开发决策以此为准

## 工作目录约定

| 路径 | 用途 |
|------|------|
| `../2026_v5` | 只读参考，不开发不提交 |
| `./` (2026_v6) | 唯一真实工作区 |

---

## 当前焦点

**Phase 1: 基础架构 + RBAC**

---

## 任务看板

### NEXT
| ID | 任务 | 状态 |
|----|------|------|
| T0005 | 业务模型：customers, bottles, sales | TODO |
| T0006 | 客户模块 CRUD API + 前端页面 | TODO |

### DONE
| ID | 任务 |
|----|------|
| T0001 | 初始化 v6 仓库布局 + SSOT 文档骨架 |
| T0002 | 后端骨架：Flask app + extensions + config |
| T0003 | Auth: JWT login + /me + axios interceptor + route guard |
| T0004 | 组件库 P0: ZButton/ZInput/ZSelect/ZModal/ZCard/ZTable |

---

## 技术栈

### 前端 (web/)
- Vue 3 + TypeScript
- Vite
- Pinia
- Vue Router 4
- Axios
- SCSS

### 后端 (api/)
- Flask 3.0
- SQLAlchemy 2.0
- Flask-Migrate (Alembic)
- Pydantic 2.x
- PyJWT
- PostgreSQL 15+

---

## 数据模型概览

### RBAC
- users, roles, permissions, role_permissions, user_roles

### 业务
- customers, bottle_types, bottles, inventory_ledger
- sales, sale_out_items, sale_back_items
- fillings, vehicles, deliveries

---

## API 端点

| 模块 | 端点 | 操作 |
|------|------|------|
| 认证 | /api/auth | login, logout, me, refresh |
| 用户 | /api/users | CRUD |
| 销售 | /api/sales | CRUD, confirm, cancel |
| 瓶子 | /api/bottles | CRUD, search |
| 客户 | /api/customers | CRUD, suggest |

---

## 关键约定

1. **软删除**: 所有业务表使用 `is_deleted` 字段
2. **审计字段**: `created_at`, `created_by`, `updated_at`, `updated_by`
3. **数值精度**: 金额 DECIMAL(12,2), 重量 DECIMAL(10,2)
4. **时区**: 数据库存 UTC，前端显示本地时区
5. **台账模式**: 库存变动通过 inventory_ledger 流水记录
