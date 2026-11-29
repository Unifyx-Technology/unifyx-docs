# Python 编码规范

适用于使用 Python 开发或交付的项目。项目应在仓库中记录支持的 Python 版本，固定 CI 使用的解释器和检查工具版本，并依照仓库记录安装依赖。优先复用仓库已有配置与命令。

## 强制项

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

## 推荐项

- 若项目需要稳定的跨模块契约，优先为公共接口补充类型注解，再按项目约定逐步引入类型检查。
- 若有第三方服务或数据库依赖，保留可独立运行的单元测试，并为高风险接口补充集成测试。

## 参考资料

- [PEP 8](https://peps.python.org/pep-0008/)
- [Python `compileall`](https://docs.python.org/3/library/compileall.html) · [Python `unittest` 测试发现](https://docs.python.org/3/library/unittest.html#test-discovery)
- [Ruff 静态检查](https://docs.astral.sh/ruff/linter/) · [Ruff 格式化](https://docs.astral.sh/ruff/formatter/)
