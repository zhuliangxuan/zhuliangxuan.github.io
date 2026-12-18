#!/usr/bin/env python3
"""把 versions/*.txt 重建为 changelog.html 里的内嵌快照。

用法（在项目根目录）：
    python scripts/sync_changelog.py

发版流程：拷 <版本>.txt 进 versions/（首行「发布时间：YYYY-MM-DD」），
然后跑本脚本，最后 git add/commit/push 即可。页面无需手改。
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERSIONS_DIR = os.path.join(ROOT, "versions")
PAGE = os.path.join(ROOT, "changelog.html")
PREFIX = "window.CHANGELOG_SNAPSHOT = "
DATE_RE = re.compile(r"^发布时间[：:]\s*(\d{4}-\d{2}-\d{2})", re.M)


def version_key(v):
    """版本号降序用：0.5.10 > 0.5.9"""
    return tuple(int(p) if p.isdigit() else 0 for p in v.split("."))


def collect():
    out = []
    for name in os.listdir(VERSIONS_DIR):
        if not re.fullmatch(r"\d+(?:\.\d+)*\.txt", name):
            continue
        path = os.path.join(VERSIONS_DIR, name)
        with open(path, encoding="utf-8") as f:
            content = f.read().strip()
        m = DATE_RE.search(content)
        date = m.group(1) if m else ""
        if not date:
            print("警告：%s 缺少首行「发布时间：YYYY-MM-DD」" % name, file=sys.stderr)
        out.append({"v": name[:-4], "d": date, "c": content})
    out.sort(key=lambda e: version_key(e["v"]), reverse=True)
    return out


def main():
    versions = collect()
    if not versions:
        print("versions/ 下没有找到版本 txt，未改动页面")
        return 1

    with open(PAGE, encoding="utf-8") as f:
        lines = f.read().split("\n")

    payload = PREFIX + json.dumps(
        {"versions": versions}, ensure_ascii=False, separators=(",", ":")
    ) + ";"

    hit = 0
    for i, line in enumerate(lines):
        if line.startswith(PREFIX):
            lines[i] = payload
            hit += 1
    if hit != 1:
        print("错误：changelog.html 中找到 %d 处快照行，应为 1 处" % hit, file=sys.stderr)
        return 1

    # 用 newline='' 保持原文件行尾风格；UTF-8 无 BOM
    with open(PAGE, "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(lines))

    print("已同步 %d 个版本到 changelog.html" % len(versions))
    print("最新：v%s（%s）" % (versions[0]["v"], versions[0]["d"] or "日期缺失"))
    print("最早：v%s（%s）" % (versions[-1]["v"], versions[-1]["d"] or "日期缺失"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
