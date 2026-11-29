# Go 编码规范

适用于使用 Go 开发或交付的项目。项目应在 `go.mod` 声明 Go 版本，并固定 CI 使用的工具链和外部检查工具版本。依赖变更须提交相应的 `go.mod` 和 `go.sum` 变动。优先复用仓库已有配置与命令。

## 强制项

### 格式

- 新增或修改的 Go 源码须符合 `gofmt` 的默认输出。由 `gofmt` 使用 Tab 缩进并处理列对齐。控制块的左大括号放在控制语句末行，例如 `if err != nil {`。 [Google Go 格式](https://google.github.io/styleguide/go/guide#formatting) · [Effective Go 格式](https://go.dev/doc/effective_go#formatting) · [Effective Go 控制块](https://go.dev/doc/effective_go#semicolons)
- 常规导入块按标准库、其他依赖与本项目包、生成的 Protobuf 包、仅用于副作用的导入依次分组，组间留一个空行。分组由评审或仓库配置的专项检查核对。 [Google Go 导入分组](https://google.github.io/styleguide/go/decisions#import-grouping)
- 行长按可读性审查，不设固定字符上限。表达式难以阅读时优先简化表达式或拆出中间变量，保留不可合理拆分的 URL 等字符串。 [Google Go 行长](https://google.github.io/styleguide/go/guide#line-length)

### 实现与验证

- 新建业务包使用简短的小写名称。多词业务标识符使用 `MixedCaps` 或 `mixedCaps`，例如 `MaxAttempts` 和 `maxAttempts`。公共包以及新增的导出类型、函数和方法须通过注释说明用途，适用时写明调用约束。 [Google Go 命名](https://google.github.io/styleguide/go/guide#mixed-caps) · [Google Go 包名](https://google.github.io/styleguide/go/decisions#package-names)
- 调用返回的 `error` 须处理或向上传递。有意忽略错误时须说明原因。需要由调用者匹配错误时，保留错误链，便于用 `errors.Is` 或 `errors.As` 检查。
- 依赖请求生命周期的外部调用须传递 `context.Context`。创建可取消上下文时须安排取消函数，启动 goroutine 时须明确退出条件和负责等待或取消的一方。
- 改变对外行为或修复缺陷时，须对受影响路径补充或更新自动化用例。用例须验证结果、状态变化或预期错误，并使用项目约定的隔离数据与环境。

## GitHub Actions 门禁

正式发起 PR 前，分支最新提交的以下三类检查须全部通过。PR 合并前，同三类检查须对最新待合并内容再次通过。项目须记录实际命令和覆盖范围。下表命令为参考。

| 检查类别 | 通过条件 | 参考命令 |
| --- | --- | --- |
| 代码规范 | `gofmt` 检查通过，项目启用的静态规则全部通过 | `gofmt -l .`，命令失败或列出未格式化文件时 CI 须失败 |
| 构建 | 各交付目标按仓库配置编译或打包成功 | `go build ./...`，多模块项目按仓库脚本覆盖相关模块 |
| 自动化用例 | 发现并执行项目约定的测试用例，结果全部通过 | `go test ./...`，有特定构建标签时使用仓库配置 |

## 推荐项

- 多组输入共用同一验证逻辑时，可使用表驱动测试和 `t.Run` 分开报告子用例。
- 改动涉及共享状态或并发时，可在支持的 CI 环境增加 `go test -race ./...`。

## 参考资料

- [Effective Go](https://go.dev/doc/effective_go) · [`gofmt`](https://pkg.go.dev/cmd/gofmt)
- [`go.mod` 参考](https://go.dev/doc/modules/gomod-ref) · [`go` 命令参考](https://pkg.go.dev/cmd/go) · [`testing` 包](https://pkg.go.dev/testing)
