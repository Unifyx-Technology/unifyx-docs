# Dart 编码规范

适用于 Dart 应用、库及 Flutter 项目中的 Dart 源码，依据 [Effective Dart](https://dart.dev/effective-dart) 的风格、文档、使用和设计指南。

## 强制项

- 包、目录、源文件和导入前缀使用 `lowercase_with_underscores`，类型与命名扩展使用 `UpperCamelCase`，变量、参数和函数使用 `lowerCamelCase`。
- 按仓库锁定的 SDK 运行 `dart format`。控制流语句使用花括号。导入按 `dart:`、`package:`、相对路径分组，组内按字母排序，导出单独成组。
- 只依赖其他包的公开入口，不导入其他包的 `lib/src/`，不使用跨越 `lib/` 边界的相对路径。
- 公共接口声明参数和返回类型。用可空类型表达缺失，先判空再访问。需要等待完成的异步操作应返回或等待对应的 `Future`，失败须能传递给调用方。

## 示例

`display_name.dart` 的公开函数同时处理缺失值和仅含空白的名称。

```dart
/// 返回去除首尾空白的名称，空名称显示为访客。
String displayName(String? name) {
  final trimmed = name?.trim();
  if (trimmed == null || trimmed.isEmpty) {
    return '访客';
  }
  return trimmed;
}
```

## 项目验证

- 在包目录运行 `dart format -o none --set-exit-if-changed .`、`dart analyze` 和 `dart test`，按交付目标构建。Flutter 工程使用对应的分析、测试与构建命令。
- 示例对 `null` 和空白字符串返回“访客”，对带首尾空格的有效名称返回去除空格后的文本。

## 推荐项

常量优先用 `lowerCamelCase`。用 `///` 给公共 API 写文档，首句说明调用结果。长表达式优先拆解到 80 字符以内，保留不可拆分的路径和多行文本。
