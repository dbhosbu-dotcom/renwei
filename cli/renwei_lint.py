#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
renwei_lint — 中文书稿 AI 味确定性检测器（不依赖大模型）

读取 metrics.json 的量化阈值，对 Markdown/纯文本书稿做正则/统计检测，输出「违规报告」。
阈值按全书字数相对 basis_chars 线性缩放。

用法:
    python renwei_lint.py 书稿.md
    python renwei_lint.py chapters/                    # 递归目录，合并统计
    python renwei_lint.py chapters/ --per-file         # 工业模式：逐文件报告
    python renwei_lint.py 小说.md --profile fiction    # 虚构类规则覆写
    python renwei_lint.py chapters/ --per-file --csv report.csv
    python renwei_lint.py 书稿.md --json

退出码: 0 = 全部正常；1 = 有 WARN/FAIL（可用于 CI 阻断）。
"""
import argparse, csv, glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
DEFAULT_METRICS = os.path.join(ROOT, "metrics.json")
PROFILE_DIR = os.path.join(ROOT, "profiles")


# ---------------------------------------------------------------- 载入

def load_spec(metrics_path, profile):
    with open(metrics_path, encoding="utf-8") as fh:
        spec = json.load(fh)
    if not profile:
        return spec, None

    ppath = profile if os.path.exists(profile) else os.path.join(PROFILE_DIR, f"{profile}.json")
    if not os.path.exists(ppath):
        sys.exit(f"找不到 profile: {profile}（应为 profiles/{profile}.json 或一个真实路径）")
    with open(ppath, encoding="utf-8") as fh:
        prof = json.load(fh)

    disabled = set(prof.get("disable", []))
    override = prof.get("override", {})
    metrics = []
    for m in spec["metrics"]:
        if m["id"] in disabled:
            continue
        if m["id"] in override:
            m = {**m, **override[m["id"]]}
        metrics.append(m)
    metrics += prof.get("add", [])
    spec["metrics"] = metrics
    return spec, prof


def collect_files(paths):
    files = []
    for p in paths:
        if os.path.isdir(p):
            for ext in ("md", "txt"):
                files += glob.glob(os.path.join(p, "**", f"*.{ext}"), recursive=True)
        else:
            files.append(p)
    return sorted(set(files))


def read(f):
    with open(f, encoding="utf-8") as fh:
        return fh.read()


# ---------------------------------------------------------------- 评估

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


ABSOLUTE = {"anthropomorphism"}  # 绝对阈值，不随字数缩放


def evaluate(metric, text, scale):
    d, t = metric.get("detect", {}), metric.get("thresholds", {})
    typ = d.get("type")
    if typ == "literal_count":
        count = text.count(d["pattern"])
    elif typ == "regex_count":
        count = len(re.findall(d["regex"], text))
    elif typ == "regex_flag":
        rx = re.compile(d["regex"])
        count = sum(1 for s in sentences(text) if rx.search(s))
    else:
        return None

    absolute = metric.get("id") in ABSOLUTE
    sc = lambda v: v if v is None else (v if absolute else max(1, round(v * scale)))
    nm, wa, fa = t.get("normal_max"), t.get("warn_at"), t.get("fail_at")
    if t.get("allowed_max") is not None and nm is None:
        nm = t["allowed_max"]
    scaled = {"normal_max": sc(nm), "warn_at": sc(wa), "fail_at": sc(fa)}
    return count, scaled, status(count, **scaled)


def analyze(text, spec):
    basis = spec.get("basis_chars", 130000)
    chars = len(re.sub(r"\s", "", text))
    scale = chars / basis if basis else 1.0
    rows, ok = [], True
    for m in spec["metrics"]:
        res = evaluate(m, text, scale)
        if res is None:
            rows.append({"id": m["id"], "name": m.get("name_zh", ""), "auto": False})
            continue
        count, scaled, st = res
        if st != "OK":
            ok = False
        rows.append({"id": m["id"], "name": m.get("name_zh", ""), "auto": True,
                     "count": count, "thresholds": scaled, "status": st,
                     "fix": m.get("fix_hint", "")})
    return {"chars": chars, "scale": round(scale, 4), "results": rows, "ok": ok}


# ---------------------------------------------------------------- 输出

def print_report(rep, title=None):
    if title:
        print(f"\n{title}")
    print(f"  正文约 {rep['chars']} 字 · 阈值缩放系数 {rep['scale']:.2f}")
    auto = [r for r in rep["results"] if r["auto"]]
    if not auto:
        return
    w = max(len(r["name"]) for r in auto)
    print(f"  {'指标':<{w}}  {'实测':>6}  {'正常≤':>6}  状态")
    print("  " + "-" * (w + 26))
    for r in auto:
        mark = {"OK": "✓", "WARN": "!", "FAIL": "✗"}[r["status"]]
        print(f"  {r['name']:<{w}}  {r['count']:>6}  {str(r['thresholds']['normal_max']):>6}  {mark} {r['status']}")
    flagged = [r for r in auto if r["status"] != "OK"]
    if flagged:
        print("\n  需处理:")
        for r in flagged:
            print(f"    · {r['name']}（{r['status']}）: {r['fix']}")
    manual = [r for r in rep["results"] if not r["auto"]]
    if manual:
        print("\n  需人工/模型判断: " + "、".join(r["name"] for r in manual))


def main():
    ap = argparse.ArgumentParser(description="中文书稿 AI 味确定性检测器")
    ap.add_argument("paths", nargs="+", help="书稿文件或目录")
    ap.add_argument("--metrics", default=DEFAULT_METRICS)
    ap.add_argument("--profile", help="规则覆写档，如 fiction（见 profiles/）")
    ap.add_argument("--per-file", action="store_true", help="工业模式：逐文件报告而非合并统计")
    ap.add_argument("--csv", metavar="OUT", help="导出汇总 CSV（配合 --per-file）")
    ap.add_argument("--json", action="store_true", help="输出 JSON")
    ap.add_argument("--quiet", action="store_true", help="只报告有问题的文件")
    args = ap.parse_args()

    spec, prof = load_spec(args.metrics, args.profile)
    files = collect_files(args.paths)
    if not files:
        sys.exit("没有找到 .md / .txt 文件")

    tag = f"（profile: {prof.get('name_zh', args.profile)}）" if prof else ""

    if args.per_file:
        reports = {f: analyze(read(f), spec) for f in files}
        bad = sum(1 for r in reports.values() if not r["ok"])
        if args.json:
            print(json.dumps({"profile": args.profile, "files": reports},
                             ensure_ascii=False, indent=2))
        else:
            print(f"\n逐文件检测 {len(files)} 个文件 {tag}")
            for f, rep in reports.items():
                if args.quiet and rep["ok"]:
                    continue
                print_report(rep, title=os.path.relpath(f))
            print("\n" + "=" * 60)
            print(f"汇总：{len(files)} 个文件，{bad} 个有问题，{len(files)-bad} 个通过")
        if args.csv:
            with open(args.csv, "w", newline="", encoding="utf-8-sig") as fh:
                w = csv.writer(fh)
                w.writerow(["文件", "字数", "指标", "实测", "正常上限", "状态", "修复建议"])
                for f, rep in reports.items():
                    for r in rep["results"]:
                        if r["auto"]:
                            w.writerow([os.path.relpath(f), rep["chars"], r["name"], r["count"],
                                        r["thresholds"]["normal_max"], r["status"], r["fix"]])
            print(f"CSV 已导出: {args.csv}")
        sys.exit(0 if bad == 0 else 1)

    rep = analyze("\n".join(read(f) for f in files), spec)
    if args.json:
        print(json.dumps({"profile": args.profile, "files": files, **rep},
                         ensure_ascii=False, indent=2))
    else:
        print_report(rep, title=f"合并检测 {len(files)} 个文件 {tag}")
        print()
    sys.exit(0 if rep["ok"] else 1)


if __name__ == "__main__":
    main()
