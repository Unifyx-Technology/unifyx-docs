# 贡献指南

请在 Issue 中说明问题、使用场景和预期结果。修改规范时列出受影响的模板、兼容性及迁移方式。公开内容只使用通用规则和合成示例。

## 本地检查

在仓库根目录使用 Python 3.13。检查覆盖文档结构、站内链接、模板字段、命名和回归用例。

```sh
python3 -B tools/check_docs.py lint
python3 -B tools/check_docs.py build
python3 -B -m unittest discover -s tools -v
```

审阅 [.githooks](.githooks) 并确认本库没有其他钩子配置后，可用 `git config --local core.hooksPath .githooks` 启用提交和推送前检查。CI 在推送和 PR 事件中复核新增提交与分支名，同时校验 PR 标题。正式发布前先运行 `python3 tools/naming.py tag-ref v1.2.0` 校验本地标签。历史提交保持原样，真正的合并提交、根提交 `Initial commit` 和受信的 Dependabot 自动分支有单独处理。

## 分支与提交

从最新主线创建短分支。每个 PR 对应一项可验证的变更。分支名使用小写英文、数字和单连字符，描述业务目的。提交和 PR 标题以目标版本开头，动作后使用中文全角冒号。

| 对象 | 格式 | 示例 |
| --- | --- | --- |
| 开发分支 | `动作/主题` | `feat/import-orders`、`fix/318-empty-name` |
| 发布分支 | `release/版本号` | `release/v1.2.0` |
| 提交首行、PR 标题 | `版本号-动作：改动内容` | `v1.2.0-feat：支持批量导入订单` |
| 正式标签 | `v主版本.次版本.修订号` | `v1.2.0` |
| 预发布标签 | `正式标签-阶段.序号` | `v1.2.0-rc.1` |
| 标签注释首行、Release 标题 | `版本号 - 变更摘要` | `v1.2.0 - 订单批量导入` |

动作使用 `feat`、`fix`、`docs`、`refactor`、`test`、`build`、`ci`、`chore`、`perf`、`style` 或 `revert`。提交动作按本次改动选择，可与分支不同。预发布阶段为 `alpha`、`beta` 或 `rc`。例如 `v1.2.0-rc.1-fix：拒绝重复订单号`。同一版本可包含多次提交，只在分发时创建标签。

发布遵循[语义化版本](https://semver.org/lang/zh-CN/)。破坏兼容性升主版本，兼容扩展升次版本，兼容修复升修订号。三个基础库独立编号。只创建带注释的标签，说明变更、兼容范围、上游版本、验证结果和回退方法。候选标签指向通过分支和 PR 检查的候选提交，正式标签指向已合入且通过主线检查的提交。管理员创建 `v*` 标签，禁止覆盖和删除，修订使用新版本。

## 合并权限

- 所有人在短分支开发，`main`、`master` 禁止直接提交和推送。保持分支最新，解决所有评审讨论，确认 `PR / lint`、`PR / build`、`PR / test` 全部通过。
- 默认要求至少一名有写权限的非作者批准最新变更。仅限三个公开基础库，仓库管理员可在 PR 中自行合入，并在 PR 留存依据。管理员同样必须通过检查。敏感权限、工作流和发布规则变更建议独立复核。
- 使用合并提交保留祖先。GitHub 默认取 PR 标题作为合并标题。新建的业务仓库须单独配置保护规则，模板不会复制 GitHub 权限。

## 协作开发者

[Unifyx Technology](https://github.com/Unifyx-Technology) 维护项目。OpenAI Codex 参与工程设计、实现、文档和测试。AI 协作通过提交尾注与 PR 记录，评审、合并和发布由具备权限的人员负责。
