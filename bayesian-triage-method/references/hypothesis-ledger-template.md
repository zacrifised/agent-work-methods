# 假设台账模板

非平凡调查开始时建一份，阶段边界更新。可存为 `hypothesis_ledger.md` 或纳入 `investigation_state.json`。

## 台账表

| 假设 | 先验/依据 | 若成立应看到 | 已见证据 | 更新 | 下一个判别实验 | 成本 |
|---|---|---|---|---|---|---|
| H1 … | 高：PCGamingWiki 有明文记录 | 限制线程数后不再崩溃 | 崩溃固定在同一指令 | stronger | 施加 ProcessorCountLie shim | 低 |
| H2 … | 中：某安全软件在运行 | 关闭防护后不再崩溃 | 崩溃栈无第三方模块 | hanging | 只加 shim、其他条件不变，观察是否仍崩 | 低 |
| H3 … | 低：校验已通过 | 重下文件后恢复 | Steam 校验零重下 | excluded | — | — |

更新值：`stronger / weaker / excluded / unchanged / hanging / leading-but-not-confirmed`

**不要归一化到 100%** —— 多因问题允许并列领先。

## 不变量（判定"算不算问题"的标准）

```
reported_symptom      : 用户/日志/视频实际显示什么
invariant             : 期望的规则（用产品或业务语言，不是技术语言）
invariant_source      : PRD / 设计评审 / case / 历史缺陷 / 用户澄清 / 实现代码
invariant_recency     : 来源时间、新鲜度风险
context_read          : 实际读过哪些上下文文档
conflicts             : 各来源之间的冲突
resolution            : 本次调查采用哪个期望、为什么
confidence_in_invariant: 对"标准本身"的置信度（≠ 现象是否发生）
context_gaps          : 缺失或模糊的期望来源
verdict               : confirmed_bug / not_bug / phenomenon_confirmed_expectation_missing / needs_confirmation
```


## 置信度要分开记

```
phenomenon_confidence : 现象确实发生了吗
root_cause_confidence : 原因确定了吗
```

现象确凿 ≠ 原因确凿。缺陷重复率高不等于根因清楚。

## 外部输入登记表

| 来源 | 结论 | 本地是否已验证 | 提取出的结构 | 证据缺口 |
|---|---|---|---|---|
| 同事/某 MCP/子代理 | … | external_unverified | leading=H?, suspended=H?, weakened=H? | 缺某日志的某字段 |

## 下一步检查的写法（要点名来源和判别点）

- 坏："需要更多日志"、"再查一下服务端"
- 好："查 game-llm-service round2 workflow 原始输出：区分 prompt 缺失约束 vs LLM 忽略约束"
- 好："查 GSC 评分阶段日志：区分 LLM 路径 vs  fallback 非 LLM 路径"
