# 术语说明

**artifact** — 本次部署构建出的安装包，manifest 锚定其路径与 hash。
**freshness** — 新鲜度；本方法分源码、构建产物、设备已装三层，各自独立判定。
**manifest** — 本次构建产物的元信息清单：路径、版本、build、HEAD、hash。
**read-back** — 从目标端回读真实状态，确认写入生效；命令成功不算。
**health 分级** — 目标设备安装前的状态判定：OK/WARN 可装，DEGRADED/BLOCKED 跳过。
**fail-closed** — 前置检查不过就停，不用"试一下"代替。
**幂等跳过** — 版本一致时跳过重装，但配置与 marker 必须重写。
**marker** — "最后一次由本流程部署"的最小可验证证据，以回读为准。
