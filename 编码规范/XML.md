# XML 编码规范

适用于机器读取的 XML 数据交换格式，依据 [Google XML Document Format Style Guide](https://google.github.io/styleguide/xmlguide.html) 整理。扩展既有协议时沿用原协议规则，富文本中的混合内容按对应标记语言处理。

## 强制项

- 新格式的元素使用稳定的命名空间。按命名空间 URI 和局部名识别元素，兼容扩展保持 URI 不变。
- 元素名、属性名和枚举值采用 ASCII 字母与数字组成的 `lowerCamelCase`，缩写按普通单词处理。新文档采用 UTF-8，手写子元素缩进 2 个空格。
- 一个元素可为空、承载文本或包含子元素，不混排有意义的文本与子元素。换行有意义的值放在元素内容中，禁止用注释承载数据。
- 用标准解析器读取，结果不得依赖属性顺序、引号形式和空元素写法。布尔值使用 `true`、`false`，内嵌二进制数据使用 Base64。

## 示例

同类测量值直接重复出现。每个读数携带单位，接收方通过默认命名空间识别这些元素。

```xml
<sample xmlns="https://example.org/measurements/2026">
  <length value="12" unit="mm"/>
  <length value="15" unit="mm"/>
</sample>
```

## 项目验证

- 使用标准解析器和本地模式文件校验文档。采用 XSD 的项目可运行 `xmllint --nonet --noout --schema sample.xsd sample.xml`，再执行读写往返测试。
- 对调 `unit` 与 `value` 的顺序，或将空标签改写成成对标签，读数应保持一致。将命名空间改成未知 URI 后，应拒绝将该元素解释为已知读数。

## 推荐项

- 优先复用现有格式。新协议可用 RELAX NG 定义结构，补充跨字段约束和空白处理规则。预计扩展的状态优先采用枚举。
