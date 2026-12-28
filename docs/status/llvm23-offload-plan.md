# Clang 23 隔离构建计划与结果（已归档）

2026-12-18 至 19 日的两次实验均已结束。以下内容用于复核历史结果。主线使用发行版 LLVM 23，当前范围见[主线现役状态](current.md)。

## 两组实验的差异

| OBS 项目 | 固定的配方版本 | 验证范围 |
| --- | --- | --- |
| `home:Sakura286:ROCm:LLVM23` | [llvm23-offload](https://github.com/Sakura286/rocm-specs/tree/eea0482e65c798c60059417b856291be9fcf2394/SPECS/clang23-linker-wrapper) | 36 个基础包和独立 wrapper。包含三字段修复、RISC-V 注册对象 ABI 调整和工具定位修复 |
| `home:Sakura286:ROCm:LLVM23NoABI` | [llvm23-no-abi](https://github.com/Sakura286/rocm-specs/tree/6a2495816de94da9ca4e982c6df17fc75a29a80f/SPECS/clang23-linker-wrapper) | 移除固定 LP64D 的补丁，保留三字段和工具定位修复，另测 PyTorch 两个风味 |

[前期实验](llvm23-offload.md)确认三字段宿主目标的打包问题。隔离构建进一步检查 hipcc、原生 HIP 与 CMake、RDC 最终链接，逐项复核强制宿主 target、资源目录别名和运行库搜索路径。设备架构选择、交叉编译和多库目录处理分别验证。

## 结果与限制

- **x86_64**　第一组使用 RX 9060 XT（gfx1200）和隔离 RPM 环境做真卡验证。既有 llama.cpp 和单独重编的 ggml-hip 均可卸载 25 层，未重建完整的 llama.cpp RPM。第二组的 78 件测试根完成 38 项真卡回归。
- **riscv64**　第一组在 SG2044 验证了原生链接和 CMake，后续停止跟踪。第二组在禁用两个 Lt 和 PyTorch 两个风味的条件下，35 个源包成功，核对了 70 件项目 RPM。无卡环境完成安装卸载验证，未在 AMD GPU 上执行数值或性能测试。
- **仍有限制**　第二组新驱动生成的注册对象 ELF flags 为 `0x0`，与 LP64D 宿主对象的 `0x5` 不匹配。三字段和显式四字段目标均可复现。实验中仅对 riscv64 的 rocFFT 使用 `--no-offload-new-driver` 后，rocFFT 与 hipFFT 构建通过。该结果不代表通用 RDC 问题已解决。

## 原计划的测试范围

下表列出当时设计的检查项。单项结论受上面的架构、设备和 RPM 范围限制。

| 测试组 | 验收内容 |
| --- | --- |
| 编译链 | hipcc、clang++ -x hip、原生 CMake HIP、RDC 最终链接、HIPRTC、COMGR 和 device libs。默认 target 不加 -gnu、不造资源目录别名。检查三字段及显式四字段，运行向量加法并回读结果。普通 C++ 编译链接也要通过 |
| 核心和工具 | rocm-core 版本、rocm-cmake 配置、rocr-runtime 与 rocminfo 枚举、rocclr 分配和拷贝、rocm-bandwidth-test 传输、amdsmi 和 rocm-smi 只读查询、hipify 转换后编译、rocprofiler-register 和 roctracer 的注册或跟踪探针 |
| 基础库与生成工具 | half、hipblas-common 头文件编译，rocprim、hipcub、rocthrust 执行归约或排序并核对结果。python-joblib、python-tensile 做导入及最小任务，stinkytofu 和 rocm-origami 验证接口及最小转换或选择 |
| 数学库 | rocblas、hipblas、hipblaslt 做小矩阵乘法，rocsparse、hipsparse、hipsparselt 做合规稀疏运算，rocfft、hipfft 验证往返误差，rocrand、hiprand 检查种子复现，rocsolver、hipsolver 检查求解残差。按 gfx1200 支持能力选择输入 |
| 系统与应用 | rccl 做可用设备范围内的通信验证，单卡结果单列。hipfile 测文件读写及数据一致性，直接 I/O 能力另列。MIOpen 冷缓存跑默认 FP32/FP16 卷积，已有 Torch 做 HIP 加法、矩阵乘法和卷积集成测试。no-fury 仅作故障对照 |
