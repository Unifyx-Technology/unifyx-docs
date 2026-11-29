# C++ 编码规范

适用于使用 C++ 的产品与交付项目。由项目技术负责人确认目标平台和工具链，开发与 CI 使用仓库声明的配置。

## 强制要求

- 在仓库记录 C++ 标准、支持的平台、编译器和构建工具版本，以及本地构建与测试命令。交付构建须使用可追溯的依赖版本。构建系统和测试框架由项目技术设计确定。
- 按 RAII 管理内存、文件、锁和句柄。自有资源使用值类型、容器或拥有所有权的资源类型，裸指针用于非拥有访问。第三方接口规定特殊所有权时，在边界封装释放逻辑。
- 跨模块接口必须明确所有权、借用对象的有效期及失败处理方式。使用外部长度、索引或整数参与内存访问与分配前，检查范围和转换。
- 遵守仓库的格式和编译警告配置，合并前处理本次改动引入的编译警告。新增检查豁免时，应在使用处说明理由，并经评审确认。

## GitHub Actions 门禁

| 检查 | 最低要求 |
| --- | --- |
| 代码风格 | 以仓库提交的规则执行格式检查。项目已配置静态检查时，一并运行。 |
| 构建与编译 | 按声明的编译器、语言标准及配置编译和链接交付目标。支持多个目标平台时，在 CI 中按交付平台运行相应验证。 |
| 自动化用例 | 运行仓库约定的测试集合，并确保实际发现用例。行为变更应覆盖主要路径及受影响的边界，缺陷修复应补充能复现问题的用例。 |

三项检查在正式发起 PR 前针对分支当前提交执行，在合并前针对最新待合并内容再次执行。仓库记录检查命令和覆盖范围。

## 推荐项

- 尚无统一格式配置时，可采用 `clang-format` 并提交 `.clang-format`。有可复用的编译参数时，可逐步引入 `clang-tidy` 检查。
- 项目已使用 CMake 时，可用 CTest 统一运行测试并输出失败详情。高风险模块可在支持的环境中增加 AddressSanitizer 或 UndefinedBehaviorSanitizer 检查。

## 官方资料

- [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- [LLVM clang-format](https://clang.llvm.org/docs/ClangFormat.html)
- [LLVM clang-tidy](https://clang.llvm.org/extra/clang-tidy/)
- [CMake CTest](https://cmake.org/cmake/help/latest/manual/ctest.1.html)
