# 贡献指南

请在 Issue 中说明问题、使用场景和预期结果。修改规范时列出受影响的模板、兼容性及迁移方式。公开内容只使用通用规则和合成示例。

## 本地检查

在仓库根目录使用 Python 3.13。检查覆盖文档结构、站内链接、模板字段、命名和回归用例。

```sh
python3 -B tools/check_docs.py lint
python3 -B tools/check_docs.py build
python3 -B -m unittest discover -s tools -v
```

审阅 [.githooks](.githooks) 并确认本库没有其他钩子配置后，可用 `git config --local core.hooksPath .githooks` 启用提交和推送前检查。CI 在推送和 PR 事件中复核新增提交、分支名和 PR 标题。正式发布前运行 `python3 tools/naming.py tag-ref v1.0.1` 校验本地标签。

## 分支与提交

每个仓库的每个版本只建一个开发分支、发起一个 PR。在最新的 `main` 上运行 `git switch -c 1.0.1` 创建版本分支。该版本的所有改动和修正都提交到同一分支，持续更新原 PR。已发布的版本号不得复用。

| 对象 | 格式 | 示例 |
| --- | --- | --- |
| 版本分支 | `X.Y.Z` | `1.0.1` |
| 每次提交的首行、PR 标题 | `vX.Y.Z-动作：简述` | `v1.0.1-fix：拒绝重复订单号` |
| 正式标签 | `vX.Y.Z` | `v1.0.1` |
| 预发布标签 | `vX.Y.Z-阶段.序号` | `v1.0.1-rc.1` |
| 标签注释首行、Release 标题 | `标签名 - 变更摘要` | `v1.0.1 - 修复订单号重复问题` |

提交首行和 PR 标题中的 `X.Y.Z` 必须与分支名一致，动作后用中文全角冒号。动作按改动选择 `feat`、`fix`、`docs`、`refactor`、`test`、`build`、`ci`、`chore`、`perf`、`style` 或 `revert`。预发布阶段可用 `alpha`、`beta` 或 `rc`，例如 `v1.0.1-rc.1-test：补充重复订单用例` 仍在 `1.0.1` 分支提交。

版本号遵循[语义化版本](https://semver.org/lang/zh-CN/)。破坏兼容性升主版本，兼容扩展升次版本，兼容修复升修订号。三个基础库独立编号。Dependabot 仅提出依赖更新建议，采纳的改动按上述命名规则提交到目标版本分支，随该版本的 PR 合并。

## 合并权限

1. `main`、`master` 禁止直接提交和推送。仅仓库负责人可通过 PR 合入主干。新建的业务仓库须单独配置保护规则，负责人变更时同步更新规则。
2. 合并前，仓库负责人核对需求、完整差异和验证结果，确认版本分支已同步最新主线、评审讨论已解决、`PR / lint`、`PR / build`、`PR / test` 全部通过。使用合并提交保留祖先，合并标题取 PR 标题。
3. 仓库启用合并后自动删除远程源分支。切回并更新 `main`，确认本地版本分支的所有提交已合入后，运行 `git branch -d 1.0.1` 清理本地分支。
4. 主线检查通过后，管理员在该版本的合并提交上创建带注释的正式标签（如 `v1.0.1`），据此发布正式 Release。预发布标签指向通过分支和 PR 检查的候选提交。所有 `v*` 标签均由管理员创建，注释说明变更、兼容范围、上游版本、验证结果和回退方法。禁止覆盖或删除标签。

## 协作开发者

[Unifyx Technology](https://github.com/Unifyx-Technology) 维护本规范库。[开发人员名单](README.md#开发人员)列出负责人和 AI 协作开发者。

按实际贡献记录作者。共同开发时，在提交正文末尾空一行，按[共同作者格式](https://docs.github.com/en/pull-requests/how-tos/commit-changes/creating-a-commit-with-multiple-authors)为每位共同作者各写一行。主作者无需重复署名。Codex 作为共同作者时使用以下尾注。

```text
Co-authored-by: Codex <noreply@openai.com>
```

PR 说明各自完成的工作。合并时核对最终提交的署名，避免遗漏或重复。署名只记录贡献，不授予访问、审批或合并权限。
