#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
renwei_lint — 中文书稿 AI 味确定性检测器（不依赖大模型）

读取同目录 metrics.json 的量化阈值，对 Markdown/纯文本书稿做正则/统计检测，
输出「违规报告」。阈值按全书字数相对 basis_chars 线性缩放。

用法:
    python renwei_lint.py 书稿.md
    python renwei_lint.py chapters/ --json
    python renwei_lint.py 书稿.md --metrics ../metrics.json

退出码: 0 = 全部 normal；1 = 有 warn/fail。
"""
import argparse, glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_METRICS = os.path.join(HERE, "..", "metrics.json")


def load_text(paths):
    files = []
    for p in paths:
        if os.path.isdir(p):
            files += glob.glob(os.path.join(p, "**", "*.md"), recursive=True)
            files += glob.glob(os.path.join(p, "**", "*.txt"), recursive=True)
        else:
            files.append(p)
    text = ""
    for f in sorted(set(files)):
        with open(f, encoding="utf-8") as fh:
            text += fh.read() + "\n"
    return text, sorted(set(files))


def sentences(text):
    return [s for s in re.split(r"[。！？\n]", text) if s.strip()]


def status(count, normal_max, warn_at, fail_at):
    if fail_at is not None and count >= fail_at:
        return "FAIL"
    if warn_at is not None and count >= warn_at:
        return "WARN"
    if normal_max is not None and count > normal_max:
        return "WARN"
    return "OK"


def evaluate(metric, text, scale):
    """返回 (count, scaled_thresholds, status) 或 None（不可自动检测）。"""
    d = metric.get("detect", {})
    t = metric.get("thresholds", {})
    typ = d.get("type")

    if typ == "literal_count":
        count = text.count(d["pattern"])
    elif typ == "regex_count":
        count = len(re.findall(d["regex"], text))
    elif typ == "regex_flag":  # 逐句命中计数（如「的」字长定语链）
        rx = re.compile(d["regex"])
        count = sum(1 for s in sentences(text) if rx.search(s))
    else:
        return None  # manual_or_structural / 配比类 → 交给人工或模型

    absolute = metric.get("id") == "anthropomorphism"  # 绝对阈值，不缩放
    def sc(v):
        return v if v is None else (v if absolute else max(1, round(v * scale)))

    nm, wa, fa = t.get("normal_max"), t.get("warn_at"), t.get("fail_at")
    am = t.get("allowed_max")
    if am is not None and nm is None:
        nm = am
    scaled = {"normal_max": sc(nm), "warn_at": sc(wa), "fail_at": sc(fa)}
    st = status(count, scaled["normal_max"], scaled["warn_at"], scaled["fail_at"])
    return count, scaled, st


def main():
    ap = argparse.ArgumentParser(description="中文书稿 AI 味确定性检测器")
    ap.add_argument("paths", nargs="+", help="书稿文件或目录")
    ap.add_argument("--metrics", default=DEFAULT_METRICS)
    ap.add_argument("--json", action="store_true", help="输出 JSON")
    args = ap.parse_args()

    with open(args.metrics, encoding="utf-8") as fh:
        spec = json.load(fh)
    basis = spec.get("basis_chars", 130000)

    text, files = load_text(args.paths)
    chars = len(re.sub(r"\s", "", text))
    scale = chars / basis if basis else 1.0

    rows, worst_ok = [], True
    for m in spec["metrics"]:
        res = evaluate(m, text, scale)
        if res is None:
            rows.append({"id": m["id"], "name": m.get("name_zh", ""),
                         "auto": False, "note": "需人工/模型判断"})
            continue
        count, scaled, st = res
        if st != "OK":
            worst_ok = False
        rows.append({"id": m["id"], "name": m.get("name_zh", ""), "auto": True,
                     "count": count, "thresholds": scaled, "status": st,
                     "fix": m.get("fix_hint", "")})

    if args.json:
        print(json.dumps({"files": files, "chars": chars,
                          "scale": round(scale, 3), "results": rows},
                         ensure_ascii=False, indent=2))
    else:
        print(f"\n检测文件: {len(files)} 个 · 正文约 {chars} 字 · "
              f"阈值缩放系数 {scale:.2f}（基准 {basis} 字）\n")
        auto = [r for r in rows if r["auto"]]
        w = max((len(r["name"]) for r in auto), default=8)
        print(f"  {'指标':<{w}}  {'实测':>6}  {'正常≤':>6}  状态")
        print("  " + "-" * (w + 26))
        for r in auto:
            nm = r["thresholds"]["normal_max"]
            mark = {"OK": "✓", "WARN": "! ", "FAIL": "✗"}[r["status"]]
            print(f"  {r['name']:<{w}}  {r['count']:>6}  {str(nm):>6}  {mark} {r['status']}")
        flagged = [r for r in auto if r["status"] != "OK"]
        if flagged:
            print("\n需处理:")
            for r in flagged:
                print(f"  · {r['name']}（{r['status']}）: {r['fix']}")
        manual = [r for r in rows if not r["auto"]]
        if manual:
            print("\n以下指标需人工/模型判断（非确定性可检测）:")
            for r in manual:
                print(f"  · {r['name']}")
        print()

    sys.exit(0 if worst_ok else 1)


if __name__ == "__main__":
    main()
