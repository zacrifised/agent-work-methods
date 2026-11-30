#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""副作用前校验：manifest 必填字段 + 候选命令决策表 9 字段 + W1–W7 证据。

用法：
  python preflight.py --manifest <path>
  python preflight.py --selftest
输出：EVIDENCE_JSON（schema: preflight_evidence_v3, cases:[{id,ok}],
      case_ids, declared_ids, coverage_ok, observations）。
--selftest 每项绑定专属故障注入；声明项与数量锚点均为独立常量，删任一项可翻 FAIL。
本脚本只出原始记录，不宣布放行；退出码只作辅助。
"""
import io
import json
import os
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# 独立常量：声明项与数量锚点，不与被测集合共用同一变量
EXPECTED_CASE_IDS = ("manifest 字段齐备", "决策表逐条齐备", "工作流 W1–W7 齐备")
EXPECTED_COUNTS = {"manifest": 8, "decision": 9, "workflow": 7}
EXPECTED_W = ("W1", "W2", "W3", "W4", "W5", "W6", "W7")

MANIFEST_FIELDS = (
    "started_at", "flow", "source_ref", "artifact_path", "artifact_hash",
    "targets", "runtime_config", "expected_readback",
)
DECISION_FIELDS = (
    "command", "purpose", "required_when", "skip_when", "skip_proof",
    "side_effect", "evidence", "failure_class", "override",
)
WORKFLOW_KEYS = ("W1", "W2", "W3", "W4", "W5", "W6", "W7")


def load(path):
    return json.load(io.open(path, encoding="utf-8"))


def evidence_ok(v):
    if not isinstance(v, str) or not v.strip():
        return False
    t = v.strip()
    return (not t.startswith("<") and
            t.lower() not in ("done", "ok", "true", "y", "n/a"))


def check(data):
    cases = []
    anchor_ok = (tuple(EXPECTED_W) == tuple(WORKFLOW_KEYS)
                 and len(EXPECTED_W) == EXPECTED_COUNTS["workflow"])
    missing = [f for f in MANIFEST_FIELDS if not data.get(f)]
    m_count_ok = len(MANIFEST_FIELDS) == EXPECTED_COUNTS["manifest"]
    cases.append(("manifest 字段齐备", not missing and m_count_ok))

    cmds = data.get("commands", [])
    bad = []
    for i, c in enumerate(cmds):
        lack = [f for f in DECISION_FIELDS if f not in c or c[f] in ("", None)]
        if lack:
            bad.append({"index": i, "missing": lack})
    d_count_ok = len(DECISION_FIELDS) == EXPECTED_COUNTS["decision"]
    cases.append(("决策表逐条齐备", bool(cmds) and not bad and d_count_ok))

    wf = data.get("workflow", {})
    wf_missing = [k for k in EXPECTED_W if not evidence_ok(wf.get(k))]
    wf_placeholder = [k for k in WORKFLOW_KEYS if isinstance(wf.get(k), str)
                      and wf[k].strip().lower() in ("done", "ok", "true", "y", "n/a")]
    w_count_ok = len(WORKFLOW_KEYS) == EXPECTED_COUNTS["workflow"]
    cases.append(("工作流 W1–W7 齐备", not wf_missing and w_count_ok and anchor_ok))

    obs = {"manifest_missing": missing, "command_count": len(cmds),
           "decision_gaps": bad, "workflow_missing": wf_missing,
           "workflow_placeholders": wf_placeholder,
           "expected_w_count": EXPECTED_COUNTS["workflow"],
           "anchor_ok": anchor_ok,
           "checked_w_count": len(WORKFLOW_KEYS),
           "manifest_field_count": len(MANIFEST_FIELDS),
           "expected_manifest_count": EXPECTED_COUNTS["manifest"],
           "decision_field_count": len(DECISION_FIELDS),
           "expected_decision_count": EXPECTED_COUNTS["decision"]}
    return cases, obs


def selftest():
    good = dict((f, "ok") for f in MANIFEST_FIELDS)
    good["commands"] = [dict((f, "ok") for f in DECISION_FIELDS)]
    good["workflow"] = dict((k, "evidence/W%d.md" % i)
                            for i, k in enumerate(WORKFLOW_KEYS, 1))
    base, _ = check(good)
    # 故障 1：删 manifest 字段（不用 pop，空表也不抛 KeyError）
    m_bad = dict(good)
    m_bad.pop("artifact_hash", None)
    # 故障 2：决策表字段缺失
    d_bad = dict(good); d_bad["commands"] = [{"command": "x"}]
    # 故障 3：W1–W7 填占位符 / 缺项
    w_bad = dict(good); w_bad["workflow"] = {"W1": "done"}
    inject = [check(m_bad)[0], check(d_bad)[0], check(w_bad)[0]]
    # cases 的 ID 硬编码，不复用 EXPECTED_CASE_IDS 生成，避免「尺子与被测集同源」
    cases = [
        ("manifest 字段齐备", base[0][1] and not inject[0][0][1]),
        ("决策表逐条齐备", base[1][1] and not inject[1][1][1]),
        ("工作流 W1–W7 齐备", base[2][1] and not inject[2][2][1]),
    ]
    coverage_ok = (len(cases) == 3 and len(EXPECTED_CASE_IDS) == 3
                   and {n for n, _ in cases} == set(EXPECTED_CASE_IDS))
    obs = {"injected_faults": [not inject[i][i][1] for i in range(len(cases))],
           "declared_count": len(EXPECTED_CASE_IDS),
           "ran_count": len(cases),
           "expected_w_count": EXPECTED_COUNTS["workflow"],
           "checked_w_count": len(WORKFLOW_KEYS)}
    return cases, coverage_ok, obs


def emit(record, exit_when_fail):
    print("EVIDENCE_JSON=" + json.dumps(
        {"schema": "preflight_evidence_v3", **record},
        ensure_ascii=False, separators=(",", ":")))
    good = (record["coverage_ok"] and
            all(c["ok"] for c in record["cases"]))
    sys.exit(0 if good else exit_when_fail)


def main():
    if "--selftest" in sys.argv:
        cases, cov, obs = selftest()
        print("=" * 56)
        for n, ok in cases:
            print("%s  %s" % ("PASS" if ok else "FAIL", n))
        print("=" * 56)
        emit({"cases": [{"id": n, "ok": bool(ok)} for n, ok in cases],
              "case_ids": [n for n, _ in cases],
              "declared_ids": list(EXPECTED_CASE_IDS),
              "coverage_ok": cov, "observations": obs}, 2)

    args = sys.argv[1:]
    if "--manifest" not in args or args.index("--manifest") + 1 >= len(args):
        print(__doc__)
        sys.exit(2)
    path = os.path.abspath(args[args.index("--manifest") + 1])
    if not os.path.isfile(path):
        print("非法路径：manifest 不存在", path)
        sys.exit(2)
    st_cases, st_cov, _ = selftest()
    if not st_cov or not all(ok for _, ok in st_cases):
        print("检测器自检失败")
        sys.exit(2)
    cases, obs = check(load(path))
    emit({"manifest_path": path,
          "cases": [{"id": n, "ok": bool(ok)} for n, ok in cases],
          "case_ids": [n for n, _ in cases],
          "declared_ids": list(EXPECTED_CASE_IDS),
          "coverage_ok": {n for n, _ in cases} == set(EXPECTED_CASE_IDS),
          "observations": obs,
          "detector_selftest_ok": st_cov}, 1)


if __name__ == "__main__":
    main()
