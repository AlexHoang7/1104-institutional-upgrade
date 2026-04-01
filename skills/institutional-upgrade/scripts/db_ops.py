#!/usr/bin/env python3
"""
测试库只读：查询 cbrc_shet_info.subsys、导出 SHOW CREATE TABLE。

用法（在技能根目录下；请使用任务输入中的 Python 安装目录）:
  "D:\\Python311\\python.exe" scripts/db_ops.py query-subsys --shetcd G071 --jdbc-url "jdbc:mysql://h:3306/db?..." --user u --password p
  "D:\\Python311\\python.exe" scripts/db_ops.py show-create --table MY_TABLE --jdbc-url "..." --user u --password p

密码可用环境变量 MYSQL_PASSWORD（不推荐命令行传参留痕）。
退出码: 0 成功；非 0 失败。
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from urllib.parse import unquote

try:
    import pymysql
except ImportError:
    print(
        "ERROR: 请安装依赖: 见 references/pip-install.md — 使用 Python安装目录\\python.exe -m pip ...（须含 -i 与 --trusted-host）",
        file=sys.stderr,
    )
    sys.exit(127)


def parse_jdbc_mysql(jdbc_url: str) -> tuple[str, int, str]:
    """
    解析 jdbc:mysql://host:port/database?params
    """
    jdbc_url = jdbc_url.strip()
    m = re.match(
        r"jdbc:mysql://([^:/]+):(\d+)/([^?]+)",
        jdbc_url,
        re.I,
    )
    if not m:
        raise ValueError(f"无法解析 JDBC URL（需要 jdbc:mysql://host:port/db 形式）: {jdbc_url[:80]}...")
    host = m.group(1)
    port = int(m.group(2))
    database = unquote(m.group(3))
    return host, port, database


def connect(jdbc_url: str, user: str, password: str):
    host, port, database = parse_jdbc_mysql(jdbc_url)
    return pymysql.connect(
        host=host,
        port=port,
        user=user,
        password=password,
        database=database,
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
    )


def cmd_query_subsys(args: argparse.Namespace) -> int:
    pw = args.password or os.environ.get("MYSQL_PASSWORD", "")
    if not pw:
        print("ERROR: 未提供密码（--password 或环境变量 MYSQL_PASSWORD）", file=sys.stderr)
        return 2
    try:
        conn = connect(args.jdbc_url, args.user, pw)
    except Exception as e:
        print(f"ERROR: 连接失败: {e}", file=sys.stderr)
        return 3
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT subsys FROM cbrc_shet_info WHERE shetcd = %s",
                (args.shetcd,),
            )
            row = cur.fetchone()
        if not row or row.get("subsys") is None:
            print(json.dumps({"ok": False, "error": "no_row_or_null_subsys", "shetcd": args.shetcd}))
            return 1
        print(json.dumps({"ok": True, "shetcd": args.shetcd, "subsys": row["subsys"]}))
        return 0
    finally:
        conn.close()


def cmd_show_create(args: argparse.Namespace) -> int:
    pw = args.password or os.environ.get("MYSQL_PASSWORD", "")
    if not pw:
        print("ERROR: 未提供密码（--password 或环境变量 MYSQL_PASSWORD）", file=sys.stderr)
        return 2
    try:
        conn = connect(args.jdbc_url, args.user, pw)
    except Exception as e:
        print(f"ERROR: 连接失败: {e}", file=sys.stderr)
        return 3
    try:
        ident = args.table.strip("`")
        if not re.match(r"^[A-Za-z0-9_]+$", ident):
            print("ERROR: 表名仅允许字母数字下划线", file=sys.stderr)
            return 4
        with conn.cursor() as cur:
            cur.execute(f"SHOW CREATE TABLE `{ident}`")
            row = cur.fetchone()
        if not row:
            print(f"ERROR: SHOW CREATE TABLE 无结果: {ident}", file=sys.stderr)
            return 4
        ddl = row.get("Create Table") or row.get("Create table")
        if not ddl:
            ddl = list(row.values())[-1]
        print(ddl)
        return 0
    finally:
        conn.close()


def main() -> int:
    ap = argparse.ArgumentParser(description="制度升级：数据库只读辅助")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p1 = sub.add_parser("query-subsys", help="查询 cbrc_shet_info.subsys")
    p1.add_argument("--shetcd", required=True)
    p1.add_argument("--jdbc-url", required=True)
    p1.add_argument("--user", required=True)
    p1.add_argument("--password", default="", help="或使用环境变量 MYSQL_PASSWORD")

    p2 = sub.add_parser("show-create", help="SHOW CREATE TABLE 输出 DDL")
    p2.add_argument("--table", required=True)
    p2.add_argument("--jdbc-url", required=True)
    p2.add_argument("--user", required=True)
    p2.add_argument("--password", default="", help="或使用环境变量 MYSQL_PASSWORD")

    args = ap.parse_args()
    if args.cmd == "query-subsys":
        return cmd_query_subsys(args)
    if args.cmd == "show-create":
        return cmd_show_create(args)
    return 99


if __name__ == "__main__":
    sys.exit(main())
