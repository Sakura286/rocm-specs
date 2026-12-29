# ROCm 主线交接

## vLLM 合并与取源 · 2026-12-29

`main` 已合入 [vLLM 0.36.0 及其依赖](vllm-1228.md)的 27 个源包配方。[独立 vLLM 工程](https://build.openruyi.cn/project/show/home:Sakura286:vLLM) 继续从 `vllm-1228` 取源。后续更新这批包时需同步到该分支。

本次合并跳过 CI。主线 workflow 仍向 `home:Sakura286:ROCm` 发送变更包名，该工程只接入原有的 38 个源包。

## 维护范围 · 2026-12-28

[配方基线 5bc4112](https://github.com/Sakura286/rocm-specs/tree/5bc41129e82049a9e87932baeab320b745ac8d45/SPECS) 与 [OBS 主项目](https://build.openruyi.cn/project/show/home:Sakura286:ROCm) 各有 **38 个源包**，清单一致。主线为 ROCm 7.14.1、系统 LLVM 23 和 Python 3.15。各组件以自己的 SPEC 为准。

- [PyTorch 2.15.0](../../SPECS/python-torch/python-torch.spec)、[TorchVision 0.29.2](../../SPECS/python-torchvision/python-torchvision.spec) 和 [llama.cpp 1.2.0](../../SPECS/llama-cpp/llama-cpp.spec) 各有默认和 ROCm 两个风味。因此每个架构有 41 个构建目标。
- [rocm-llvm](../../SPECS/rocm-llvm/rocm-llvm.spec) 提供 device-libs、COMGR 和 hipcc。由发行版维护系统 LLVM 23。此项目已移除 `llvm23`、独立的 `clang23-linker-wrapper` 和项目配置里对应的 `Support` 依赖，保留了 riscv64 的 sandbox 约束。
- 主线不再维护 `python-triton`、`python-vllm` 或 `python-joblib`。hipBLASLt 和 hipSPARSELt 仍需要 `python3dist(joblib)`。两架构的四份 `_buildinfo` 均解析到 `home:misaka00251:python:rebuild` 的 `python-joblib-1.5.3-6.1.nor`。实建时再查 `_buildenv`，并复核并行代码生成和进程清理。旧版 Joblib 1.6.0 的测试结论不能沿用。

## 取源与验证 · 2026-12-28 15:24:56 CST 快照

主项目 `home:Sakura286:ROCm` 的 38 份 `_service` 均从 `https://github.com/Sakura286/rocm-specs.git` 的 `main` 提取 `SPECS/<包名>/*`。37 个源包的展开文件已与基线逐一核对，`miopen` 修订 16 当时仍在取源。各包服务执行时间不同，核对同一 srcmd5 下的 `.obsinfo` 提交和对应目录内容。

| 仓库与架构 | 构建情况 | 失败日志 |
| --- | --- | --- |
| `amd64_build/x86_64` | 9 个构建中，18 个等待依赖，14 个失败 | 14 个目标在安装阶段缺少 `/usr/lib/rpm/brp-strip-static-archive` |
| `riscv64_build/riscv64` | 7 个构建中，1 个已调度，26 个等待依赖，7 个失败 | 5 个目标缺少同一脚本。`rocm-llvm` 和 `rocr-runtime` 在同一 worker 准备构建根时无法移除 `build-preinstall/dev/pts/ptmx`，尚未进入编译 |

两个架构均已解除临时 wrapper 导致的依赖阻塞。此次尚未完成全栈构建、发布、实际 RPM 检查或功能验收。

## 复查顺序

1. 用 `osc prjresults --xml home:Sakura286:ROCm` 刷新状态。先核对 `miopen` 取源和各失败目标的最新修订，避免重复触发在途服务。
2. 比较失败构建根的 RPM 宏、脚本提供包和实际安装版本。对 riscv64 的 `rocm-llvm` 和 `rocr-runtime` 另查 worker 清理日志。核实发行版工具链版本和 HIP 链接行为后，再判断是否需要改配方。
3. 依次核对构建、发布、签名和实际安装情况。x86_64 做快速验证，riscv64 另行核实 RPM、真机功能与 GPU 覆盖。历史实验的设备使用范围不延续到新任务。

## 历史对照

- [12 月 13 日 Python 3.15 迁移](../rocm-7.14.1-python315.md)记录了旧版依赖和 Torch 的安装卸载测试。
- [12 月 15 日 MIOpen 修复](https://github.com/Sakura286/rocm-specs/commit/75e91a9871346f90f3611a7becf4c7ef125d84d3)针对 gfx12 Winograd FP16 汇编。修订 10 的发布结果不能替代新修订的冷缓存卷积复验。
- [12 月 18 日 HIP 链接实验](llvm23-offload.md)和[两组隔离构建结果](llvm23-offload-plan.md)记录了三字段目标与 RISC-V RDC ABI 问题。隔离项目的构建开关和通过数量只适用于当时的实验。
