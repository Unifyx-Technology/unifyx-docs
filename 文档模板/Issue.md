# Issue 模板

一次记录一个问题或目标。先搜索已有 Issue，有新证据时直接补在原讨论下。只贴可公开的示例和脱敏记录。安全问题按项目的 `SECURITY.md` 私下报告。

| 模板 | 怎么填 | 目标路径 |
| --- | --- | --- |
| [缺陷报告](<Bug Report.md>) | 对照实际与预期结果，提供最短复现步骤和版本环境。 | `.github/ISSUE_TEMPLATE/bug-report.md` |
| [功能请求](<Feature Request.md>) | 说明使用者遇到的限制，举例描述改进后的结果。 | `.github/ISSUE_TEMPLATE/feature-request.md` |
| [Pull Request](<Pull Request.md>) | 关联 Issue 和验收编号，记录改动、验证结果及未覆盖项。 | `.github/pull_request_template.md` |

委派给 Agent 时，在 Issue 中补齐 [AI 开发任务单](<AI 开发任务单.md>)。负责人先确认范围和暂停条件。PR 沿用同一组验收编号，便于逐项核对结果。

## 接入仓库

使用通用或 ERP 模板时，在项目根目录运行 `make forms`，核对生成差异后提交。手工接入时，按表中路径复制文件。模板合入默认分支后生效。参见 GitHub 的 [Issue 配置](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository)、[PR 配置](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository)和[关联 Issue 的规则](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue)。

## 字段参考

- Anthropic Claude Cookbooks 的[缺陷报告](https://github.com/anthropics/claude-cookbooks/blob/main/.github/ISSUE_TEMPLATE/bug_report.yml)和 [PR 模板](https://github.com/anthropics/claude-cookbooks/blob/main/.github/pull_request_template.md)关注受影响的文件、预期输出与本地验证。
- Google ADK Python 的[功能请求](https://github.com/google/adk-python/blob/main/.github/ISSUE_TEMPLATE/feature_request.md)和 [PR 模板](https://github.com/google/adk-python/blob/main/.github/pull_request_template.md)关注使用场景、替代方案与可复核的测试步骤。
- Microsoft VS Code 的[缺陷报告](https://github.com/microsoft/vscode/blob/main/.github/ISSUE_TEMPLATE/bug_report.md)和 [PR 模板](https://raw.githubusercontent.com/microsoft/vscode/main/.github/pull_request_template.md)用简短提示收集版本、复现步骤和关联 Issue。
