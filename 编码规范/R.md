# R 编码规范

适用于 R 包、分析脚本和可复现报告。依据 [Google’s R Style Guide](https://google.github.io/styleguide/Rguide.html) 整理。Google 在 Hadley Wickham 的 [tidyverse 指南](https://style.tidyverse.org/syntax.html)基础上调整了函数命名、返回值等规则，原文标注 [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/)。

## 强制项

- 函数用大驼峰，私有函数以点开头，如 `.ReadBatch`。普通变量用 `snake_case`。保留 S3 方法所需的点号。块内缩进 2 个空格，行宽以 80 字符为目标。
- 赋值用 `<-`，函数实参命名用 `=`。管道结果也从左侧命名，不使用向右赋值。函数用 `return()` 明确返回结果。
- 不使用 `attach()`。第三方函数用 `包名::函数名` 指明来源。需导入的中缀运算符等按需声明，避免批量引入无关名称。
- R 包提供 `包名-package.R` 包级文档。数据处理函数写清输入类型、缺失值处理和输出形状。

## 示例

```r
MedianDelay <- function(delay_ms) {
  if (all(is.na(delay_ms))) {
    return(NA_real_)
  }
  return(stats::median(delay_ms, na.rm = TRUE))
}
```

无有效测量值时返回数值型缺失值，避免将空样本解释为零延迟。

## 项目验证

- 包项目执行 `R CMD build .`，对生成的源码包运行 `R CMD check`。脚本项目可用 `Rscript --vanilla tests/check.R` 在独立会话中加载依赖和运行断言。
- 示例中 `c(2, NA, 4)` 应得到 `3`，空向量和全缺失向量应得到 `NA_real_`。涉及抽样时验证固定种子下结果可复现。

## 推荐项

- 用数据快照或合成样本复核统计口径。升级 R 或依赖包时保留 `sessionInfo()` 和关键结果对比。
