# Swift 编码规范

适用于 Swift 包与应用。依据 [Google Swift Style Guide](https://google.github.io/swift/) 和 [Swift API Design Guidelines](https://www.swift.org/documentation/api-design-guidelines/) 整理。

## 强制项

- 每级缩进 2 个空格，行宽上限 100 列，不用分号分隔或结束语句。导入及不可拆分的文本按原文例外处理。`case` 与所属 `switch` 对齐，分支内再缩进一级。
- 显式导入直接使用的模块。普通模块、单独声明、测试专用 `@testable` 导入依次分组，组内按字典序排列，组间空一行。
- 类型和协议用 `UpperCamelCase`，函数、属性、枚举成员和全局常量用 `lowerCamelCase`。参数标签应使调用处含义明确。同一作用域中的重载连续排列。
- 用访问修饰符表达可见性。对可能缺失或类型不符的外部数据显式处理失败。生产代码使用强制解包或强制转换时，若上下文无法直接证明安全，须注释说明成立条件。

## 示例

用 `guard` 处理缺失和越界两种输入，调用方用可选值判断是否接受请求。

```swift
func pageSize(from requestedSize: Int?) -> Int? {
  guard let size = requestedSize, (1...100).contains(size) else {
    return nil
  }
  return size
}
```

## 项目验证

- 按项目格式配置检查源码。Swift Package Manager 项目执行 `swift build` 和 `swift test`，Xcode 应用按支持的 scheme 和目标设备构建测试。
- 示例覆盖 `nil`、`0`、`1`、`100` 和 `101`，仅区间内的两个端点保留原值。

## 推荐项

用扩展按协议或职责组织大型类型。为公开函数记录参数、返回值和抛错条件，重点说明缺失值与空值的区别。
