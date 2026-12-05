# rocm-specs 主线仓库

本文件适用于 `Sakura286/rocm-specs` 的 `main` 分支（工作区副本 `rocm-specs/`）。工作区公共约定见 `../AGENTS.md`；本地副本、分支与 OBS 项目的唯一映射见 `../skills/rpm-obs-upgrade/references/projects.md`。

## 仓库角色

- `main` 分支对应 OBS 项目 `home:Sakura286:ROCm`，API 为 `https://pickaxe.oerv.ac.cn`；本地 OBS 工作副本为 `obs/home:Sakura286:ROCm/`。
- 当前基线为 ROCm 7.14.1、系统 LLVM 23（`rocm-llvm` 的 `llvm_maj_ver 23`）。源码标签、固定提交和各组件自身版本仍须逐包核实，不能据 SPEC 版本推断升级已完成。
- 该分支是 `rocm10` 实验分支的上游配方来源；两分支使用同一 Git remote，但配方版本、OBS 项目和工具链不同，不互相套用。

## 目录布局

- `SPECS/<包名>/`：单包 SPEC、补丁和辅助文件；OBS 包名通常使用该目录名。
- `SPECS/` 现有 69 个目录，其中 33 个属于 ROCm 栈（`rocm-*`、`hip*`、`roc*`、`miopen`、`half`、`python-tensile`、`amdsmi`、`stinkytofu`）；其余为 `python-torch`、`python-vllm` 等外围包。
- `_service`、`_constraints` 等 OBS 服务配置在 OBS 项目侧维护，不在本仓库的包目录中；修改配方后须核对服务配置的 `revision=main` 和 `extract=SPECS/<包名>/*`。

## OBS 触发工作流

- `.github/workflows/trigger-obs.yml` 在推送到 `main` 时，根据 `git diff` 找出变更的 `SPECS/<包名>`，逐个调用 `https://pickaxe.oerv.ac.cn/trigger/runservice?project=home:Sakura286:ROCm&package=<包名>`。
- `workflow_dispatch` 提供 `package` 输入，用于强制触发单个包。
- Actions 触发成功仅表示 OBS trigger HTTP 请求返回 200；source service 是否实际完成及源码是否更新，仍须核对 OBS `.obsinfo` 的 Git SHA、展开源码 srcmd5、构建／发布结果和实际 RPM。
- 不要向 `main` 推送未经核实的配方，也不要把 `rocm10` 的手动触发流程套用到本项目。

## 验证约定

- `amd64_build/x86_64`（依赖 `openruyi/x86_64`）用于快速验证；`riscv64_build/riscv64`（依赖 `openruyi/riscv64`）用于最终验收。
- 最终验收要求 riscv64 构建、发布、实际 RPM 检查及与包用途相符的功能验证；x86_64 通过不能代替 riscv64。需要目标机时使用 `ssh sh-plct-sg2044`。
- 提交身份使用 `CHEN Xuan <chenxuan@iscas.ac.cn>`；临时文件、日志和构建产物放在工作区 `tmp/<任务名>/`，不使用系统 `/tmp` 或 `/var/tmp`。
