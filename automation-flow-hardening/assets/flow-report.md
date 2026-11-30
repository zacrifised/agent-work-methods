# 流程报告：<流程名>

## 0. 七阶段产物

| 阶段 | 产物路径 | 状态 |
| --- | --- | --- |
| 1 意图 | 目标 / 约束 / 成功判据 | |
| 2 设计 | 已确认设计文档 | |
| 3 计划 | 计划文件 | |
| 4 执行 | 逐任务结果 + 两道审查记录 | |
| 5 验证 | 验证命令原文与原始输出 | |
| 6 评审 | 评审记录与分歧裁决 | |
| 7 收尾 | 收尾确认 | |

跳阶段处填 skip proof；设计 / 计划 / 验证 / 评审四阶段不得静默跳过。

## 1. truth source 与四层 freshness

| 层 | truth source | 证据 | 状态（live / cached / inferred / stale） |
| --- | --- | --- | --- |
| source | | | |
| artifact | | | |
| target | | | |
| config | | | |

## 2. manifest 与 preflight

- manifest 路径：
- `preflight.py --manifest` 原始输出（EVIDENCE_JSON 原文）：
- 目标集合来源（显式参数 / 白名单 / manifest）：
- 自动发现是否扩大范围：是 / 否（否为合格）

## 3. dry-run 六问

- 读哪个 truth source：
- 会操作哪些目标 / 不会操作哪些发现到的非目标：
- 复用还是重建哪个 artifact、依据：
- 会写哪些配置 / marker / 远端状态：
- 哪些步骤有副作用、哪些只读：
- 缺哪些证据会阻止真实执行：

## 4. 命令决策与跳过证明

| command | purpose | required_when | skip_when | skip_proof | side_effect | evidence | failure_class | override |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

## 5. read-back 与断言

- 写入后目标端真实回读结果（或 marker 及其证明边界）：
- 主断言（用户可感知面）：
- 诊断断言（只作解释）：
- 期望值绑定的业务阶段 / 最终态来源：
- network 证据绑定的动作窗口：

## 6. 失败分类

| 目标/步骤 | 类别 | 依据 | 处置 |
| --- | --- | --- | --- |

类别：global blocker / per-target blocker / product failure / tool-env gap / script bug / evidence gap / 故意跳过。
`evidence gap` 不按成功闭环汇报。

## 7. 收尾自检

- 凭据未进命令行参数：是 / 否
- 报告无 token / Authorization / 含密 URL / 敏感数据：是 / 否
- 开箱即用 5 条（入口 / 依赖 / 新机器可跑 / 多环境可复用 / 副作用三要求）：是 / 否
- 临时文件 / 分支已清理：是 / 否
- 单点成功未包装成整条链路成功：是 / 否
- 产出方不宣布放行（是 / 否）：____
- 独立执行方复算结论（贴 `EVIDENCE_JSON` 原始输出）：____
