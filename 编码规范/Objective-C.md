# Objective-C 编码规范

适用于 Apple 平台的 Objective-C 组件。依据 [Google Objective-C Style Guide](https://google.github.io/styleguide/objcguide.html) 整理。Objective-C++ 文件中的 C++ 部分参照 [C++ 编码规范](C++.md)。

## 强制项

- 每级缩进 2 个空格，行宽上限 100 列。与 C++ 共用格式配置的项目可统一为 80 列。方法声明超长时每个参数单独一行，续行至少缩进 4 个空格，尽可能对齐冒号。
- 跨应用共享的类和协议必须有项目专属前缀，采用至少三个字符以避开 Apple 保留的双字母前缀。扩展外部类时，分类名带项目前缀，方法以前缀的小写形式加下划线开头。
- 方法和属性用 `lowerCamelCase`，实例变量加前导下划线。布尔形容词属性保留原词，getter 用 `is` 前缀。点语法仅用于属性。
- 集合声明用轻量级泛型注明元素类型。需要保留字符串或集合快照时使用 `copy`，初始化方法和自定义 setter 直接访问实例变量时也要执行复制。

## 示例

属性的 `copy` 约束由自动生成的 setter 执行，调用方继续编辑原数组不会改变成员列表。

```objective-c
#import <Foundation/Foundation.h>

@interface UXTSelection : NSObject

@property(nonatomic, copy) NSArray<NSString *> *itemIDs;

@end
```

## 项目验证

- 按目标 SDK 和项目 scheme 完成格式检查、编译及 XCTest，核对共享头文件可由调用方直接导入。
- 传入可变数组后清空原数组，确认属性仍保留原列表。另测空数组。集合浅复制不保证元素本身不可变。

## 推荐项

异步派发前固定输入快照。对 ARC 未托管的资源，在声明或交接处写明持有方和释放时机。
