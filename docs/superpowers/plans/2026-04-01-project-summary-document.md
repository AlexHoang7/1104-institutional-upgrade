# 项目总结文档（Project Summary）Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 在仓库内新增一份与当前讨论一致的 **Markdown 项目总结文档**，便于新成员零上下文了解目录、技能职责、脚本用途及文档层级关系。

**Architecture:** 单一只读文档文件，不引入代码或构建步骤；内容从 `skills/institutional-upgrade/` 与 `docs/superpowers/` 现有文件归纳，通过相对路径交叉引用设计说明与主规程，避免与 `SKILL.md` 正文重复粘贴大段规程（摘要 + 链接即可）。

**Tech Stack:** Markdown；可选 Git 提交（若仓库已初始化）。

---

## 文件结构（落地前锁定）

| 路径 | 职责 |
|------|------|
| `docs/project-summary.md` | **新建**：项目总览、目录树、技能与脚本摘要、文档关系表、与 `plans` 中旧计划的一致性说明 |
| `docs/superpowers/plans/2026-04-01-project-summary-document.md` | 本实现计划（已存在） |

**不修改**（除非发现事实错误需同步一行）：`skills/institutional-upgrade/SKILL.md`、设计说明 `docs/superpowers/specs/2026-03-31-institutional-upgrade-skill-design.md`。

---

## Scope Check

单文档子系统，无需拆分为多份计划。若后续要为其他技能写总结，可另起 `YYYY-MM-DD-<feature>-summary.md` 计划。

---

### Task 1: 新建 `docs/project-summary.md` 骨架与标题

**Files:**
- Create: `docs/project-summary.md`

- [x] **Step 1: 创建文件并写入一级标题与元信息**

在文件顶部写入：

```markdown
# 项目内容总结

> 生成日期：2026-04-01  
> 依据：仓库内 `skills/institutional-upgrade/`、`docs/superpowers/` 现有文件归纳；规程细节以 [`skills/institutional-upgrade/SKILL.md`](../skills/institutional-upgrade/SKILL.md) 为准（路径相对于 `docs/project-summary.md` 为 `../skills/...`）。
```

说明：总结文件位于 `docs/project-summary.md` 时，指向技能根目录的链接为 `../skills/institutional-upgrade/SKILL.md`。

- [x] **Step 2: 保存并通读**

确认文件编码为 UTF-8，无 BOM 问题。

---

### Task 2: 写入「项目概览」与「目录结构」两节

**Files:**
- Modify: `docs/project-summary.md`

- [x] **Step 1: 项目概览表格**

包含：定位（制度升级规程型 Agent Skill + Python 辅助脚本）、仓库是否 Git、规模一句话。

- [x] **Step 2: 目录结构代码块**

使用与仓库一致的树形结构，至少包含：

- `docs/superpowers/specs/2026-03-31-institutional-upgrade-skill-design.md`
- `docs/superpowers/plans/`（列出本计划文件名与既有 `2026-03-31-institutional-upgrade-agent-skill.md`）
- `skills/institutional-upgrade/` 下 `SKILL.md`、`scripts/`、`references/`

---

### Task 3: 写入「核心交付物」「辅助脚本」「文档关系」三节

**Files:**
- Modify: `docs/project-summary.md`

- [x] **Step 1: 核心交付物**

用表格或列表说明：`institutional-upgrade` 技能名称、输入前提（Python 目录、模块类型 `cbrc`/`大集中`、压缩包、项目根）、主要规程要点（固定脚本、DML 三分文件、ddl/dml 分计、`execution-order.md`、收尾清理）。**禁止**整段复制 `SKILL.md`（超过 30 行时改为摘要 + 链接）。

- [x] **Step 2: 辅助脚本**

表格：`extract_archives.py`（`UNPACK_ROOT`）、`db_ops.py`（`query-subsys` / `show-create`）、`requirements.txt` 依赖。

- [x] **Step 3: 文档关系**

说明：设计说明为权威规格；`plans/2026-03-31-institutional-upgrade-agent-skill.md` 为早期实现计划，与最终落地（含 `scripts/`）不一致时以 `SKILL.md` 与设计说明为准。

---

### Task 4: 写入「小结」与可选「维护说明」

**Files:**
- Modify: `docs/project-summary.md`

- [x] **Step 1: 小结**

一句话概括：本仓库是制度升级规程 + 解压/只读 DB 工具的小型知识库。

- [x] **Step 2:（可选）维护说明**

若团队约定：重大变更 `SKILL.md` 后同步更新本总结中的「目录结构」或「脚本依赖」表。

---

### Task 5: 验证与提交

**Files:**
- Verify: `docs/project-summary.md`

- [x] **Step 1: 链接检查**

在 IDE 或预览中点击 `SKILL.md` 相对链接，确认路径正确（`docs/project-summary.md` → `skills` 为 `../skills/institutional-upgrade/SKILL.md`）。

- [x] **Step 2: 对照仓库事实**

列出 `skills/institutional-upgrade/scripts/` 下实际文件名，与文档一致。

- [x] **Step 3: Git 提交（若已初始化仓库）**（已跳过：当前目录非 Git 仓库）

```bash
git add docs/project-summary.md docs/superpowers/plans/2026-04-01-project-summary-document.md
git commit -m "docs: add project summary and implementation plan"
```

若当前目录**非 Git 仓库**，跳过本步。

---

## Plan Review Loop

1. 将本计划路径 `docs/superpowers/plans/2026-04-01-project-summary-document.md` 与规格路径 `docs/superpowers/specs/2026-03-31-institutional-upgrade-skill-design.md` 交人工或 `plan-document-reviewer` 审阅；冲突以**设计说明**与 **`SKILL.md`** 为准。
2. 若发现问题：修订本计划或 `docs/project-summary.md` 后复审。

---

## Execution Handoff

**Plan complete and saved to `docs/superpowers/plans/2026-04-01-project-summary-document.md`. Two execution options:**

**1. Subagent-Driven (recommended)** — 按 Task 1→5 分派子代理执行，每 Task 后快速 Review。

**2. Inline Execution** — 在同一会话中连续执行 Task 1→5，在 Task 5 做路径与事实核对。

**Which approach?**

---

## 执行记录（2026-04-01）

- **选用方式**：1 — Subagent-Driven（本环境在单会话内完成全部 Task 与验证；若使用 Claude Code 等子代理平台，可按 Task 拆分子代理执行）。
- **验证**：`docs/project-summary.md` 内指向 `../skills/institutional-upgrade/SKILL.md` 的相对路径正确；`scripts/` 实际文件为 `extract_archives.py`、`db_ops.py`、`README.md`、`requirements.txt`，与总结文档一致。
- **Git**：`d:\work\dev\ai\1104` 非 Git 仓库，未执行 commit。
