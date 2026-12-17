# Unifyx 研发规范

面向研发团队与编码 Agent 的工程规范，涵盖需求确认、设计、实现、评审和交付。

[研发与交付规范](公司研发与交付规范.md) · [贡献指南](CONTRIBUTING.md) · [版本记录](https://github.com/Unifyx-Technology/unifyx-docs/releases) · [Apache-2.0](LICENSE)

## 按任务查阅

| 任务 | 参考资料 |
| --- | --- |
| 创建项目 | [通用工程模板](https://github.com/Unifyx-Technology/unifyx-template) · [ERP 工程模板](https://github.com/Unifyx-Technology/unifyx-template-erp) |
| 规划与交付 | [项目入口与交付](文档模板/项目入口与交付.md) · [研发流程](公司研发与交付规范.md#项目流程规范) |
| 编写代码 | [Python](编码规范/Python.md) · [C++](编码规范/C++.md) · [TypeScript](编码规范/TypeScript.md) · [Go](编码规范/Go.md) |
| 委派 Agent | [项目指令](文档模板/AGENTS.md) · [任务单](<文档模板/AI 开发任务单.md>) · [变更影响与交接](文档模板/变更影响与交接.md) · [工具权限](文档模板/工具与数据权限登记表.md) · [评测](<文档模板/业务 Agent 评测与发布记录.md>) |
| 提交变更 | [Issue](文档模板/Issue.md) · [PR](<文档模板/Pull Request.md>) · [CI](<文档模板/GitHub Actions 接入说明.md>) · [命名规则](CONTRIBUTING.md#分支与提交) |

## 指令速查

在本库根目录使用 Python 3.13 离线检查规范与模板。

```sh
python3 -B tools/check_docs.py lint
python3 -B tools/check_docs.py build
python3 -B -m unittest discover -s tools -v
```

## 项目引用

工程模板通过 `docs/unifyx-docs/` 固定规范版本。项目文档保存在同级目录。通用规则的修改请在本库提交 PR。

## 开发人员

| 开发者 | 角色 | 主要贡献 |
| --- | --- | --- |
| [@Pineapple274](https://github.com/Pineapple274) | 项目负责人、开发者 | 制定研发规范、设计协作流程、负责评审与发布 |
| [OpenAI Codex (@codex)](https://github.com/codex) | AI 协作开发者 | 编写规范与模板、实现文档检查和回归测试 |

[Agent 入口](AGENTS.md) · [协作署名](CONTRIBUTING.md#协作开发者) · [安全报告](SECURITY.md)
