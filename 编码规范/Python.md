# Python 编码规范

适用于使用 Python 开发或交付的项目。项目应在仓库中记录支持的 Python 版本，固定 CI 使用的解释器和检查工具版本，并依照仓库记录安装依赖。优先复用仓库已有配置与命令。

## 强制项

### 格式

- 代码块每层缩进 4 个空格，禁止用 Tab 缩进。表达式在圆括号、方括号或花括号内续行，按起始元素对齐或悬挂缩进 4 个空格。闭合括号独占一行时，与开括号所在行的缩进对齐。 [Google Python 缩进](https://google.github.io/styleguide/pyguide.html#s3.4-indentation)
- 源码按 80 字符排版，文档字符串的摘要行须在 80 字符以内。长导入、注释中的长 URL、路径和选项、无空白且难以拆分的模块级字符串常量及检查工具的抑制注释可保留长行。其他行若格式化后仍难以合理拆分，也可保留。 [Google Python 行长](https://google.github.io/styleguide/pyguide.html#s3.2-line-length)
- 顶层函数或类的定义之间留两个空行，类内方法之间以及类文档字符串与首个方法之间留一个空行。清除行尾空白。单行函数调用的括号内侧不留空格，逗号前不留空格，逗号后同一行仍有元素时留一个空格。 [Google Python 空行](https://google.github.io/styleguide/pyguide.html#blank-lines) · [Google Python 空格](https://google.github.io/styleguide/pyguide.html#whitespace)
- 文件顶部的导入按 `__future__`、标准库、第三方库、仓库内模块分组。常规 `import` 每行导入一个模块，例如将 `import os, sys` 拆成两行。 [Google Python 导入格式](https://google.github.io/styleguide/pyguide.html#s3.13-imports-formatting)

### 实现与验证

- 新增或修改的代码须通过仓库配置的格式化和静态检查。项目未另行约定时，命名遵循 PEP 8，模块、函数和变量用 `snake_case`，类用 `CapWords`，常量用 `UPPER_CASE`。
- 捕获异常时须指定可处理的异常类型，不得静默丢弃异常。转换异常时须保留原始原因，例如使用 `raise ... from exc`。
- 不得将密钥、令牌、真实客户数据写入源码、提交或测试样例。网络请求须设置有限的超时时间。可关闭的文件、连接等资源须明确其释放方式。
- 改变对外行为或修复缺陷时，须对受影响路径补充或更新自动化用例。用例须验证结果、状态变化或预期异常，并使用项目约定的隔离数据与环境。

## GitHub Actions 门禁

正式发起 PR 前，分支最新提交的以下三类检查须全部通过。PR 合并前，同三类检查须对最新待合并内容再次通过。项目须记录实际命令和覆盖范围。下表命令为参考。

| 检查类别 | 通过条件 | 参考命令 |
| --- | --- | --- |
| 代码规范 | 项目配置的格式和静态规则全部通过 | `ruff format --check .` 与 `ruff check .` |
| 构建或语法校验 | 交付包、镜像等产物须完成仓库定义的构建。直接交付源码时须完成语法校验 | 仓库的构建命令，或 `python -m compileall -q src`，其中 `src` 替换为实际源码目录 |
| 自动化用例 | 发现并执行项目约定的测试用例，结果全部通过 | `python -m unittest discover`，或仓库已有的测试命令 |

采用 Ruff 的项目可参考下列 `pyproject.toml` 配置。`line-length` 是格式化目标。需要 CI 拦截超长行时显式启用 `E501`，并按规范校准其豁免和检查范围。格式化检查通过后，评审者仍需核对文档字符串摘要等未被工具覆盖的规则。 [Ruff 配置](https://docs.astral.sh/ruff/settings/) · [Ruff `E501`](https://docs.astral.sh/ruff/rules/line-too-long/)

```toml
[tool.ruff]
line-length = 80
indent-width = 4

[tool.ruff.format]
indent-style = "space"
```

## 推荐项

- 若项目需要稳定的跨模块契约，优先为公共接口补充类型注解，再按项目约定逐步引入类型检查。
- 若有第三方服务或数据库依赖，保留可独立运行的单元测试，并为高风险接口补充集成测试。

## 参考资料

- [PEP 8](https://peps.python.org/pep-0008/)
- [Python `compileall`](https://docs.python.org/3/library/compileall.html) · [Python `unittest` 测试发现](https://docs.python.org/3/library/unittest.html#test-discovery)
- [Ruff 静态检查](https://docs.astral.sh/ruff/linter/) · [Ruff 格式化](https://docs.astral.sh/ruff/formatter/)
