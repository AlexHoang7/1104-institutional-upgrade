# 项目内容总结

> **生成日期**：2026-04-01  
> **依据**：仓库内 `skills/institutional-upgrade/`、`docs/superpowers/` 现有文件归纳。规程与硬门禁的**唯一执行依据**为 [`skills/institutional-upgrade/SKILL.md`](../skills/institutional-upgrade/SKILL.md)。

---

## 1. 项目概览

| 项 | 说明 |
|----|------|
| **定位** | 面向「制度升级」场景的 **Cursor/Agent 规程型技能包**，配套 **Python 辅助脚本**（解压、测试库只读查询、表结构导出）。 |
| **仓库状态** | 工作区可能**未初始化 Git**；若已纳入版本管理，可对 `docs/` 与 `skills/` 变更单独提交。 |
| **规模** | 少量 Markdown 设计/计划文档 + 技能目录 `skills/institutional-upgrade/`（含 `SKILL.md`、脚本与参考）。 |

---

## 2. 目录结构

```text
1104/
├── docs/
│   ├── project-summary.md          # 本文件（项目总结）
│   └── superpowers/
│       ├── specs/
│       │   └── 2026-03-31-institutional-upgrade-skill-design.md
│       └── plans/
│           ├── 2026-03-31-institutional-upgrade-agent-skill.md
│           └── 2026-04-01-project-summary-document.md
└── skills/institutional-upgrade/
    ├── SKILL.md
    ├── scripts/
    │   ├── extract_archives.py
    │   ├── db_ops.py
    │   ├── requirements.txt
    │   └── README.md
    └── references/
        ├── README.md
        └── pip-install.md
```

---

## 3. 核心交付物：`institutional-upgrade` 技能

- **技能名**：`institutional-upgrade`（见 `SKILL.md` 的 YAML front matter）。
- **任务输入（摘要）**：用户须提供 **Python 安装目录**、**制度升级模块类型**（仅 `cbrc` 或 `大集中`）、**厂商压缩包路径**（`.zip` / `.rar` / `.7z`）、**项目根路径**；连库前须完成**七项检查表**（含版本号、版本日期、JDBC、用户名、密码等）。
- **规程要点（摘要）**：
  - 解压与数据库只读访问**必须**通过 `scripts/` 下固定脚本完成，禁止会话内手写等价实现。
  - **`cbrc`**：用 `query-subsys` 反查模块；**`大集中`**：`<模块>` 固定为 `fsss`，不得用 `query-subsys` 定模块。
  - 厂商变更 DML 按报表拆成 `delete` / `update` / `insert` 分文件；执行顺序以**厂商语句时间线**为准，非固定 D-U-I。
  - `ddl` 与 `dml` **两套独立序号**；单文件 UTF-8 ≤ 1024 KB；推荐生成 `execution-order.md` 分阶段清单。
  - 任务结束须清理临时文件，保留约定路径下的交付物。

完整条款、命名表与工作流见 [`SKILL.md`](../skills/institutional-upgrade/SKILL.md)。

---

## 4. 辅助脚本（技术摘要）

| 路径 | 功能 |
|------|------|
| `scripts/extract_archives.py` | 顶层与嵌套解压；成功时 stdout **最后一行**为 `UNPACK_ROOT=<绝对路径>`。`.zip` 标准库；`.7z` 用 `py7zr`；`.rar` 等可依赖系统 **7z**（PATH）。 |
| `scripts/db_ops.py` | **只读**：`query-subsys`（查 `cbrc_shet_info`）；`show-create`（`SHOW CREATE TABLE`）。支持环境变量 `MYSQL_PASSWORD`。 |
| `scripts/requirements.txt` | `pymysql>=1.1.0`，`py7zr>=0.20.0` |

依赖安装须使用 `"{Python安装目录}\python.exe -m pip"`，并遵循 [`references/pip-install.md`](../skills/institutional-upgrade/references/pip-install.md) 中的镜像与 `--trusted-host` 要求。

---

## 5. 文档关系

| 文档 | 作用 |
|------|------|
| [`docs/superpowers/specs/2026-03-31-institutional-upgrade-skill-design.md`](superpowers/specs/2026-03-31-institutional-upgrade-skill-design.md) | 设计说明：目标、硬门禁、路径命名、工作流、变更记录。 |
| [`docs/superpowers/plans/2026-03-31-institutional-upgrade-agent-skill.md`](superpowers/plans/2026-03-31-institutional-upgrade-agent-skill.md) | 较早的**实现计划**；其中部分表述（如早期「纯 Markdown、无脚本硬依赖」）已被仓库中的 **`scripts/`** 替代。 |
| [`docs/superpowers/plans/2026-04-01-project-summary-document.md`](superpowers/plans/2026-04-01-project-summary-document.md) | 生成本总结文档的 **writing-plans** 实现计划。 |

**一致性原则**：与最终实现不一致时，以 **[`SKILL.md`](../skills/institutional-upgrade/SKILL.md)** 与 **设计说明 `specs`** 为准。

---

## 6. 小结

本仓库是一个 **制度升级规程 + 解压/数据库只读 Python 工具** 的小型知识库：执行入口为 `skills/institutional-upgrade/SKILL.md`，设计依据在 `docs/superpowers/specs/`。

**维护建议**：若对 `SKILL.md` 或脚本职责有重大变更，请同步更新本页「目录结构」「辅助脚本」或「文档关系」中的事实性描述。

---

## 7. 变更记录

| 日期 | 说明 |
|------|------|
| 2026-04-01 | 初版：按讨论与仓库现状整理 |
