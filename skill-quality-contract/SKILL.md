---
name: skill-quality-contract
description: "Quality gate for a newly produced skill: both S1-S5 criteria and G1-G9 toolchain checks must pass for release. Optionally generates a leak-free handoff brief for an independent reviewer. Use when a skill has been authored and its quality must be checked. Trigger: skill 质量校验 / 放行判据 / 门禁自检 / 交接材料包 / 新 skill 验收."
agent_created: true
version: 1.1
category: methodology
platforms: [agent-agnostic]
dependencies: "python>=3.9 (stdlib only) for scripts"
---
# Skill 质量契约
这是什么/何时读：一个 skill 已产出并落盘、需要判断质量是否达标时读。含质量门禁与可选的 leak-free 交接材料包；送不送专家评审由用户决定，本方法不判断、不发起、不承接评审。

## 核心流程
**WHEN → THEN**：skill 已落盘，需要判断质量是否达标（送审前必须先过这一关）。

**产出方**
1. 跑门禁脚本核 S1–S5 判据；不过则修 skill 后重跑，不进入下一步。
2. 门禁通过后职责即结束，向用户报告结果，不判断、不发起专家评审。
3. 用户决定送审时，跑材料包生成脚本（默认 dry-run，加执行参数才落盘），生成交接材料：不含结论/裁决/改动清单/处置状态；给一句话交接指令 + 专家角色建议，不要求复制 prompt。
4. 用户决定不送时，如实写「质量门禁通过，未送专家评审（用户决定）」。
5. 专家结论回来后按裁决回流处理：标二级输入、只裁分歧、给选项与出处；未通过则回到第 1 步重跑到通过。

**审核方**
1. 读审核 prompt（唯一真源，无需复制）。
2. 按材料包的审核对象逐个读其说明文件与 references / assets / scripts。
3. 按放行判据逐项核被评 skill，抽查一手证据，不采信自报；并核交接链路自检无阻断。
4. 输出格式：完整定位 + 行号 + 原文片段 + 一句人话「在问什么」。

**两组门禁**：S1–S5（skill 质量判据）全部 PASS 且 G1–G9（工具链自检，与行为闸门 G1–G12 不同命名空间）无 FAIL 才放行，两组不互相替代。判定规则、故障推翻要求、交付前动作全部以放行判据文件为准，本文件不重复。独立执行方另跑故障注入套件，按 `EVIDENCE_JSON` 的 `observations` 复算，不按退出码或逐项 PASS 字样判定。

**流程治理门禁**：与「评审 skill 好不好」互补，只核流程走没走对。先判断该由哪个 governing skill 治理本次工作，再核该 skill 是否被遵循、预期产物与证据是否交付；只审流程，不执行业务实现；发现偏离 route back 到 governing skill，不在本层替它修复；结论区分「流程正确 / 流程偏离 / 证据不足」，不给产品真值判定。

**硬规则**
- 单场景，不扩成通用任务路由，不引入多种审核模式；不用分数当启用开关。
- 答案清单优先：材料包与 prompt 不含结论、裁决、改动清单、处置状态。
- 审核方是无上下文新会话。
- 一条信息只在一处：放行判据是门禁真源，审核 prompt 是 prompt 真源；被评 skill 本体同样遵守三层渐进式披露（metadata / SKILL.md 主体 / bundled resources），`description` 写清「做什么 + 何时触发」，同一规则正文只在 SKILL.md 或 references 一处保留、其余只留指针，大 references（>10k 词）在 SKILL.md 给 grep 搜索模式。
- 脚本参数化、默认 dry-run；新增泄漏或占位符缺失默认阻断落盘；自检必须调用被测函数。
- 交付物对真人和机器/agent 都高可读：结构化字段 + 表格 + 完整出处 + 自足引用。
- **skill 内核自足、与输出格式解耦**：skill 规定的是产出内容所依据的规则 / 约束 / 边界 / 正反例，不把某种格式写成内核硬约束，也不对平台默认格式作「吸收 / 未吸收」声明。用户未指定格式时按宿主一贯默认兜底（文字版产物 md、自绘图 svg、脚本按编程语言选型、其他按对应载体默认）；用户显式指定格式（如画像要 docx）时即按指定格式产出或转换，不因默认格式拒绝或锁死路径（目标格式 ≠ 转换路径，见 `conduct-v2.md`〈目标格式 ≠ 转换路径〉）。格式是表象、由转换层承担，不是 skill 内核或流程治理 gate 的判据。

## 完成判据
- S1–S5 全部 PASS 且 G1–G9 无 FAIL；任一项不过则修后重跑。
- 材料包与 prompt 无答案泄漏；审核方为新会话、逐项核一手证据。
- 独立执行方按原始观测量复算故障注入结果。
- 被评 skill 元数据与渐进式披露核过：description 具体可触发、无同一规则正文双处复制、大 references 有检索入口（细则仍以放行判据文件为准，不在本文件重定义 S1–S5）。
- 不判断、不发起专家评审；不拿专家结论直接改成自己的结论；不用本方法复评它自己。

**判据入口**：S1–S5 与 G1–G9 判据在 `references/release-gates.md`，审核 prompt 在 `assets/reviewer-prompt.md`；精确判定读对应文件，不凭字面猜。

## 平台/环境依赖
门禁脚本 `verify_gates.py`、`fault_injection_suite.py`、`build_handoff.py`、`scan_s2_exceptions.py` 由新机器按本机环境组装；脚本调用的外部验证器路径须在本机重新设定，材料包中的路径说明随之改变。


## 资源索引

| 文件 | 内容 | 何时读 |
|---|---|---|
| `references/release-gates.md` | G1–G9 工具链自检 + S1–S5 放行判据 | 启用判定、复核方逐项核、改 skill 后自检 |
| `references/scenario-routing.md` | 场景边界 / 人工动作 / 结论回流 | 处理复核结论 |
| `assets/reviewer-prompt.md` | 复核方执行 prompt（唯一真源） | 复核方加载 skill 后第一步 |
| `assets/handoff-brief-template.md` | 材料包模板 | 生成材料包时 |
| `references/isolation-checklist.md` | 答案清单 + 5 类禁止项 | 交付前自检、复核材料包 |
| `references/expert-mechanism.md` | 会话选择 / 交接材料五项 | 判断独立会话 vs 当前会话 |
| `scripts/build_handoff.py` | 生成材料包 + 门禁自检 + 占位符契约 | 每次交接时 |
| `scripts/verify_gates.py` | 独立门禁自检 | 改 skill 任一文件后必跑 |
| `scripts/fault_injection_suite.py` | 故障注入临时副本，输出 returncode 与证据摘要 | 独立执行方按 `EVIDENCE_JSON` 复算，判定权在那一侧 |
| `scripts/scan_s2_exceptions.py` | 只读扫描字面词表命中 | 复核方复算 S2 时 |

## 反例

- ❌ 扩成通用任务路由，或引入多种审核模式。
- ❌ 用分数当启用开关。
