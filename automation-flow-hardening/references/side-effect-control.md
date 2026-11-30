# side effect control

## 固定 manifest，再执行副作用

有副作用的自动化在真正写目标**前**，先冻结本次执行 manifest：

- `started_at` / 流程名
- source 分支、完整 commit 或配置版本
- artifact 路径、版本、hash 或其它唯一标识
- target allowlist 或解析出的目标集合
- runtime config / flags / marker
- expected read-back fields

后续步骤**只消费 manifest**：不要在 worker 或循环里重新猜分支、重新 find 产物、
重新生成目标集合或修改共享 manifest。

## 产物不可变、可寻址

- 不要拿 mutable 构建目录 / 缓存目录 / 临时下载目录当长期产物引用
- 产物需复用时，立即 snapshot 到按 source / lane / build / timestamp 隔离的目录
- **hash 输入不能包含绝对路径**——复制到不同目录后同一产物的 hash 应保持稳定
- 读元信息以**最终交付物**为准；中间脚本"设置过"的值 ≠ 最终产物实际值

## 目标选择 fail-closed

- 目标集合必须来自显式参数、白名单、manifest 或用户确认
- 自动发现**只用于解析白名单目标的当前 id/address/transport，不用于扩大范围**
- 发现更多 connected/paired/reachable/online 目标时，**不自动操作它们**
- 部分目标不可用时，按任务语义决定继续可用目标还是整体停止；
  报告要区分"可用目标一致"与"全量目标一致"

## 写入后真实 read-back

任何写入目标端的动作都要尽量做**目标端真实回读**：

- install 后读目标端实际版本
- config 写入后从目标端重新读取
- API 写入后查远端资源状态
- 文件复制后读目标端文件或校验 hash
- 数据库变更后查目标库，**而不是只信本地待写 SQL**

目标端不支持完整回读时，写入可验证 marker，并说明 marker 的**证明边界**。

## 跳过动作也要保留证明

跳过构建/安装/写入/刷新时，必须写清跳过依据。常见安全条件：

- source 与 manifest full commit 一致
- artifact metadata 与 expected source-derived version 一致
- target 当前状态与本次 manifest 一致
- config / marker read-back 与本次 manifest 一致

**版本号相同只能证明"可考虑跳过安装"，不能证明"由本流程部署"。**
来源证明以后续 marker 或其它目标端证据为准。

## 并行边界

并行只发生在**全局状态冻结之后**：

- **串行**：拉取 source、决定 artifact、构建、生成 manifest
- **并行**：每目标 worker 执行 re-probe、必要写入、read-back
- **汇总**：主流程等待全部 worker，读取每目标独立 result，再做跨目标一致性检查

worker 不改共享 manifest、不写同一个 append-only 结果文件、不自己重新构建或重新解析目标集合。

## dry-run 标准

dry-run **不是只打印命令**，它至少要回答：

- 会读哪个 truth source
- 会操作哪些目标，**不会**操作哪些发现到的非目标
- 会复用还是重建哪个 artifact，依据是什么
- 会写哪些配置、marker 或远端状态
- 哪些步骤有副作用，哪些只读
- 缺少哪些证据会阻止真实执行
