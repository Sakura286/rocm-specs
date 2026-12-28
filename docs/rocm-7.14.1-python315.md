# ROCm 7.14.1 与 Python 3.15

> **历史记录 · 2026-12-13**　以下结果对应当时的 Python 3.15 迁移、Torch 修订和 OBS 构建环境。保留原始包数、时间、在途状态和测试限制，供回归对照。后续维护范围和验证进度见[主线现役状态](status/current.md)。

## 2026-12-13 22:13 CST Torch ROCm 修订 7 的 x86_64 安装与卸载

- 离线 DNF5 启用包签名验证。6.1 四件安装后升级至 7.1，再移除主包，四件一起卸载。另一个环境只点名安装主包，自动带入同版本 inductor-devel，移除主包时两件一并卸载。三个安装状态下的 CPU 张量探针均通过。
- 核对五笔事务完成记录。两次卸载后 199 件基础包清单均与初始清单逐字一致，Python 3.15.2 的 find_spec 返回 None，直接导入抛出 ModuleNotFoundError。底座从已验签的解包根复制并用 rpm --justdb 登记，真实 DNF 事务仅覆盖 Torch 包。详见 tmp/rocm714-py315/torch7-rocm-dnf/work/run2/logs。RISC-V 和 GPU 未在本轮测试。

## 2026-12-13 22:08 CST Torch ROCm 修订 7 的 x86_64 功能复验

- 主包配同版 inductor-devel，无 Torch SDK 或 test，Python 3.15.2 冒烟 22/22 通过。RCCL、hipFile 与 MIOpen 均实际加载。两架构 MIOpen 均导出 x86_64 Torch 引用的 62 个符号。未执行 GPU 运算。
- 加入 test 后，37 个程序的 1,085 项 CPU 测试与 test_shim 的 9 项均通过。独立复跑共 1,094 项一致。开发包另测 7 个 CMake 场景，纯 C++ 使用导出的 fmt 链接运行，三个 HIP 工程严格编链生成 gfx1100 产物，缺 hipSPARSELt 的负例按预期拒绝配置。
- 公开仓按主线、Python rebuild、Python、openruyi 优先级求解，15 个组合全部通过。仅用主线和 openruyi 仍缺 Python 3.15。CPU 主包、带开发包、全四件分别选 117、126、127 件，ROCm 分别选 169、198、199 件。六组去重后 203 件的实物 SHA256 均与已验签仓库索引一致。此项不代表全量安装。
- 证据见 tmp/rocm714-py315 下的 torch7-rocm-python、torch7-rocm-native、torch7-native-cross、torch7-rocm-sdk、public-x86-solve7 和 check-2207。RISC-V 需独立验收。

## 2026-12-13 22:05 CST Torch 修订 7 的 x86_64 发布核验

- x86_64 全部 41 个目标构建成功且仓库已发布。92 件非源码包的大小、SHA256、DISTURL、签名与摘要均核实。与 16:19 快照相比仅 Torch 两种风味的八件从 6.1 更新到 7.1。
- Torch ROCm 两修订的 292 个构建依赖摘要全部一致，14,988 个非目录条目均保留。仅新增 inductor-devel 对 torch/ 的共管。2,562 对 Python 字节码仅时间戳不同，独立 ATenConfig.cmake 仍指向构建时临时目录。下游使用 find_package(Torch)。
- RISC-V 启用目标 37/39 成功，两个 Lt 保持暂停。Torch CPU 编译到 1757/1947，ROCm 已进入 RPM 文件检查。当前 74 件构建产物仅 7 件与旧公开索引相符，尚未完成发布和最终验收。证据见 tmp/rocm714-py315 下的 publication-2203、check-2203、torch7-next 和 torch7-rocm-delta。

## 2026-12-13 19:56 CST RISC-V llama.cpp ROCm 修订 6

- OBS history 记录 19:41:50 构建完成，CTest 54/54。主包、开发包与八件配套依赖验签通过。RISC-V 沙盒中 CMake 和 pkg-config 消费者均编译链接运行成功。私有前缀与默认 /usr 布局各运行两次 tiny GGUF，四份 125 字节输出均与 CPU 版一致。默认路径能打开并初始化 HIP 插件，随后提示无设备。推理指定 -ngl 0，未验证 GPU 计算。
- 独立复核两架构插件。各含 144 组未压缩的 Clang bundle，共 576 个 AMDGPU ELF。四个目标各 8,291 个内核条目，逐目标比较内核名和频次，两架构完全一致。不能以此推断机器码等价。
- 本地 73 件签名 RPM 加公开仓快照的 DNF5 预检通过，ROCm 主包 71 件、开发包 72 件、与 Triton 联合 115 件，均选中 hipBLAS 2.2、rocBLAS 8.1 和 rocSOLVER 8.1。三个系统库的公开版本早于实际构建，尚待纯公开仓与真机验证。证据见 tmp/rocm714-py315 下的 llama-rv-hip6-next、llama6-hip-payload、check-195306。

## 2026-12-13 19:42 CST Torch 修订 7 的 x86_64 CPU 运行与编译

- Python 冒烟 20/20 通过。Torch 张量与 Triton 3.9.0 同进程运行带掩码加法，长度 259、65、64、1 均正确，尾部 64 项哨兵保持完整。独立运行 Inductor 时使用构建同版 SLEEF 2.43，六例 fullgraph 数值通过。
- 另按前轮 117 包清单保留 115 件并换入正式 7.1 主包和 inductor-devel，全部复验签名。无 NumPy、Triton、Buddy 或 Torch CMake SDK，使用公开仓 SLEEF 2.42。导入有 NumPy 缺失警告，冒烟 20/20 及 Inductor 六例仍全部通过，生成代码实际使用 AVX512-VNNI 和 SLEEF。此为离线手工组装，尚待公开仓新版求解。
- 证据见 tmp/rocm714-py315 下的 torch7-cpu-python、torch7-cpu-closure 与 check-194046。19:40 日志中 Torch ROCm 两架构、RISC-V Torch CPU 仍在编译，RISC-V llama.cpp ROCm 正在运行 CTest。尚未完成 riscv64 最终验收。

## 2026-12-13 19:09 CST Torch 修订 7 的 x86_64 CPU 卸载验证

- 在隔离的既有底座副本上，以正式签名 RPM 和开启包签名校验的 DNF5 真实提交事务。修订 6 四包升级到修订 7、仅点名主包自动安装主包和 inductor-devel 两条路径均通过张量与反向传播测试。没有从空根重装系统。
- 两条路径分别执行 dnf5 remove --no-autoremove python-torch 后，空 torch 目录消失，Python 3.15.2 的 find_spec("torch") 返回 None，导入触发 ModuleNotFoundError。另放入用户文件再卸载，目录中只保留该文件，SHA256 未变，Python 将目录识别为命名空间。三组卸载前后的 127 件基础包清单均一致。
- 证据见 tmp/rocm714-py315/torch7-cpu-dnf/work/run2。161 项检查通过，范围限 x86_64 CPU，不含 ROCm 与 riscv64。

## 2026-12-13 19:08 CST Torch 修订 7 的 x86_64 CPU 原生验证

- OBS 记录 18:57:59 构建完成。2.15.0-7.1.nor 四包验签通过，主包和 inductor-devel 共同管理 torch 父目录。与修订 6 比较，227 项实际构建依赖相同，14,771 个非目录条目没有增减，头文件、库和测试程序摘要相同。2,562 对 Python 字节码仅时间戳变化。独立 ATenConfig 仍含无效的打包临时路径和空库列表，开发接口使用 find_package(Torch)。
- 未安装 Torch CMake 开发包时，37 个原生程序通过 1,087 项测试，与修订 6 逐项一致。另跑 test_shim，无需 LD_LIBRARY_PATH，9 项全部通过。共 38 个程序、1,096 项测试。
- 补入同版 devel 和声明的依赖后，GCC 16.2.0 与 CMake 4.4.5 下四个消费者的配置、构建、运行均成功。ATen 与 c10::Semaphore 探针输出 [5, 7, 9]，c10d 的 logging、error、TraceUtils 探针均通过，未手工链接 fmt。前后 CMake 配置摘要相同。
- 证据见 tmp/rocm714-py315 下的 torch7-first、torch7-cpu-delta 和 torch7-cpu-native。此处仅计 x86_64 CPU 快速验证，不计 ROCm 或 riscv64 最终验收。

## 2026-12-13 17:49 CST RISC-V Triton 无 NumPy 的 CPU JIT

- 去掉 NumPy 和 OpenBLAS，保持 Torch 缺席，改用 Python 标准库提供缓冲与参考值。加法、矩阵乘、正弦三例全部通过，两组尾部哨兵保持不变。两次独立运行中三个内核目标文件和三个启动库的 SHA256 分别完全相同。七件 RPM 独立验签通过，3,470 项文件摘要一致。证据见 tmp/rocm714-py315 下的 triton-rv-stdlib 与 check-174912。
- 范围为 QEMU 用户态下的 CPU JIT。解释器和内部测试模块仍直接导入 NumPy。手工组装环境使用 numactl 4.15，仓库求解为 4.16，未验证完整 92 包安装事务。x86_64 快速验证仍待两项 Torch 构建，riscv64 最终验收仍待 Torch 双风味和 llama.cpp ROCm 版，尚未使用 SG2044 或 GPU。

## 2026-12-13 17:43 CST RISC-V Triton 默认工具发现与 CPU JIT

- 在独立组装的只读 /usr 中，Python 3.15.2 使用主线 Triton 3.9.0-2.1。PATH 只有 /usr/bin，未指定 LLVM、Buddy、编译器或动态库位置。LLVM 工具从 Buddy 私有目录解析，Buddy 和 g++ 由 PATH 找到。补齐 Base 原有的 lp64d 链接后，重新组装并从空缓存运行，259 元素带掩码加法、16×16 矩阵乘法和 131 元素正弦均与 NumPy 参考一致。
- 独立核签九件 RPM 并核对 4,798 项文件摘要，全部通过。三个 RISC-V 目标文件各自对应一个含相同内核名与 Python 初始化符号的启动库。证据见 tmp/rocm714-py315 下的 triton-rv-default-jit 和 check-174319。
- 本次使用额外的 NumPy 和 OpenBLAS，没有安装 Torch。默认求解清单未含这两个额外包，无 NumPy 的运行需单独验证。尚未进行真实安装事务、SG2044 或 GPU 测试。OBS 仍有五项构建中，未出现失败项。

## 2026-12-13 17:24 CST RISC-V Torch ROCm 依赖联载与下游预检

- 六个数学运行库和其他依赖已在同一份独立前缀中联载。31 项动态链接检查通过，同一进程加载的 29 个库都能按映射路径及 SHA256 追溯到相应 RPM。全目录扫描的 94 个标记中，10 个是 GPU 代码对象，83 个 Python 扩展与 LLVMPolly 所需符号分别能在 Python 和 LLVM 库中找到。没有逐个运行这些扩展。
- 核实 24 项 CMake 能力的提供者，独立复验 28 个完整 RPM 的签名及摘要。MIOpen 开发包另计，仅核实签名头和前段的九个头文件及配置文件。abseil-cpp-devel 已声明同版 abseil-cpp-testing 依赖。
- 按 x86_64 修订 6 的实际导出清单，在 RISC-V 纯 C++ 工程中复测 15 个外部目标。未显式查找 hipFile 或 RCCL，仍能完成严格链接和运行。它们由 Torch 内部使用，未出现在公开链接清单中。当前保留安装侧查找逻辑，待修订 7 实物复核。
- 17:21 OBS 快照中，x86_64 已成功 39/41，riscv64 已成功 36/39。两架构 Torch CPU、ROCm 和 RISC-V llama.cpp ROCm 均在构建。上述结果仅覆盖依赖，未验收修订 7 实物，未使用 GPU 或 SG2044。工作区证据见 tmp/rocm714-py315 下的 torch7-rv-rocm-preflight、check-170317、torch7-rv-sdk-preflight 和 check-172127。

## 2026-12-13 16:58 CST RISC-V hipSOLVER 与应用依赖预检

- OBS 架构级作业历史确认 hipSOLVER 修订 4 的第二次构建于 16:31:12 成功，耗时 284 秒。运行包和开发包均为 7.14.1-4.2.nor，签名通过，头摘要符合 Torch 修订 7 预解析。QEMU 沙盒中的 CMake 消费者已严格链接，使用本轮 rocSOLVER 8.1 和 rocBLAS 8.1。GesvdjInfo 创建、销毁均成功，无设备时创建句柄返回 6。开发包依赖 rocSPARSE，没有要求 hipSPARSE。
- AMD SMI 开发包的 CMake 版本为 26.5.0.99999。补入已声明的 libmnl 后，C 和 C++ 程序均得到库版本 26.5.0。独立复验 15 件沙盒输入的签名通过。amdsmitst 和 hipsparse-bench 只核实动态库解析。
- 本地 71 件已验签的 RISC-V RPM 配合四仓元数据，DNF5 单独求解 hipSOLVER 主包和开发包分别选出 71 件和 79 件。数学库、MIOpen、RCCL 与 Triton 联合求解选出 135 件。含两个 Lt 开发包的组合选出 114 件。两种组合的 MIOpen 都使用主线公开仓原有 hipBLASLt 12.1。排除主线仓时可能回落到未验证的 7.2.4。新索引发布后要复查实际选包。本轮未安装，未纳入 MIOpen 开发包。
- 16:56 的 OBS 快照中，x86_64 成功 39/41，riscv64 成功 36/39。两架构的 Torch 双风味和 RISC-V 的 llama.cpp ROCm 仍在构建。未进行 GPU 或 SG2044 测试，riscv64 最终验收仍待完成。工作区证据见 tmp/rocm714-py315 下的 rv-hipsolver4-next、rv-smi-sdk、check-164108、check-165118 和 check-165658。

## 2026-12-13 16:46 CST RISC-V 应用构建依赖与主机接口

- riscv64 的 Torch 修订 7 CPU、ROCm 及 llama.cpp 修订 6 ROCm 分别安装 225、289、171 件构建依赖。按构建日志逐条核对，名称、版本和发行号均与 16:34 的预解析一致。两项 ROCm 构建均通过 Clang 23.1.5 的 HIP ABI 检查和 CMake 生成。Torch 已启用 ROCm、NCCL 和分布式支持。llama.cpp 已开始用 HIP 编译四种 GPU 目标。构建和发布仍在进行。
- rocSOLVER 8.1 与 hipBLAS 2.2 的 RISC-V 运行包及开发包已验签。沙盒 CMake 严格链接与主机接口通过，缺设备时创建句柄均返回 6。hipBLAS 直接依赖 librocsolver.so.0，程序加载的是新库。应用验证用的八件运行包与两个应用的预解析相符。rocSOLVER 两架构的 1,069 项公开接口相同，四种 GPU 各 247 对设备对象的内核名相符。部分机器码有差异，未验证 GPU 数值。
- x86_64 快速验证中，已发布的修订 6 ROCm 开发组共 198 件，包含原运行组的全部 169 件。另加四件构建工具，202 件签名、摘要和大小均通过。独立解包后，纯 C++ 下游张量与 fmt 通过，在查找 Torch 前后分别启用 HIP 都能编译链接出 gfx1100 对象。该结果不覆盖修订 7。
- 证据见工作区 tmp/rocm714-py315 下的 check-164108、rv-solver8-next、rocsolver8-payload、torch6-rocm-sdk-closure。未访问 SG2044 和 GPU，riscv64 最终验收仍待完成。

## 2026-12-13 16:34 CST RISC-V 数学库构建完成，两个 ROCm 应用开始编译

- riscv64 启用的 39 项中 36 项成功。rocSOLVER 8.1、hipSOLVER 4.2、hipBLAS 2.2 依次完成。后两者的实际构建环境均选用本轮 rocSOLVER 8.1。Torch CPU、Torch ROCm 和 llama.cpp ROCm 均在构建，没有等待依赖或失败项。两个 Lt 包继续仅在 riscv64 暂停。
- 已核实两个 ROCm 应用的日志头。llama.cpp 为修订 6，Torch 为修订 7。RISC-V Torch ROCm 的 289 项预解析与推送前相比，变动仅为上述三种数学库及配套开发包。仍须在构建结束后核对实际依赖和签名产物。
- 复核 16:19 的 RISC-V 清单，66 件中已有 65 件核实签名、摘要和来源。7 件与公开仓一致，58 件未匹配公开索引。MIOpen 开发包缺完整载荷。该清单早于三种数学库成功。修订 7 的 RISC-V Inductor 前置测试中，30 件依赖通过验签，Python 3.15.2 下的 GCC 16 与 OpenMP 扩展和独立程序求和均为 5050。尚未验证 Torch 实物。
- x86_64 快速验证中，修订 6 的 ROCm 主包按公开四仓求解得到 169 件，全部验签。独立解包后，22 项 Python 冒烟和 CPU fullgraph 算例通过。修订 7 两个风味均通过 CMake 配置，正在编译。
- 证据见工作区 tmp/rocm714-py315 下的 check-163122、rv-manifest-1619 和 torch6-rocm-closure。未进行 GPU 或 SG2044 真机测试，RISC-V 最终验收仍待完成。

## 2026-12-13 16:26 CST Torch 双风味公开仓验证和目录修复

- 16:19 的 x86_64 公开快照中，41 项全部成功，92 个非源 RPM 均通过签名、主索引摘要、文件长度和 DISTURL 核对。Torch 两种风味各四件，版本为 2.15.0-6.1.nor。riscv64 已成功 33/39，当前成功目标产生的 66 件二进制中仅 7 件与旧公开索引匹配。验签台账见工作区 tmp/rocm714-py315/check-161906 和 publication-1619。
- x86_64 Torch ROCm 修订 6 的 292 项实际构建依赖摘要与预解析一致。头文件包承接 9,453 个 include 文件，内容及权限与原开发包一致。仅安装主包与头文件包时，Python 冒烟通过 22 项，按进程映射确认加载 hipFile 和 RCCL。62 个 MIOpen 引用均可在两个架构的实际库中找到。原生 CPU 测试通过 1,085 项，另有 9 项 test_shim 测试在无额外库路径时通过。
- 七项 CMake 验证符合预期，覆盖普通 C++、启用 HIP 的先后顺序、未指定 ROCM_PATH、缺失 hipSPARSELt 等场景。普通 C++ 能直接链接 fmt 并运行张量计算。Clang 23.1.5 通过 HIP 编译器识别和 ABI 检测，成功离线编译链接 gfx1100。使用包内 CMake 导出参数编译四个 Torch 和 ATen 入口均通过，均未引入 GCC 16 拒绝的低精度向量头。直接包含 hipSPARSELt 完整头的 GCC 限制仍存在。未测 GPU 执行。
- 新鲜四仓按主线、Python 重建仓、Python 仓、openruyi 的优先级 10、20、30、40 进行 DNF5 预演，15 项全部可解。仅安装主包时 CPU 117 件、ROCm 169 件，加开发包后分别为 126 和 198 件。单用主线和 openruyi 仍不能满足 Python 3.15 相关依赖。详见 torch6-rocm-python、torch6-rocm-native、torch6-rocm-sdk、public-x86-solve6。
- RISC-V Torch CPU 在 15:33 换机重新开始。考虑到 x86_64 修订 6 已完成存档，RISC-V ROCm 尚未开建，16:21 推送 c3a8ac35082b6ffe82fae9fe1703faea35fe7564，仅为头文件包增加父目录归属。16:24 核实 OBS 修订 7 展开摘要 f0d0e2cf4fd7caa8a8d7aee0a76264eb，18 个配方文件和源码归档相符。四组依赖预解析均未改变，无新增调度限制。复核时三个旧预解析摘要日志被同名覆盖，已按保留的两轮原始 XML 重新比对，见 torch7-release/recheck-prior.log。
- 16:26 的构建状态仍处于切换期。RISC-V CPU 日志属于修订 6，rocSOLVER 已结束编译，尚待 OBS 确认。后续逐架构、逐风味重新查验修订 7 的真实包、共同目录归属及卸载行为。仍未完成 riscv64 最终验收，未访问 SG2044。

## 2026-12-13 14:07 CST RISC-V hipSPARSE 和下游依赖

- 从架构级作业历史核实，hipSPARSE 修订 5 的第二次作业于 09:37:14 成功，耗时 758 秒。运行包和开发包均为 7.14.1-5.2.nor.riscv64，验签通过。QEMU 沙盒中，使用本轮 rocBLAS 8.1 和 rocSPARSE 5.1 严格链接成功，矩阵描述符创建和销毁均返回 0。
- 已暂停重建的 hipSPARSELt 复用旧包。补齐 hipSPARSE 开发头后，Clang 23 主机模式配合 `-Wno-c++11-narrowing` 可编译完整头，直连和 CMake 消费者均返回 0.2.9。GCC 16 拒绝 HIP 低精度头中的 3 和 6 分量向量声明，保留此限制。未测 GPU。
- x86_64 成功 40/41。Torch ROCm 修订 6 于 13:32 更换构建槽后重新编译，源摘要和 292 个依赖摘要均未改变，尚无失败记录。riscv64 成功 33/39，Torch CPU 和 rocSOLVER 构建中，hipBLAS 和 hipSOLVER 等待 rocSOLVER，两个 ROCm 风味的应用仍在等待数学库。两个 Lt 继续仅在 riscv64 暂停。
- 工作区证据见 tmp/rocm714-py315 下的 rv-hipsparse5、check-140157 和 check-140724。尚未完成 RISC-V 最终验收。

## 2026-12-13 13:15 CST RISC-V MIOpen 运行包和 Torch 构建依赖

- 13:10 的 OBS 快照中，x86_64 成功 40/41，Torch ROCm 修订 6 正在编译。riscv64 成功 33/39，Torch CPU 和 rocSOLVER 正在编译，四项等待依赖，另两个 Lt 包保持暂停。RISC-V Torch CPU 从 10:47 开始的构建日志对应修订 6，先前修订 5 未取得终态。
- RISC-V MIOpen 修订 9 实际构建使用 hipBLASLt 12.1、rocBLAS 8.1 和 rocRAND 5.1。运行包验签通过。QEMU 用户态沙盒中，五个头均可编译，CMake 消费者返回 3.5.2，无设备时创建句柄返回 7。源码扫描得到的 59 个接口可链接。x86_64 Torch ROCm 修订 5 的实际动态库还引用六个额外的描述符接口，RISC-V MIOpen 已导出这六项。
- 13:17 补验使用已核对摘要的 Torch 2.15.0 源码。源码中可找到 65 个 MIOpen 接口名，其中三个只在注释中出现，另外 62 个均由 x86_64 Torch ROCm 修订 5 动态库实际引用。两架构均用 openRuyi GCC 16.2 严格链接并立即绑定全部 65 个地址。后续仍需按 RISC-V Torch 新包复核实际引用。详见工作区 tmp/rocm714-py315/miopen-abi-union 和 check-131616。
- RISC-V Torch ROCm 预解析中的 MIOpen 主包及开发包已由 7.1 更新至 9.1，两者的头摘要标识均与对应 RPM 一致。待补的数学库为 rocSOLVER、hipBLAS 和 hipSOLVER。实际构建依赖仍需以完成时的 _buildenv 复核。
- 开发包有 316 MiB 可复用分片。签名头列出的 44 个常规文件摘要与已验证的 x86_64 文件逐项相符。RISC-V 分片中仅五个头和四个 CMake 文件完整，首个数据库只收到部分内容。待公开仓发布后续传并核验完整包及 35 个数据库。未做 GPU 或 SG2044 验证。
- 工作区证据见 tmp/rocm714-py315 下的 check-123626、rv-miopen9、check-131013、rv-miopen9-full 和 check-131441。

## 2026-12-13 12:29 CST x86_64 仓库取包顺序与 ROCm 开发依赖

- 在已验签的四个公开仓快照中，DNF5 同优先级按名称求解时，两个风味的 Torch 均选中 Python 重建仓的 2.15.0-21.2.nor，Triton 也选中该仓的 3.9.0-8.2.nor。仅在该仓排除同名包后，Triton 又选中 openruyi 的 3.9.0-7.1.or。
- 按 ROCm 主线、Python 重建仓、Python 仓、openruyi 依次设置优先级 10、20、30、40，CPU 和 ROCm 两组联合求解均选中主线 Torch 2.15.0-5.1.nor、Triton 3.9.0-2.1.nor 和 llama.cpp 1.1.1-6.1.nor。仅钉三个包的版本会改变 LLVM 的解析结果。仅做命令级预检，未改系统配置。
- 用修订 5 实际记录预演 Torch ROCm 修订 6，补入头文件包要求的编译器、Python 和 SLEEF 开发头后，运行组由 146 件增至 168 件。开发组 197 件，包含全部 24 项 CMake 依赖，miopen-devel 仅在开发组。预演未计入独立的 inductor-devel 实包，待新包复核。
- 本次仅做 x86_64 离线求解。仓库别名、复现命令和逐包来源见工作区 tmp/rocm714-py315/check-122725/solve/RESULT.md。未完成 RISC-V 最终验收。

## 2026-12-13 12:21 CST Torch 卸载后的目录归属

- 主线本地候选只在两个风味共用的 `%files inductor-devel` 增加 `%dir %{python3_sitearch}/torch`，使主包和头文件包共同管理父目录。未增加卸载脚本。两架构、两风味展开后仅此一行变化，构建依赖与约束不变。SPEC 检查、pre-commit、16 个补丁顺序应用和两风味准备构建均通过。
- x86_64 上模拟包的 104 项检查通过，目录内有用户文件时会保留。另将修订 6 的已验签头文件包在隔离目录重打，原有 9,511 项文件记录的属主、模式、大小、摘要和标志逐项不变。新增父目录记录，和主包的记录同为 root:root 0755。除父目录外没有重叠。仅该实验件未签名，未向外分发。
- 使用三件原包及实验头文件包，在离线 DNF5 中分别安装两件套和四件套。两种组合均可运行张量计算，卸载后 `torch/` 消失，Python 3.15.2 的 `find_spec("torch")` 返回 None，127 个基础包均保留。全载荷实验通过 79 项检查。修订 6 的正式包仍有残留问题，新修订需另验。
- 12:21 的 OBS 快照中 x86_64 成功 40/41，Torch ROCm 正在编译。riscv64 已成功 32/39，Torch CPU、MIOpen 和 rocSOLVER 构建中，四项等待依赖，两个 Lt 继续暂停。为保留当前修订的构建和验收机会，目录修复暂未推送。RISC-V 最终验收未完成。
- 工作区证据见 tmp/rocm714-py315 下的 torch6-dir-owner/work/run5、torch6-dir-full/work/run2、torch-check-install/dir-owner 和 check-122116。

## 2026-12-13 12:10 CST Torch CPU 的签名校验、回滚和卸载

- 在上轮已升级环境的独立副本中，DNF5 开启 RPM 包签名检查，本地仓元数据未签名。7 个实际 RPM 均已独立验签。缺钥时降级被拒，包清单不变。导入已核对的 home 公钥后，`dnf5 downgrade --allowerasing python-torch python-torch-devel python-torch-test` 将修订 6 四包降至修订 5 三包，移除 inductor-devel。按同样三个包名升级时自动补回 inductor-devel。两次头文件清单一致，归属随版本迁移，矩阵乘法和反向传播均通过。
- `dnf5 remove --no-autoremove python-torch` 移除了四个 Torch 包，保留全部 127 个基础包。主包先于 inductor-devel 移除，留下空的 `site-packages/torch` 目录。Python 3.15.2 将其识别为命名空间包，`import torch` 仍可成功，但没有 `torch.tensor`。在独立副本中仅移除空目录后，`find_spec("torch")` 返回 None。卸载后仍可能误判 Torch 可用，待复核父目录归属。
- OBS 状态接口已恢复。12:08:45 的快照显示 x86_64 成功 40/41，riscv64 成功 32/39，另有两个 Lt 暂停。暂无失败，RISC-V 最终验收未完成。工作区证据见 tmp/rocm714-py315 下的 torch6-cpu-rollback/work/runs/run1 和 check-120845。

## 2026-12-13 12:03 CST Torch CPU 安装、升级与开发接口

- x86_64 快速验证中，DNF5 在预置依赖的隔离根内实际安装了 Torch CPU 主包，自动补入同版 `python-torch-inductor-devel`，未安装 CMake 开发包。另一隔离根从 2.15.0-5.1.nor 的主包、开发包及测试包升级到 6.1.nor，自动增加头文件包。新装和升级后分别核对了 14,590 和 14,771 个非目录文件，内容和唯一归属均与 RPM 一致。9,265 个头文件归 inductor-devel，30 个 CMake 文件归 devel。两个环境都通过矩阵乘法和反向传播检查。已装旧版测试包时，升级仓还必须提供匹配的新版测试包。
- 事务前隔离验签 134/134 通过。上述两轮用已解包的依赖和 `rpm --justdb` 初始化基础环境，在本地仓关闭 DNF 包签名检查后提交 Torch 事务。另从空根安装全部 117 件时，用户命名空间无法为 `/var/spool/mail` 设置属主，filesystem 与 ca-certificates 安装失败，只装入 115 件。空根全量安装未通过。
- 按四个公开仓的元数据和本地修订 6 实物，DNF5 求解 `python-torch-devel cmake ninja` 选出的 130 件与独立解包根逐件相符，包括运行所需的 117 件、开发接口增加的 9 件和构建工具 4 件。只指定 Torch_DIR，四个 C++ 示例均编译、链接、运行通过，三个 c10d 示例无需自行链接 fmt。
- riscv64 的 Torch ROCm 修订 6 验收入口通过 26 项防误用检查，12 个补充 RPM 已验签。对照构建预解析，六个数学运行库中已匹配 rocBLAS 和 hipSPARSE，仍需 hipBLAS、hipSOLVER、rocSOLVER 和 MIOpen。实际验收须与构建完成后的 `_buildenv` 对账。该项只完成准备。
- 12:02 的 x86_64 公开仓索引与 10:30:14 已验签版本一致，尚无 Torch 修订 6。本轮 OBS 状态接口超时，最后可核实的 11:52 快照中 x86_64 成功 40/41，riscv64 成功 32/39，两个 Lt 继续暂停。RISC-V 最终验收未完成。
- 工作区证据在 tmp/rocm714-py315 下的 torch6-cpu-transaction/runs/run3、check-120204、torch6-cpu-sdk-closure/runs/run3、check-115229 及其 rocm-review 子目录。

## 2026-12-13 11:42 CST Torch CPU 的实际运行依赖

- 按 DNF 空根求解清单逐件比对并复算 117 个 RPM 的 SHA256 和大小。两件为 OBS 新构建的 x86_64 Torch CPU 修订 6 主包和 inductor-devel。其余 115 件来自公开仓，其中 openruyi 86 件、Python 重建仓 19 件、Python 仓 10 件。隔离验签全部通过。未使用其他环境的动态库。
- 在只有上述 117 件的独立解包根中，按 binutils 的实际布局补上 ld 选择链接并用根内 ldconfig 生成缓存。Python 3.15.2 下 20 项检查和 6 个 Inductor 完整图算例全部通过。生成代码使用 AVX512-VNNI 和公开仓 SLEEF 3.9.0-2.42.or。没有安装 Torch CMake 开发包、Triton、Buddy 或 NumPy。导入时提示缺少可选 NumPy，未测试与 NumPy 的互操作。此轮未运行 RPM 安装脚本。
- x86_64 已成功 40/41，仍在构建 Torch ROCm。riscv64 已成功 32/39，Torch CPU 进度 574/1947，MIOpen 517/620，rocSOLVER 37/260。四个目标等待依赖，两个 Lt 维持暂停。尚未完成 RISC-V 最终验收。
- 证据位于工作区 tmp/rocm714-py315 下的 torch6-cpu-closure/runs/run7 和 check-114204。

## 2026-12-13 11:30 CST Torch 与 Triton 联测及 ATen 使用方式

- x86_64 的 Torch CPU 2.15.0-6.1.nor 主包与同版 inductor-devel 在没有 Torch SDK、测试包或 Triton 的环境下通过 20 项 Python 检查。另在独立环境加入 Triton 3.9.0-2.1.nor 和 Buddy 0.1.4-7.3.or，将 Torch 张量直接传给 Triton CPU 内核。长度 259、65、64、1 的向量加法结果均正确，输出末尾的 64 个保护元素均未被改写。新缓存含两个 x86-64 启动库。此项与 Inductor 的 C++ 代码生成分开计数。
- C++ 下游按上游文档使用 `find_package(Torch REQUIRED)` 和 `TORCH_LIBRARIES`。实测上游 ATen 安装示例的原始 main.cpp 可链接并输出 3×4 全 1 张量。独立 `ATenConfig.cmake` 还存在空的 `ATEN_LIBRARIES`，仅修复头文件路径后示例仍无法链接。未采用该局部补丁，独立 ATen 入口不计通过。
- 11:30 的 OBS 快照中 x86_64 成功 40/41，Torch ROCm 正在编译 HIP 对象。riscv64 启用目标成功 32/39，MIOpen、rocSOLVER 和 Torch CPU 正在构建，四个目标仍在等待依赖。两项 Lt 保持暂停。RISC-V 最终验收未完成。
- 本节证据位于工作区 tmp/rocm714-py315 下的 torch6-cpu-python、torch6-aten-scope、torch6-aten-usage 和 check-113012。

## 2026-12-13 11:25 CST Torch 修订 6 的 x86_64 CPU 实物验证

- CPU 修订 6 在 11:14:06 完成构建。四个 2.15.0-6.1.nor 二进制包签名和源码摘要均已核实，实际构建环境的 227 项依赖摘要与预解析一致。对比修订 5 的非目录文件，没有路径丢失。9,265 个文件从 devel 迁到 inductor-devel，摘要、权限均不变。最初统计的 9,506 条记录中含 241 个子目录。新增的三项是新子包的许可证与 NOTICE。
- 只解包主包和 inductor-devel，未装 Torch CMake SDK、Triton 或 Buddy。Python 3.15.2 上的 Inductor 完整计算图编译和执行通过 6 例，包含逐点归约与 sin、cos、exp，未发生计算图中断。选择 AVX512-VNNI，生成的两个内核库都引用 SLEEF 向量函数。公开仓 SLEEF 3.9.0-2.42.or 与构建版 2.43.or 的头、机器代码段和 4,698 项动态导出记录一致。
- 37 个原生程序共 1,087 项通过，另有 test_shim 的 9 项直接运行通过。未设 LD_LIBRARY_PATH，加载器从 torch/bin/../lib 解析依赖。用 GCC 16.2 和 CMake 4.4.5 指定 Torch_DIR，四个只链接 Torch 的下游项目全部编译、链接、运行成功，覆盖 ATen、c10::Semaphore 和 c10d 日志、异常及追踪头文件。单独调用 find_package(ATen CONFIG) 在两个修订上都指向 OBS 构建目录，须与正常的 find_package(Torch) 路径分开处理。
- 使用本地修订 6 四包和已验签的四仓元数据，DNF 空根求解只点名主包时选出 117 件，自动包含同版 inductor-devel、GCC C++、Python 开发包和 SLEEF 开发包。指定 Torch devel 后增加 9 件，合计 126 件。升级求解也会补入 inductor-devel。未提交实际安装或升级事务，仍须在公开仓更新后复核。省去两个 Python 3.15 配套仓会缺少 Python ABI 和 7 个 Python 依赖。
- 11:19 快照中 x86_64 已成功 40/41，Torch ROCm 编译到 1247/2592。riscv64 已成功 32/39，Torch CPU 编译到 336/1947，ROCm 风味仍等待 hipBLAS、hipSOLVER、MIOpen 和 rocSOLVER。两项 Lt 继续暂停。RISC-V 公开仓快照仍为 11 月 14 日，只有使用本地已验签的 Triton 和 llama.cpp CPU 包并加上 Python 配套仓后，二者组合的 95 件依赖才可解析。RISC-V 最终验收尚未完成。
- 证据位于工作区 tmp/rocm714-py315 下的 torch6-first、torch6-config、torch6-inductor/ACTUAL.md、torch6-cpu-native、torch6-cpu-solve 和 public-rv-solve。

## 2026-12-13 10:46 CST 修订 5 发布核验与 Torch 安装修订

- x86_64 的 41 个目标均已成功，公开仓库 10:30:14 的签名索引含 90 个二进制 RPM。逐件复算 SHA256 并核对 DISTURL、OBS 源码摘要和签名，90/90 通过。MIOpen 开发包通过公开地址续传，44 个常规文件含 35 个数据库文件均与 RPM 清单一致。此批 Torch 是修订 5。
- 公开仓依赖解析测试中，主线与 openruyi 两仓能满足 llama.cpp 两个风味的主包和开发包。Torch 与 Triton 需要额外启用 home:misaka00251:python:rebuild 和 home:misaka00251:python 的 amd64 仓库，才有完整的 Python 3.15 依赖。加入后 12 种组合均能求解，未向宿主安装。
- x86_64 Torch ROCm 修订 5 通过 22 项无设备检查。系统 RCCL 和 hipFile 均实际加载。另有 1,085 个 CPU 测试通过。test_shim 单独启动仍缺库。原始 CMake 配置缺 13 个目标，临时重放安装修复后 16 个目标全部可见，纯 C++ 消费者和两种 HIP 启用顺序通过严格链接。将 rocRAND、elfutils 和 libelf 换为实际构建时的修订后，22 项检查再次全部通过。
- riscv64 的 39 个启用目标中 32 个已成功。MIOpen、rocSOLVER 和 Torch CPU 在编译，hipBLAS、hipSOLVER、llama.cpp ROCm、Torch ROCm 等待依赖。两个 Lt 继续暂停。公开仓库仍为 11 月 14 日版本，仅 7 个二进制与当前成功产物匹配。尚未完成最终验收。
- riscv64 Triton 修订 2 的构建历史完成时间为 06:47:12。早期轮询 URL 错误，52 次 404 均不作时间依据。10:30 后取件时的历史、环境、源码及二进制清单均与 06:47 快照逐字相同。实际签名包在 RV64 沙盒内通过加法、矩阵乘法、正弦三项 CPU JIT 数值测试，并生成 4,832 字节 gfx1100 HSACO。清空路径提示后 7 个工具的默认查找与版本调用也通过。未连接 SG2044，未执行 GPU 负载。
- Torch 的修订 5 在 RISC-V 上于 09:26:16 更换 worker 重新编译，10:35 进度 611/1947。两个 x86_64 风味的修订 5 包与实测证据已保留。将头文件分包、SDK 依赖、CMake 导出和 test_shim 路径合并为一次更新，避免多轮重启。仅向 main 推送 python-torch 四个文件，提交为 a426fb50d24fecbc814946f4bde15bed82c24bb1，GitHub Actions 49057724893 成功。修订 6 的展开源码摘要为 b24ff6b528f56a93157fc2646af70ddd。18 个文件和源码归档、四组构建依赖与预解析均相符。更新后 x86_64 两个风味与 riscv64 CPU 均已进入构建，riscv64 ROCm 仍等依赖。修订 6 的四包实物须单独验收。
- 证据位于工作区 tmp/rocm714-py315 下的 check-103511、publication-1035-fixed、public-x86-solve、miopen-public-x86、public-x86-extras、torch5-rocm-accept、torch-rocm5-sdk、torch-rocm5-test、torch-rocm5-exact、triton-rv-rpm、triton-rv-default 和 torch6-release 目录。

## 2026-12-13 07:35 CST RISC-V rocBLAS 成功与 Torch 安装方案

- riscv64 已成功 31/39。rocBLAS 修订 8 的构建环境含 Python 3.15.2、Joblib 1.6.0、Tensile 7.14.1 和 Clang 23.1.5。主包和开发包 7.14.1-8.1 均已验签。七个下游目标均已解析到新版运行库。rocSOLVER、hipSPARSE、MIOpen 已进入调度队列，hipBLAS 和 hipSOLVER 等待 rocSOLVER。llama.cpp 和 Torch 的 ROCm 风味仍等依赖。Torch CPU 编译到 1697/1947。两个 Lt 继续暂停。
- x86_64 快速验证已有 40/41 构建成功。Torch ROCm 修订 5 编译到 1575/2592。保留在途构建，安装修复仍在本地，尚未触发新修订。RISC-V Torch ROCm 的预解析中 numactl 已从 4.17.or 更新到 4.18.or，两版分开保存，取件时应按实际构建环境核对。
- 本地方案采用独立的 `-inductor-devel`，主包与头文件包双向锁定同架构同版本。默认安装将增加 C++ 编译器和 Python 开发头。完整 CMake 依赖由 `-devel` 引入。此功能分包与通用规范中头文件归入同名 `-devel` 的字面要求有差异，向上游提交时需说明并评审。
- 使用修订 5 的实际头文件和模拟 RPM 在隔离环境中执行 DNF5 事务，120 项断言符合预期。升级和降级后 9,265 个头文件均只有一个归属。切换风味并保留开发接口可在同一条 `dnf5 install --allowerasing` 命令中指定新主包和新开发包。如需测试包也应一并指定。仅交换主包会移除原开发包和测试包。缺少 SLEEF 时，新装和升级均被拒绝，旧版安装状态不变。
- x86_64 修订 5 主包叠加同版头文件，使用构建时的 SLEEF 3.9.0-2.43.or。逐点计算、归约和 sin、cos、exp 三组尾块结果均符合容差，图中断为零。有 sleef.h 时选择 AVX512-VNNI，生成核通过已载入的 libsleef 解析三个向量函数。无该头时回退到标量。保留仅 x86_64 的 `pkgconfig(sleef)` 依赖。以上仍须用新四包实物复验。
- 证据见工作区 `tmp/rocm714-py315/` 下的 `check-073456/`、`torch-header-lock/`、`torch-dnf-final/work/final2/logs/summary.txt`、`torch-sleef-exact/` 和 `torch-check-install/20261213-072750/`。

## 2026-12-13 07:18 CST Torch ROCm 换机复核与安装风险

- x86_64 已成功 40/41。Torch ROCm 在 06:07:53 换机后仍构建修订 5，展开源码、构建参数和日志头中的摘要均为 `7210e90f662bb08a15a9ac5bba363fb1`。Clang 23.1.5 的 HIP 编译器及 ABI 探测通过，检测到 hipFile 0.3.0、AMD SMI 26.5.0.99999 和 RCCL 2.30.4。USE_CUFILE、USE_NCCL、USE_SYSTEM_NCCL 均为 ON。07:16 快照已编译到 HIP 对象 1538/2592。
- riscv64 已成功 30/39。Torch CPU 编译到 1608/1947，rocBLAS 到 482/485，7 项等依赖，两个 Lt 保持暂停。公开仓库两架构签名与索引摘要通过，元数据时间仍为 11 月 14 日。
- RISC-V 沙盒清除了旧 rocBLAS 的影响。独立前缀中 60 个 RPM 和补取的 9 个系统包验签通过。68 个包与构建预解析版本和摘要一致，另含运行依赖 python-dill。13 个新增共享库成功加载。两个 MAGMA 库的未解析符号均属于 hipBLAS 和 hipSPARSE，rocSPARSE 还需要 rocBLAS。缺失的六个新运行包为 rocblas、rocsolver、hipblas、hipsparse、hipsolver 和 miopen。
- x86_64 私有 RPM 事务模拟的 36 个场景符合各自预期，覆盖升级、缺包、错架构和跨风味互斥。保留新头文件包再降级到旧开发包会造成重复归属。独立审查还指出按通用规范的字面要求，头文件应归入同名 -devel。后续核实功能分包和双向版本锁，再决定是否采用 -inductor-devel。本地候选尚未推送。
- 证据见工作区 `tmp/rocm714-py315/` 下的 `check-071644/`、`pub-index-071815/`、`torch-rocm-rv-base/`、`torch-rv-extras/`、`torch-header-transaction/`、`torch-binary-audit/` 和 `torch-install-review/`。

## 2026-12-13 06:47 CST RISC-V Triton 构建成功，Torch 安装问题本地复测

- riscv64 已成功 30/39，Triton 修订 2 的构建历史、环境和源码均为 `201f18067044d910972805b311ce1bb3`，Git 提交 `64d4070`。构建测试 50 项通过、5 项预期失败、246 项排除。构建所用 Buddy 0.1.4-7.1 和 Python 3.15.2 的包摘要与沙盒预备件一致。Triton 实物的签名和 JIT 运行另行核实。Torch CPU 和 rocBLAS 仍在构建，另有 7 项等待依赖。x86_64 已成功 40/41，Torch ROCm 在构建。
- x86_64 主线 Torch CPU 修订 5 与 Triton 共存时，单装 Torch 主包运行 torch.compile 的 Inductor 后端缺少 cpp_prefix.h。仅补同版 torch/include 后，三个长度的逐点计算与归约均与 eager 一致，图中断数为零，产生三个 C++ 共享库。此项与直接调用 Triton 的 JIT 测试分开计。
- 本地候选以同架构、同版的 -inductor-devel 提供整个头文件树并引入 gcc-c++ 和 Python 开发头。完整 SDK 的 CMake 依赖保留在 -devel。按修订 5 清单模拟重新分配文件，消除了两个重复的目录条目，未丢文件。另将 fmt 的安装接口加到 torch_cpu_library，修订 5 导出配置模拟中的四组 C++ 消费者均通过。ROCm 配置的 8 个场景用历史包预演，仍须以主线 RPM 严格链接复测。
- 本地通过静态检查、仓库钩子、16 个补丁顺序应用、两风味双架构展开及两风味源码准备。OBS 预解析显示两架构均有 GCC 16.2.0 和 Python 3.15.2 开发文件，四个构建环境的包及摘要与当前主线一致。尚未推送候选，未完成发布或 GPU 验收。
- 证据见工作区 `tmp/rocm714-py315/` 下的 `check-064719/rv-triton/`、`torch-inductor-headers/`、`torch-fmt-install/`、`torch-config-replay/` 和 `torch-check-install/RESULT.md`。

## 2026-12-13 06:36 CST RISC-V 默认插件路径与 Torch 开发包依赖

- 在只读 RISC-V 用户态环境中按系统路径放置已验签的 RPM 文件，清空动态库和插件路径提示。llama.cpp CPU 修订 6 两次从 `/usr/lib64/ggml/libggml-cpu.so` 加载后端，离线推理均生成相同的 125 字节，SHA256 与此前一致。带宽工具的两个程序名均从系统插件目录打开 builtin 和 transferbench，内置帮助与 x86_64 相同。RCCL 在本轮 HIP 与 ROCR 运行库上返回版本 23004，AltRsmi 通过 44/44。以上未测硬件带宽或 GPU 计算。
- x86_64 的 Torch CPU 修订 5 开发包在使用 c10d 的 logging、error 和 TraceUtils 头文件时需要 fmt 开发文件。共同开发依赖已在本地候选中加入 cmake(fmt)。双架构预解析显示 CPU 下游只新增 fmt 与 fmt-devel，ROCm 下游及四个 Torch 构建环境的依赖摘要均未变化。logging 和 error 仍需验证安装后的链接接口。
- RISC-V 的 Torch 与 Triton 联测环境已验证 Python 3.15.2、NumPy、C++ 扩展及 Buddy 生成的 RISC-V 对象。两个框架的实际联测仍待出包。06:33 的 OBS 快照中 x86_64 成功 40/41，riscv64 成功 29/39。
- 证据见工作区 `tmp/rocm714-py315/` 下的 `llama-rv-default/`、`rv-bw-plugins/`、`rv-comm-rpms/`、`torch-fmt-cpu5/`、`torch-check-install/`、`torch-triton-rv-joint/` 和 `check-063302/`。

## 2026-12-13 06:25 CST RISC-V 通信与带宽工具构建完成，Torch 安装检查发现两项缺口

- riscv64 已成功 29/39。RCCL 7.14.1-16.1 与 rocm-bandwidth-test 7.2.4-10.2 的作业记录、构建历史和构建环境与预期源码一致，均使用 Python 3.15.2。RCCL 较早开编，使用 hipcc 11.1、rocm-hip 7.1 和 rocr-runtime 5.1。带宽工具使用 12.1、7.2 和 6.1。两包的运行验收另计。Torch ROCm 预解析已选中 RCCL 16.1。
- riscv64 仍在编译 Torch CPU、Triton 和 rocBLAS。另有 7 项直接或间接等待 rocBLAS，两个 Lt 继续暂停。x86_64 成功 40/41，仅 Torch ROCm 在编译。
- x86_64 主线 Torch CPU 修订 5 的开发包缺少 cmake(protobuf)。按现有声明组装环境，Caffe2Config 第 48 行找不到 Protobuf。加入 protobuf-devel 及其 Abseil、zlib 传递依赖后，C++ 消费者得到 [5, 7, 9]。ROCm 安装侧查找 CMake 目标的试验使用历史包，主线包到货后须复核导出目标和严格链接。
- 同一修订的 37 个原生测试程序共通过 1087 项。另对 126 个程序检查动态链接，仅 test_shim 无法从 bin 找到同包组的 libtorch 等三个库。隔离重编该目标，在安装时加入相对路径 $ORIGIN/../lib 后，不设 LD_LIBRARY_PATH 也通过 9/9 项。此结果限本地候选修复。
- 证据见工作区 `tmp/rocm714-py315/` 下的 `check-062520/`、`check-062048/torch-rocm.xml`、`torch-devel-cpu5/RESULT.md`、`torch-cmake-hip-real/RESULT.md`、`torch-cpu5-test/RESULT.md` 与 `torch-shim-fix/RESULT.md`。

## 2026-12-13 06:14 CST 主线 Torch CPU 与 Triton 联测

- x86_64 的 python-torch 2.15.0-5.1.nor 已构建。主包、开发包和测试包的签名、载荷摘要和修订 5 的源码标识均已核实。Python 3.15.2 下的 CPU 冒烟检查通过 20/20。开发包的直接依赖缺少 cmake(protobuf)，下游 C++ 导入另行验证。
- 同一进程将 Torch 张量直接传入 Triton 3.9.0 的 CPU JIT，使用 Buddy 0.1.4-7.3.or。长度 259、65、64 和 1 的向量加法与 Torch 结果一致，四组越界保护值均保持原样。新缓存中生成了两个 x86-64 启动器。
- x86_64 已成功 40/41。Torch ROCm 修订 5 在 06:07 换机重新开始，原因尚未查明。新日志显示 HIP 编译器与 ABI 探测通过，系统 RCCL 和 GDS 仍开启。riscv64 已成功 27/39，5 项构建中，7 项等依赖，两个 Lt 继续暂停。两架构公开仓库的签名索引仍为 11 月 14 日版本。
- 证据见工作区 `tmp/rocm714-py315/` 下的 `torch-cpu5-accept/RESULT.md`、`torch-cpu-watch5/smoke-cpu.log`、`cmake-decision/rocm/RESULT.md` 和 `pub-index-061351/checks.txt`。

## 2026-12-13 05:50 CST RISC-V 的 hipFFT 与新版 rocFFT 兼容性

- hipFFT 修订 3 第二次作业于 04:54:50 以 unchanged 结束，OBS 继续提供 7.14.1-3.1。主包、开发包和测试包均已验签，大小和 SHA256 与公开仓库的签名索引相符。无需等待 3.2。
- hipFFT 3.1 构建时使用 rocFFT 6.1。沙盒改用本轮 rocFFT 8.1，直接链接与 CMake 两种方式均通过，版本查询分别返回 10038 和 1.0.38。无设备时 hipfftPlan1d 返回 5，rocfft_setup 返回 1。
- 两组主机 API 探针均通过。rocFFT 能创建和销毁描述符，设置交错及平面布局，拒绝非有限缩放值，正确处理 field 和 brick。hipFFT 的版本属性可还原为 10038，非法属性和空输出指针均返回 4。
- 补入与 rocFFT 构建环境摘要一致的 FFTW 3.3.11-12.2.or 后，两个测试程序的四项 FFTW 依赖全部解析，ldd -r 无未定义符号。两者在解析命令行前查询 GPU 数量，因 hipErrorNoDevice 退出 134，连 --help 也无法显示。四点 DFT 仅验证了 FFTW 参考库。尚未验证 GPU FFT 数值。
- x86_64 成功 39/41，两个 Torch 目标仍在编译。riscv64 成功 27/39，5 项在构建，7 项等待依赖，两个 Lt 暂停。05:43 公开仓库仍为 11 月 14 日索引，rocFFT 8.1 尚未发布。
- 工作区证据见 `tmp/rocm714-py315/` 下的 `check-054209/hipfft-jobs.xml`、`check-055008/result.xml`、`pub-index-054307/checks.txt` 和 `rv-fft/`、`rv-fft-tests/`、`check-054622/`、`rv-fft-host/` 各自的 `RESULT.md`。

## 2026-12-13 05:17 CST RISC-V 的 llama.cpp CPU 修订 6、hipCUB 测试包与 rocSPARSE

- llama.cpp CPU 的 1.1.1-6.1 主包和开发包验签通过。主包三份许可证与源码一致，OBS 选中的 55 项 CTest 全部通过。RV64 沙盒内 CMake 与 pkg-config 使用解包前缀均可编译、链接并加载模型。两次小模型解码输出均为 125 字节，与 x86_64 的 SHA256 相同。独立槽中用新包重编探针，128 位和 256 位 RVV 各通过 72 项量化点积，两种构建方式各通过 20 项矩阵乘法。指令记录确认两个向量长度分别进入对应的 IQ4_NL 和 MXFP4 内核。
- hipcub-test 7.14.1-7.1 的 49 个 RISC-V 程序均通过动态链接检查。仅执行无需设备的 test_hipcub_no_half_operators，退出码为 0。其余 48 个程序的 82 个代码包中，逐项核对了 gfx1100、gfx1101、gfx1200、gfx1201 共 328 个设备 ELF。构建用 rocm-hip 7.1 和 gtest 3.30，沙盒加载用 rocm-hip 7.2 和 gtest 3.28。尚未运行 GPU 测试。
- rocSPARSE 修订 5 使用构建时的 rocBLAS 7.14.1-6.1 补测，两个依赖包的 SIGMD5 均与构建环境相符。严格链接、无设备错误路径、有效矩阵与 COO 描述符生命周期均通过。空指针销毁断言失败，探针退出 13。头文件提及无效指针返回 3，源码 rocsparse_auxiliary.cpp 第 892 行的函数直接删除描述符后返回成功，两个架构传入空指针时均返回 0。保留此差异，待 rocBLAS 修订 8 构建后再测新组合。
- OBS 中 x86_64 成功 39/41，Torch CPU 于 05:08 自动重新开编，两个 Torch 目标均在编译。riscv64 成功 27/39，5 项构建中，7 项等待依赖，另有两个 Lt 暂停。05:15 两架构公开仓库签名有效，索引仍为 11 月 14 日版本。RISC-V 的 llama.cpp ROCm 版尚未构建，未进行 SG2044 或 GPU 验收。
- 证据在工作区 `tmp/rocm714-py315/` 下的 `llama-rv-rev6/RESULT.md`、`llama-vlen6/RESULT.md`、`rv-hipcub-tests/RESULT.md`、`rv-rocsparse-buildenv/RESULT.md`、`check-051330/hipcub-verify.json`、`check-051330/rocsparse-null.txt`、`pub-index-051510/summary.json` 和 `check-051711/result.xml`。

## 2026-12-13 05:07 CST RISC-V 的 hipCUB 联合编译通过，rocSPARSE 已构建

- hipCUB 修订 7 的实际 RPM 为 7.14.1-7.1。构建历史与已保存的构建环境均为第 1 次，使用 hipcc 11.1、rocm-hip 7.1 和 Python 3.15.2。当前依赖预解析的第 2 次包含较新的工具链，不能用来描述已有 RPM。用新工具链在本机 RISC-V 沙盒联合编译 rocPRIM、hipCUB 和 rocThrust，CMake 默认选择 HIP 链接器，得到 RISC-V 可执行文件及 gfx1100 设备对象。未执行 GPU 内核。
- hipFFT 修订 3 的第 2 次任务记录为 unchanged，保留 7.14.1-3.1 RPM。原构建环境使用 rocFFT 6.1 及 Python 3.14.9。与新 rocFFT 8.1 的兼容性须用实际库验证。rocSPARSE 修订 5 构建成功，rocSOLVER 和 hipSPARSE 均仍等待 rocBLAS。
- riscv64 成功 26/39，6 项构建中，7 项等依赖，另有两个 Lt 暂停。x86_64 成功 39/41，Torch ROCm 正在编译。Torch CPU 于 04:49 打包末期重新排队，未留下可取的 RPM 或失败记录，未手动重试。
- 证据见工作区 `tmp/rocm714-py315/` 下的 `rv-hipcub-joint/RESULT.md`、`check-050536/`、`check-050711/result.xml` 和 `check-044956/RESULT.md`。

## 2026-12-13 04:49 CST llama.cpp 修订 6 完成 x86_64 快速验证

- CPU 和 ROCm 两个版本的主包及开发包共 4 个 RPM 通过验签，DISTURL 均指向修订 6 的源码摘要 `82956349123b3d73b93f136da44df3a8`。两个主包均独立保留 LICENSE、LICENSE-cpp-httplib 和 LICENSE-jsonhpp。文件清单和解包内容的 SHA256 均与源码相符，两份构建日志均无文件重复告警。
- CPU 版通过所选 55 项 CTest，ROCm 版通过所选 54 项。两个版本均通过 openRuyi 默认路径下的 CMake 与 pkg-config 消费测试。四次小模型 CPU 推理的输出与修订 5 逐字节一致。ROCm 版在补齐隔离测试环境中的 rocSOLVER 链接后，确认 HIP 插件已加载并开始初始化，因无设备回落至 CPU。尚未测试 GPU 推理。
- riscv64 的 rocFFT 7.14.1-8.1 已构建，hipFFT 正在编译。x86_64 成功 39/41，剩两个 Torch 目标正在构建。riscv64 成功 23/39，9 项构建中，7 项等依赖，两个 Lt 继续暂停。04:46 公开仓库签名验证通过，两架构索引仍为 11 月 14 日版本。
- 证据见工作区 `tmp/rocm714-py315/` 下的 `llama-rev6-x86/RESULT.md`、`check-044902/llama-rev6.json`、`check-044902/result.xml`、`check-044509/rocfft/_history.xml` 和 `pub-index-044615/summary.json`。

## 2026-12-13 04:30 CST rocRAND 修订 5 双架构通过主机端检查

- x86_64 和 riscv64 的 rocRAND 7.14.1-5.1 对应同一源码摘要 `720fb954fcc7ff6c5dea08e16da8aa39`，4 个目标 RPM 与 19 个配套 RPM 均通过隔离验签。两个架构均可独立包含 rocrand.hpp 和 rocrand.h。使用设备头 rocrand_kernel.h 时仍须先包含 hip/hip_runtime.h。
- 每个架构分别通过 rocRAND 的 5306 项和 hipRAND 的 726 项 Philox 数值检查，版本 API 返回 400500，hipRAND 链接测试通过。x86_64 的首个版本探针缺少私有 HIP 库的链接搜索路径，加入 -rpath-link 后独立重编并确认装载新库。riscv64 在本机沙盒中测试。未覆盖依赖 GPU 的高层生成与销毁。
- riscv64 的 MIOpen 和 Torch ROCm 预解析均选中 rocRAND 及开发包 5.1.nor。MIOpen 等待项已缩减为 rocBLAS 及开发包。OBS 中 x86_64 成功 38/41，3 项构建中。riscv64 成功 22/39，9 项构建中，8 项等待依赖，另有两个 Lt 暂停。
- 证据见工作区 `tmp/rocm714-py315/rand-rev5-test/RESULT.md` 和 `tmp/rocm714-py315/check-043025/` 中的 verify-rand.log、ldd-rand.txt、miopen.xml、python-torch:rocm.xml 和 result.xml。

## 2026-12-13 04:15 CST llama.cpp 修订 5 的开发包与 RVV 补测

- x86_64 在隔离的 openRuyi 用户空间中使用 GCC 16、CMake 4.4.5 和 pkgconf 3.0.11。清除额外路径设置后，CPU 与 ROCm 两种开发包都能从默认目录找到 llama 和 ggml，使用 CMake 和 pkg-config 编译的消费者也都能加载模型。此前宿主编译器下需要指定库目录，目标工具链下无需修改配方。
- riscv64 在本机 QEMU 用户态沙盒内分别设置 128 位和 256 位向量长度。两种长度下，IQ4_NL、MXFP4 点积均通过 72 项，包含 8 个仅尾块非零的用例。点积与通用实现逐位相同，相对双精度参考值的最大绝对误差为 4.77e-7。CMake 和 pkg-config 构建的矩阵乘法测试各通过 20 项。用实际插件符号地址核对 QEMU 指令记录，确认两次分别命中对应长度的内核。未在物理设备上验证。
- 证据见工作区 `tmp/rocm714-py315/` 下的 `llama-devel-native-x86/RESULT.md`、`llama-rv-quant/RESULT.md` 和 `llama-vlen-check/checks.json`。修订 6 尚在构建，后续需核对新包。

## 2026-12-13 04:07 CST llama.cpp 许可证修复已进入 OBS 修订 6

- 修订 5 的 riscv64 CPU 包通过验签，在本机 RV64 沙盒中完成两次离线推理。两次输出与 x86_64 的三次结果逐字节一致。x86_64 两种版本的开发包在指定库目录后通过 CMake 和 pkg-config 消费测试。
- 提交 `876f145` 在打包前将 cpp-httplib 许可证另存为 LICENSE-cpp-httplib，避免覆盖 ggml 作者的 LICENSE。对照打包已复现旧包缺失主许可证，并验证新写法可保留三份与源码摘要一致的许可证。两种版本的实际新 RPM 仍须重验。
- OBS 修订 6 的展开源码摘要为 `82956349123b3d73b93f136da44df3a8`。已核对 5 个配方文件、1 个源码归档、4 个构建目标的依赖及 3 个已启动任务的日志。riscv64 ROCm 版仍等待 hipBLAS、rocBLAS 和 rocSOLVER。
- x86_64 成功 37/41，另有 4 项构建中。riscv64 成功 21/39，10 项构建中，8 项等依赖，另有两个 Lt 继续暂停。两个架构的 Torch、Triton 和 llama.cpp 均无包级调度约束。公开仓库签名和索引摘要通过，索引仍停留在 11 月 14 日。
- 工作区证据位于 `tmp/rocm714-py315/` 下的 `check-040311/llama-rev5-outputs.json`、`llama-devel-x86/RESULT.md`、`llama-license/REPORT.md`、`frameworks/staging/llama-cpp/20261213-040722/`、`frameworks/states/20261213-040725/` 和 `pub-index-040716/summary.json`。

## 2026-12-13 03:55 CST llama.cpp 修订 5 通过三项构建，发现许可证文件覆盖

- x86_64 上 llama.cpp 1.1.1-5.1 的 CPU 和 ROCm 版分别通过所选的 55 项和 54 项 CTest。隔离环境中 CPU 版一次、ROCm 版两次均以 CPU 解码同一份小型未训练 GGUF。三次输出均为 125 字节，SHA256 为 `02b423bd5675a2e9a5542a5e516664a341c741b8627e20683b38529b2960e5b0`。HIP 插件包含 gfx1100、gfx1101、gfx1200、gfx1201 四种目标，动态加载后初始化报告无设备。未验证 GPU 推理。
- 核对两份 x86_64 运行包，发现 %license 按文件名安装，cpp-httplib 的 LICENSE 覆盖了顶层 LICENSE。前者 SHA256 以 4b45cbe1 开头，后者以 94f29bbe 开头。riscv64 CPU 构建通过 55 项 CTest，也有同名警告。需要保留两份独立文件并重验。riscv64 ROCm 版仍等待 BLAS 依赖。
- Triton 3.9.0 在 x86_64 改用与构建环境两项 hdrmd5 完全一致的 Buddy 0.1.4-7.3.or 后，三项 CPU JIT 数值、AMD 插桩及 NVPTX 检查再次通过。生成的 gfx1100 HSACO 为 4880 字节。RISC-V Torch CPU 沙盒预备环境已通过 29 个 RPM 的验签和独立副本的 Python 3.15.2 依赖检查，尚未测试 Torch 本体。
- OBS 快照中 x86_64 已成功 39/41，余下两个 Torch 目标编译中。riscv64 成功 22/39，9 项构建中，8 项等依赖，两个 Lt 包继续暂停。公开发布及 riscv64 最终验收待完成。
- 证据在工作区 `tmp/rocm714-py315/` 下的 `llama-rev5-x86/RESULT.md`、`check-035502/llama-rev5-review.json`、`check-035502/rv-llama-check.log`、`check-035502/result.xml`、`triton-x86-buddy-exact/RESULT.md`、`check-035216/buddy-recheck.json` 和 `torch-rv-env/RESULT.md`。

## 2026-12-13 03:45 CST Triton x86_64 快速验证通过，rocRAND 双架构重建

- x86_64 的 python-triton 3.9.0-2.1.nor 已通过隔离验签。Python 3.15.2 实际装载本轮 RPM，CPU JIT 的掩码向量加法、矩阵乘法和正弦与 NumPy 参考值一致。离线编译生成 4864 字节的 gfx1100 HSACO，AMD 插桩和 NVPTX 检查通过。未执行 GPU 内核。首测使用 Buddy 0.1.4-3.1.nor，待用构建环境的 0.1.4-7.3.or 复核。
- RISC-V 下 rocRAND 修订 4 与 hipRAND 修订 6 的 Philox 头文件算法分别通过 5306 和 726 项检查。补齐 gtest 后 test_hiprand_linkage 通过。无设备环境下仍无法通过动态库的主机生成器测试。
- 双架构的主机 C++ 编译器均能复现独立包含 rocrand.hpp 时 printf 未声明。提交 `f957e5a` 仅在 rocrand_mtgp32.h 增加 stdio.h。发布前缩减了补丁的空行上下文，重跑本地门禁并核对解包后的头文件与双架构通过测试的版本逐字节一致。设备 API 按上游示例先包含 hip/hip_runtime.h。两架构的构建日志均确认使用 OBS 修订 5，源码摘要 `720fb954fcc7ff6c5dea08e16da8aa39`，待实物复测。
- 因 rocRAND 重建，x86_64 当前成功 37/41，4 项构建中。riscv64 成功 21/39，10 项构建中、8 项等待依赖，两个 Lt 继续暂停。03:43 两架构的公开仓库签名和索引摘要校验通过，索引仍为 11 月 14 日版本，未列出新版 Triton 或 MIOpen 开发包。
- 工作区证据见 `tmp/rocm714-py315/` 下的 `triton-x86-rpm/RESULT.md`、`rv-rand-numeric/RESULT.md`、`rand-header-fix/REPORT.md`、`rand-release/`、`check-034501/result.xml` 和 `pub-index-034306/summary.json`。

## 2026-12-13 03:40 CST Triton 通过 x86_64 构建，RISC-V 测试环境已就绪

- x86_64 的 python-triton 修订 2 已产出 3.9.0-2.1.nor。OBS 的 lit 测试发现 301 项，按 Conversion/TritonToLinalg/ 筛选执行 55 项，50 项通过、5 项按预期失败。新 RPM 的 CPU JIT 和 AMD 离线编译仍待实测。x86_64 成功 38/41，Torch 两个风味和 llama.cpp ROCm 正在编译。
- riscv64 成功 22/39，9 项编译中，8 项等待依赖。Triton 的 LLVM 构建日志记录到第 3554/5911 步。独立沙盒中 9 个依赖包通过验签，两个 Buddy 包和 Python 3.15.2 主包、库、开发包的头摘要均与构建依赖清单一致。NumPy 和三个现编扩展可运行，Buddy 的 opt、llc 已生成 RISC-V 对象。仅测试环境使用 numactl 4.15，构建清单为 4.17。沙盒未混入旧 Torch 或 Triton。
- riscv64 的 rocRAND 7.14.1-4.2 与 hipRAND 7.14.1-6.1 已通过运行库加载、CMake 链接和版本查询。无 GPU 时，主机生成器仍调用 HIP，随机数生成和销毁未通过。另发现独立包含 rocrand.hpp 时，rocrand_mtgp32.h 使用的 printf 缺少声明，正在验证修复。
- 证据见工作区 `tmp/rocm714-py315/` 下的 `check-034021/result.xml`、`check-034021/x86-triton-check.log`、`check-034021/rv-triton-headers.json`、`triton-rv-env/RESULT.md` 和 `rv-rand/RESULT.md`。

## 2026-12-13 03:32 CST Torch ROCm 通过 hipFile 配置检查

- x86_64 的 Torch ROCm 修订 5 在 OBS 中识别了 Clang 23.1.5、ROCm 7.14.1、hipFile 0.3.0 和 RCCL 2.30.4。CMake 汇总中 USE_ROCM、USE_CUFILE、USE_NCCL 和 USE_SYSTEM_NCCL 均为 ON。配置和生成已完成，日志记录到第 677/2592 个构建步骤。仍需新 RPM 验证 GDS 和 RCCL 的实际链接与 Python 接口。
- 两个架构的 hipFile 运行包与开发包共 4 个，隔离复验签名和摘要全部通过。四个包的 SIGMD5 均与各架构 Torch ROCm 的构建依赖头摘要一致。两个 CPU 目标均未引入 hipFile。双架构 CMake 消费者都能调用 hipFileGetVersion 并得到 0.3.0。未做 GPU 文件读写。
- x86_64 成功 37/41，另有 4 项构建中。riscv64 成功 22/39，9 项构建中，8 项等待依赖。rocRAND 已成功，rocFFT 开始构建。hipBLASLt 与 hipSPARSELt 仅在 riscv64 暂停。两架构的 Torch、Triton、llama.cpp 共 10 个构建目标均未解析出包级调度约束。
- 工作区证据见 `tmp/rocm714-py315/` 下的 `frameworks/states/20261213-033243/hipfile-torch-verified.txt`、同目录 `logs/`、`frameworks/probes/20261213-033248/`、`hipfile-x86/RESULT.md` 和 `hipfile-rv/RESULT.md`。

## 2026-12-13 03:17 CST hipFile 双架构构建成功，Torch 修订 5 已生效

- hipFile 在两个架构均已产出 7.14.1-2.1 的运行包和开发包。RISC-V 两个 RPM 验签通过，开发包提供 cmake(hipfile) 0.3.0。沙盒 CMake 消费者使用 hip::hipfile 编译链接成功，hipFileGetVersion 返回 0.3.0，ais-check --help 成功。未测试 GPU 文件读写。
- Torch 提交 `f87afd4` 对应 OBS 修订 5，展开源码摘要 `7210e90f662bb08a15a9ac5bba363fb1`。核对了 15 个配方文件及源码归档。ROCm 构建和开发包加入 cmake(hipfile)，冒烟测试检查 GDS 开关，保留系统 RCCL。CPU 版不引入 hipFile。四个目标调度的依赖包名和头摘要均与推送前预解析一致。
- x86_64 构建成功 37/41，Torch CPU、Torch ROCm、Triton 和 llama.cpp ROCm 正在构建。llama.cpp CPU 修订 5 已构建成功，仍须单独验证该修订的 RPM。riscv64 构建成功 21/39，9 项构建中、9 项等待依赖，两个 Lt 包继续暂停。两架构均无失败项。修订变化使两架构的 Torch CPU 构建也重新启动。
- x86_64 的 miopen-devel 下载仍在约 350 秒后中断。已核对 28 个常规文件摘要，另有 16 个文件和整体载荷待公开发布后验证。未将局部结果计作完整验签。
- 工作区证据位于 `tmp/rocm714-py315/` 下的 `hipfile-rv/RESULT.md`、`hipfile-release/REVIEW.md`、`frameworks/staging/python-torch/20261213-031744/`、`frameworks/states/20261213-031747/` 和 `large-rpm/RESULT.md`。

## 2026-12-13 03:08 CST hipFile 加入主线，RISC-V HIPRTC 离线编译通过

- hipFile 提交 `8ad6dda`，OBS 修订 2，源码摘要 `2bea65137d1189d80e642a50d55c0ea4`。从 OBS 重新下载的 therock-7.14.1 归档 SHA-256 为 `3a6ae6ef43378d2d6dab797d777e51f06bbfcf60c0d84577d1dfdcea116ece66`，与发行清单和 SPEC 一致。OBS 包仅保存指向 main 的 _service。两个架构均用 LLVM 23.1.5，无包级约束。
- 03:08:16 的快照中，x86_64 成功 36/41，另有 4 项构建中、1 项失败。hipFile 已产出运行包和开发包 7.14.1-2.1。Torch ROCm 的旧修订 4 仍显示失败。新配方预解析增加 hipfile 和 hipfile-devel，x86_64 解析成功。riscv64 成功 20/39，另有 10 项构建中、9 项等待依赖，两项 Lt 暂停。hipFile 尚在构建，Torch 的改动暂未推送。
- RISC-V 沙盒中，ROCR 和 HIP 的运行包与开发包共 4 个通过验签。HSA 在无设备时返回 4104，HIP 版本 API 返回 71460850，设备查询返回 hipErrorNoDevice。HIPRTC 通过 CMake 导入，离线编译 vecadd 生成 4536 字节的 gfx1100 ELF。错误源码按预期被拒绝。没有执行 GPU 内核。
- RISC-V 的 rocPRIM 与 rocThrust 修订 3 通过签名、CMake 接口检查和 hipcc 离线编译。核实共享 ccache 中两个结果对应另一槽的 CMake C/C++ ABI 探针，三个 HIP 输出的摘要均与编译日志一致。hipCUB 当时仍在构建，未使用其历史 RPM。
- 证据位于工作区 `tmp/rocm714-py315/` 下的 `frameworks/staging/hipfile/20261213-030720/`、`hipfile-release/`、`check-030816/`、`rv-runtime/RESULT.md`、`rv-hiprtc/RESULT.md`、`rv-headers/RESULT.md` 和 `headers-followup-030253/cache-audit/RESULT.md`。

## 2026-12-13 03:02 CST Torch 的 HIP 探测通过，缺少 hipFile

- 02:58:53 的 OBS 快照中，x86_64 成功 35 项、构建中 4 项、失败 1 项。riscv64 成功 20 项、构建中 9 项、等待依赖 9 项，两个 Lt 包继续暂停。此时尚未引入 hipFile。
- x86_64 的 Torch ROCm 修订 4 已识别 Clang 23.1.5 并通过 HIP ABI 探测。随后在 LoadHIP.cmake 第 369 行因找不到 hipfile 的 CMake 配置停止。PyTorch 2.15 在 Linux 的 ROCm 7.14 及以上要求 hipFile 和 AMD SMI，当前已提供后者。计划使用 rocm-systems 的 therock-7.14.1 发行归档补齐 hipFile，并核实 GDS 编译开关。llama.cpp ROCm 修订 5 已越过原先失败的 acc.cu，编译命令含 -x hip 和四个目标。
- RISC-V 沙盒实测两种 HIP 编译器识别方法均能通过编译、ABI 探测和混合源码链接。LLVM 23.1.5 能自动找到 GCC 16，加上 --gcc-triple 前后隐式目录完全一致。主线不加此选项。此项仅覆盖最小工程。
- RISC-V 历史 Lt 库所需的 37 个 HIP 版本化符号均由本轮运行库提供。两库通过 ldd -r 与最小 CMake 消费测试。hipSPARSELt 的完整头文件依赖 hipsparse/hipsparse.h，单独安装开发包时缺少对应依赖声明。Torch 已显式请求 cmake(hipsparse)，两个架构的构建依赖清单都有 hipsparse-devel。待新版 hipSPARSE 产出后补验完整头文件。保留两个 Lt 包的暂停状态。
- x86_64 MIOpen 修订 9 的运行包验签通过，59 个 Torch 用到的外部接口均能链接。开发包下载中断，已核实头文件和 CMake 文件，仍需核实完整载荷与内核数据库。
- 证据位于工作区 `tmp/rocm714-py315/` 下的 `frameworks/states/20261213-025853/`、`frameworks/probes/20261213-025844/`、`rv-hip-id/RESULT.md`、`rv-lt-link/RESULT.md`、`x86-miopen/RESULT.md` 和 `hipfile-release/preflight/`。

## 2026-12-13 02:53 CST 原有 35 包在 x86_64 构建成功，更新两个 HIP 配方

- x86_64 的 hipSPARSELt 修订 9 使用 Python 3.15.2、Joblib 1.6.0 和 psutil 7.2.2。两个 RPM 均通过验签，CMake 消费者查得版本 0.2.9。LLVM 23 核对 gfx942、gfx950 各 1 个内核 ELF、64 个 Tensile 包，目标与目录一致，另各 66 个元数据文件均能解压。此包的 GPU 目标沿用其原有配方。
- llama.cpp 提交 `217783c` 对应修订 5，源码摘要 `abd4f01391d2d548fa565ce32678581e`。HIPFLAGS 保留完整主机目标，关闭 Clang 从 lib 目录隐式查找 HIP 运行库的行为，交由 hip-lang 显式链接 lib64 中的库。移走测试环境的 compiler-rt 别名后，真实 Clang 识别成功但 ABI 链接失败。配方改在构建目录提供目标别名，四架构 acc.cu 编译与最小共享库链接均通过本地测试。OBS 已识别 Clang 23.1.5 并通过 ABI 探测。
- Torch 修订 3 的 x86_64 ROCm 构建实际报错为找不到设备库，日志中路径缺少 lib 目录。提交 `4c40747` 对应修订 4，源码摘要 `6248b7085efd87d5f038aab46bc45e57`。修正设备库目录，用编译对象识别 HIP 编译器并保留 ABI 链接，使用同类构建目录别名。两种架构的 CPU 展开保持一致，ROCm 继续启用系统 RCCL。
- 两个新修订及 Triton 的双架构 10 个目标均通过展开源码与构建依赖复核，无新增约束。02:52:42 快照中，x86_64 成功 35 项，另 5 项均在构建，包含因同源变更重新构建的 CPU 风味。riscv64 成功 20 项、构建中 9 项、等待依赖 9 项。暂停的两个 Lt 包仍有 4 个历史 RPM 可供依赖解析，签名、预解析 hdrmd5 和公开索引 SHA-256 一致，未引入 Python 依赖。
- RV64 沙盒中，HIPIFY 修订 4 的默认、显式路径和 Perl 转换结果与 x86_64 一致。补齐依赖后，rocminfo 报告无设备，rocprofiler-register、stinkytofu 和 rocm-smi 消费者均能运行。另验证了 origami 数值缩放和排序、roctracer 4.1 的范围嵌套、hipblas-common 的 C/C++ 头文件及 CMake 接口。未验证 GPU 计算或真实追踪。
- 证据位于工作区 `tmp/rocm714-py315/` 下的 `base-watch6/RESULT.md`、`x86-sparselt-targets/elf.tsv`、`llama-hip-final/REPORT.md`、`torch-hip-final/REPORT.md`、`torch-release/REVIEW.md`、`frameworks/states/20261213-025242/`、`frameworks/probes/20261213-025338/`、`rv-lt-deps/RESULT.md`、`hipify-rv-rev4/RESULT.md`、`rv-tools-retest/RESULT.md` 和 `rv-companion/RESULT.md`。
## 2026-12-13 02:42 CST llama.cpp CPU 推理及 RISC-V 工具链验证

- x86_64 快速验证使用 llama-cpp 1.1.1-4.1 真实 CPU RPM。修订 4 的源码摘要为 `2499dfaed89d52fffc03cf1f945288bd`，提交 `1e933fb`。验签通过。隔离加载包内的 libllama、ggml 和 CPU 后端，用本地生成的未训练 GGUF 连续推理两次，均完成 6 个提示词元和 15 次解码，输出 SHA-256 均为 `02b423bd5675a2e9a5542a5e516664a341c741b8627e20683b38529b2960e5b0`。llama-cli 对照通过。尚未验证 ROCm 后端或模型质量。
- riscv64 沙盒以 rocm-llvm 修订 12 和 rocr-runtime 修订 6 的 RPM 通过 COMGR 3.3 的 C、C++ 和 CMake 消费测试。四项代码生成操作均成功，覆盖 GCN 汇编、OpenCL C 转位码、位码转可重定位对象和位码转汇编。hipcc 离线编译并链接 RISC-V 可执行文件，解包确认设备对象为 gfx1100。私有库目录加入动态库搜索路径后，ldd -r 未报告缺库或未解析符号。未执行 GPU 内核。
- 02:42 构建快照中 x86_64 成功 35/40，正在构建 hipSPARSELt、Torch CPU 和 Triton。Torch ROCm 仅等待 hipSPARSELt，llama.cpp ROCm 修订 4 仍因编译器识别问题失败。riscv64 成功 17/38，另有 11 项构建中、10 项等待依赖，两个 Lt 包按约定暂停。
- 02:39 的公开仓库索引签名和 primary 摘要均通过校验，索引仍为 11 月版本。直接从 OBS 取回索引中同名同版本的 6 个 RPM 并逐一验签、核实大小和 SHA-256，全部匹配。两架构各有 half、rocm-cmake，riscv64 另有 roctracer 和 roctracer-devel。其他已构建 RPM 在公开索引中尚未匹配，x86_64 有 75 个，riscv64 有 29 个。未把其他架构缓存或 OBS 构建成功计为公开发布。
- 工作区证据位于 `tmp/rocm714-py315/` 下的 `llama-x86-rpm/RESULT.md`、`llvm-rv-test/RESULT.md`、`llvm-rv-link/RESULT.md`、`summary-024223/result.xml`、`publication/summary.json`、`publication-identity/20261213-024101/sha.json` 和 `publication-recheck/replay.log`。最后一项是离线重放，沿用 02:39 的索引和构建记录。

## 2026-12-13 02:32 CST riscv64 的 ROCR 构建通过

- rocr-runtime 修订 6 在 riscv64 产出 7.14.1-6.1 的运行库和开发包。构建历史与实际环境源码摘要均为 `03bb8c0fb7266c4b6bf686742e5f2d5f`，使用 clang23、llvm23 和 lld23 23.1.5，没有安装 clang23-static 或 llvm23-static。rocBLAS、rocRAND、rocPRIM、roctracer 等已开建。运行库功能仍待 RV64 沙盒验证。
- x86_64 的 HIPIFY 修订 4 已用真实新 RPM 验签和复测。未设置 LD_LIBRARY_PATH 时，libclang-cpp 和 libLLVM 均从 /usr/lib64 解析。二进制无 RPATH 或 RUNPATH，默认与显式资源目录的转换结果相同。
- x86_64 的 hipBLASLt 修订 14 已通过签名、头文件、CMake 链接和版本宏检查。用 LLVM 23 逐一检查四种架构的 381 个 Tensile 压缩包、4 个 Transform 包、4 个主内核 ELF 与 4 个 extop ELF，目标均与目录一致。另有 393 份元数据全部解压成功。无 GPU 时 hipblasLtCreate 终止进程并返回 1，未验证设备运行。
- x86_64 的 rocSPARSE、hipSOLVER、hipSPARSE 及配套依赖共 24 个 RPM 通过验签。复核测试给三库的无设备返回码及主机对象生命周期增加了断言，三项均通过。AMD 后端将空句柄映射到 HIPSOLVER_STATUS_NOT_INITIALIZED，hipsolverDestroy(nullptr) 返回 1 符合实现。
- Torch 的候选 HIPFLAGS 修改不影响两架构的 CPU 配方展开，待解决 HIP 编译器识别后再推送。x86_64 的 CPU 版修订 3 首轮日志已显示写出 RPM，随后同一源码重新进入构建，OBS 当时未记录成功历史和可取件的二进制，原因未确认。
- 工作区证据位于 `tmp/rocm714-py315/` 下的 `toolchain-check/rocr-rv-023227/`、`hipify-x86-rev4/RESULT.md`、`x86-lt/logs/llvm23-targets.tsv`、`x86-sparse/strict/REVIEW.md`、`torch-hip-fix/REPORT.md`、`check-022747/`、`torch-cpu-rev3/022845/` 和 `check-023217/`。

## 2026-12-13 02:27 CST riscv64 的 rocm-llvm 构建成功

- riscv64 的 rocm-llvm 修订 12 已产出 7.14.1-12.1 的五个二进制 RPM。构建历史与实际环境的源码摘要均为 `51d076e858d2f3cdeabe9a17b332f9a3`。此次使用 clang23 和 llvm23-static 23.1.5，无 clang23-static。ROCR 和 HIPIFY 已开建。实际 RPM 的 RV64 沙盒测试待完成。
- HIPIFY 主线提交 `02485b6` 删除旧版遗留的运行库搜索路径。本机在隔离环境中对修订 3 的副本执行 chrpath -d 后，清空环境变量且不使用动态库缓存，仍能从 /usr/lib64 装载两个 LLVM 库，默认和显式资源目录的转换输出相同。OBS 修订 4 的源码摘要为 `0dc3b8dea4e61ffa4d65ea24effb922c`，已核实四个配方文件与双架构构建依赖，新构建的 RPM 尚待复测。
- x86_64 的 llama-cpp:rocm 修订 4 已通过 ABI 探测，但 CMake 未能识别 HIP 编译器。编译 acc.cu 的命令已有完整主机三元组，却没有指定 HIP 语言，Clang 将 gfx1100 当成 CUDA 架构并报错。下一轮须验证真实 .cu 目标与共享库链接。Torch 的本地探针也出现编译器标识未知，仍需核实影响。
- 工作区证据位于 `tmp/rocm714-py315/` 下的 `toolchain-check/rv-0226/`、`hipify-path-fix/REPORT.md`、`toolchain-check/hipify/20261213-022611/`、`llama-failure/rev4.log`、`torch-hip-probe/build-fixed-hipflags/CMakeFiles/CMakeConfigureLog.yaml` 与 `status-022715/result.xml`。

## 2026-12-13 02:22 CST llama.cpp 通过 HIP 探测，hipBLASLt 构建成功

- 主线提交 `1e933fb` 只在 llama.cpp 的 ROCm 风味使用 CMAKE_HIP_FLAGS_INIT 传入完整 GNU 主机三元组。OBS 修订 4 的源码摘要为 `2499dfaed89d52fffc03cf1f945288bd`。已核对 Git 提交、五个配方文件、源码归档及双架构两种风味的构建依赖。x86_64 的四个 GPU 目标已通过 HIP 编译器探测和 CMake 配置，随后进入编译。两种风味都尚未完成 RPM 推理验证。
- Torch 2.15.0 的 LoadHIP.cmake 也调用 enable_language(HIP)。使用相同版本 Clang 和 CMake 运行最小探针，现有 HIPFLAGS 复现了目标格式错误。保留设备库路径并补上 GNU 主机三元组后，离线编译生成四个目标的代码。尚未在完整 Torch 的 OBS 构建中验证。
- x86_64 的 hipBLASLt 修订 14 已构建成功，实际构建环境采用 Python 3.15.2 与 Joblib 1.6.0，MIOpen 和 hipSPARSELt 正在构建。riscv64 两个 Lt 包保持暂停。02:22:38 的启用目标中，x86_64 成功 33/40，riscv64 成功 13/38，未出现 failed 或 unresolvable。
- x86_64 的 rocm-llvm 修订 12 配合 rocr-runtime 修订 6 通过 COMGR 3.3 版本查询和 hipcc 离线编译，内核与并行算法头文件均生成 gfx1100 ELF。该组 14 个 RPM 通过验签。HIPIFY 与 ROCR 另组的 3 个 RPM 通过验签，部分文件与前组重复。HIPIFY 默认资源目录转换通过，但 hipify-clang 的 RUNPATH 保留了字面量 `%rocmllvm_libdir`，需修正。无设备时 hsa_init 返回 4104。未执行 GPU 计算。
- Triton 的隔离环境验证了 Python 3.15.2、NumPy、C 扩展编译和 Buddy 工具。此处未加载 Torch 或 Triton，仍需新 RPM 的功能验证。
- 工作区证据在 `tmp/rocm714-py315/` 下的 `llama-hip-fix/obs-022203/`、`frameworks/states/20261213-022054/`、`torch-hip-probe/RESULT.md`、`lt-accept/022214/`、`check-022238/`、`llvm-rpm-test/RESULT.md`、`hipify-rocr-x86/RESULT.md` 和 `triton-env/RESULT.md`。

## 2026-12-13 02:16 CST 三个修复包的 x86_64 构建成功

- 已核实 rocm-llvm 7.14.1-12.1、rocr-runtime 7.14.1-6.1、hipify 7.14.1-3.1 的历史记录和实际构建环境。三者的源码摘要与新修订一致，都未安装 clang23-static。rocr-runtime 还去掉了 llvm23-static。新 RPM 的签名与功能检查仍在进行。riscv64 的 rocm-llvm 正在构建，另外两个包等待它的产物。
- x86_64 的 llama-cpp:rocm 在 CMake 的 HIP 编译器探测中失败。配置时有 CMAKE_HIP_COMPILER_TARGET，testHIPCompiler.hip 的实际编译命令未带目标参数，clang-offload-bundler 拒绝主机三元组。CPU 版在两个架构继续构建。
- Torch 验收脚本增加了 ROCm 7.14.1、HIP 7.14.60850 及实际映射库路径的核对。两种隔离模式均通过历史 CPU 样本的 17 项检查，同时识别出旧 ROCm 样本的两项 HIP 不匹配及三项 RCCL 缺失。主线 Torch 与 Triton 的新 RPM 尚未验收。
- 工作区证据目录为 `tmp/rocm714-py315/` 下的 `toolchain-check/actual-021540/`、`toolchain-check/actual-021611/`、`toolchain-check/state-021636/`、`llama-failure/_log` 和 `torch-smoke/RESULT.md`。

## 2026-12-13 02:10 CST 三个包已移除 clang23-static

riscv64 上 rocm-llvm 两次、rocr-runtime 两次、hipify 一次在初始化构建根时解包 clang23-static 失败。报错涉及 libclangCodeGen.a 或 libclangDaemon.a，具体文件系统原因未确定。三个修复均已推送，已核对展开源码、原始归档和双架构构建依赖。未增加调度约束。

| 包 | 主线提交 | OBS 修订 | 构建依赖与本地验证 |
| --- | --- | --- | --- |
| rocm-llvm | `2b547f1` | 12 | 保留 LLVM 的 CMake 导出和 llvm23-static。COMGR 链接 libclang-cpp 和 libLLVM，版本查询返回 3.3。 |
| rocr-runtime | `ea6e627` | 6 | 直接查找 clang 与 llvm-objcopy，两套静态库均已移除。实际编译得到 18 个 blit 与 8 个 trap 代码对象，并生成 OpenCL 源文件。 |
| hipify | `f2d4da4` | 3 | 保留 llvm23-static，使用 clang-cpp。修正系统 Clang 资源目录后，在模拟安装路径下用示例声明头转换 CUDA 源码，默认和显式资源目录结果一致。 |

本地 COMGR、HIPIFY 使用 LLVM 23.1.7 的共享库与静态归档占位文件，构建时针对宿主 glibc 版本差异调整链接选项。ROCR 着色器使用 23.1.5。OBS 采用 23.1.5。新 RPM 仍须复测。02:10 的 rocm-llvm 在 riscv64 构建中，在 x86_64 排队，另外两个包都等待其产物。x86_64 成功 25/40，riscv64 成功 12/38。修订更新使原先成功的三个 x86_64 包重新进入队列。

此前 x86_64 的 12 个数学和通信包通过头文件、链接或主机 API 检查，RCCL 的 AltRsmi 测试通过 44 项。复核该测试目录中含基座依赖的 35 个 RPM，签名与摘要均通过。无 GPU 时 rocRAND 和 hipRAND 的生成器销毁测试触发 SIGABRT，原因待进一步确认。未验收 GPU 计算或多卡通信。工具链新 RPM 可用后须重跑 HIP 离线编译。

工作区证据位于 `tmp/rocm714-py315/` 下的 `toolchain-check/`、`llvm-fix/REPORT.md`、`rocr-driver/REPORT.md`、`hipify-final/RESULT.md`、`x86-math/RESULT.md` 与 `x86-math/checks/signatures.log`。

## 2026-12-13 02:03 CST Torch 和 Triton 已启用

主线共有 38 个源码包。x86_64 启用 40 个构建目标，riscv64 启用 38 个，仅暂停 hipblaslt 和 hipsparselt。三个新增源码包均未设置包级约束，两个架构的十份构建依赖清单与对应源码摘要一致。未引入 vLLM。

| 目标 | x86_64 | riscv64 |
| --- | --- | --- |
| python-torch 2.15.0 CPU | 已排队 | 构建中 |
| python-torch 2.15.0 ROCm | 等待 Lt、MIOpen 等 | 等待 HIP、数学库等 |
| python-triton 3.9.0 | 已排队 | 构建中 |
| llama-cpp 1.1.1 CPU | 已排队 | 构建中 |
| llama-cpp 1.1.1 ROCm | 已排队 | 等待 HIP 和数学库 |

- Torch 配方提交 `f4e3e90`，OBS 修订 3，展开源码 `41f6297de5f35ebcb98355361982e0e0`。OBS 获取了后续提交 `64d4070`，已核实两次提交的 Torch 目录完全相同，15 个文件和 1 个归档一致。保留主线 `b7e77e0` 的系统 RCCL 支持、测试包文件及功能检查。CPU 关闭 NCCL。PyTorch 2.15 的 HIP 测试安装条件及系统 RCCL 的 CMake 目标已核对，实际编译和加载仍待验证。
- Triton 配方提交 `64d4070`，OBS 修订 2，展开源码 `201f18067044d910972805b311ce1bb3`。7 个文件和 3 个归档一致。两个架构都解析到 Buddy 0.1.4、引导编译器 Clang 22.1.8 和 Python 3.15.2。
- Torch 双架构均解析到 Python 3.15.2 和 LLVM 23.1.5。riscv64 的 ROCm 构建依赖中包括项目已有的 hipblaslt-devel 7.14.1-12.1 与 hipsparselt-devel 7.14.1-7.1。还需在构建完成后核实实际使用版本。
- 本机仅验证到源码准备阶段。Torch 缺少的 pocketfft 和 Valgrind 头文件、Triton 缺少的 nanobind 许可证使用任务目录内占位文件。llama.cpp 的本地 CPU 基线能用固定随机权重的小模型重复推理，待新 RPM 重跑。
- x86_64 构建成功 28、构建中 3、排队 4、等待依赖 5。riscv64 成功 12、构建中 9、等待依赖 16、失败 1。rocm-llvm 在两台 worker 解包 clang23-static 时失败，尚未确认文件系统原因。两套静态库解包合计约 38.8 GiB，正在核查动态库替代方案。
- 工作区证据位于 `tmp/rocm714-py315/` 的 `frameworks/states/20261213-020300/`、`frameworks/staging/`、`torch-port/rccl/`、`triton-port/REPORT.md`、`llama-smoke/RESULT.md` 和 `llvm-review/RESULT.md`。

## 2026-12-13 01:53 CST llama-cpp 已启用，Python 三包通过 RV64 沙盒检查

- `llama-cpp` 1.1.1（b12977）已推送到主线 `e92a69b53bc96176d21aba0100632d5fc6b22e7c`。OBS 修订 3，展开源码 `f121a80f7e3c4112134052f54d9f844f`。已核对 SPEC、四个补丁和源码归档，四个目标均已启用，只有 `_multibuild` 和 `_service`，未增加包级约束。x86_64 两种构建已调度，riscv64 CPU 构建中，ROCm 等待 HIP 和数学库。尚待新 RPM 运行验证。
- RV64 沙盒中，本轮 Joblib 1.6.0、Tensile 7.14.1、AMD SMI 7.14.1 均使用 Python 3.15.2。Joblib 三种返回模式各通过 40 项并完成资源清理。Tensile 的架构识别、模块及命令行检查通过。额外在两种架构用 ParallelMap 各跑 20 项任务，均由两个独立子进程执行并按序返回。AMD SMI 的版本查询正确，无设备时初始化返回预期的 DRIVER_NOT_LOADED。沙盒未验证 GPU 或真机驱动。
- 已使用隔离密钥库核对本轮已下载的 27 个项目 RPM，20 个来自 x86_64 仓库，7 个来自 riscv64 仓库。全部签名及摘要通过。此结果不覆盖仍在构建的新包。
- 证据位于工作区 `tmp/rocm714-py315/`，见 `frameworks/states/20261213-015311/`、`llama-port/REPORT.md`、`riscv-tests/RESULT.md`、`parallel-check/` 与 `signatures/RESULT.md`。

## 2026-12-13 01:50 CST 增加 llama-cpp，跟进 riscv64 依赖解包错误

- 主线接入 `llama-cpp` 与 `llama-cpp:rocm`，沿用 ROCm 10 项目验证过的 1.1.1（b12977）源码，适配主线 LLVM 23 和 ROCm 7.14.1。OBS 包中只有 `_service` 和 `_multibuild`，没有添加调度约束。新配方核对完成前暂缓构建。两个架构的 CPU 和 ROCm 依赖预解析通过，后续用实际 RPM 做 CLI、动态库和离线小模型推理测试。硬件加速另行验证。
- 新增三个源码包全部启用后，主线合计 38 个源码包。按 CPU 和 ROCm 分别计数，x86_64 共 40 个构建目标，riscv64 扣除暂停的两个 Lt 后为 38 个。预解析结果和旧制品不计入新构建。
- riscv64 AMD SMI 已成功，实际构建环境为 Python 3.15.2，srcmd5 与当前源码一致。Torch 的 CPU 和 ROCm 以及 Triton 现已在双架构通过依赖预解析。
- riscv64 rocm-llvm 在第二台 worker 仍无法解包 clang23-static 的 libclangCodeGen.a。rocr-runtime 首次在 libclangDaemon.a 写入失败，已换到 pico-itx-box06:0 重试。两包均在安装依赖期间失败。正在验证 ROCm 10 的 Clang 动态库和驱动程序方案能否用于本分支，尚未确定 worker 文件系统的具体故障原因。
- 工作区证据在 `tmp/rocm714-py315/` 的 `frameworks/preview/`、`frameworks/staging/llama-cpp/`、`llvm-retry/second-failure.log` 和 `rocr-review/`。

## 2026-12-13 01:45 CST 扩展构建范围

主线新增两个源码包，计划在 x86_64 和 riscv64 各增加三个构建目标。Torch 和 Triton 均不添加包级调度约束。本轮不接入 vLLM。原有 35 个包继续跟进，只有 riscv64 的 hipblaslt 和 hipsparselt 保持暂停。

| OBS 目标 | 基线 | 实际 RPM 验证项目 |
| --- | --- | --- |
| python-torch | openRuyi 2.15.0，默认 CPU | 导入、张量计算、自动求导及 CPU 构建标识 |
| python-torch:rocm | 同一源码包，OBS 原生 `_multibuild` 增加 rocm | 隔离安装，核实 HIP 版本、动态链接、RCCL 与可执行的算子 |
| python-triton | openRuyi 3.9.0，Buddy 0.1.4 与固定 LLVM 源码 | 导入、CPU JIT 与 AMD 离线代码生成 |

配置依据为 openRuyi 的 Torch 提交 `46749b6109b9a954477cc414c874732612c1af5a` 和 Triton 提交 `a2d64686541d4f1cfe9cb14fd44267b1f2489462`。OBS 两个源码包均跟踪 `Sakura286/rocm-specs` 的 `main`，已配置服务，首次同步仍指向旧配方，暂缓调度。新版通过本地门禁、推送及展开源码核对后再逐包启用。

依赖预解析中，两个架构的 CPU Torch 和 Triton 均可解析。x86_64 的 ROCm Torch 选到本项目 7.14.1 的 HIP、AMD SMI 和两个 Lt 开发包。riscv64 的 ROCm Torch 等待 AMD SMI 完成 Python 3.15 重建。预解析不计入构建成功数。证据在工作区 `tmp/rocm714-py315/frameworks/` 的 `preview/`、`staging/` 和 `states/20261213-014529/`。

## 2026-12-13 01:36 CST x86_64 Python RPM 快速验证

- Joblib 1.6.0-2.1、Tensile 7.14.1-3.2 和 AMD SMI 7.14.1-4.2 三个 RPM 的 Python ABI 均为 3.15。在独立目录用 Python 3.15.2 运行，Joblib 通过多进程、资源清理和缓存检查，Tensile 通过双进程 ParallelMap 和 CLI 帮助检查。已复核 13 份文件的 SHA-256，未验证 OBS 签名。
- AMD SMI 初测受到另一实验目录的库影响。隔离后复测并核对进程映射，确认 Python 加载了本轮 RPM 的 `amdsmi/libamd_smi.so`，库版本 26.5.0。Radeon 780M 的枚举、型号和显存查询通过。该机没有暴露 `gpu_metrics` 节点，完整指标查询返回 `AMDSMI_STATUS_UNEXPECTED_DATA`，CLI 使用率为 `N/A`。未测试 GPU 计算负载。该 RPM 缺少 Python dist-info，无法通过 importlib.metadata 查询版本。
- OBS 快照中 x86_64 成功 25/35，riscv64 成功 10/33，两个架构均无 failed 或 unresolvable。riscv64 的 AMD SMI 与重试中的 rocm-llvm 仍在构建，最终验收待完成。
- 工作区证据位于 `tmp/rocm714-py315/`，见 `x86-tests/REPORT.md`、`x86-amdsmi-mapping.log` 和 `python-acceptance-013644/result.xml`。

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
