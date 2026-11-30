# assertion contract

## 失败分类（处置指引，非枚举；权威枚举见下方「唯一权威枚举，7 类」）

**先按下列情形判断处置方向，枚举值一律以权威 7 类为准：**

- `global blocker`：source 不可达、构建失败、manifest 不可信、artifact 缺失 → 通常停止后续写入
- `per-target blocker`：单设备/单环境/单账号/单资源失败 → 通常不影响其它目标，但报告该目标失败
- `evidence gap`：结果可能正确，但缺 read-back/hash/marker/日志/manifest → **不能按成功闭环汇报**
- 流程文档与真实工具行为不一致（归入 `script bug`）→ 完成当前任务后优先回写 skill

最终报告要分别给出 source、artifact、target、config 和 blocker。
**不要把单点成功包装成整条链路成功。**

## 自动化断言契约

断言要证明**目标行为**，不要证明脚本自己的中间假设。

- **主断言 vs 诊断断言必须分层**：主断言来自用户/目标系统可感知可回读的结果，决定 pass/fail；
  诊断断言来自接口、日志、源码、network record、缓存或中间变量，**默认只解释问题**，
  除非该诊断面本身就是 case 目标。
- **期望值必须绑定业务阶段**：多阶段流程（create/update/restore/cleanup）分别记录中间态与最终态；
  最终态只能用**最后一次成功 read-back** 作为期望来源，中间态由日志/审计流水/阶段性 read-back 证明。
- **字段要标注状态语义**：不要默认 cleanup 等于所有字段完全复原。
  区分 `reversible`（余额、开关、上下架）、`monotonic`（累计值、时间戳）、`append-only`（流水、日志）。
- **直连接口必须遵循契约**：绕过 UI 或 generated client 直连时，用 IDL/OpenAPI/真实产品请求
  校验字段名、枚举、时间单位、分页字段——**不要凭经验拼 snake_case/camelCase**。
- **network 证据必须绑定动作窗口**：每个动作前清空或标记 recorder，等待目标请求完成，
  取 action-scoped 或 latest matching record；**不要**用页面初始化、reload、旧请求或另一动作的 record。
- **UI 等待必须等业务终态**：`networkidle`、请求 200、DOM loaded 只是底层信号；
  还要等目标标题、关键区块、空态、错误态、弹窗关闭、按钮状态等业务终态。
  超时后保留最后可见文本、截图和 network/console 诊断。
- **runner 自身要有低成本回归检查**：至少覆盖 payload shape、期望值阶段选择、
  主/诊断断言分类、报告渲染、历史 artifact replay 或等价 fixture，
  **避免脚本误报被当成产品回归**。

## 失败分类（唯一权威枚举，7 类）

`global blocker` / `per-target blocker` / `product failure` / `tool-env gap` / `script bug` / `evidence gap` / `故意跳过`。
其余文件只引用本节，不再另列枚举；`evidence gap` 不按成功闭环汇报。
