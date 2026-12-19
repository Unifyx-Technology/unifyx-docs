# Haskell 编码规范

适用于 Haskell 库、命令行工具和服务。依据 [Google Haskell Style Guide](https://google.github.io/styleguide/haskellguide.html) 整理。

## 强制项

- 每级缩进 4 个空格，行宽 80 列。类型和构造器使用大驼峰，函数和变量使用小驼峰。下划线保留给未使用的参数、测试及属性等明确场景。
- 模块显式列出导出项。由 Template Haskell 批量生成导出项时可例外。外部模块按需导入或使用限定名，组内按模块全名排序。
- 顶层函数写出类型签名。用 Haddock 说明模块及导出接口的语义，尤其是空值与失败条件。
- 对输入做穷尽匹配。仅在相邻逻辑已保证安全时使用 `head`、`!!` 或 `fromJust`。用 `Maybe` 表示缺失，用 `Either` 携带具体失败原因。

## 示例

```haskell
-- | Return the first pending item, if any.
firstPending :: [a] -> Maybe a
firstPending [] = Nothing
firstPending (item : _) = Just item
```

空队列是正常状态，调用者可直接匹配返回值。

## 项目验证

- 用项目指定的 GHC 版本编译，在 CI 对自有代码启用 `-Wall -Werror`。Cabal 项目可运行 `cabal build all` 和 `cabal test all`。
- 验证空列表返回 `Nothing`，多项列表返回首项。为此类查询增加一个无需遍历尾部即可产生结果的用例。

## 推荐项

- 外部和内部导入分组。可用 QuickCheck 验证对任意非空列表，查询结果只取决于首项。
