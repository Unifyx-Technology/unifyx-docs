# Kotlin 编码规范

适用于 Android 项目的 Kotlin 源码，依据 [Google Android Kotlin Style Guide](https://developer.android.com/kotlin/style-guide) 整理。其他 Kotlin 项目在技术设计中明确适用范围和工具配置。

## 强制项

- 单一顶层类使用同名 `.kt` 文件，多个相关声明按职责命名。包名全小写，不加下划线。所有导入合并为一组，按 ASCII 排序，禁止通配符。
- 每级缩进 4 个空格，每行一条语句，省略行末分号。行宽上限 100 列，包声明、导入和无法合理拆分的内容可例外。长函数签名每个参数独占一行，右括号与返回类型另起一行。
- 类和接口用 `PascalCase`，普通函数、参数和实例属性用 `camelCase`。返回 `Unit` 的 `@Composable` 函数以 `PascalCase` 名词或名词短语命名。
- 仅顶层或 `object` 中无自定义 getter、内容深度不可变且无可观察副作用的常量用 `UPPER_SNAKE_CASE`。标量常量用 `const val`，实例上的只读属性仍按普通属性命名。
- 仅当整个 `if/else` 表达式在一行内时才可省略花括号。

## 示例

最小页码为编译期常量。缺失页码与超出下界的页码都回到第一页。

```kotlin
private const val FIRST_PAGE = 1

fun normalizePage(requestedPage: Int?): Int {
    val page = requestedPage ?: FIRST_PAGE
    return page.coerceAtLeast(FIRST_PAGE)
}
```

## 项目验证

- 使用项目配置的 Kotlin 格式检查。Android 项目按实际构建变体执行检查、打包与单元测试，例如 `./gradlew lintDebug assembleDebug testDebugUnitTest`。
- 示例分别输入 `null`、`0` 和 `2`，预期返回 `1`、`1` 和 `2`。涉及设备行为时另跑对应的仪器测试。

## 推荐项

单表达式函数可使用表达式体。公开 API 用 KDoc 说明可空参数的语义和默认行为。
