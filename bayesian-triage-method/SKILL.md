---
name: bayesian-triage-method
description: "Bayesian-style root-cause triage for non-trivial investigations where the symptom is known and the cause is not. Use when several explanations remain plausible, verification is costly, evidence conflicts, or a conclusion must survive challenge; it runs a cost-aware search over a hypothesis space with explicit likelihood updates, excluded alternatives, and discriminating experiments. Trigger: 根因是什么 / 为啥会这样 / 是不是回归 / 怎么排除 / 先查哪个."
agent_created: true
version: 1.2
category: methodology
platforms: [agent-agnostic]
dependencies: "none (documentation only)"
---

# 贝叶斯式排查

## 范围

覆盖：现象已知、原因未知的非平凡调查（bug / 崩溃 / 性能 / 故障 / 运维诊断，以及画像 / insight / 归因 / 评估等需要多假设排除的结论）。
不覆盖：现象与原因都已知的执行任务；单候选且验证成本低的直查。

## 完成判据

- 非平凡判据命中任一即开台账：多个说得通的解释 / 单次验证成本高 / 证据互相矛盾
- 候选集列全，逐类覆盖机制（清单见 `references/core-loop.md`），不穷举实例
- 每个候选写「若成立应看到」与先验依据；先扫 `references/case-library.md` 与两轮外部先验
- 每条证据同时给 `P(E|H)` 与 `P(E|¬H)` 的定性判断；似然比接近 1 不更新后验；不算数值
- 更新值用定性词，台账不归一化到 100%
- 被排除项逐条写具体子情形与依据
- 悬置项给判别实验；结论项有决定性证据且对当前候选集排他
- 两轮外部先验已做（现象级 + 证据级）
- 卡死信号命中时按 `references/agent-restart-protocol.md` 重启：上限 3 轮、每轮换切入角度
- 结论由独立执行方按台账与报告的原始观测量复算；产出方不宣布放行，`ok` / 退出码 / 逐项 PASS 只作辅助

- 给真人的结论说人话：把 `leading/hanging/excluded/weakened`、`P(E|H)`、`ok`/退出码/逐项 PASS 等台账字段留在台账与复算材料里；对用户说清「目前最可能是⋯、还排除不了⋯、下一步看什么、这一条凭什么能把它们分开」，不用状态标签和符号堆结论。结构化台账与真人结论互不替代

## WHEN → THEN

**WHEN**：现象已知、原因未知，且非平凡判据命中任一。
**THEN**（主循环 7 步，细则见 `references/core-loop.md`）：
1. 列全假设；先扫 `references/case-library.md`，并跑两轮外部先验（`references/external-priors.md`）。
2. 按信息增益排序，优先能一刀砍掉一片假设的实验。
3. 每条证据算两个似然；似然比接近 1 不更新后验；不算数值。
4. 显式更新、显式淘汰，不默默丢假设。
5. 区分「证伪」与「未观察到」；后者标 `hanging` 并给判别实验。
6. 做判别性实验：一次只改一个变量，结果要能同时移动多个假设的权重。
7. 命中卡死信号 → 重开第 1 步；执行见 `references/agent-restart-protocol.md`。

卡死信号：所有候选被 `excluded`/`weakened` 到解释不了现象；连续 2–3 次实验 `unchanged`；
想不出新判别实验；领先假设找不到能证伪它的实验；按已交付结论修复或规避后现象仍在。

## 硬规则

1. 证据先于结论：没有证据填证据缺口，不填结论。
2. 结论要经得起 challenge：顶不住就写成领先方向。
3. 决定性证据 = 有区分力，能把 H 与其余候选分开；「没找到反证」「跑通了 / 没报错」不算。
4. 排他 = 排除其余候选，不是排除全部可能性；候选集不全时按第 7 步重启。
5. 并列结论只适用于独立候选；先判关系类型（互斥 / 独立 / 因果链 / 包含 / 共因）。
6. 不说笼统「已排除」；写清排除了哪个具体子情形。
7. 机制声明门：宣称「机制是 X」前先做反例搜索。
8. 代理 ≠ 目标：间接指标写清覆盖边界。
9. 排不掉时降级为「领先方向 + 下一个判别实验」，不为闭合结论牺牲排他性。
10. 结论不写免责语；假设空间错由第 7 步处理。
11. 每个候选的更新值与被排除项都要留在台账里，可被他人复算。
12. 产出方不宣布放行；放行由独立执行方按原始观测量复算决定，包内实存的主文件 / references / 模板三处口径一致（本包无 scripts）。
13. 语义类词表命中（教学性对比 / 其他 skill 名）由审核方独立判读；本 skill 不预写逐条裁定结论。

## 资源索引表

| 文件 | 内容 | 何时读 |
| --- | --- | --- |
| `references/core-loop.md` | 7 步细则、信息增益、似然比、机制声明门、代理落差表 | 写判别实验 / 判断实验值不值得做 |
| `references/case-library.md` | 先验案例库：现象 → 根因 → 判别实验 | 开工先扫 |
| `references/external-priors.md` | 两轮检索、检索式构造、结果用法 | 拿到现象 / 拿到精确标识时 |
| `references/evidence-standards.md` | 立标准、双重零信任、不变量模板、结论纪律 | 判「算不算问题」/ 写结论 |
| `references/hypothesis-ledger-template.md` | 台账表头、不变量字段、置信度分离、外部输入登记表 | 开台账 / 跨会话调查 |
| `references/agent-restart-protocol.md` | 重启协议：隔离、换角度、上限 3 轮、只留分歧 | 命中卡死信号 |
| `references/long-tasks-and-checklist.md` | 长任务上下文预算、收尾自检清单 | 长任务 / 收尾 |
| `assets/triage-report.md` | 排查结论报告模板 | 结论落盘 |

## 反例

- ❌ 只留一个假设就开始验证。
- ❌ 用「跑通了 / 没报错 / 没找到反证」当决定性证据。
- ❌ 拿所有候选都预测得到的证据更新后验。
- ❌ 台账归一化到 100%，或写「排除了 A，故 B 上升到 xx%」。
- ❌ 看不到痕迹就写「已排除」。
- ❌ 卡死在同一假设空间里继续加实验。
- ❌ 本地啃两小时不做外部先验检索。
- ❌ 结论里写「不排除存在未知原因」这类免责语。
- ❌ 用一处证据同时改多个变量，却当成判别性实验。
