---
name: automation-flow-hardening
description: "Design, modify, and review automation flows with side effects (batch scripts, deploys, environment sync, CI) so they are reviewable, recoverable, parallel-safe, and explainable rather than merely passing once. Use when writing batch/deploy/sync scripts, reviewing an automation failure, or deciding whether a command should run. Trigger: 批处理 / 部署脚本 / 环境同步 / 这条命令该不该执行 / 自动化复盘."
agent_created: true
version: 1.0
category: engineering
platforms: [agent-agnostic]
dependencies: "python>=3.9 (stdlib only)"
---

# 自动化流程加固

## 范围

覆盖：有副作用的自动化流程（脚本 / 部署 / 批量操作 / 环境同步 / CI）的设计、修改与复盘。
不覆盖：纯只读查询；单条无副作用命令的即席执行。

## 完成判据

- `references/workflow-core.md` 的意图 → 设计 → 计划 → 执行 → 验证 → 评审 → 收尾七阶段已走完，且每段有落盘产物
- 候选命令决策表 9 字段逐条填全（`references/decision-table.md`）；答不出用途的命令默认不执行
- 四层 freshness 各自有证据，truth source 已定义（`references/freshness-and-truth.md`）
- 副作用前 manifest 已冻结；贴 `scripts/preflight.py --manifest <path>` 的 `EVIDENCE_JSON` 原文，由独立执行方按 `observations` 复算；`ok` / 退出码只作辅助
- 目标集合来自显式参数 / 白名单 / manifest，自动发现未扩大范围
- 每个写入动作有目标端真实 read-back 或带证明边界的 marker
- 每个跳过动作有 skip proof；dry-run 回答了 `references/side-effect-control.md` 的六问
- 失败按 7 类分类；主断言来自用户可感知面，诊断断言只作解释
- 凭据不出现在命令行参数；报告可定位问题且不泄密
- 交付物满足 `references/credentials.md` 的开箱即用 5 条

## WHEN → THEN

**WHEN**：要写 / 改 / 复盘有副作用的自动化流程。
**THEN**：
1. 按 `references/workflow-core.md` 走七阶段；设计未确认、计划未落盘前不执行任何写动作。
2. 逐条过候选命令决策表；填不全 9 字段的命令默认不执行。
3. 定义 truth source 与四层 freshness；本地缓存一律标 `cached` / `inferred`。
4. 冻结 manifest（`assets/manifest-template.json`），跑 `preflight.py --manifest`；
   按 `EVIDENCE_JSON.observations` 由独立执行方复算判定失败，失败即阻断（不采信 rc / `ok`）。
5. dry-run 回答六问，列出会操作 / 不会操作的目标与缺哪些证据会阻止真实执行。
6. 串行冻结全局状态 → 并行每目标 re-probe / 必要写入 / read-back → 汇总跨目标一致性。
7. 按 7 类归因；`evidence gap` 不按成功闭环汇报。
8. 落 `assets/flow-report.md`；按 `references/workflow-core.md` 做完成前验证与评审，再收尾。

## 硬规则

1. 「是否执行某条命令」是显式判断；不把已知命令全部串起来跑。
2. 优雅 = 用最小必要动作产生足够证据，让每个动作的收益 / 风险 / 成本 / 跳过依据可解释。
3. 跳过不是静默省略，必须有 skip proof。
4. `git pull` / 缓存命中 / 构建成功 / 安装成功 / 写配置成功各自只证明各自局部状态。
5. worker 不改共享 manifest、不共写 append-only 结果文件、不自行重建或重解析目标集合。
6. 目标自动发现只解析白名单目标的当前 id / address / transport，不扩大范围。
7. 版本号相同只能证明「可考虑跳过安装」，不能证明「由本流程部署」。
8. 主断言来自用户 / 目标系统可回读结果；接口、源码、缓存、中间变量默认只作诊断。
9. 期望值绑定业务阶段；最终态只以最后一次成功 read-back 为期望来源。
10. 字段标状态语义：`reversible` / `monotonic` / `append-only`，不默认 cleanup 等于全字段复原。
11. token 走 stdin 或环境变量，不进命令行参数；401/403 按「类型错 → scope 不足 → 已失效」排查。
12. 不把单点成功包装成整条链路成功；不把脚本误报当成产品回归。
13. 完成前验证要贴原始输出；无证据不写「已完成」。
14. 产出方不宣布放行；放行由独立执行方按原始观测量复算决定。

## 资源索引表

| 文件 | 内容 | 何时读 |
| --- | --- | --- |
| `references/workflow-core.md` | 自足工作流契约（W1–W7 为约束编号，带可观测判据与阶段映射） | 任何自动化任务开工先读 |
| `references/decision-table.md` | 优雅 9 标准 + 候选命令决策表 9 字段 | 定命令集时 |
| `references/freshness-and-truth.md` | 四层 freshness、truth source、缓存语义 | 判「最新 / 已同步」时 |
| `references/side-effect-control.md` | manifest 冻结 / 产物不可变 / 目标 fail-closed / read-back / skip proof / 并行 / dry-run | 写目标前 |
| `references/assertion-contract.md` | 失败分类唯一权威枚举（7 类）、主诊断断言分层、期望值阶段、network 窗口、UI 终态、runner 回归 | 写断言 / 归因时 |
| `references/credentials.md` | 凭据纪律、审计路径、开箱即用 5 条 | 涉及 token / 交付时 |
| `scripts/preflight.py` | manifest 与决策表的可跑校验（`--selftest` 自检） | 副作用前、改 skill 后 |
| `assets/manifest-template.json` | 本次执行 manifest 模板 | 冻结 manifest 时 |
| `assets/flow-report.md` | 流程报告模板 | 结论落盘时 |

## 反例

- ❌ 设计没确认就开写脚本；计划没落盘就执行写动作。
- ❌ 把已知命令全部串起来执行，不逐条判必要性。
- ❌ 用「命令更少 / 日志更短 / 一次跑通」当优雅标准。
- ❌ 用本地 remote-tracking ref 或缓存直接断言「线上已同步」。
- ❌ worker 在循环里重新猜分支、重新 find 产物、改共享 manifest。
- ❌ 发现更多 connected / online 目标就自动操作它们。
- ❌ 版本号相同就写「本流程已部署」。
- ❌ 用接口 200 或 DOM loaded 当业务终态断言。
- ❌ 把 network 初始化请求或另一动作的 record 当证据。
- ❌ token 出现在命令行参数里；认证失败一上来就重新生成 token。
- ❌ 跳过动作不写依据；`evidence gap` 按成功汇报。
