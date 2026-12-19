# Go 编码规范

适用于 Go 模块中的库、服务和命令行工具。以 [Google Go Style Guide](https://google.github.io/styleguide/go/guide) 为主，具体取舍查阅 [Style Decisions](https://google.github.io/styleguide/go/decisions)。在 `go.mod` 声明版本，依赖更新同步提交相应的 `go.sum` 变更。

## 强制项

- 格式以 `gofmt` 输出为准。保留 Tab 缩进，控制语句左花括号同行。行宽无固定上限，难读的长表达式优先拆成有名称的中间结果。
- 导入依次按标准库、项目及第三方包、生成的 Protobuf 包、副作用导入分组，组间空一行。仅在主程序和确有需要的测试中使用副作用导入。
- 包名简短、小写。标识符用 `MixedCaps` 或 `mixedCaps`，缩写保持一致，如 `userID`。公共包和导出声明写文档注释，说明调用条件与返回语义。
- 处理或传递 `error`，有意忽略时说明理由。需要调用方识别底层错误时，保留可由 `errors.Is` 或 `errors.As` 检查的错误链。
- 依赖请求生命周期的调用沿途传递上下文，显式参数 `ctx context.Context` 放首位。创建可取消上下文后安排取消调用，明确每个 goroutine 的退出条件和等待方。

## 示例

调用方可以区分格式错误和数值超出范围，错误消息补充了字段含义。

```go
import (
	"fmt"
	"strconv"
)

func parsePort(raw string) (uint16, error) {
	port, err := strconv.ParseUint(raw, 10, 16)
	if err != nil {
		return 0, fmt.Errorf("parse port: %w", err)
	}
	return uint16(port), nil
}
```

## 项目验证

- 各模块运行 `gofmt -l .`，命令失败或列出文件都应阻断合入。复核导入分组，按项目构建标签执行 `go build ./...`、`go test ./...`。
- 对示例验证 `65535` 正常，`65536` 和空字符串分别匹配 `strconv.ErrRange` 与 `strconv.ErrSyntax`。

## 推荐项

参考 [Best Practices](https://google.github.io/styleguide/go/best-practices) 组织表驱动测试。涉及并发时在支持的平台增加 `go test -race ./...`。
