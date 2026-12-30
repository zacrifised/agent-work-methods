---
name: deployment
description: "Design and execute real-device deployment and batch installation so that the exact same artifact is installed everywhere and proven by read-back. Use when syncing code, building, and installing to one or more devices. Trigger: 部署 / 真机安装 / 批量装机 / 更新包 / 同步代码构建安装."
agent_created: true
version: 1.0
category: engineering
platforms: [agent-agnostic]
dependencies: "none (documentation only)"
---

# 真机部署与批量安装

## 核心流程
WHEN → THEN：要部署/更新真机上的包。

### 三层 freshness 必须分开判（最核心）
1. **源码 freshness**：`pull` 返回 `Already up to date` 只说明本地 HEAD = 远端最新，**不说明**这个 HEAD 被构建过、也不说明设备装了它。
2. **构建 freshness**：产物存在 + bundle id 正确 + build number 等于当前 HEAD 的期望值 + 工作区无影响构建的 dirty source +（有 manifest 时）full HEAD / app_path / sha256 交叉一致，才允许复用旧产物；否则必须从当前 HEAD 重建。远端 truth（API/用户给的 commit）与本地 ref 冲突时优先怀疑本地 ref stale，精确 refspec 更新后再判。
3. **设备 freshness**：设备端已装版本与本次 manifest 完全一致才可跳过 uninstall/install；仅凭"源码没变"或"版本看起来一样"都不算。

### 单一产物锚定
一次部署只生成/固定一个 build artifact（manifest 里记 app_path、bundle id、version、build、full HEAD、sha256）。所有设备从同一个 app_path 安装。不同分支/泳道的产物隔离到不同快照目录，不共用一个会被覆盖的 DerivedData 路径。sha256 用稳定文件清单生成，不含绝对路径（同一 .app 复制到别处 hash 不变）。安装命令只引用 manifest 的 app_path，不在设备循环里重新 find。

### 设备白名单与 health 分级（fail-closed）
设备集合显式白名单，不按"connected/wired"自动扩大。每台先只读探测（list + details + capability），分级：
- OK / WARN：可进入安装
- DEGRADED / BLOCKED：预警并跳过，**绝不先卸载再尝试安装**（避免装不回去）
低副作用恢复（wait/check/enable/details）可用；高风险动作（unpair/reboot/重启服务/改 DDI）要用户明确授权。安装前再同步 re-probe，后台保活不能替代步骤级检查。

### 并行边界
构建、manifest 生成串行；设备 worker 可并行。每个 worker 只处理一台、内部严格串行（re-probe → 版本检查 → 可选装 → 配置注入 → 回读），stdout/stderr 和结果文件每设备独立，不并发 append 同一文件。主流程 wait 所有 worker 后再串行做第二轮一致性复查。一个 worker 失败不影响其他。

### 写后独立读回（三轮）
1. 安装后从设备读 app list，核对 bundle id / version / build 与 manifest 一致——`install` 命令成功不算数。
2. 配置注入后从设备 copy-back plist 到**新本地文件**读回，不读本地待写副本。
3. 全部完成后等 5–10 秒做第二轮复查，确认所有可安装设备的版本/配置/marker 与 manifest 一致；不一致=被外部覆盖或配置未落地，报告具体设备与期望/实际值，不静默修正。

### 幂等与来源 marker
版本一致可跳过 uninstall/install，但**配置与部署 marker 必须强制重写**（修复别的流程装了同版本包但没写本机配置的情况）。marker 是"最后一次由本流程部署"的最小可验证证据，回读为准，不能仅凭版本相同宣称成功。

### 保活与清理
后台保活只用只读命令、有间隔下限（如 ≥20s）、每轮写 per-device 日志和 health summary。**用 trap 在流程结束时清理后台 loop**——用完当场停，不留残留进程。高风险恢复动作前必须确认。

### 恢复与失败纪律
- 失败后再次执行：默认从失败步继续；只有用户明确要求重头或上下文等价于重头才从头。
- 构建失败直接终止，不继续安装。
- 签名/设备/环境问题只查 pitfalls、如实报告；未经用户显式要求不做激进修复（不改业务代码/签名/期望来让环境通过）。
- 卸载时旧包不存在是正常前置状态，不中断。
- 无线抖动失败只重试该设备，不扩大目标集合。
- 部署成功定义要显式写（如：服务正常 + 至少一台设备安装成功），不满足即失败。

### 汇报纪律
部署前后各一次 source-of-truth 快照（各仓库 branch/head、bundle id、build number、lane/env）。只汇报快照、实际变更的仓库、设备逐台状态（found/skipped/install ok/failed/config ok/failed）、health 分级、回读验证结果、log_dir、阻塞项。压缩重复构建输出和无变化日志。

## 完成判据
- 三层 freshness 分别判定并写明依据
- manifest 存在且所有设备从同一 app_path 安装
- 每台目标有 health 分级与安装前 re-probe
- 每设备三轮读回（app list / 配置 copy-back / 延迟复查）有原始路径
- 后台进程已清理（trap 或显式 kill），无残留
- 失败/跳过设备逐台列出，不宣称"全部一致"除非全部真通过

## 与其他审计层的关系
本模块是执行方法，不是审计层。改动生效验证走 `change-verification.md`，流程走对没走 `workflow-governance-review.md`，结论分歧走 `adversarial-review.md`。
