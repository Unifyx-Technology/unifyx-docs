# Rust 编码规范

适用于 Rust 库和可执行程序。依据 [Google Rust Style Guide](https://google.github.io/styleguide/rustguide.html) 整理，通用排版和命名参阅 [Rust Style Guide](https://doc.rust-lang.org/style-guide/) 与 [Rust API Guidelines](https://rust-lang.github.io/api-guidelines/naming.html)。

## 强制项

- 使用项目固定工具链的 rustfmt 排版，每级缩进 4 个空格，目标行宽 100 列。配置须与工具链兼容，局部跳过格式化须说明原因。
- 类型、trait 和枚举变体用 `UpperCamelCase`，模块、函数、方法和局部变量用 `snake_case`，常量和静态变量用 `SCREAMING_SNAKE_CASE`。
- 正常缺失用 `Option`，需要返回失败原因时用 `Result`。优先用模式匹配或 `?` 传递失败。禁止对可预期的输入错误直接调用 `unwrap` 或 `expect`。
- 将 `unsafe` 限制在最小范围。对调用者有安全前提的接口在文档中写明 `# Safety`，每个 `unsafe` 块和 `unsafe impl` 上方以 `// SAFETY:` 解释如何满足前提。

## 示例

输入无首字节时返回 `None`。非空时返回标记字节及余下切片，切片继续借用输入。

```rust
fn split_tag(bytes: &[u8]) -> Option<(u8, &[u8])> {
    let (&tag, payload) = bytes.split_first()?;
    Some((tag, payload))
}
```

## 项目验证

- Cargo 工作区执行 `cargo fmt --all -- --check`、`cargo build --workspace` 和 `cargo test --workspace`，按交付目标补测适用的特性组合。
- 对示例验证空输入无结果，单字节输入有标记且负载为空，多字节输入保留剩余字节的顺序。

## 推荐项

使用 Clippy 提示常见误用。仅当不变量确实必须成立且无法由类型表达时，用带有原因的 `expect` 说明失败含义。
