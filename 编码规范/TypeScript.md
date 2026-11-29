# TypeScript 编码规范

适用于使用 TypeScript 的产品与交付项目。由项目技术负责人确认运行环境和工具链，开发与 CI 使用仓库声明的配置。

## 强制要求

- 在仓库记录 TypeScript、运行环境和包管理器版本，以及本地检查命令。提交依赖锁文件，CI 按锁文件安装。框架由项目技术设计确定。
- 新项目在用于 CI 的 `tsconfig.json` 或其基础配置中启用 `strict`。存量项目暂时无法启用时，记录受影响范围、收敛计划和责任人。未经评审不得降低已启用的类型检查。
- 网络请求、文件、环境变量和用户输入等外部数据进入业务逻辑前必须校验。未验证的值使用 `unknown` 表示，经运行时校验后再使用。
- 新增显式 `any`、绕过类型校验的断言或 `@ts-ignore` 等检查豁免时，应在使用处说明必要性，并由评审者确认。明确区分业务失败与系统异常，调用方必须能获得可处理的错误结果。
- 遵守仓库的格式和代码检查配置。已有检查豁免应限定到必要范围，变更时说明原因。

## 格式要求

- 代码块每级缩进 2 个空格，缩进不得使用 Tab。[Google JavaScript 缩进规则](https://google.github.io/styleguide/jsguide.html#formatting-block-indentation)
- 每行最多 80 列，超出时按语法结构换行。ES 模块的 `import` 与 `export ... from`、需要保持可复制或检索的长 URL、命令或字符串可以例外。[Google JavaScript 行宽规则](https://google.github.io/styleguide/jsguide.html#formatting-column-limit)
- 普通字符串使用单引号。字符串含单引号时，可用双引号减少转义。需要插值时使用模板字面量，TSX 属性引号由项目配置确定。[Google TS/JS 引号规则](https://google.github.io/styleguide/tsguide.html#use-single-quotes)
- 变量声明、表达式和 `return` 等语句末尾显式写分号。多行数组或对象字面量的末项与闭合符号分行时，保留尾逗号。[Google JavaScript 分号规则](https://google.github.io/styleguide/jsguide.html#formatting-semicolons-are-required) · [数组尾逗号](https://google.github.io/styleguide/jsguide.html#features-arrays-trailing-comma) · [对象尾逗号](https://google.github.io/styleguide/jsguide.html#features-objects-use-trailing-comma)

### Prettier 配置示例

采用 Prettier 的项目可将以下团队示例写入 `.prettierrc.json`，与工具版本一同纳入版本控制。`printWidth` 是换行目标，80 列上限及例外由 lint 或评审核对。[Prettier 配置选项](https://prettier.io/docs/options)

```json
{
  "tabWidth": 2,
  "useTabs": false,
  "printWidth": 80,
  "singleQuote": true,
  "semi": true,
  "trailingComma": "es5"
}
```

格式校验命令可使用 `prettier --check "src/**/*.{ts,tsx,mts,cts}"`，按项目的源码目录调整匹配范围。[Prettier 命令行](https://prettier.io/docs/cli#--check)

## GitHub Actions 门禁

| 检查 | 最低要求 |
| --- | --- |
| 代码风格 | 以仓库配置执行格式检查和 lint。 |
| 构建与类型 | 对交付代码执行完整的 TypeScript 类型检查。负责交付应用或包的项目还须执行相应构建。 |
| 自动化用例 | 运行仓库约定的测试集合，并确保实际发现用例。行为变更应覆盖主要路径及受影响的边界，缺陷修复应补充能复现问题的用例。 |

三项检查在正式发起 PR 前针对分支当前提交执行，在合并前针对最新待合并内容再次执行。仓库记录检查命令和覆盖范围。

## 推荐项

- 新项目尚无 lint 方案时，可采用 ESLint 与 `typescript-eslint`。业务规则较复杂时，可评估启用基于类型信息的规则。
- 使用独立构建工具转译源码的项目，可另用 `tsc --noEmit` 执行类型检查。按仓库的项目配置覆盖全部交付入口。
- 对需要区分字段缺失与显式 `undefined` 的接口，可在评估兼容性后启用 `exactOptionalPropertyTypes`。

## 官方资料

- [TypeScript 严格模式](https://www.typescriptlang.org/tsconfig/strict.html)
- [TypeScript 编译器命令](https://www.typescriptlang.org/docs/handbook/compiler-options.html)
- [typescript-eslint 入门](https://typescript-eslint.io/getting-started/)
