# C++ 编码规范

适用于 C++ 库、服务和应用。依据 [Google C++ Style Guide](https://google.github.io/styleguide/cppguide.html) 整理。项目声明语言标准、编译器、构建工具和目标平台。

## 强制项

- 每级缩进 2 个空格，函数左花括号与签名末行同行。行宽上限 80 列，难以拆分的注释与字符串、包含指令、头文件保护宏及 `using` 声明按原文例外处理。
- 类型和普通函数用 `PascalCase`，变量和命名空间用 `snake_case`。类的普通数据成员加尾随下划线，结构体成员不加。程序运行期间值固定的静态常量用 `kMaxSize` 形式。
- 头文件应能独立编译，直接包含所需声明，保护宏用 `<PROJECT>_<PATH>_<FILE>_H_`。源文件按对应头文件、C 系统头、C++ 标准库、其他库、本项目依次分组，组间空一行，组内按字母排序。
- 用 RAII 管理资源。跨模块说明所有权、借用期限和失败语义。动态对象转移独占所有权时用 `std::unique_ptr`，裸指针用于非拥有访问。第三方释放约定封装在接口边界。
- 对外部长度、索引和整数转换先校验范围，再访问或分配内存。

## 示例

先确认起点有效，再用剩余长度判断区间，避免无符号加法溢出。

```cpp
#include <cstddef>

bool FitsRange(std::size_t offset, std::size_t length, std::size_t capacity) {
  return offset <= capacity && length <= capacity - offset;
}
```

## 项目验证

- 使用 clang-format 时，按项目配置运行 `clang-format --dry-run --Werror range.cc`，替换为实际文件。按目标平台编译、链接并运行测试，处理新增编译警告。
- 对示例验证末尾空区间有效、起点越界无效，以及长度取类型最大值时仍能拒绝越界。

## 推荐项

用 `BasedOnStyle: Google` 初始化格式配置。按平台支持情况运行 clang-tidy、AddressSanitizer 和 UndefinedBehaviorSanitizer。
