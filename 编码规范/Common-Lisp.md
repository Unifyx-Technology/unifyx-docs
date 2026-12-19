# Common Lisp 编码规范

适用于 Common Lisp 系统、库和扩展。依据 [Google Common Lisp Style Guide](https://google.github.io/styleguide/lispguide.html) 整理。

## 强制项

- 源码符号采用小写连字符形式。单词谓词以 `p` 结束，多词谓词以 `-p` 结束。全局常量用 `+limit+`，特殊变量用 `*limit*`。
- 每行最多 100 字符，使用空格。绑定列表换行时缩进 4 格或对齐首项，主体缩进 2 格或对齐首个表达式。闭括号随末项收尾。
- 用包区分命名空间。生产代码只调用其他包导出的符号。为顶层定义提供文档字符串，说明参数、返回值及副作用。
- 能用函数表达的逻辑优先写成函数。宏中需要临时绑定时用 `gensym` 避免捕获外部变量，处理值参数时避免重复求值。

## 示例

```lisp
(defun valid-quantity-p (quantity)
  "Return true if QUANTITY is a positive integer."
  (and (integerp quantity)
       (plusp quantity)))
```

先检查类型，再判断正负。调用者可以向这个谓词传入任意对象。

## 项目验证

- 使用项目支持的 Lisp 实现编译、加载系统和运行测试。采用 ASDF 时，分别调用 `(asdf:load-system :orders)` 与 `(asdf:test-system :orders)`，将示例系统名替换为实际名称并核实测试已执行。
- 示例中 `1` 应通过，`0`、`1/2` 和 `nil` 应返回假。修改宏时，增加带计数副作用的参数用例，核对求值次数。

## 推荐项

- 按包组织文件，优先隔离 I/O 与可独立测试的计算逻辑。用 `macroexpand-1` 复核新增宏的展开结果。
