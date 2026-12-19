# HTML/CSS 编码规范

适用于 HTML 页面、模板及 CSS 样式，依据 [Google HTML/CSS Style Guide](https://google.github.io/styleguide/htmlcssguide.html)。框架绑定、组件属性和第三方选择器保留约定的大小写。

## 强制项

- 使用 UTF-8 和 2 个空格缩进。完整页面以 `<!doctype html>` 开头，原生 HTML 标签名与属性名小写，属性值用双引号。外部脚本、样式和媒体使用 HTTPS。
- 依据语义选择元素，导航使用链接，操作使用按钮。表单控件提供可访问名称，信息图片写明替代文本，纯装饰图片使用 `alt=""`。
- 结构、样式和交互分开维护。自定义类名用小写单词与连字符表达用途。样式使用类选择器，脚本可以用 `data-*` 标记。标签关联和页内定位使用唯一的 `id`。
- 选择器和声明各占一行，左花括号前留一个空格，属性冒号后留一个空格。每条声明以分号结尾，CSS 字符串用单引号。遵守项目约定的声明顺序。

## 示例

标签通过 `for` 关联输入框，样式独立使用类名，表单提交时按 `name` 传值。

```html
<label for="item-count">件数</label>
<input class="item-count" id="item-count" name="count" type="number" min="1">
```

```css
.item-count {
  max-width: 100%;
  width: 8rem;
}
```

## 项目验证

- 检查构建产物的 HTML 有效性与 CSS 语法，在目标浏览器验证键盘操作、焦点和窄屏布局。
- 示例中点击标签应聚焦输入框，输入 0 应触发最小值校验。

## 推荐项

保持选择器简短，避免用 ID、过长的祖先链或 `!important` 提高样式优先级。跨应用嵌入的组件可用统一的短前缀隔离类名。
