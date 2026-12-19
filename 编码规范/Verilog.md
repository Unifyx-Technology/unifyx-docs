# Verilog 编码规范

适用于可综合 RTL 和测试平台。依据 [Google Verilog Style Guide](https://google.github.io/styleguide/verilogguide.html) 整理，新增设计以 SystemVerilog-2017 为基准。接入旧 IP 时记录方言及工具限制。

## 强制项

- 每级缩进 2 个空格，续行缩进 4 格，每行最多 100 字符。不可拆分的包含路径可例外。每个源文件声明一个设计单元，文件名与单元名一致，源文件用 `.sv`，头文件用 `.svh`。
- 模块和普通信号用 `lower_snake_case`，可调参数用大驼峰，宏用大写下划线。端口列出方向、类型和位宽，时钟和复位在前。时钟用 `clk`，高有效同步与异步复位分别用 `rst` 和 `arst`，多时钟域加前缀。
- 组合逻辑使用 `assign` 或 `always_comb`，过程内使用阻塞赋值 `=`，每条路径完整赋值。时序逻辑使用非阻塞赋值 `<=`，同一寄存器位由单一过程驱动。

## 示例

```systemverilog
module event_flag (
    input  logic clk,
    input  logic rst,
    input  logic capture,
    output logic pending
);
  always_ff @(posedge clk) begin
    if (rst) begin
      pending <= 1'b0;
    end else if (capture) begin
      pending <= 1'b1;
    end
  end
endmodule
```

同步复位优先于捕获。两者均无效时，寄存器保持原值。

## 项目验证

- 可运行 `verilator --lint-only event_flag.sv` 检查模块，随后编译并仿真测试平台。交付 RTL 时按目标器件执行综合，复核锁存器、位宽和时序报告。
- 测试在同一上升沿同时复位和捕获，确认输出清零。解除复位后再次捕获，再经过一拍空闲，确认标志保持置位。

## 推荐项

- 用断言描述复位、握手与状态转移条件。跨时钟域信号单独检查同步结构和复位释放时序。
