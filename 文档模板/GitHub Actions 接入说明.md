# GitHub Actions 接入说明

公司工程模板已在 `.github/workflows/ci.yml` 定义检查。项目沿用现有工作流，按组件补充工具链、依赖与测试环境。新仓库另行配置 GitHub 保护规则。

## 触发与检查

| 事件 | 检查对象 | 检查名 |
| --- | --- | --- |
| 分支 `push` | 所有分支的推送提交，含版本分支和主干 | `Push / lint`、`Push / build`、`Push / test` |
| 标签 `push` | 所有标签指向的提交，另由 lint 校验标签名和注释 | `Push / lint`、`Push / build`、`Push / test` |
| `pull_request` | PR 打开、更新提交、重新打开、编辑或转为待评审时，检查与目标分支合并后的测试提交 | `PR / lint`、`PR / build`、`PR / test` |

向已有 PR 的分支推送会触发两组检查。合并前核对最新的 PR 检查，发布前核对标签检查。[GitHub Actions 触发事件](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request)

## 工作流模板

1. **初始化**　在版本分支审阅初始化脚本后运行 `make setup`。按[子模块操作](../工程规范/仓库结构.md#子模块操作)核对 `docs/unifyx-docs` 与 `plugins/unifyx-plugins` 的固定提交。首次建库如补建了子模块指针，随初始化提交一并纳入版本控制。CI 核对项目的[工作流配置](<../工程规范/Agent 协作.md#跨项目工作流>)，不依赖个人选择，不执行第三方工作流。
2. **登记组件**　接入首个业务组件时，在根目录 `unifyx.toml` 启用 `mode = "project"`，按[仓库结构](../工程规范/仓库结构.md)登记项目和组件。每个组件在自己的目录执行 `lint`、`build`、`test`。在相应作业中配置所需工具版本和依赖安装步骤。
3. **核对结果**　在仓库根目录运行 `make check`，核对本地命令与 CI 的三项检查。版本 PR 按[任务单](<AI 开发任务单.md>)提供一个 TOML 代码块。模板使用目标分支的检查脚本验证任务范围，提交人另附各项验收证据。

`lint` 检查格式和静态规则。`build` 按组件执行编译、链接、打包或等效的类型与装载检查。`test` 执行基线用例和相关回归，涉及接口、数据库或多组件协作时按设计执行集成测试。

独立规范库检查文档结构、链接与表单，并运行回归测试，命令见[本地检查](../CONTRIBUTING.md#本地检查)。

### 存量 TypeScript 后端示例

采用 Node.js、pnpm 和 PostGIS 的项目可按下表映射已有脚本。固定 Node.js 和 `packageManager` 版本，使用 `pnpm install --frozen-lockfile` 安装锁定依赖。

| 作业 | 验收内容 |
| --- | --- |
| `lint` | 运行 `pnpm lint` 和项目已有的格式校验。存量格式迁移单独提交。 |
| `build` | 运行 `pnpm typecheck`。需要编译或打包的服务还要验证可部署制品。 |
| `test` | 运行 `pnpm test` 和数据库约束用例。仅在该作业启动隔离的 PostGIS 测试服务，使用合成数据。确认服务就绪，核对端口映射、库名、时区、测试进程及 SQL 脚本的连接参数。 |

## 合并规则

在 **Settings → Rules → Rulesets** 为 `main` 和 `master` 配置两组规则，并按[合并权限](../CONTRIBUTING.md#合并权限)核验效果。

1. 对所有人要求通过 PR 合并，禁止强推和删除主干。合并前同步最新主线、解决评审讨论，并通过 GitHub Actions 提供的 `PR / lint`、`PR / build`、`PR / test`。
2. 单独启用 **Restrict updates**。只允许仓库负责人以 **For pull requests only** 模式绕过此项限制。负责人交接时同步更新名单。

按[分支与提交](../CONTRIBUTING.md#分支与提交)设置版本分支与标签规则。开发分支名称匹配 `^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$`，主干与受信依赖机器人分支除外。仅管理员可以创建 `v*` 标签，禁止覆盖或删除。启用 **Automatically delete head branches**，在合并后清理远程源分支。

[GitHub 规则说明](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets) · [规则集配置](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository)
