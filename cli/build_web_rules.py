#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
从 metrics.json + profiles/*.json 生成 docs/rules.js，供网页版 demo 使用。

规则只维护一份（JSON），网页版自动跟随——避免改了规则忘了改网页。

用法:
    python cli/build_web_rules.py
"""
import json, os, re, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
OUT = os.path.join(ROOT, "docs", "rules.js")

# 51 条规则里可直接高亮的 AI 腔调短语（按规则编号分组）
PHRASES = {
    "AI 腔调": {
        "rules": "2,10,15,17,18",
        "list": ["值得注意的是", "需要强调的是", "不可否认", "毋庸置疑", "众所周知",
                 "总而言之", "综上所述", "与此同时", "在此背景下", "首先", "其次",
                 "此外", "再者", "不等于", "不意味着", "不构成", "仅为参考",
                 "请咨询", "遵医嘱", "专业人士的指导", "未来可期", "让我们一起",
                 "踏上一段", "改变人生的旅程", "保驾护航", "双刃剑"],
    },
    "空洞修饰": {
        "rules": "12,14",
        "list": ["极其重要", "不可或缺", "至关重要", "显著的成效", "全方位", "提质增效",
                 "深入探讨", "赋能", "抓手", "打法", "闭环", "颗粒度", "底层逻辑",
                 "顶层设计", "在当今", "背景下", "随着.{0,8}的发展"],
    },
    "欧化中文": {
        "rules": "22,23,24,26",
        "list": ["进行了", "作出了", "做出了", "加以", "予以", "被.{0,6}所",
                 "通过.{0,20}使", "通过.{0,20}让", "经过.{0,15}使",
                 "当.{0,12}的时候", "在.{0,6}方面", "发挥着.{0,8}作用"],
    },
    "模糊归因": {
        "rules": "16,39",
        "list": ["研究表明", "专家认为", "业内人士指出", "越来越多的证据", "学界普遍",
                 "有研究显示", "大量数据表明", "某知名", "某国际知名", "某大厂"],
    },
    "过度拟人": {
        "rules": "38",
        "list": ["试图", "伺机", "游荡", "全力以赴", "察觉到", "意识到",
                 "扮演.{0,6}角色", "决心"],
        "fiction_off": True,
    },
    "虚构·陈腐反应": {
        "rules": "F4",
        "list": ["心里一紧", "心中一紧", "心如刀绞", "瞳孔一缩", "打了个寒颤",
                 "呼吸一滞", "后背发凉", "咬紧牙关", "眉头紧锁"],
        "fiction_only": True,
    },
    "虚构·万能场景": {
        "rules": "F3",
        "list": ["阳光透过.{0,8}洒", "微风轻轻", "空气中弥漫着", "天空湛蓝", "阳光明媚"],
        "fiction_only": True,
    },
    "虚构·情绪直述": {
        "rules": "F2",
        "list": ["感到.{0,6}(悲伤|痛苦|愤怒|喜悦|失落|绝望|恐惧)",
                 "内心充满", "心中充满"],
        "fiction_only": True,
    },
}


def js_metric(m):
    d = m.get("detect", {})
    t = m.get("thresholds", {})
    typ = d.get("type")
    if typ == "literal_count":
        det = {"type": "literal", "pattern": d["pattern"]}
    elif typ == "regex_count":
        det = {"type": "regex", "re": d["regex"]}
    elif typ == "regex_flag":
        det = {"type": "sentence", "re": d["regex"]}
    else:
        return None
    nm = t.get("normal_max", t.get("allowed_max"))
    return {"id": m["id"], "name": m.get("name_zh", m["id"]), "detect": det,
            "normal_max": nm, "warn_at": t.get("warn_at"), "fail_at": t.get("fail_at"),
            "fix": m.get("fix_hint", ""), "rule": m.get("rule", "")}


def build():
    spec = json.load(open(os.path.join(ROOT, "metrics.json"), encoding="utf-8"))
    prof = json.load(open(os.path.join(ROOT, "profiles", "fiction.json"), encoding="utf-8"))

    base = [x for x in (js_metric(m) for m in spec["metrics"]) if x]

    disabled = set(prof.get("disable", []))
    override = prof.get("override", {})
    fic = []
    for m in spec["metrics"]:
        if m["id"] in disabled:
            continue
        mm = {**m, **override.get(m["id"], {})}
        x = js_metric(mm)
        if x:
            fic.append(x)
    for m in prof.get("add", []):
        x = js_metric(m)
        if x:
            fic.append(x)

    manual = [m.get("name_zh", m["id"]) for m in spec["metrics"]
              if m.get("detect", {}).get("type") not in
              ("literal_count", "regex_count", "regex_flag")]
    manual_fic = manual + [x["name_zh"] for x in prof.get("manual_only", [])]

    data = {
        "basis_chars": spec.get("basis_chars", 130000),
        "absolute": ["anthropomorphism"],
        "profiles": {
            "default": {"label": "非虚构（科普/商业/通用）", "metrics": base, "manual": manual},
            "fiction": {"label": "小说 / 剧本", "metrics": fic, "manual": manual_fic},
        },
        "phrases": PHRASES,
        "version": spec.get("skill_version", ""),
    }

    js = ("// 自动生成，请勿手改 —— 由 cli/build_web_rules.py 从 metrics.json + profiles/ 生成\n"
          "window.RENWEI_RULES = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w", encoding="utf-8").write(js)

    print(f"已生成 {os.path.relpath(OUT, ROOT)}")
    print(f"  非虚构: {len(base)} 条自动指标 + {len(manual)} 条需人工")
    print(f"  虚构类: {len(fic)} 条自动指标 + {len(manual_fic)} 条需人工")
    print(f"  高亮短语: {sum(len(v['list']) for v in PHRASES.values())} 条")


if __name__ == "__main__":
    build()
