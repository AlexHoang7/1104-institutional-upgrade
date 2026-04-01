# 依赖安装（强制）

本 Skill **必须**使用用户提供的 **Python 安装目录** 下的 **`python.exe` 模块方式**调用 `pip`，并带组织镜像参数；**不得**直接使用裸 `pip` / `python`（避免未配置 PATH 时报错）。

## 组织镜像（固定）

| 配置 | 值 |
|------|-----|
| **索引源 `-i`** | `http://pypi.weoa.com/root/pypi/+simple/` |
| **`--trusted-host` 主机名** | `pypi.weoa.com` |

> 若组织变更镜像地址，**仅更新本文件**与下述命令中的对应片段。

## 唯一允许的安装命令（在技能根目录执行）

将 **`D:\Python311`** 替换为任务输入中的 **Python 安装目录**（含 `python.exe` 的目录）：

```bash
"D:\Python311\python.exe" -m pip install -r scripts/requirements.txt -i http://pypi.weoa.com/root/pypi/+simple/ --trusted-host=pypi.weoa.com
```

Windows PowerShell / CMD 均须保留引号（路径含空格时尤其必要）。**仍须保留** `-i` 与 `--trusted-host`。

### 类 Unix（可选）

若在无 Windows 的环境使用本 Skill，将解释器换为 **`$PYTHON_DIR/bin/python3`**，其余 `-m pip` 与镜像参数不变。

## 禁止

- 在未确认 **Python 安装目录** 时执行安装命令。
- 仅执行 `pip install ...` 或 `python -m pip ...` 而不使用**已确认目录**下的解释器（除非 PATH 已由组织统一配置且规程另有说明）。
- 省略 **`-i`** 或 **`--trusted-host`**（除非组织书面允许并更新本文件与 `SKILL.md`）。
