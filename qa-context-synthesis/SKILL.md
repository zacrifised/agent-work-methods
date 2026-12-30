---
name: qa-context-synthesis
description: "Synthesize PRD, reviews, meeting notes, prototypes, cases and execution evidence into a traceable QA context package before authoring cases, designing L1, executing, or reviewing defects. Use when you need to answer 'what are we testing based on'. Trigger: 测试用例上下文 / 需求综合 / 上下文包 / 基于什么测."
agent_created: true
version: 1.0
category: qa
platforms: [agent-agnostic]
dependencies: "none (documentation only)"
---

# QA 上下文包

## 范围

覆盖：写改 case、设计 L1、执行测试、分析 bug、复盘前后，把零散材料合成可追溯上下文。
不覆盖：正式 case 资产的编写、断言 manifest、runner 实现、测试执行与产品放行结论——这些各有其 owner。

## Role Contract

只 owns 源清单、范围图、决策日志、数据/状态/边界上下文、未决问题。源文档 / 视觉证据 / 用户口径 / 上下文包互相冲突时标待确认或 route back，不在本层静默定口径。

## 核心流程

1. 列源文档清单（PRD / 技术评审 / OpenSpec / 会议纪要 / 原型 / 已有 case / bug），按模块归类；共享文档写明被哪些模块消费，不能混放。
2. 关键文档缺失且用户授权了范围时，可做低等级 source discovery（找文档链接 / 明确澄清）；聊天原文只作发现来源 / 冲突提示，**不是 SSOT**，读到正文后按文档类型重新定级。
3. 富文本留原件 + 文本提取 + 视觉证据 + manifest；图示把识别事实映射到风险 / 边界 / 测试点 / case / 不覆盖项。提取与视觉冲突、图示不可读 → 列 Open Questions，不静默取一方。
4. 标重复 / 过期 / 冲突 / 后续澄清 / 不确定。不从代码反推需求预期（代码最多作已实现功能或 bug 补洞的辅助输入）。
5. 输出上下文包（字段见下），结论引用源文档或已确认澄清；无法追溯的预期标为假设。

## 上下文包字段（至少）

Source Inventory（文档 / 版本 / 归档路径 / 页码标题片段）｜Scope Map（模块 / 角色 / 端 / 上下游 / 共享资源）｜Decision Log（已确认规则 + 来源 + 是否需确认）｜Open Questions（阻塞 / 高风险歧义 / 待决策）｜Data Flow（生产者 / 存储接口 / 消费者 / 回显落库验证点）｜State Model（阶段 / 轮次 / 状态迁移 / 退出 / 重连 / 取消 / 异常恢复）｜Boundary Matrix（等价类 / 边界 / 非法 / 空值默认 / 组合风险）｜Diagram Facts（图示位置 / 识别事实 / 风险 / 测试点 / 不覆盖）｜Cross-platform Matrix（各端 / 容器 / 真机）｜Quality Attributes（性能 / 发热 / 网络 / 音频 / 视觉 / 第三方 SLA / 成本）｜Test Layering（case / L1 / L2 人工 / 现场观察）｜Assumptions and Exclusions。

## 反查（写完 case 后）

PRD 显性需求是否落 case；PRD 没写但平台常识 / 边界 / 错误推断是否覆盖或标不覆盖；图示表格颜色状态批注删除线里的约束是否落 case；新增 / 修改 / 状态变更是否查提交值 / 回显 / 查询 / 持久化 / 下游消费；多轮多阶段是否查状态清理与重置；多端是否覆盖生产端到消费端。

## 期望分级（五档，必须区分）

`需求明确` / `需求隐含` / `常识推断` / `QA 风险补充` / `待确认`。PRD 缺口和经验推断分开标注，不混写成"需求"。

## 与 L1 / 执行的关系

设计 L1 时拆出：机器稳定断言（接口 / DB / 日志 / timeline / 页面元素 / 客户端事件）、低成本替身（mock / 静态资源 / 协议回放 / 模拟器）、真机保留项（发热 / 真实网络 / RTC / 权限 / 音频回音）、人工观感项（视觉质量 / 内容识别准确率 / 可接受等待）。执行时补充版本 / lane / 环境 / 账号 / 数据 / mock 边界，失败证据与归因区分环境噪音、第三方失败、产品缺陷。

## 完成判据

- 每条结论可追溯到源文档或已确认澄清；无来源标假设
- 群聊发现追溯到被读文档正文，聊天原文不替代高等级文档
- 共享文档说明消费路径
- 冲突 / 不可读 / 不确定进 Open Questions，不静默定口径
- 上下文包可被 case / L1 / 执行 / 复盘直接消费

## 与其他审计层的关系

本 skill 是输入证据结构，不是审计层。改动生效验证走 `change-verification`，流程走对没走 `workflow-governance-review`，结论分歧走 `adversarial-review`。

## 资源索引

- `GLOSSARY.md` — 本方法用到的专有术语
- `README.md` — 安装、依赖、最小例子
