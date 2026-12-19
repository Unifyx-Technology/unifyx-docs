# Java 编码规范

适用于 Java 库、服务和应用。依据 [Google Java Style Guide](https://google.github.io/styleguide/javaguide.html) 整理。构建与测试使用项目声明的 JDK 和目标字节码版本。

## 强制项

- 源文件用 UTF-8，每个顶层类型单独成文件，文件名与类型名大小写一致。静态导入在前，普通导入在后，两组间空一行，组内按导入名的 ASCII 顺序排列。禁用通配符和整模块导入。
- 每级缩进 2 个空格，续行至少加 4 个空格。行宽上限 100 列，包声明、导入和无法合理拆分的内容按原文例外处理。条件和循环体始终用花括号，左花括号与语句同行。
- 类型用 `UpperCamelCase`，方法、普通字段、参数和局部变量用 `lowerCamelCase`。仅将深度不可变且无可观察副作用的 `static final` 字段视为常量，使用 `UPPER_SNAKE_CASE`。
- 同名重载连续排列。覆盖父类或实现接口方法时标注 `@Override`，父方法已弃用时可省略。捕获异常后处理或传递，确需忽略时在捕获块说明依据。

## 示例

容量上限是常量，容量判断封装为方法。限制值本身仍在允许范围内。

```java
final class BatchPolicy {
  private static final int MAX_ROWS = 500;

  boolean accepts(int rowCount) {
    return rowCount > 0 && rowCount <= MAX_ROWS;
  }
}
```

## 项目验证

- 使用项目固定的格式检查器。在 Maven 项目运行 `./mvnw verify`，Gradle 项目可运行 `./gradlew build`。核对受影响模块的测试报告和目标 JDK 兼容性。
- 示例覆盖空批次、恰好 500 行和超出一行的输入。若异常被转换为业务错误，另测错误类型与原因。

## 推荐项

使用 [google-java-format](https://github.com/google/google-java-format) 统一编辑器与 CI 的排版结果。公开接口用 Javadoc 记录调用约束和异常条件。
