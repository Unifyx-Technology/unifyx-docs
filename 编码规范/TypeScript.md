# TypeScript 编码规范

适用于 TypeScript 应用、库及 TSX，依据 [Google TS/JS Style Guide](https://google.github.io/styleguide/tsguide.html) 整理。通用排版沿用 [JavaScript 规范](JavaScript.md#强制项)，TSX 属性引号由项目配置确定。

## 强制项

- 新项目在 CI 使用的 `tsconfig.json` 或基础配置中启用 `strict`。存量项目记录未覆盖范围、责任人和迁移计划，未经评审不得降低类型检查。
- 类型、类和接口用 `UpperCamelCase`，函数、变量与属性用 `lowerCamelCase`。接口名不加类型前缀 `I`，私有成员使用语言提供的访问控制。
- 新模块使用具名导出。对象形状优先声明为 `interface`，联合类型使用 `type`。简单数组写成 `T[]`，复杂元素可用 `Array<A | B>`。
- 外部输入以 `unknown` 接收，经运行时校验后使用。失败结果必须能让调用方区分业务拒绝和系统异常。新增 `any` 或跳过检查的断言须就地说明原因并经评审。
- 禁止使用 `@ts-ignore`、`@ts-nocheck` 隐藏错误。`@ts-expect-error` 仅用于验证编译器应拒绝的测试用例，注明预期错误。

## 示例

通过类型守卫把外部值收窄到已支持的方向，调用方可在失败分支拒绝请求。

```ts
/** 列表支持的排序方向。 */
export type SortOrder = 'asc' | 'desc';

/** 判断输入是否属于公开接口允许的方向。 */
export function isSortOrder(value: unknown): value is SortOrder {
  return value === 'asc' || value === 'desc';
}
```

## 项目验证

- 按锁文件安装依赖，检查格式与静态规则，对全部交付入口执行类型检查、构建及测试。单配置项目可用 `tsc --noEmit -p tsconfig.json`，仅转译不能代替类型检查。
- 验证 `'asc'`、`'desc'` 均通过，`'ASC'` 和 `null` 被拒绝。消费端在成功分支中应能直接使用 `SortOrder`。

## 推荐项

- 可用 Prettier 统一格式，结合 ESLint 与 typescript-eslint 检查类型相关规则。接口需严格区分字段缺失和显式 `undefined` 时，评估启用 `exactOptionalPropertyTypes`。
