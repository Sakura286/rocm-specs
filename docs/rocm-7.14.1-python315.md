# ROCm 7.14.1 与 Python 3.15

## 2026-12-13 01:34 CST Python 依赖恢复，riscv64 rocm-llvm 重试

- riscv64 的 Joblib 与 Tensile 均构建成功，实际构建环境的 srcmd5 与本轮源码一致，Python 为 3.15.2。Tensile 使用 Joblib 1.6.0 和 msgpack 1.2.1。rocBLAS 的 Python 3.14 依赖错误已消失，仍等待 HIP 等上游包。
- riscv64 rocm-llvm 首次在 `pico-itx-hc040:0` 初始化构建环境时安装 clang23-static 失败，cpio 写入 libclangCodeGen.a 出错，尚未进入编译。未确认具体文件系统原因。01:33:58 仅重试该包，源码和约束未改，OBS 已调度到 `pico-itx-box05:0`。待复核是否越过安装阶段。证据在工作区 `tmp/rocm714-py315/watch/logs/` 与 `tmp/rocm714-py315/llvm-retry/`。
- x86_64 通过 CMake 消费者与 CTest，版本 API 返回 7.14.1，half 结果为 3.25。hipcc 离线编译生成 gfx1100 设备 ELF，链接来自本轮 RPM 的 HIP 与 HSA 库，ldd -r 未发现未解析符号。复用本地 clang 23.1.5、glibc、GCC 头文件和 CMake，未执行 GPU 程序。详见工作区 `tmp/rocm714-py315/x86-base/RESULT.md`。

## 2026-12-13 01:24 CST 仅暂停 riscv64 的两个 Lt 包

主线 OBS 项目 `home:Sakura286:ROCm` 中，`hipblaslt` 和 `hipsparselt` 的包级 `_meta` 均设为 `<build><disable arch="riscv64"/></build>`。x86_64 继续跟进全部 35 个包，riscv64 跟进其余 33 个包。两包原有 `_constraints` 保持不变，ROCm10 未改动。

01:22 曾暂停双架构并终止 x86_64 hipblaslt 构建。01:24 恢复 x86_64 后，hipblaslt 已重新开跑，hipsparselt 等待 hipsparse、rocsparse 和 rocblas。两包 x86_64 的 `_buildinfo` 均解析到 Python 3.15.2 和 Joblib 1.6.0，hipsparselt 另解析到 psutil 7.2.2，待成功后核实实际构建环境。riscv64 两包均为 `disabled`，Joblib 已成功，Tensile 正在构建。

工作区 `tmp/rocm714-py315/hold-lt/` 保存首次暂停记录，`tmp/rocm714-py315/hold-rv/` 保存最新元数据、构建日志和调度记录，复核快照为 `012459/`。

## 2026-12-13 01:15 CST 构建检查点

项目为 `home:Sakura286:ROCm`，主线保持系统 LLVM 23。34 个原有源码包加上 `python-joblib`，合计 35 个。保留 `rocm-bandwidth-test` 7.2.4 的既有例外。下列状态是检查点，实时结果以 OBS 为准。

| 架构 | 构建成功 | 构建中 | 等待依赖 | 依赖无法解析 |
| --- | ---: | ---: | ---: | ---: |
| x86_64 | 12 | 7 | 16 | 0 |
| riscv64 | 5 | 9 | 20 | 1 |

上表统计 OBS 状态。相同产物可能由 OBS 判定为 unchanged，不能据此认定所有 RPM 都已换版或完成测试。

## 配方与调度

- `21dcb759161b312fc75b3bf96ac6e09ae895be49` 引入 Joblib 1.6.0，包含针对带点路径的测试修复。OBS 源码修订 2。
- `58ba0a778e4ca07626557711b4cb461c25aa5cc7` 清除 11 个 SPEC 的调度指令，并为 hipSPARSELt 增加 psutil。对应 OBS 修订为 hipblaslt 14、hipcub 7、hiprand 6、hipsparselt 9、miopen 9、rccl 16、rocblas 8、rocfft 8、rocsolver 8、rocsparse 5、stinkytofu 7。
- 只有 OBS 包中保存无前缀的 `_constraints`。hipblaslt 和 hipsparselt 在两个架构要求 jobs 至少为 32。hipcub、miopen、rccl、rocblas、rocfft、rocsolver 仅在 x86_64 保留原有门槛。其余包无包级限制。项目原有 riscv64 sandbox 配置保留。
- 在 openruyi 之前依次引入 `home:misaka00251:python:rebuild` 与 `home:misaka00251:python`，分别使用 amd64 和 rva23 对应 x86_64 和 riscv64。两架构解析到适配 Python 3.15 的 libomp23-devel。保留 local 重建策略，显式请求重建未改源码的 23 个包。
- 已对照 35 个展开源码目录和本地 SPEC、补丁，确认 12 个变更包的 .obsinfo 与上述 Git 提交一致。更新配方后须重新核对。

## 验证与后续

- x86_64 快速验证中。Joblib、Tensile 和 AMD SMI 已使用 Python 3.15.2 构建成功，Tensile 实际构建环境使用 Joblib 1.6.0。后续查新 RPM 的 ABI、功能和全栈发布。
- riscv64 仍待验收。等待 Joblib 构建后再核实 Tensile 和 rocBLAS 的依赖解析。确认两个 Lt 包实际构建环境采用新 Joblib，检查调度与并行代码生成。若其他包仍依赖旧 Python，先查当前源码修订与实际构建环境，再决定是否重建。
- RV64 沙盒使用本轮 rocm-core 7.14.1-2.2 及配套 devel、rocm-cmake 7.14.1-3.1 和 half 7.14.1-2.1，CMake 配置、编译、链接、RISC-V ELF 检查、ldd -r 和 CTest 通过。版本 API 返回 7.14.1，半精度计算结果 3.25。沙盒独立加载 Python 3.15.2。SG2044 暂不可用，尚未进行本轮真机或 GPU 验收。
- 工作区证据目录为 `tmp/rocm714-py315/`。提交与源码见 `pushed.txt`、`verified.log` 和 `verified/`，仓库及调度见 `readback/`，构建请求见 `priority.log` 和 `rest.log`，当前快照见 `handoff-011533/result.xml`。沙盒配置、Python 启动和下游测试分别见 `rv-local.json`、`rv-python-final.log` 和 `test-base.log`。
