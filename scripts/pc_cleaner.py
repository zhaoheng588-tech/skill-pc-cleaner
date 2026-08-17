#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""电脑清理助手（默认只读扫描，清理需确认）
用法:
  python pc_cleaner.py scan          # 只读扫描（安全）
  python pc_cleaner.py temp          # 查看临时文件占用
  python pc_cleaner.py big --top 20  # 大文件排行
"""
import sys
import os
from pathlib import Path
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


def fmt(n):
    for u in ("B", "KB", "MB", "GB"):
        if n < 1024:
            return f"{n:.1f}{u}"
        n /= 1024
    return f"{n:.1f}TB"


def temp_dirs():
    dirs = []
    for env in ("TEMP", "TMP"):
        if os.environ.get(env):
            dirs.append(Path(os.environ[env]))
    dirs += [Path.home() / "AppData/Local/Temp"]
    return [d for d in dirs if d.exists()]


def scan_temp():
    total = 0
    count = 0
    for d in set(temp_dirs()):
        for p in d.rglob("*"):
            try:
                if p.is_file():
                    total += p.stat().st_size
                    count += 1
            except Exception:
                pass
    print(f"临时文件: {count} 个, 共 {fmt(total)}")
    print("提示: 可手动清空（关闭占用程序后）")


def big_files(top=20, root=None):
    root = Path(root) if root else Path.home()
    items = []
    for p in root.rglob("*"):
        try:
            if p.is_file() and p.stat().st_size > 10 * 1024 * 1024:
                items.append((p.stat().st_size, p))
        except Exception:
            pass
    items.sort(reverse=True)
    print(f"大文件 Top{top}（>10MB）:")
    for size, p in items[:top]:
        print(f"  {fmt(size):>8}  {p}")


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "scan"
    if cmd == "scan":
        scan_temp()
        print()
        big_files(top=10)
    elif cmd == "temp":
        scan_temp()
    elif cmd == "big":
        big_files()
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
