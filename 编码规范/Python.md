# Python 编码规范

适用于 Python 模块、服务、脚本和交付包。依据 [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html) 整理。

## 强制项

- 每级缩进 4 个空格，括号内续行对齐首项或悬挂缩进 4 格。行宽目标为 80 字符，长导入、URL 等难以合理拆分时可例外。文档字符串摘要不得超过 80 字符。
- 顶层定义间空两行，方法间、类文档字符串与首个方法间空一行。模块顶部依次分组导入 `__future__`、标准库、第三方库和仓库内模块。常规 `import` 每行一个模块。
- 模块、函数和变量用 `snake_case`，类用 `CapWords`，常量用 `UPPER_CASE`。公共接口说明返回值、异常与副作用。避免共享可变的默认参数。
- 捕获能处理的具体异常。转换异常时用 `raise ... from exc` 保留原因。用 `with` 或等效机制释放文件与连接。
- Unifyx 项目须记录支持的 Python 版本，固定 CI 解释器、依赖与检查工具版本。网络调用设有限超时，源码和测试样例不得包含凭据或真实客户数据。

## 示例

```python
def parse_count(raw: str) -> int:
    """Returns the count or raises ValueError for invalid or negative input."""
    try:
        count = int(raw)
    except ValueError as exc:
        raise ValueError("Expected an integer") from exc
    if count < 0:
        raise ValueError("Count cannot be negative")
    return count
```

格式错误保留转换原因，负数单独报告范围错误。底层异常可能包含原始输入，向外部返回错误时只给出经审核的提示。

## 项目验证

- 使用仓库约定的静态与格式检查。采用 Ruff 时可运行 `ruff check .` 和 `ruff format --check .`。交付包或镜像时执行实际构建，交付源码时可用 `python -m compileall -q src` 检查对应目录。
- 用 `python -m unittest discover` 或项目测试入口执行用例。示例应覆盖零值、负数和非整数字符串，最后一种还要核对异常链。

## 推荐项

- 为公共接口补充类型注解，按项目约定运行类型检查。隔离外部依赖，为服务边界补充集成用例。
- Ruff 的 `line-length = 80` 控制格式化目标。启用 [E501](https://docs.astral.sh/ruff/rules/line-too-long/) 前核对例外范围，另行审查文档字符串摘要。
