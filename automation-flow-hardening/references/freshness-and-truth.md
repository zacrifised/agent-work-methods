# freshness and truth

## 分层判断 freshness

**不要用一个状态代表整条链路。** 至少按风险拆成四层：

- **source freshness**：远端真实版本、分支、commit、配置源是否已同步
- **artifact freshness**：当前产物能否证明由当前 source 构建
- **target freshness**：目标机器/设备/环境/数据库/远端服务是否已用上本次 artifact
- **config freshness**：运行时变量、开关、权限、marker 是否真实落地

`git pull`、缓存命中、构建成功、安装成功、写配置成功——**各自只证明各自局部状态**。
后续步骤能否跳过，必须由**对应层**的证据决定。

## 明确 truth source 与缓存语义

- 对"最新/当前/线上/已同步"这类判断，先定义 truth source：API、远端 ref、manifest、目标端回读、数据库查询、或用户给定文件。
- 本地 remote-tracking ref、缓存文件、旧 manifest、构建目录、最近一次日志**都只是候选证据**；
  可能 stale 时必须标注为 `cached` / `inferred`，并在成本可接受时做远端或目标端复核。
- **当用户指出本地判断与其看到的结果不一致时，优先怀疑本地缓存、wrapper、默认分支、
  浅 clone、旧环境变量或读错会话——不要直接否定用户看到的 truth source。**
