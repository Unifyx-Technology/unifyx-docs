# GitHub Actions 接入说明

本模板以采用 Node.js 24、pnpm 和 PostGIS 的 TypeScript 后端为例。接入时，将下方 YAML 放入目标仓库的 `.github/workflows/ci.yml`。如已有同用途的 `CI` 工作流，在原文件中更新触发条件和作业。

## 触发与检查

| 事件 | 检查对象 | 检查名 |
| --- | --- | --- |
| 分支 `push` | 推送后分支的最新提交。覆盖 `main` 和所有版本分支，标签推送不触发。 | `Push / lint`、`Push / build`、`Push / test` |
| `pull_request` | PR 打开、重新打开或源分支更新时，检查 GitHub 将源分支与目标分支合并后生成的测试提交 `refs/pull/<编号>/merge`。 | `PR / lint`、`PR / build`、`PR / test` |

示例将 lint、build、test 拆分为三个并行作业。向已开 PR 的源分支推送时，两组检查会分别运行。 [GitHub Actions 触发事件](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request)

`build` 对应 `pnpm typecheck`，执行编译期类型检查。该后端由 Node.js 24 直接运行 TypeScript 源文件。`test` 运行 `pnpm test` 和数据库约束 SQL，PostGIS 服务只在这个作业启动。若要加入已有的 `pnpm format:check`，先单独处理存量格式，再决定是否将它纳入 lint 作业。

## 工作流模板

pnpm 版本从项目的 `package.json` 中的 `packageManager` 字段读取，安装使用现有 lockfile。YAML 锚点复用四个初始化步骤。 `app_test` 为示例库名。接入现有仓库时，沿用现有测试数据库名称、端口、时区和 SQL 路径，并确保 PostGIS 服务、测试进程、健康检查和 SQL 命令使用同一组连接参数。 [GitHub YAML 锚点与别名](https://docs.github.com/en/actions/reference/workflows-and-actions/reusing-workflow-configurations#yaml-anchors-and-aliases)

```yaml
name: CI

"on":
  push:
    branches: ['**']
  pull_request:

permissions:
  contents: read

jobs:
  lint:
    name: ${{ github.event_name == 'pull_request' && 'PR' || 'Push' }} / lint
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - &checkout
        uses: actions/checkout@v4
      - &setup_pnpm
        uses: pnpm/action-setup@v4
      - &setup_node
        uses: actions/setup-node@v4
        with:
          node-version: 24
          cache: pnpm
      - &install
        run: pnpm install --frozen-lockfile
      - run: pnpm lint

  build:
    name: ${{ github.event_name == 'pull_request' && 'PR' || 'Push' }} / build
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - *checkout
      - *setup_pnpm
      - *setup_node
      - *install
      - run: pnpm typecheck

  test:
    name: ${{ github.event_name == 'pull_request' && 'PR' || 'Push' }} / test
    runs-on: ubuntu-latest
    timeout-minutes: 15
    services:
      db:
        image: postgis/postgis:18-3.6
        env:
          POSTGRES_DB: app_test
          POSTGRES_HOST_AUTH_METHOD: trust
          TZ: Australia/Sydney
        ports:
          - 55432:5432
        options: >-
          --health-cmd "pg_isready -h 127.0.0.1 -U postgres -d app_test"
          --health-interval 2s
          --health-timeout 3s
          --health-retries 30
    steps:
      - *checkout
      - *setup_pnpm
      - *setup_node
      - *install
      - run: pnpm test
      - name: 数据库约束测试
        run: |
          psql -h 127.0.0.1 -p 55432 -U postgres -d app_test -X -q -v ON_ERROR_STOP=1 \
            -f db/schema.sql -f db/config.sql -f db/seed.sql
          sed "s|/db/|$PWD/db/|g" db/run_tests.sql > "$RUNNER_TEMP/run_tests.sql"
          psql -h 127.0.0.1 -p 55432 -U postgres -d app_test -X -q -v ON_ERROR_STOP=1 \
            -f "$RUNNER_TEMP/run_tests.sql"
```

## 合并规则

1. 从最新 `main` 创建版本分支（如 `1.0.1`）。核对 `Push / lint`、`Push / build`、`Push / test` 全部通过后，发起该版本唯一的 PR。每次提交的首行和 PR 标题使用与分支匹配的[版本号](../CONTRIBUTING.md#分支与提交)。修正推送到原分支，更新原 PR。主干禁止直接开发、推送、强推和删除。
2. 在 **Settings → Rules → Rulesets** 为 `main` 和 `master` 配置两组规则。第一组适用于所有人，要求通过 PR、同步最新主线、解决评审讨论，并通过 GitHub Actions 提供的 `PR / lint`、`PR / build`、`PR / test`。
3. 第二组启用 **Restrict updates**，只将仓库负责人账号加入允许名单，模式为 **For pull requests only**。负责人核对差异和验证结果后合并。交接时同步调整名单，核验生效范围。
4. 在 **Settings → General → Pull Requests** 启用 **Automatically delete head branches**。合并后更新本地 `main`，确认版本分支的所有提交已合入，再运行 `git branch -d 1.0.1` 清理本地分支。
5. 添加开发分支命名规则，覆盖除默认分支及受信依赖机器人分支外的所有分支。选择 **Restrict branch names**，要求匹配正则表达式 `^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$`。版本 PR 只接受数字分支。

使用模板新建仓库后需单独配置保护规则。详见 [GitHub 规则说明](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets)与[规则集配置](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository)。
