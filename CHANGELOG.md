# 版本记录

## adversarial-review

- 1.0：独立第二方复核方法：信息隔离、五种复核模式、答案清单优先、只裁分歧；含隔离检查脚本、术语说明与 README。

## change-verification

- 1.0：改动后低成本验证：Q1 正向观测、Q2 回归、L0/L1/L2 分级、检测器自检与还原确认；含检查脚本、术语说明与 README。

## evidence-discipline

- 1.0：结论分级、先读后断、阳性对照、时间轴核实、结案判据与 16 项开工检查；含术语说明与 README。

## methodology-kernel

- 1.0：跨领域原则单一真源：观测 / 实验 / 结论 / 结案 / 进化五组原则与五道闸门；含长任务状态恢复、术语说明与 README。

## qa-evidence-and-artifacts

- 1.0：测试证据与产物纪律：职责边界、失败八类主类、覆盖反查、源文档留存、提单与缺陷闭环；含术语说明与 README。

## test-strategy-design

- 1.0：从项目特征推导测试策略：L0–L3 分层、三角色判定、质量目标边界、CI 接入层级与稀缺资源门禁；含术语说明与 README。

## screenshot-ocr

- 1.0：截图 OCR 准确率保障：模型选型、异质引擎分歧裁决、字形复核、盲读校对、CER 口径与残余错误清单；含检查脚本、术语说明与 README。

## test-case-authoring

- 1.1：补图示材料文字提取的可信口径：来源分级、容错等级、复核判据、置信度禁用与下游追溯。
- 1.0：从需求文档编写测试用例资产：输入包、覆盖索引、边界成对、生成后自检与下游消费边界；含术语说明与 README。

## skill-quality-contract

- 1.0：skill 质量门禁：S1–S5 质量判据与 G1–G9 自检，两组都通过才放行；
  可选生成无泄漏交接材料供外部独立评审；含检查脚本、术语说明与 README。

## automation-flow-hardening

- 1.0：副作用流程加固：manifest 冻结、read-back、skip proof、dry-run 六问与失败分类决策表；含自检脚本、术语说明与 README。

## bayesian-triage-method

- 1.2：〈范围〉补非技术场景（画像/insight/归因/评估），配合开工检查默认加载；产出方给自己的中间结论同样按完成判据独立复算。
- 1.1：结论交付分两层：给真人的结论说人话，状态标签与似然符号留在台账与复算材料里；排查报告模板结论段先给人话并加收尾自检项。
- 1.0：贝叶斯式根因分诊：假设空间、似然比、判别实验、排他检验、机制声明门与结案分级；含先验案例库、术语说明与 README。

## deployment
- 1.0：真机部署纪律：三层 freshness、单一产物 manifest、health 分级 fail-closed、并行边界、三轮读回、幂等+marker。

## qa-context-synthesis
- 1.0：QA 上下文包：11 字段、五档期望分级、写 case 前后反查、来源追溯。

## commit-push-all
- 1.0：多仓库提交顺序：先子仓后主仓、只当前分支、detached HEAD 停、禁强推与破坏性操作。

## test-strategy-design
- 增量：L1P 线上无感巡检——用户不可见、唯一前缀短生命周期数据、清理失败 failed_cleanup_required、不直接删 DB。

## evidence-discipline
- 增量：长调查状态持久化与 compact 恢复、业务不变量门禁、二手诊断 external_unverified 与现象/根因置信度分离。
