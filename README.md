# Unifyx 研发规范

公司研发文档库，供项目负责人、开发者、QA 和编码 Agent 查阅。涵盖项目交付、工程结构、语言规范和 AI 协作要求。

[研发流程](公司研发与交付规范.md) · [仓库结构](工程规范/仓库结构.md) · [Agent 协作](<工程规范/Agent 协作.md>) · [贡献指南](CONTRIBUTING.md) · [版本记录](https://github.com/Unifyx-Technology/unifyx-docs/releases) · [Apache-2.0](LICENSE)

## 规范索引

| 职责 | 查阅内容 |
| --- | --- |
| 规划与交付 | [项目流程](公司研发与交付规范.md#项目流程规范) · [文档管理](公司研发与交付规范.md#文档材料管理规范) · [场景验收](工程规范/场景验收.md) |
| 工程与代码 | [仓库与组件](工程规范/仓库结构.md) · [编码规范索引](编码规范/README.md) · [项目验证要求](编码规范/README.md#项目验证) |
| 协作与发布 | [开发流程](公司研发与交付规范.md#开发流程规范) · [分支、提交与版本](CONTRIBUTING.md#分支与提交) · [合并权限](CONTRIBUTING.md#合并权限) · [持续集成](<文档模板/GitHub Actions 接入说明.md>) |
| AI 研发 | [AI 开发规范](公司研发与交付规范.md#ai-开发规范) · [Agent 文件与权限](<工程规范/Agent 协作.md>) · [共享技能](<工程规范/Agent 协作.md#共享技能>) · [Codex 项目配置](<工程规范/Agent 协作.md#codex-项目配置>) · [变更影响与交接](文档模板/变更影响与交接.md) |

## 表单与示例

| 场景 | 资料 |
| --- | --- |
| 项目准备 | [单客户项目立项](公司研发与交付规范.md#单客户项目立项) · [需求文档 PRD](文档模板/PRD.md) · [技术设计 TDD](文档模板/TDD.md) · [项目入口与交付](文档模板/项目入口与交付.md) |
| GitHub 协作 | [Issue 指南](文档模板/Issue.md) · [缺陷](<文档模板/Bug Report.md>) · [需求](<文档模板/Feature Request.md>) · [PR](<文档模板/Pull Request.md>) |
| 编码 Agent | [AGENTS.md 示例](文档模板/AGENTS.md) · [SKILL.md 示例](文档模板/SKILL.md) · [任务单](<文档模板/AI 开发任务单.md>) |
| 工具与业务 Agent | [工具与数据权限](文档模板/工具与数据权限登记表.md) · [评测与发布](<文档模板/业务 Agent 评测与发布记录.md>) |

## 在项目中使用

[通用模板](https://github.com/Unifyx-Technology/unifyx-template)通过两个只读 Git 子模块固定公司规范 `docs/unifyx-docs/` 和 [Agent 工作流目录](https://github.com/Unifyx-Technology/unifyx-plugins) `plugins/unifyx-plugins/`。[ERP 模板](https://github.com/Unifyx-Technology/unifyx-template-erp)继承通用模板并追加行业约束。项目在 `docs/` 维护自己的规格和决策。

在项目根目录运行 `make plugins-plan` 查看选用的工作流。Agent 按任务查阅固定版本的原文，无需安装客户端插件。

[四库职责与更新](工程规范/仓库结构.md#继承与更新) · [子模块操作](工程规范/仓库结构.md#子模块操作) · [工作流入口](<工程规范/Agent 协作.md#跨项目工作流>)

## 指令速查

在本库根目录使用 Python 3.13 离线检查规范与模板。

```sh
python3 -B tools/check_docs.py lint
python3 -B tools/check_docs.py build
python3 -B -m unittest discover -s tools -v
```

## 开发人员

| 开发者 |
| --- |
| [@Pineapple274](https://github.com/Pineapple274) |
| [OpenAI Codex (@codex)](https://github.com/codex) |

[Agent 入口](AGENTS.md) · [协作署名](CONTRIBUTING.md#协作开发者) · [安全报告](SECURITY.md)
