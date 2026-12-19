# Vim script 编码规范

适用于传统 Vim 脚本和插件。依据 [Google Vimscript Style Guide](https://google.github.io/styleguide/vimscriptguide.html) 整理。Vim9 script 项目应另行说明方言差异。

## 强制项

- 每级缩进 2 个空格，续行缩进 4 格，行宽 80 列。函数和命令名用大驼峰，变量与自动命令组用小写下划线。变量标明作用域，如 `s:`、`a:`、`l:`、`b:`。
- `plugin/` 注册命令，`autoload/` 存放按需加载的函数。函数用 `function!` 和 `abort` 定义。用户命令注册时不用 `!` 强制覆盖同名命令。
- 自动命令放入插件专属的 `augroup`，重新定义前仅在该组内执行 `autocmd!`。局部设置用 `setlocal` 或 `&l:`。
- 普通字符串优先单引号。显式选择大小写比较方式，正则表达式显式指定匹配模式，避免受用户的 `ignorecase`、`magic` 选项影响。

## 示例

在 `autoload/report.vim` 定义文件类型判断函数。

```vim
function! report#IsCsv(file_name) abort
  return a:file_name =~? '\m\c\.csv$'
endfunction
```

该函数明确忽略大小写，只匹配以 `.csv` 结尾的名称。

## 项目验证

- 可用 `vim -Nu NONE -i NONE -n -es -S tests/run.vim` 隔离用户配置。测试脚本将项目加入 `runtimepath`，检查 `v:errors`，有断言失败时用 `cquit` 返回非零。
- 分别开启和关闭 `ignorecase` 与 `magic`，确认 `Q1.CSV` 均匹配，`Q1.csv.bak` 均不匹配。重复加载自动命令时，每个事件只执行一次逻辑。

## 推荐项

- 库函数优先返回可断言的值，将窗口操作和消息展示留在命令入口。跨编辑器插件按声明的兼容范围分别运行测试。
