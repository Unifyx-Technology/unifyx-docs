# Tcl/Tk 编码规范

适用于 Tcl 脚本、扩展和 Tk 界面。[Google 风格目录](https://google.github.io/styleguide/) 引用的 [Dodekalogue](https://wiki.tcl-lang.org/page/Dodekalogue) 说明 Tcl 的解析与替换规则。下列命名和排版为 Unifyx 项目约定。

## 强制项

- 每级缩进 4 个空格。模块使用命名空间，过程和变量用小驼峰。跨命名空间的回调使用完整过程名。
- 用花括号包裹过程体、条件和 [expr 表达式](https://www.tcl-lang.org/man/tcl8.6/TclCmd/expr.htm)，让表达式求值器按需执行分支。字符串比较用 `eq` 或 `ne`。
- 用 [list](https://www.tcl-lang.org/man/tcl8.6/TclCmd/list.htm) 构造命令及参数，按需用 `{*}` 展开列表。禁止把外部输入直接拼入待求值的脚本。
- [Tk 按钮](https://www.tcl-lang.org/man/tcl8.6/TkCmd/button.htm)的 `-command` 回调显式绑定所需参数。可独立测试的业务处理放在界面代码之外。

## 示例

```tcl
namespace eval ::report {
    proc labelFor {name} {
        return "Report: $name"
    }
}

set name {Q1 [draft]}
set callback [list ::report::labelFor $name]
set label [{*}$callback]
```

名称中的方括号是普通数据。回调收到一个完整参数，返回 `Report: Q1 [draft]`。

## 项目验证

- 使用声明的 Tcl 版本运行 `tclsh tests/all.tcl` 或仓库测试入口，确保失败用例使进程返回非零。Tk 测试在支持图形会话的环境运行。
- 验证空字符串、空格和方括号均保留原值。界面测试通过按钮的 `invoke` 方法检查回调仅执行一次。

## 推荐项

- 将 Tcl 与 Tk 版本分别记入测试环境说明。涉及多语言界面时，覆盖 Unicode 标签和键盘操作。
