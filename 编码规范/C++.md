# C++ 编码规范

适用于使用 C++ 的产品与交付项目。由项目技术负责人确认目标平台和工具链，开发与 CI 使用仓库声明的配置。

## 强制要求

- 在仓库记录 C++ 标准、支持的平台、编译器和构建工具版本，以及本地构建与测试命令。交付构建须使用可追溯的依赖版本。构建系统和测试框架由项目技术设计确定。
- 按 RAII 管理内存、文件、锁和句柄。自有资源使用值类型、容器或拥有所有权的资源类型，裸指针用于非拥有访问。第三方接口规定特殊所有权时，在边界封装释放逻辑。
- 跨模块接口必须明确所有权、借用对象的有效期及失败处理方式。使用外部长度、索引或整数参与内存访问与分配前，检查范围和转换。
- 遵守仓库的格式和编译警告配置，合并前处理本次改动引入的编译警告。新增检查豁免时，应在使用处说明理由，并经评审确认。

## 格式要求

- 代码块每级缩进 2 个空格，缩进不得使用 Tab。函数定义的左花括号放在签名末行。[Google C++ 缩进规则](https://google.github.io/styleguide/cppguide.html#Spaces_vs._Tabs) · [函数声明与定义](https://google.github.io/styleguide/cppguide.html#Function_Declarations_and_Definitions)
- 单行最多 80 列。难以合理拆分的注释或字符串字面量、`#include` 指令、头文件保护宏和 `using` 声明可以例外。[Google C++ 行宽规则](https://google.github.io/styleguide/cppguide.html#Line_Length)
- 头文件应能独立编译，直接包含所需头文件，并以 `#ifndef` 与 `#define` 设置保护宏。宏名称采用 `<PROJECT>_<PATH>_<FILE>_H_`。[Google C++ 自包含头文件](https://google.github.io/styleguide/cppguide.html#Self_contained_Headers) · [头文件保护宏](https://google.github.io/styleguide/cppguide.html#The__define_Guard)
- 源文件依次包含对应头文件、C 与系统头文件、C++ 标准库头文件、其他库的头文件和本项目头文件。非空组之间空一行，组内按字母顺序排列。[Google C++ 头文件包含顺序](https://google.github.io/styleguide/cppguide.html#Names_and_Order_of_Includes)

### clang-format 配置示例

采用 `clang-format` 的项目可将以下团队示例保存为 `.clang-format`。项目头文件与第三方头文件需要按实际路径区分时，可补充 `IncludeCategories`。[LLVM clang-format 配置选项](https://clang.llvm.org/docs/ClangFormatStyleOptions.html)

```yaml
BasedOnStyle: Google
IndentWidth: 2
UseTab: Never
ColumnLimit: 80
```

格式校验可使用 `clang-format --dry-run --Werror src/example.cc include/example.h`，将示例路径替换为纳入检查的项目文件。[LLVM clang-format 命令行](https://clang.llvm.org/docs/ClangFormat.html)

## GitHub Actions 门禁

| 检查 | 最低要求 |
| --- | --- |
| 代码风格 | 以仓库提交的规则执行格式检查。项目已配置静态检查时，一并运行。 |
| 构建与编译 | 按声明的编译器、语言标准及配置编译和链接交付目标。支持多个目标平台时，在 CI 中按交付平台运行相应验证。 |
| 自动化用例 | 运行仓库约定的测试集合，并确保实际发现用例。行为变更应覆盖主要路径及受影响的边界，缺陷修复应补充能复现问题的用例。 |

三项检查在正式发起 PR 前针对分支当前提交执行，在合并前针对最新待合并内容再次执行。仓库记录检查命令和覆盖范围。

## 推荐项

- 有可复用的编译参数时，可逐步引入 `clang-tidy` 检查。
- 项目已使用 CMake 时，可用 CTest 统一运行测试并输出失败详情。高风险模块可在支持的环境中增加 AddressSanitizer 或 UndefinedBehaviorSanitizer 检查。

## 官方资料

- [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- [LLVM clang-format](https://clang.llvm.org/docs/ClangFormat.html)
- [LLVM clang-tidy](https://clang.llvm.org/extra/clang-tidy/)
- [CMake CTest](https://cmake.org/cmake/help/latest/manual/ctest.1.html)
