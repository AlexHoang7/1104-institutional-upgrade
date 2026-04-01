# scripts/ — 辅助脚本

与上级目录 `SKILL.md` 配套：**解压**、**数据库只读**（`cbrc_shet_info` / `SHOW CREATE TABLE`）。

## 安装（在技能根目录执行）

技能根目录即包含 `SKILL.md` 的 `institutional-upgrade/` 文件夹（例如 `~/.claude/skills/institutional-upgrade/`）。

**必须**使用 **`../references/pip-install.md`** 中的完整命令：先由用户提供 **Python 安装目录**，再使用 **`"{Python安装目录}\python.exe" -m pip ...`**（含 **`-i`** 与 **`--trusted-host`**），不得使用裸 `pip`。

## 调用方式

在**技能根目录**下使用 **`"{Python安装目录}\python.exe" scripts/<脚本名> ...`**（见上级 `SKILL.md` 示例）。

- **`.zip`**：`zipfile`
- **`.7z`**：`py7zr`，或系统 **7z**
- **`.rar`**：需系统 **7z** 在 PATH
