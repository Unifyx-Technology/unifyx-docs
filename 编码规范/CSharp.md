# C# 编码规范

适用于采用 Google 风格的 C# 组件。依据 [Google C# Style Guide](https://google.github.io/styleguide/csharpguide.html) 整理。项目用 `.editorconfig` 明确缩进、换行和命名约定。

## 强制项

- 每级缩进 2 个空格，常规续行加 4 个空格，行宽上限 100 列。左花括号同行，控制语句保留花括号，每行一条语句。
- 命名空间、类型、方法、公开字段和公开属性用 `PascalCase`，接口用 `I` 前缀。局部变量和参数用 `camelCase`，非公开字段和属性用 `_camelCase`。`static`、`readonly` 等修饰符不改变命名。
- 文件名用 `PascalCase`，优先与主要类型同名。`using` 指令置于命名空间之前，`System` 系列在前，其余按字母排序。
- 集合入参只暴露实现需要的能力。使用 `IEnumerable<T>` 时最多遍历一次。需要计数或索引时，选择对应的只读接口并说明空集合行为。

## 示例

调用方可以传入只生成一次的序列，遇到首个无效数量就返回。

```csharp
using System.Collections.Generic;

public static class QuantityRules {
  public static bool HasInvalidQuantity(IEnumerable<int> quantities) {
    foreach (int quantity in quantities) {
      if (quantity <= 0) {
        return true;
      }
    }
    return false;
  }
}
```

## 项目验证

- .NET SDK 项目依次运行 `dotnet format --verify-no-changes`、`dotnet build` 和 `dotnet test`，指定实际解决方案或项目。复核格式工具未覆盖的命名与行宽。
- 用空序列、含零的序列和重复枚举即抛错的迭代器验证返回值与遍历次数。

## 推荐项

接口实现集中排列。简单只读属性可用表达式体，复杂条件拆成有名称的局部变量。
