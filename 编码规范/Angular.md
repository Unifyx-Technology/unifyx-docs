# Angular 编码规范

适用于 Angular 应用和组件库，依据 [Angular Style Guide](https://angular.dev/style-guide)。脚本与模板分别遵循 [TypeScript](TypeScript.md) 和 [HTML/CSS](HTML-CSS.md) 规范。以下路径相对 Angular 应用目录。

## 强制项

- 应用入口放在 `src/main.ts`。在 `src/` 内按业务功能分组，组件、外部模板、样式及单元测试就近存放，构建脚本和工具配置放在源码目录外。
- 文件名与主要标识符对应，多词用连字符连接。组件 `OrderSummary` 使用 `order-summary.ts`，外部模板和样式共用主文件名，单元测试使用 `order-summary.spec.ts`。
- 组件负责展示与交互。将业务计算、数据访问移出模板，复杂派生状态集中在组件或独立函数中。生命周期方法只组织初始化和清理步骤。
- 按业务动作命名事件处理方法，如 `saveDraft()`。使用生命周期钩子时实现对应接口，避免拼写错误导致钩子没有执行。

## 示例

支持信号输入的项目中，组件接收可用数量。只供模板读取的派生状态使用 `protected`，输入和计算信号保持只读引用。

```ts
import {Component, computed, input} from '@angular/core';

@Component({
  selector: 'app-stock-label',
  template: '<span>{{ label() }}</span>',
})
export class StockLabel {
  readonly quantity = input.required<number>();
  protected readonly label = computed(() =>
    this.quantity() > 0 ? '有货' : '缺货'
  );
}
```

## 项目验证

- 在工作区运行项目的模板检查、构建和组件测试。Angular CLI 项目可用 `ng build`、`ng test --watch=false`，多项目工作区指定目标项目。
- 为示例依次设置数量 1 和 0，断言渲染文本从“有货”变为“缺货”。

## 推荐项

依赖注入优先使用 `inject()`。简单样式切换优先使用类绑定和样式绑定。存量组件遵循当前 Angular 版本支持的 API 和本地命名惯例。
