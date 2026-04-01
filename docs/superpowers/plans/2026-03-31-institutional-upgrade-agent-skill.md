# 制度升级 Agent Skill 实现计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 在仓库中新增纯规程型 Cursor Agent Skill（`SKILL.md`），使大模型按脑暴与设计说明完成本地制度升级包解析、模板落位、测试库结构拉取、备份与拆分 SQL 落盘及自检。

**Architecture:** 单一 Markdown 技能文件承载全部 MUST/NEVER、开篇检查表、路径与命名表、分步工作流与失败处理；不引入可执行脚本硬依赖。可选在同目录放置简短 `README` 仅说明如何引用该 Skill（若团队需要），**不**强制。

**Tech Stack:** Markdown、Cursor Agent Skills 前置元数据（YAML front matter）；无应用代码、无单元测试框架。

**权威依据：** `docs/superpowers/specs/2026-03-31-institutional-upgrade-skill-design.md`

---

## 文件结构（落地前锁定）

| 路径 | 职责 |
|------|------|
| `skills/institutional-upgrade/SKILL.md` | 唯一主交付物：规程、检查表、硬门禁、命名、工作流、连接与安全说明 |
| `docs/superpowers/specs/2026-03-31-institutional-upgrade-skill-design.md` | 已有设计说明；实现后可将其中「状态」改为已交付（可选小改） |

说明：若团队习惯将 Skill 放在用户级目录（如 `~/.cursor/skills/`），可将同一份 `SKILL.md` 复制过去；本计划以**仓库内** `skills/institutional-upgrade/SKILL.md` 为创建目标，路径明确、可版本管理。

---

### Task 1: 创建 Skill 目录与 YAML 前置元数据

**Files:**
- Create: `skills/institutional-upgrade/SKILL.md`（仅含 front matter + 占位标题）

- [ ] **Step 1: 新建目录**

在仓库根下创建 `skills/institutional-upgrade/`。

- [ ] **Step 2: 写入最小 `SKILL.md` 头部**

在文件顶部使用 Cursor/Agent Skill 常见格式（与团队现有 Skill 对齐；若无惯例，采用下列字段）：

```yaml
---
name: institutional-upgrade
description: 本地制度升级包：模板落位、按厂商顺序拆分 SQL、测试库 SHOW CREATE TABLE 备份、全局序号与 execution-order；开篇五项检查表通过后才可连库。
---
```

- [ ] **Step 3: 加一级标题与一句话摘要**

例如 `# 制度升级（本地包）规程`，并写一句适用前提：压缩包已下载并解压。

---

### Task 2: 开篇检查表与 §2.1～2.2 硬门禁正文

**Files:**
- Modify: `skills/institutional-upgrade/SKILL.md`

- [ ] **Step 1: 复制设计 §2.1 表格**

将五项（版本号、版本日期、JDBC URL、用户名、密码）写成 Markdown 表格，列含「检查项」「说明/用户填写」；写明 **五项全部确认后才可连接数据库**；写明未确认前仅允许只读扫描、**禁止**连库与向 `scripts\<版本号>\` 写 SQL，**向 `excel_template` 写入须在检查表完成后**（与设计一致）。

- [ ] **Step 2: 写入 §2.2 要点**

版本号与版本日期语义、JDBC/用户名/密码必须由用户会话内提供、Skill 不得写死凭据；连库或写入 `scripts\<版本号>\...` 的 SQL 前必须完成检查表。

---

### Task 3: 厂商顺序、作业后自检、失败处理（§2.3～2.5）

**Files:**
- Modify: `skills/institutional-upgrade/SKILL.md`

- [ ] **Step 1: §2.3 厂商 SQL 顺序**

逐条写入：文件顺序、文件内语句顺序；DML 禁止重排/跳跃/穿插以凑类型；全局序号反映厂商时间线。

- [ ] **Step 2: §2.4 作业完成后自检**

备份与厂商表意图一致；拆分后顺序与厂商一致；全局序号连续并与清单一致；不通过则修正或列缺口。

- [ ] **Step 3: §2.5 失败即停**

任何失败停止、列缺口、禁止静默跳过。

---

### Task 4: 路径、命名、全局序号、版本日期（设计 §3～4）

**Files:**
- Modify: `skills/institutional-upgrade/SKILL.md`

- [ ] **Step 1: 报表模板路径**

`项目根\suncrs\system\public\<模块>\excel_template`，说明从解压包按模块目录复制。

- [ ] **Step 2: SQL 根路径与自动建目录**

`scripts\<版本号>\tdsql\adm\rrs_autom_web\ddl` 与 `dml`，不存在则创建。

- [ ] **Step 3: 备份与拆分文件名模式**

与设计表格一致：`序号_模块_报表_bak_版本号_create.sql` / `_insert.sql`；`序号_模块_报表名_delete|update|insert.sql`；备份表名 `表名_bak_版本日期`。

- [ ] **Step 4: 全局序号与执行顺序**

一套序号跨 ddl+dml；排序规则 = 文件名数字前缀。

- [ ] **Step 5: 版本日期格式**

默认 `YYYYMMDD`，以用户当次确认为准。

---

### Task 5: 数据库连接与安全（设计 §5）

**Files:**
- Modify: `skills/institutional-upgrade/SKILL.md`

- [ ] **Step 1: JDBC 占位格式**

写入设计中的示例格式串（含 `<主机>` `<端口>` `<库名>`），**不得**填入真实主机或密码。

- [ ] **Step 2: 只读用途说明**

`SHOW CREATE TABLE` 仅用于生成备份脚本；不在规程中强制写生产；禁止在 Skill、对话日志、生成物中持久化密码。

- [ ] **Step 3: 安全提示**

凭据仅当次使用；密管与仓库策略一句话。

---

### Task 6: 分步工作流与 execution-order（设计 §6）

**Files:**
- Modify: `skills/institutional-upgrade/SKILL.md`

- [ ] **Step 1: 编号列出 7 步**

与设计 §6 一致：检查表 → 模板 → 只读解析厂商 SQL → 连库 SHOW CREATE TABLE → 分配全局序号与落盘 → `execution-order.md` → 自检。

- [ ] **Step 2: 定义 `execution-order.md` 要求**

说明必须列出**跨 ddl 与 dml** 的全局排序路径列表；可与 `scripts\<版本号>\...` 相对路径书写。

---

### Task 7: 设计说明交叉引用与可选状态更新

**Files:**
- Modify: `docs/superpowers/specs/2026-03-31-institutional-upgrade-skill-design.md`（可选）

- [ ] **Step 1: 在 `SKILL.md` 末尾增加「依据」**

指向 `docs/superpowers/specs/2026-03-31-institutional-upgrade-skill-design.md`。

- [ ] **Step 2:（可选）更新设计文档状态行**

将「待 writing-plans」改为「Skill 已按计划落地」并注明日期。

---

### Task 8: 交付验证（无自动化测试时的验收清单）

**Files:**
- Verify: `skills/institutional-upgrade/SKILL.md`

- [ ] **Step 1: 对照设计 §2～7 逐项勾选**

确认无遗漏硬门禁、检查表五项、路径表、工作流 7 步、JDBC 无真实凭据。

- [ ] **Step 2: 通读全文**

术语与 Windows 路径分隔符（`\`）与设计一致；`模块`、`报表名` 占位说明清晰。

- [ ] **Step 3: Git 提交（若已初始化仓库）**

```bash
git add skills/institutional-upgrade/SKILL.md docs/superpowers/specs/2026-03-31-institutional-upgrade-skill-design.md
git commit -m "docs: add institutional-upgrade procedural Agent Skill"
```

若当前目录**非 Git 仓库**，跳过提交，仅保留文件。

---

## Plan Review（可选）

- 将本计划路径 `docs/superpowers/plans/2026-03-31-institutional-upgrade-agent-skill.md` 与规格路径 `docs/superpowers/specs/2026-03-31-institutional-upgrade-skill-design.md` 交给人工或 `plan-document-reviewer` 子代理做一次一致性审阅；有冲突则以**设计说明**为准修订 `SKILL.md`。

---

## Execution Handoff

Plan complete and saved to `docs/superpowers/plans/2026-03-31-institutional-upgrade-agent-skill.md`. Two execution options:

**1. Subagent-Driven (recommended)** — Dispatch a fresh subagent per task, review between tasks, fast iteration.

**2. Inline Execution** — Execute tasks in this session using executing-plans, batch execution with checkpoints.

**Which approach?**
