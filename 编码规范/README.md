# 编码规范

按变更的文件和运行环境选读。本目录覆盖 [Google Style Guides](https://google.github.io/styleguide/) 索引中的 24 项，包含语言、框架、脚本和数据格式。每篇给出 Unifyx 采用的规则、原创示例、验证方法和建议。项目无需引入未使用的技术栈。

| 范围 | 指南 |
| --- | --- |
| 服务与应用 | [Go](Go.md) · [Java](Java.md) · [C#](CSharp.md) · [Python](Python.md) |
| 系统与硬件 | [C++](C++.md) · [Rust](Rust.md) · [Verilog](Verilog.md) |
| Web | [HTML/CSS](HTML-CSS.md) · [JavaScript](JavaScript.md) · [TypeScript](TypeScript.md) · [Angular](Angular.md) |
| 移动与跨端 | [Kotlin](Kotlin.md) · [Swift](Swift.md) · [Objective-C](Objective-C.md) · [Dart](Dart.md) |
| 数据分析与函数式编程 | [R](R.md) · [Haskell](Haskell.md) · [Common Lisp](Common-Lisp.md) |
| 自动化与工具 | [Shell](Shell.md) · [Tcl/Tk](Tcl-Tk.md) · [Vim script](Vim-script.md) |
| 文档与数据交换 | [Markdown](Markdown.md) · [JSON](JSON.md) · [XML](XML.md) |

## 选用规则

1. 先确认项目固定的规范版本、组件配置和外部契约。混合变更按职责组合阅读。例如修改 Angular 下单页面及 API，分别核对 Angular 组件、TypeScript 类型、HTML/CSS 可访问性和 JSON 字段兼容性。
2. **强制项**纳入静态检查或人工评审。**推荐项**结合项目采用。示例只说明局部决策。不同指南之间，框架决定组件组织，语言决定代码风格，数据契约决定线上字段与语义。
3. 升级时对比既有格式化器、生成文件和公开接口。冲突须在项目设计或 PR 记录适用路径、原因、验证方式及负责人结论。禁止随功能变更批量重排无关文件或静默修改外部契约。未收录的技术按项目确认的官方指南执行。

## 项目验证

项目记录工具链版本、锁定的依赖和实际命令。版本分支发起 PR 前及合并前均须通过[三项检查](<../文档模板/GitHub Actions 接入说明.md>)。

| 检查 | 通过条件 |
| --- | --- |
| lint | 校验格式和适用的静态规则。仅列出差异的工具需由脚本将差异转为失败。人工规则在 PR 给出路径与结论 |
| build | 按目标平台编译、打包或验证产物。文档和数据格式可用渲染、解析及契约校验 |
| test | 实际发现并执行用例，覆盖有效输入、失败边界和受影响调用方。修复缺陷时保留复现和回归结果 |

## 来源与许可

各篇依据 [Google 及其贡献者的风格指南](https://github.com/google/styleguide)和索引所链接的外部资料，按公司场景选编、重组并补充验证要求。采用范围以本库发布版本为准。上游更新由维护者复核后通过 PR 引入。

Google Style Guides 站内文档采用 [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/)，其代码示例采用 [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0)。相关改编内容保留来源与署名。单篇另列的来源及外部维护的指南按各自页面所列许可使用。本库原创内容按 [Apache-2.0](../LICENSE) 发布。
