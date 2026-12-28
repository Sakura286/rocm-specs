# Clang 23 HIP 链接实验记录

2026-12-18 的前期实验已结束。后续隔离构建见[实验计划与结果](llvm23-offload-plan.md)，当前配方见[主线现役状态](current.md)。

## 问题和验证方法

当宿主目标只有三个字段时，Clang 23 的 linker wrapper 生成的 HIP bundle 条目与 offload bundler 查找的标识不一致。默认目标下，原生 CMake HIP 和跨编译单元 RDC 链接均可复现错误。

[LLVM #216938](https://github.com/llvm/llvm-project/pull/216938) 在构造 HIP host bundle 时补齐环境字段，保留编译器的默认目标。回移到 LLVM 23 时调整了相邻代码和测试输入的 GPU 拼写。测试分别检查三字段目标补齐 `unknown`、显式四字段目标保留 `gnu`，以及普通 C++ 链接不受影响。

## 当时的工具选择

实验使用 LLVM 23.1.7 源码，构建根当时提供 LLVM 23.1.5。比对两个版本的 `ClangLinkerWrapper.cpp` 后，单独构建工具并安装到 `/usr/libexec/clang23-linker-wrapper/`。Clang 的默认配置通过 `-B` 选取该工具。直接指定原路径、禁用默认配置或覆盖搜索路径都可能绕过它。

[隔离分支的历史 SPEC](https://github.com/Sakura286/rocm-specs/blob/eea0482e65c798c60059417b856291be9fcf2394/SPECS/clang23-linker-wrapper/clang23-linker-wrapper.spec) 包含后续的 RISC-V ABI 和工具定位调整。主线已移除独立工具包，使用发行版 Clang。

## 本地实验结果

| 环境 | 已核验 | 限制 |
| --- | --- | --- |
| x86_64，gfx1100 编译目标 | 样包通过 FileCheck、普通 C++、CMake HIP 和 RDC 链接 | 使用混合编译环境，未做完整 DNF 事务 |
| SG2044，riscv64，gfx1201 编译目标 | 原版复现错误，修订后 HIP 编译链接和配置选择通过 | 该阶段未构建 riscv64 RPM，也未执行 GPU 程序 |

多库目录导致的运行库路径问题仍需单独判断。两架构的实验曾使用 `-no-hip-rt`。三字段修复本身不能证明跨编译单元的 RISC-V 浮点 ABI 匹配。
