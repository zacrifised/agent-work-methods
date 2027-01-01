---
name: commit-push-all
description: "Commit and push a main repository together with its changed sub-repos in the correct order. Use only when the user explicitly asks to commit and push all changes across repositories. Trigger: 提交推送所有改动 / 全部提交并推 / commit and push all."
agent_created: true
version: 1.1
category: engineering
platforms: [agent-agnostic]
dependencies: "none (documentation only)"
---

# 多仓库提交与推送顺序

## 范围

覆盖：用户明确要求提交推送所有改动，且涉及主仓库 + 多个子仓库。
不覆盖：整理改动、生成 commit message、查看 status、准备提交——这些不触发本方法。

## 核心流程（顺序不可颠倒）

0. **推前先拉最新（机械）**：每个目标仓库在开始改动或 push 前，先 `fetch` 并核当前分支与远端关系，用 `pull --ff-only` 拉到最新再开始改；若本次改动之前已存在未推送提交或与远端分叉，先停并报告，不盲目 pull、不强推；push 后核 HEAD 与 origin 当前分支一致。
1. 检查主仓库 + 范围内有改动的子仓库状态。
2. 只处理范围内有改动的子仓库；明确排除的子模块即使有改动也忽略（除非用户点名）。
3. 先提交推送所有目标子仓库：每个只在当前分支做 `add -A` → `commit` → `push`，不 checkout / switch / 新建分支。
4. 任一仓库是 detached HEAD → 立即停止并告知用户。
5. 所有子仓库 push 成功后才回主仓库：`add -A` → commit（含更新后的子仓指针）→ push 当前分支。
6. 汇报哪些已 commit/push、哪些被忽略。

## 顺序不变约束

先子仓后主仓；主仓提交须包含更新后的子仓指针。这是唯一允许的提交顺序，不是风格选择。

## 安全约束

- 任一仓库 push 失败立即停并报告；禁 `push --force` 或任何强推。
- 禁 `commit --amend` / rebase / reset / checkout 回滚等破坏性操作，除非用户明确要求。
- 不因"提交全部"就把排除目录算进来。
- 用户没给 commit message 时不要停下来问，按各仓库实际改动自行生成简洁可读的 message。
- 当前分支没有 upstream 时用 `git push -u origin "$branch"`。

## 完成判据

- 子仓全部 push 成功后才动主仓（可核对顺序）
- 无强推 / amend / rebase / reset / checkout
- 每个目标仓库在改动/push 前已拉取到远端最新（或已核无分叉并报告），push 后 HEAD 与远端一致
- detached HEAD 或 push 失败已停并报告
- 忽略的仓库逐项列出

## 与其他审计层的关系

本 skill 是执行方法，不是审计层。改动生效验证走 `change-verification`，流程走对没走 `workflow-governance-review`，结论分歧走 `adversarial-review`。

## 资源索引

- `GLOSSARY.md` — 本方法用到的专有术语
- `README.md` — 安装、依赖、最小例子
