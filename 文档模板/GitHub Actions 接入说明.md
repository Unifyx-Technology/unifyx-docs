# GitHub Actions 接入说明

本模板以采用 Node.js 24、pnpm 和 PostGIS 的 TypeScript 后端为例。接入时，将下方 YAML 放入目标仓库的 `.github/workflows/ci.yml`。如已有同用途的 `CI` 工作流，在原文件中更新触发条件和作业。

## 触发与检查

| 事件 | 检查对象 | 检查名 |
| --- | --- | --- |
| 分支 `push` | 推送后分支的最新提交。覆盖 `master` 和其他分支，标签推送不触发。 | `Push / lint`、`Push / build`、`Push / test` |
| `pull_request` | PR 打开、重新打开或源分支更新时，检查 GitHub 将源分支与目标分支合并后生成的测试提交 `refs/pull/<编号>/merge`。 | `PR / lint`、`PR / build`、`PR / test` |

原 CI 只在 `master` 推送和 PR 事件时运行，三类检查共用一个 `check` 作业。示例把推送范围扩到所有分支，保留原来的 PR 触发范围，并将 lint、build、test 拆成三个并行作业。向已开 PR 的源分支推送时，两组检查会分别运行。 [GitHub Actions 触发事件](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request)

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

三个公开基础库另设管理员评审例外。将禁止直推、必需检查和讨论解决置于无例外规则中。仅对独立批准规则配置仓库管理员的 PR 限定例外。业务项目沿用下列默认流程。基础库另在 lint 中核对命名，标签推送也会触发工作流。


1. 首次接入时，确认分支推送和 PR 分别产生三项检查。正式创建 PR 前，提交者核对分支最新提交的三项 `Push / …` 结果。配置必需检查前，等待对应 PR 的三项检查成功。GitHub 要求新增的必需检查在最近七天内至少有一次成功记录。 [必需检查排查说明](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks)
2. 套餐支持时，在目标仓库的 `Settings → Rules → Rulesets` 为默认分支启用规则。要求走 PR、默认至少一位有写权限的非作者批准，并将三个 `PR / …` 检查设为必需项，同时启用 `Require branches to be up to date before merging`。 `Push / …` 检查用于分支反馈。 [GitHub Ruleset 规则](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets)
3. GitHub Free 的组织仓库仅在公开仓库提供原生分支保护及分支 ruleset。私有组织仓库需要 GitHub Team 或 Enterprise。参考的私有试点在核对时默认分支处于未保护状态，查询生效规则时 GitHub 返回套餐功能不可用。该状态下可以运行 CI，合并仍依赖人工检查。 [分支保护的套餐范围](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches#who-can-use-this-feature)
