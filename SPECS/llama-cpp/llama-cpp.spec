# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: CHEN Xuan <chenxuan@iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# CPU is the default flavor
%global flavor @BUILD_FLAVOR@%{nil}
%if "%{flavor}" == "rocm"
%bcond rocm 1
%bcond vulkan 0
%elif "%{flavor}" == "vulkan"
%bcond rocm 0
%bcond vulkan 1
%else
%bcond rocm 0
%bcond vulkan 0
%endif

%global build_number 13368
# Private libraries should not expose public ABI
# The libllama* is CLI tools
# The libggml-* entries are dlopen()ed backend plugins under %%{_libdir}/ggml
%global __provides_exclude ^(libllama-.*-impl|libggml-cpu.*|libggml-hip|libggml-vulkan)\\.so
%global __requires_exclude ^libllama-.*-impl\\.so
# Exclude network/model-related, maintainer-only, and GGML_BACKEND_DL-incompatible tests
# The dsv4 and kimi-k3 rollback tests require model files omitted from the release tarball and OBS offline builds
# test-llama-context needs models from the excluded test-generate-models
# test-llama-context-model downloads a model over the network
# test-conversion-fp8 and test-kv-cache-scales require PyTorch and Transformers
%global ctest_exclude_common (test-tokenizers-ggml-vocabs|test-download-model|test-thread-safety|test-state-restore-fragmented|test-recurrent-state-rollback|test-save-load-state|test-quant-type-selection|test-gguf-model-data|test-arg-parser|test-jinja-py|test-backend-ops|test-llama-archs|test-generate-models|test-recurrent-state-rollback-nemotron-h|test-recurrent-state-rollback-dsv4|test-recurrent-state-rollback-kimi-k3|test-llama-context|test-llama-context-model|test-conversion-fp8|test-kv-cache-scales)
%if %{with rocm} || %{with vulkan}
# GPU flavors exclude test-opt because package is built with no GPU device
%global ctest_exclude ^(%{ctest_exclude_common}|test-opt)$
%else
%global ctest_exclude ^%{ctest_exclude_common}$
%endif

%global rocm_version 7.14.1

%global llvm_maj_ver 23

%if %{with rocm}
Name:           llama-cpp-rocm
%elif %{with vulkan}
Name:           llama-cpp-vulkan
%else
Name:           llama-cpp
%endif
Version:        1.2.0
Release:        %autorelease
Summary:        LLM inference in C/C++
%if %{with vulkan}
License:        MIT AND Apache-2.0 AND Unlicense AND BSD-2-Clause AND BSD-3-Clause AND AML-glslang AND MIT-Khronos-old AND (GPL-3.0-or-later WITH Bison-exception-2.2)
%else
License:        MIT AND Apache-2.0 AND Unlicense
%endif
URL:            https://github.com/ggml-org/llama.cpp
VCS:            git:https://github.com/ggml-org/llama.cpp.git
#!RemoteAsset:  sha256:37b7738ab4410424bc0534720c39b9cfd0157f2ee99f971b2428f512c386f895
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz
# Match ggml/src/ggml-vulkan/cmake/shaderc/sources.json. The system glslang
# lacks GL_EXT_cooperative_matrix_maintenance1, required by gated_delta_net_cm.
#!RemoteAsset:  sha256:b0f73c2f50df5f24e78fae6d04f1e95131c65ea3ea13fd8998a317a5d632a51f
Source1:        https://github.com/google/shaderc/archive/b64fd42c4a2a9d501c47aca5d3571f7673a5e9cc.tar.gz
#!RemoteAsset:  sha256:907174a24713c6202c146f164bf81783f1fbc79c8cb821a30f18f159eb980312
Source2:        https://github.com/KhronosGroup/glslang/archive/e1b562a8bed273a02f30b59b66a5d499793cede5.tar.gz
#!RemoteAsset:  sha256:82c62146083fd558735a3171cf97cfc47903ca7d368482e87f94bd44883c0f00
Source3:        https://github.com/KhronosGroup/SPIRV-Tools/archive/ef96ed763b43b59b33b31b362f09a02b729fa1c9.tar.gz
#!RemoteAsset:  sha256:392f4801409aad9c4f1b77745f179952fd6264e4c8bd0fc1bc45dfa6807bf6d0
Source4:        https://github.com/KhronosGroup/SPIRV-Headers/archive/04fd3caa1e8267e4d95c806cad901181728e1006.tar.gz
BuildSystem:    cmake

%if %{with rocm}
# llama.cpp/ggml produces unstable output in riscv64 ROCm with default batch size
Patch2000:      2000-limit-rocm-batch-size.patch
%endif

# Fix RISC-V RVV IQ4_NL/MXFP4 dot products dropping the last odd block
# https://github.com/ggml-org/llama.cpp/pull/30643
Patch2001:      2001-rvv-iq4nl-mxfp4-odd-tail.patch

BuildOption(prep):  -n llama.cpp-%{version}
BuildOption(conf):  -G Ninja
BuildOption(conf):  -DLLAMA_BUILD_IS_DEV=OFF
BuildOption(conf):  -DLLAMA_BUILD_NUMBER=%{build_number}
# Source0 is an archive without .git; preserve the verified release tag commit
BuildOption(conf):  -DLLAMA_BUILD_COMMIT=7b923e60af99239b876f33c192b736623ab573cf
BuildOption(conf):  -DLLAMA_BUILD_EXAMPLES=OFF
BuildOption(conf):  -DLLAMA_TESTS_INSTALL=OFF
# Building the Web UI downloads frontend assets
BuildOption(conf):  -DLLAMA_BUILD_UI=OFF
BuildOption(conf):  -DLLAMA_USE_PREBUILT_UI=OFF
BuildOption(conf):  -DGGML_NATIVE=OFF
BuildOption(conf):  -DGGML_BACKEND_DL=ON
BuildOption(conf):  -DGGML_BACKEND_DIR=%{_libdir}/ggml
%ifarch x86_64
BuildOption(conf):  -DGGML_CPU_ALL_VARIANTS=ON
%endif
%ifarch riscv64
# ggml appends its own -march even with GGML_NATIVE disabled.
%if "%{openruyi_riscv_arch}" != "-march=rva23u64"
BuildOption(conf):  -DGGML_RVV=OFF
BuildOption(conf):  -DGGML_RV_ZFH=OFF
BuildOption(conf):  -DGGML_RV_ZVFH=OFF
BuildOption(conf):  -DGGML_RV_ZICBOP=OFF
BuildOption(conf):  -DGGML_RV_ZIHINTPAUSE=OFF
%endif
%endif
%if %{with rocm}
BuildOption(conf):  -DGGML_HIP=ON
BuildOption(conf):  -DCMAKE_HIP_COMPILER=%{rocmllvm_bindir}/clang++
BuildOption(conf):  -DCMAKE_HIP_COMPILER_ID_TEST_FLAGS_FIRST=-c
BuildOption(conf):  -DAMDGPU_TARGETS=%{rocm_gpu_list_default}
%endif
%if %{with vulkan}
BuildOption(conf):  -DGGML_VULKAN=ON
BuildOption(conf):  -DGGML_VULKAN_SHADERC_SOURCE_DIR=%{_builddir}/%{buildsubdir}/shaderc
%endif
BuildOption(check):  --exclude-regex '%{ctest_exclude}'

BuildRequires:  cmake
BuildRequires:  ninja
BuildRequires:  pkgconfig(openssl)
%if %{with rocm}
BuildRequires:  clang(major) = %{llvm_maj_ver}
BuildRequires:  clang-devel(major) = %{llvm_maj_ver}
BuildRequires:  clang%{llvm_maj_ver}-tools-extra
BuildRequires:  libomp-devel(major) = %{llvm_maj_ver}
BuildRequires:  cmake(amd_comgr)
BuildRequires:  cmake(hip) >= %{rocm_version}
BuildRequires:  cmake(hipblas)
BuildRequires:  cmake(hsa-runtime64)
BuildRequires:  cmake(rocblas)
BuildRequires:  compiler-rt(major) = %{llvm_maj_ver}
BuildRequires:  hipcc
BuildRequires:  lld(major) = %{llvm_maj_ver}
BuildRequires:  llvm(major) = %{llvm_maj_ver}
BuildRequires:  llvm-devel(major) = %{llvm_maj_ver}
BuildRequires:  rocm-device-libs
BuildRequires:  rocm-llvm-macros >= %{rocm_version}
%else
BuildRequires:  libomp-devel
%endif
%if %{with vulkan}
BuildRequires:  cmake(VulkanLoader)
BuildRequires:  pkgconfig(SPIRV-Headers)
BuildRequires:  python3
%endif

# For multimodel AI
Suggests:       ffmpeg
%if %{without rocm}
%if %{without vulkan}
Provides:       llama-cpp-cpu
Conflicts:      llama-cpp-rocm
Conflicts:      llama-cpp-vulkan
%else
Conflicts:      llama-cpp
Conflicts:      llama-cpp-rocm
%endif
%else
Conflicts:      llama-cpp
Conflicts:      llama-cpp-vulkan
%endif

%description
llama.cpp provides performant inference for large language models in plain
C/C++. This package includes command-line tools, a server, and shared libraries.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
%if %{without rocm}
%if %{without vulkan}
Provides:       llama-cpp-devel = %{version}-%{release}
%endif
%endif

%description    devel
Headers, shared-library links, pkg-config metadata, and CMake package files for
developing applications against llama.cpp and ggml.

%prep -a
# Rename cpp-httplib LICENSE to avoid colliding with top-level LICENSE
cp vendor/cpp-httplib/LICENSE LICENSE-cpp-httplib

%if %{with vulkan}
mkdir -p shaderc/third_party/glslang shaderc/third_party/spirv-tools shaderc/third_party/spirv-headers
tar -xf %{SOURCE1} -C shaderc --strip-components=1
tar -xf %{SOURCE2} -C shaderc/third_party/glslang --strip-components=1
tar -xf %{SOURCE3} -C shaderc/third_party/spirv-tools --strip-components=1
tar -xf %{SOURCE4} -C shaderc/third_party/spirv-headers --strip-components=1
cp shaderc/LICENSE LICENSE-shaderc
cp shaderc/third_party/glslang/LICENSE.txt LICENSE-glslang
cp shaderc/third_party/spirv-tools/LICENSE LICENSE-spirv-tools
cp shaderc/third_party/spirv-headers/LICENSE LICENSE-spirv-headers

%build -p
# Shaderc is a nested CMake build and does not inherit Ninja's job limit.
export CMAKE_BUILD_PARALLEL_LEVEL="$RPM_BUILD_NCPUS"
%endif

%check -a
# Smoke-test the newly built CLI
LD_LIBRARY_PATH=%{_vpath_builddir}/bin %{_vpath_builddir}/bin/llama-cli --version

%files
%doc README.md
%license LICENSE LICENSE-cpp-httplib licenses/LICENSE-jsonhpp
%if %{with vulkan}
%license LICENSE-shaderc LICENSE-glslang LICENSE-spirv-tools LICENSE-spirv-headers
%endif
%{_bindir}/llama*
%{_libdir}/ggml/
%{_libdir}/libggml*.so.*
%{_libdir}/libllama-*-impl.so
%{_libdir}/libllama*.so.*
%{_libdir}/libmtmd.so.*

%files devel
%{_includedir}/ggml*.h
%{_includedir}/gguf.h
%{_includedir}/llama*.h
%{_includedir}/mtmd*.h
%{_libdir}/cmake/ggml/
%{_libdir}/cmake/llama/
%{_libdir}/libggml*.so
%{_libdir}/libllama.so
%{_libdir}/libllama-common.so
%{_libdir}/libmtmd.so
%{_libdir}/pkgconfig/llama.pc

%changelog
%autochangelog
