# Shell 编码规范

适用于小型命令行工具和脚本封装。依据 [Google Shell Style Guide](https://google.github.io/styleguide/shellguide.html) 整理。

## 强制项

- 新增可执行脚本默认使用 Bash，首行写 `#!/bin/bash`，文件头说明用途。平台要求 POSIX sh 时明确解释器并按目标环境测试。库文件和非简单函数写明参数、输出与退出状态。
- 每级缩进 2 个空格，行宽 80 字符。函数和普通变量用 `snake_case`，常量与导出变量用 `UPPER_CASE`。函数内显式使用 `local`，命令替换与声明分开，保留失败状态。
- 用双引号保护参数展开，原样传递参数列表用 `"$@"`，多项参数用数组。用 `$(...)` 执行命令替换，避免拼接字符串交给 `eval`。
- 结果写入标准输出，错误写入标准错误。检查关键命令和管道状态，失败返回非零值。含辅助函数的可执行脚本将 `main` 放在函数区末尾，由文件末行调用。

## 示例

```bash
#!/bin/bash
# Print a single nonempty report name.
main() {
  if [[ "$#" -ne 1 || -z "${1:-}" ]]; then
    printf '%s\n' 'Expected one report name' >&2
    return 2
  fi
  printf '%s\n' "$1"
}

main "$@"
```

固定格式串使名称中的百分号保持原样，参数中的空格也不会拆分成多个单词。

## 项目验证

- 对 Bash 脚本运行 `bash -n report.sh` 和 `shellcheck report.sh`，用项目声明的解释器运行集成用例。POSIX 脚本改用目标 shell 与对应检查模式。
- 示例传入 `'Q1 50%'` 时只输出原文和换行。无参数、空参数或多个参数时，检查标准输出为空、标准错误有提示且退出状态为 2。

## 推荐项

- 超过约 100 行、控制流复杂或大量处理结构化数据时，评估改用项目已有的通用编程语言。
