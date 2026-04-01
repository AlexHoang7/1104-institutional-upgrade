#!/usr/bin/env python3
"""
顶层 + 嵌套解压：.zip（标准库）、.7z（py7zr）、.rar 与其它格式（优先调用系统 7z 可执行文件）。

用法（在技能根目录 ~/.claude/skills/institutional-upgrade/ 下；请使用任务输入中的 Python 安装目录）:
  "D:\\Python311\\python.exe" scripts/extract_archives.py --archive D:\\pkg.zip --out D:\\work\\unpack

退出码: 0 成功；非 0 失败。最后一行 stdout 为: UNPACK_ROOT=<绝对路径>
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ARCHIVE_SUFFIXES = {".zip", ".rar", ".7z"}


def _which_7z() -> str | None:
    for name in ("7z", "7z.exe"):
        p = shutil.which(name)
        if p:
            return p
    return None


def extract_one(archive: Path, dest: Path) -> None:
    """将单个压缩包解压到 dest（已存在则写入其下）。"""
    dest.mkdir(parents=True, exist_ok=True)
    suf = archive.suffix.lower()
    if suf == ".zip":
        with zipfile.ZipFile(archive, "r") as zf:
            zf.extractall(dest)
        return
    if suf == ".7z":
        try:
            import py7zr

            with py7zr.SevenZipFile(archive, mode="r") as z:
                z.extractall(path=dest)
            return
        except Exception:
            pass
    # .rar / 回退的 .7z：尝试 7z 命令行
    seven = _which_7z()
    if not seven:
        raise RuntimeError(
            "无法解压该格式：未找到 7z 可执行文件（请将 7-Zip 加入 PATH），"
            "且 .7z 无法用 py7zr 打开。"
        )
    r = subprocess.run(
        [seven, "x", "-y", f"-o{dest}", str(archive)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if r.returncode != 0:
        raise RuntimeError(
            f"7z 解压失败 (code={r.returncode}): {r.stderr or r.stdout}"
        )


def find_archives(root: Path) -> list[Path]:
    out: list[Path] = []
    for p in root.rglob("*"):
        if p.is_file() and p.suffix.lower() in ARCHIVE_SUFFIXES:
            out.append(p)
    return sorted(out, key=lambda x: str(x).lower())


def main() -> int:
    ap = argparse.ArgumentParser(description="制度升级包：顶层与嵌套解压")
    ap.add_argument("--archive", required=True, help="顶层压缩包绝对路径 (.zip/.rar/.7z)")
    ap.add_argument("--out", required=True, help="解压输出根目录（将创建）")
    args = ap.parse_args()

    top = Path(args.archive).resolve()
    out_root = Path(args.out).resolve()

    if not top.is_file():
        print(f"ERROR: 找不到压缩包: {top}", file=sys.stderr)
        return 2
    if top.suffix.lower() not in ARCHIVE_SUFFIXES:
        print(f"ERROR: 不支持的扩展名: {top.suffix}", file=sys.stderr)
        return 2

    out_root.mkdir(parents=True, exist_ok=True)
    try:
        extract_one(top, out_root)
    except Exception as e:
        print(f"ERROR: 顶层解压失败: {e}", file=sys.stderr)
        return 3

    processed: set[str] = set()
    processed.add(str(top.resolve()))

    max_rounds = 200
    for _ in range(max_rounds):
        pending: list[Path] = []
        for p in find_archives(out_root):
            rp = str(p.resolve())
            if rp in processed:
                continue
            pending.append(p)
        if not pending:
            break
        for p in pending:
            rp = str(p.resolve())
            processed.add(rp)
            dest = p.parent / f"{p.stem}_extracted"
            dest.mkdir(parents=True, exist_ok=True)
            try:
                extract_one(p, dest)
            except Exception as e:
                print(f"ERROR: 嵌套解压失败 {p}: {e}", file=sys.stderr)
                return 4
    else:
        print("ERROR: 嵌套解压轮数过多，中止", file=sys.stderr)
        return 5

    print(f"UNPACK_ROOT={out_root}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
