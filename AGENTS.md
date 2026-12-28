# ROCm 主线

`Sakura286/rocm-specs` 的 `main` 对应 OBS 项目 `home:Sakura286:ROCm`。先读[现役状态](docs/status/current.md)，再按需查历史记录。使用 openRuyi 多仓工作区时，先读工作区根目录的 `AGENTS.md`，按 `skills/rpm-obs-upgrade/references/projects.md` 核对项目映射。

- 主线维护 ROCm 7.14.1 及配套的 PyTorch、TorchVision 和 llama.cpp。系统 LLVM 23 由发行版提供。[rocm-llvm](SPECS/rocm-llvm/rocm-llvm.spec) 继续构建 device-libs、COMGR 和 hipcc。依赖某个包不代表主线维护其源码配方。
- 配方在 `SPECS/<包名>/`，目录名通常为 OBS 包名。与实验分支共用 remote，保留 main 的规则和 [workflow](.github/workflows/trigger-obs.yml)。逐包确认组件版本、固定提交和补丁来源。
- 核对 OBS 包侧 `_service` 的 Git URL、`revision=main` 和 `extract=SPECS/<包名>/*`。移除包时检查项目 `_config`、其他包的依赖和两架构的 `_buildinfo`。禁止 Git 仓库存放 `_constraints` 和 SPEC 内嵌 `#!BuildConstraint:`。包级 XML 仅在 OBS 直接维护无前缀副本。x86_64 按需，riscv64 仅 hipblaslt、hipsparselt 可用，其他包如需该约束，须显式限定在 x86_64。核对 _buildinfo、匹配 worker 与实际调度。
- 推送前检查整个差异范围。工作流按变更路径触发，删除的目录也会被选中。手动入口接受 `package`。HTTP 成功后仍须核对 .obsinfo、srcmd5、发布与 RPM。amd64_build/x86_64 快速验证；riscv64_build/riscv64 最终验收含发布、实际产物和功能验证，分别报告。
