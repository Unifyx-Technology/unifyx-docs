# JavaScript 编码规范

适用于浏览器、服务端和工具脚本中的 JavaScript。原 [Google JavaScript Style Guide](https://google.github.io/styleguide/jsguide.html) 已停止更新。新增代码同时参考 [Google TS/JS Style Guide](https://google.github.io/styleguide/tsguide.html) 的通用规则，语言选择按项目技术设计执行。

## 强制项

- 使用 UTF-8、2 个空格缩进，每行一条语句，显式写分号。每行最多 80 列，完整模块路径、长 URL 与需原样复制的命令等可例外。控制流使用花括号。
- 普通字符串使用单引号，含单引号时可用双引号，插值使用模板字面量。多行数组和对象的末项与闭合符号分行时保留尾逗号。
- 类使用 `UpperCamelCase`，函数、参数与局部变量使用 `lowerCamelCase`。优先使用 `const`，需要重新赋值时使用 `let`，每次声明一个变量。
- 新的 ES 模块使用具名导出。保留既有模块的导出契约，禁止隐式全局变量和改写内置对象原型。
- 使用严格相等比较，跨类型转换须明确。失败时抛出 `Error` 或其子类，异步调用须等待、返回或显式处理拒绝。

## 示例

按数字索引读取首选项，拒绝会隐式转换为数字的字符串及越界值。

```js
/** 返回指定位置的选项，索引从零开始。 */
export function optionAt(options, index) {
  if (!Number.isInteger(index) || index < 0 || index >= options.length) {
    throw new RangeError('无效的选项索引');
  }
  return options[index];
}
```

## 项目验证

- 按锁文件安装依赖，执行仓库的格式、静态检查、构建和测试命令。用目标运行时加载发布入口，验证实际导出。
- 示例中索引 0 命中第一项，字符串 `'0'` 和空数组上的索引 0 均抛出 `RangeError`。

## 推荐项

公开函数用 JSDoc 说明参数约束、返回值和异常。多分支异步逻辑优先用 `async` 与 `await`，将错误处理限制在能采取恢复措施的调用范围内。
