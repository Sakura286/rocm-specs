# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: CHEN Xuan <chenxuan@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Originally extracted from Fedora Project
# Authors: The Fedora Project Contributors

%global srcname torch

# PyTorch upstream use clang as default toolchain
%global toolchain clang

%global miniz_version 3.0.2

%bcond test 1

# The default flavor builds a CPU-only torch
%global flavor @BUILD_FLAVOR@%{nil}
%if "%{flavor}" == "rocm"
%bcond rocm 1
%else
%bcond rocm 0
%endif

# MPI process group is optional. RCCL multi-node bootstraps via torchrun/TCPStore.
# TODO: openmpi not included in openRuyi
%bcond mpi 0

%global _lto_cflags %nil

# Disable dwz with rocm because memory can be exhausted
%if %{with rocm}
%define _find_debuginfo_dwz_opts %{nil}
%endif

# Pytorch third-party buildrequires
#
# These system_xxx is kept for debug with some reasons:
#
# 1. some package that is not included in openRuyi.
# 2. some package on openRuyi lack some required component.
# 3. the corresponding version is mismatched with openRuyi.
%bcond system_flatbuffers 0
# Pytorch hardcode httplib to third_party/cpp-httplib
%bcond system_httplib 0
# TODO: kineto not included in openruyi
%bcond system_kineto 0
# TODO: tensorpipe not included in openRuyi
%bcond system_tensorpipe 0

%if %{with rocm}
Name:           python-%{srcname}-rocm
%else
Name:           python-%{srcname}
%endif
Version:        2.15.0
Release:        %autorelease
Summary:        PyTorch AI/ML framework
# From pyproject.toml; ISC is from bundled TensorPipe.
License:        Apache-2.0 AND (Apache-2.0 WITH LLVM-exception) AND BSD-2-Clause AND BSD-3-Clause AND BSL-1.0 AND ISC AND MIT
URL:            https://pytorch.org/
VCS:            git:https://github.com/pytorch/pytorch.git
# The PyPI package is wheels-only(binary package)
# The GitHub tag archive excludes submodules
# The official release asset includes the third_party C++ sources needed for a distro source build
#!RemoteAsset:  sha256:d0688c9feb1139c6304675c41f4c5fbb8e5b084f19a83d9f95ddcb10ced9e3e7
Source0:        https://github.com/pytorch/pytorch/releases/download/v%{version}/pytorch-v%{version}.tar.gz
# Functional smoke test for the just-built torch, run by the check phase.
Source1:        pytorch-smoke-test.py
BuildSystem:    pyproject

BuildOption(prep):  -n pytorch-v%{version}
# packages: torch, torchgen, functorch, torchrun
BuildOption(install):  -l '*torch*'
# torch.lib.lib*: C++ shared libs
# torchgen.static_runtime.gen_static_runtime_ops: imports non-opensource Meta-internal libfb;
# torch.utils.tensorboard*: needs tensorboard, not yet packaged in openRuyi.
BuildOption(check):  -e 'torch.lib.lib*'
BuildOption(check):  -e 'torchgen.static_runtime.gen_static_runtime_ops'
BuildOption(check):  -e 'torch.utils.tensorboard*'

BuildRequires:  clang
BuildRequires:  clang-tools-extra
BuildRequires:  cmake
BuildRequires:  cmake(concurrentqueue)
BuildRequires:  cmake(fmt)
BuildRequires:  cmake(LLVM)
BuildRequires:  cmake(ONNX)
BuildRequires:  cmake(onnxruntime)
BuildRequires:  cmake(sleef)
BuildRequires:  cmake(zlib)
BuildRequires:  compiler-rt
BuildRequires:  cpuinfo
BuildRequires:  eigen3
BuildRequires:  foxi-devel
BuildRequires:  fp16-devel
BuildRequires:  fxdiv-devel
BuildRequires:  libomp-devel
BuildRequires:  libstdc++-devel
BuildRequires:  lld
BuildRequires:  ninja
BuildRequires:  pkgconfig(nlohmann_json)
BuildRequires:  pkgconfig(numa)
BuildRequires:  pkgconfig(openblas64)
BuildRequires:  pkgconfig(protobuf)
BuildRequires:  pkgconfig(python3)
BuildRequires:  pkgconfig(valgrind)
BuildRequires:  pocketfft-devel
BuildRequires:  pthreadpool-devel
BuildRequires:  psimd-devel
BuildRequires:  pyproject-rpm-macros
BuildRequires:  python3dist(filelock)
BuildRequires:  python3dist(fsspec)
BuildRequires:  python3dist(jinja2)
BuildRequires:  python3dist(networkx)
BuildRequires:  python3dist(numpy)
BuildRequires:  python3dist(packaging)
BuildRequires:  python3dist(pip)
BuildRequires:  python3dist(pybind11)
BuildRequires:  python3dist(pyyaml)
BuildRequires:  python3dist(scikit-build-core)
BuildRequires:  python3dist(setuptools)
BuildRequires:  python3dist(six)
BuildRequires:  python3dist(sympy)
BuildRequires:  python3dist(typing-extensions)

%if %{with system_httplib}
BuildRequires:  cmake(httplib)
%endif

%if %{with mpi}
BuildRequires:  openmpi-devel
%endif

%if %{with test}
BuildRequires:  pkgconfig(gmock)
BuildRequires:  pkgconfig(gtest)
# urllib3 is needed by torch.distributed.elastic.rendezvous.etcd_rendezvous_backend
BuildRequires:  python3dist(urllib3)
%endif

%if %{with system_flatbuffers}
BuildRequires:  pkgconfig(flatbuffers)
%endif

%if %{with rocm}
BuildRequires:  cmake(amd_comgr)
BuildRequires:  cmake(amd_smi)
BuildRequires:  cmake(hip)
BuildRequires:  cmake(hipblas)
BuildRequires:  cmake(hipblaslt)
BuildRequires:  cmake(hipcub)
BuildRequires:  cmake(hipfft)
BuildRequires:  cmake(hipfile)
BuildRequires:  cmake(hiprand)
BuildRequires:  cmake(hiprtc)
BuildRequires:  cmake(hipsparse)
BuildRequires:  cmake(hipsparselt)
BuildRequires:  cmake(hipsolver)
BuildRequires:  cmake(hsa-runtime64)
BuildRequires:  cmake(miopen)
BuildRequires:  cmake(rccl)
BuildRequires:  cmake(rocblas)
BuildRequires:  cmake(rocfft)
BuildRequires:  cmake(rocm-core)
BuildRequires:  cmake(rocprim)
BuildRequires:  cmake(rocrand)
BuildRequires:  cmake(rocsolver)
BuildRequires:  cmake(rocthrust)
BuildRequires:  pkgconfig(magma)
BuildRequires:  rocm-cmake
BuildRequires:  rocm-llvm-macros
BuildRequires:  roctracer-devel
%endif

# torch.compile generates C++ at runtime and uses the matching Torch headers.
Requires:       %{name}-inductor-devel%{?_isa} = %{version}-%{release}
Requires:       libomp
Requires:       python3dist(dill)
Requires:       python3dist(pyyaml)
%if %{with rocm}
Requires:       amdsmi
%endif

%if %{with rocm}
Provides:       pytorch-rocm = %{version}-%{release}
Conflicts:      python-%{srcname}
%else
Provides:       python-%{srcname} = %{version}-%{release}
Provides:       pytorch = %{version}-%{release}
Provides:       python3-%{srcname} = %{version}-%{release}
Provides:       python3-%{srcname}%{?_isa} = %{version}-%{release}
%python_provide python3-%{srcname}
Conflicts:      python-%{srcname}-rocm
%endif

%package inductor-devel
Summary:        Headers and compiler dependencies for TorchInductor
# Keep the headers in sync on downgrades without pulling in the full CMake SDK.
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       gcc-c++
Requires:       pkgconfig(python3)
%ifarch x86_64
# Inductor's AVX probes silently fall back to scalar code without sleef.h.
Requires:       pkgconfig(sleef)
%endif
%if %{with rocm}
Conflicts:      python-%{srcname}-inductor-devel
%else
Conflicts:      python-%{srcname}-rocm-inductor-devel
%endif

%description inductor-devel
TorchInductor compiles CPU kernels and their Python bindings at runtime.
The headers it uses depend on the operators and the target architecture.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       cmake(concurrentqueue)
Requires:       cmake(fmt)
Requires:       cmake(protobuf)
%if %{with rocm}
# Include the exported ROCm targets and the components probed by LoadHIP.
Requires:       cmake(amd_comgr)
Requires:       cmake(amd_smi)
Requires:       cmake(hip)
Requires:       cmake(hipblas)
Requires:       cmake(hipblaslt)
Requires:       cmake(hipcub)
Requires:       cmake(hipfft)
Requires:       cmake(hipfile)
Requires:       cmake(hiprand)
Requires:       cmake(hiprtc)
Requires:       cmake(hipsparse)
Requires:       cmake(hipsparselt)
Requires:       cmake(hipsolver)
Requires:       cmake(hsa-runtime64)
Requires:       cmake(miopen)
Requires:       cmake(rccl)
Requires:       cmake(rocblas)
Requires:       cmake(rocprim)
Requires:       cmake(rocrand)
Requires:       cmake(rocsolver)
Requires:       cmake(rocthrust)
%endif

%description devel
CMake metadata and dependencies for building extensions against %{name}.
The matching runtime pulls in the Torch headers.

%if %{with test}
%package test
Summary:        Installed native test payload for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description test
Native test programs, helper libraries, and fixtures for post-install
validation of %{name}. This is not the complete upstream Python test suite.
%endif

%patchlist
# Clang fails on a -Wc2y-extensions diagnostic from benchmark's __COUNTER__ preprocessor check.
1000-benchmark-silence-c2y-counter-warning.patch
# Add gfx1100/gfx1101/gfx1151 to getHipblasltPreferredArchs()
# On gfx1100 rocBLAS fp16 GEMM has no Tensile solution for some shapes and fails with
# HIPBLAS_STATUS_INTERNAL_ERROR; default to hipBLASLt there
# https://github.com/pytorch/pytorch/commit/10a5f2ff7c90d8c84938b0e789ab2f4145f90b5d
1001-default-to-hipblaslt-on-gfx110x.patch
# In pytorch-smoke-test.py, torch.dot()/torch.vdot() on complex tensors return 0
# because ATen's BLAS ABI probe misdetects OpenBLAS's cblas_*dot*_sub interface
# force the CBLAS complex-dot path
# There is similar solution in downstream:
# https://github.com/conda-forge/pytorch-cpu-feedstock/issues/180
# https://github.com/conda-forge/pytorch-cpu-feedstock/blob/main/recipe/patches/0004-Use-BLAS_USE_CBLAS_DOT-for-OpenBLAS-builds.patch
2001-force-cblas-complex-dot-for-openblas.patch
2002-use-system-googletest.patch
2003-use-system-fmt.patch
2004-use-system-cmake-dependencies.patch
# Remove git submodule checks
2005-skip-unused-submodule-prebuild-checks.patch
# Workaround for system llvm22 AMDGPU codegen bug
# Should Drop this if llvm 23.1.0 enabled
2006-loss-hip-O0-workaround-llvm22-codegen.patch
# Adapt shared CUDA/HIP declarations to the ROCm 7.2 clang ABI.
2007-fix-rocm-compatibility.patch
# Skip try-run phase of cmake for bundled 'benchmark'
2008-skip-benchmark-try-run.patch
# Install the GLOO test
2009-install-cpu-gloo-test.patch
# Avoid compiling and dispatching RVV code for the rva20 baseline.
2010-gate-rvv-kernel-on-vector-target.patch
# Drop license-files entries for unbundled third_party dirs removed in %prep
2011-prune-unbundled-license-files.patch
# Find the ROCm CMake packages named by the exported targets when downstream
# projects have not enabled HIP themselves, instead of relying on LoadHIP.
2012-caffe2config-find-hip-deps.patch
# Set INSTALL_RPATH on the installed test_shim binary, like its siblings.
2013-fix-test-shim-install-rpath.patch
# Export the fmt link dependency of the public c10d headers.
2014-export-fmt-for-install-consumers.patch

%description
PyTorch is a Python package that provides two high-level features:

 * Tensor computation (like NumPy) with strong GPU acceleration
 * Deep neural networks built on a tape-based autograd system

You can reuse your favorite Python packages such as NumPy, SciPy,
and Cython to extend PyTorch when needed.

%prep -a
# GitHub release tarballs identify the version as an alpha, so replace that
echo "%{version}" > version.txt

# Remove bundled egg-info
rm -rf %{srcname}.egg-info

# Release comes fully loaded with third party src
# Remove what we can
#
# For 2.1 this is all but miniz-2.1.0
# Instead of building as a library, caffe2 reaches into
# the third_party dir to compile the file.
# mimiz is licensed MIT
# https://github.com/richgel999/miniz/blob/master/LICENSE
mv third_party/miniz-%{miniz_version} .
%if %{without system_flatbuffers}
# Need the just untarred flatbuffers/flatbuffers.h
mv third_party/flatbuffers .
%endif

%if %{without system_tensorpipe}
mv third_party/tensorpipe .
%endif

%if %{without system_httplib}
mv third_party/cpp-httplib .
%endif

%if %{without system_kineto}
mv third_party/kineto .
%endif

mv third_party/gloo .
%if %{with test}
mv third_party/benchmark .
%endif
mv third_party/mslk .

# Remove everything
rm -rf third_party/*
# Put stuff back
mv miniz-%{miniz_version} third_party

%if %{without system_flatbuffers}
mv flatbuffers third_party
%endif

%if %{without system_tensorpipe}
mv tensorpipe third_party
%endif

%if %{without system_httplib}
mv cpp-httplib third_party
%endif

%if %{without system_kineto}
mv kineto third_party
%endif

mv mslk third_party

mv gloo third_party

%if %{with test}
# googletest is provided by the system gtest-devel (openRuyi package) instead
# of the vendored submodule -- see 2002-use-system-googletest.patch, which makes
# PyTorch's cmake call find_package(GTest) and alias the GTest:: targets to the
# bare names the test CMakeLists link against.
mv benchmark third_party

# Benchmark configuration is applied by patch 2008.
%endif

# Fake out pocketfft, and system header will be used
mkdir third_party/pocketfft
cp %{_includedir}/pocketfft_hdronly.h third_party/pocketfft/

# Use the system valgrind headers
mkdir third_party/valgrind-headers
cp %{_includedir}/valgrind/* third_party/valgrind-headers

%if %{with rocm}
./tools/amd_build/build_amd.py
%endif

%generate_buildrequires
# We use a git tarball instead of PyPI version
export PYTORCH_BUILD_VERSION=%{version}
export PYTORCH_BUILD_NUMBER=1
# Too much extra packages for PyTorch, use '-R' to skip them
%pyproject_buildrequires -R

%build -p
export PYTORCH_BUILD_VERSION=%{version}
export PYTORCH_BUILD_NUMBER=1
# Control the number of jobs
# The build can fail if too many threads exceed the physical memory
# Run at least one thread, more if CPU & memory resources are available.
COMPILE_JOBS=`nproc`
if [ ${COMPILE_JOBS}x = x ]; then
    COMPILE_JOBS=1
fi
# Take into account memory usage per core, do not thrash real memory
# TraceType/VariableType files can consume 4GB+ per compilation unit
# Use a more conservative estimate: 4GB per job for safety
BUILD_MEM=4
MEM_KB=0
MEM_KB=`cat /proc/meminfo | grep MemTotal | awk '{ print $2 }'`
MEM_MB=`eval "expr ${MEM_KB} / 1024"`
MEM_GB=`eval "expr ${MEM_MB} / 1024"`
COMPILE_JOBS_MEM=`eval "expr 1 + ${MEM_GB} / ${BUILD_MEM}"`
if [ "$COMPILE_JOBS_MEM" -lt "$COMPILE_JOBS" ]; then
    COMPILE_JOBS=$COMPILE_JOBS_MEM
fi
# Ensure at least 2 jobs to avoid single-threading the large files
if [ "$COMPILE_JOBS" -lt 2 ]; then
    COMPILE_JOBS=2
fi
export MAX_JOBS=$COMPILE_JOBS

# For verbose cmake output
# export VERBOSE=ON
# For verbose linking
# export CMAKE_SHARED_LINKER_FLAGS=-Wl,--verbose

# Manually set this hardening flag
export CMAKE_EXE_LINKER_FLAGS=-pie
export BUILD_CUSTOM_PROTOBUF=OFF
export BUILD_NVFUSER=OFF
export BUILD_SHARED_LIBS=ON
export BUILD_TEST=OFF
%if %{with test}
export BUILD_TEST=ON
%endif
# Use Release instead of RelWithDebInfo to reduce compile time and memory usage
export CMAKE_BUILD_TYPE=Release
export CMAKE_FIND_PACKAGE_PREFER_CONFIG=ON
export CAFFE2_LINK_LOCAL_PROTOBUF=OFF
export INTERN_BUILD_MOBILE=OFF
export USE_CUDA=OFF
export USE_FAKELOWP=OFF
export USE_FBGEMM=OFF
export USE_FLASH_ATTENTION=OFF
export USE_GLOO=ON
export USE_ITT=OFF
export USE_KINETO=OFF
export USE_KLEIDIAI=OFF
export USE_LITE_INTERPRETER_PROFILER=OFF
export USE_LITE_PROTO=OFF
export USE_MAGMA=OFF
export USE_MEM_EFF_ATTENTION=OFF
export USE_MKLDNN=OFF
export USE_MPI=OFF
export USE_MSLK=OFF
export USE_NCCL=OFF
export USE_NNPACK=OFF
export USE_NUMPY=ON
export USE_OPENMP=ON
export USE_PYTORCH_QNNPACK=OFF
export USE_ROCM=OFF
export USE_SYSTEM_SLEEF=ON
export USE_SYSTEM_EIGEN_INSTALL=ON
export USE_SYSTEM_ONNX=ON
export USE_SYSTEM_PYBIND11=ON
export USE_SYSTEM_LIBS=OFF
export USE_SYSTEM_NCCL=OFF
export USE_XNNPACK=OFF
export USE_XPU=OFF
export USE_SYSTEM_PTHREADPOOL=ON
export USE_SYSTEM_CPUINFO=ON
export USE_SYSTEM_FP16=ON
export USE_SYSTEM_FXDIV=ON
export USE_SYSTEM_PSIMD=ON
export USE_SYSTEM_XNNPACK=OFF
export USE_DISTRIBUTED=ON
export USE_TENSORPIPE=ON
%if %{without system_tensorpipe}
export TP_BUILD_LIBUV=OFF
%endif

%if %{with mpi}
export USE_MPI=ON
%endif

%if %{with rocm}
export USE_ROCM=ON
export USE_ROCM_CK_SDPA=OFF
export USE_ROCM_CK_GEMM=OFF
export USE_FBGEMM_GENAI=OFF

export USE_MAGMA=ON
# RCCL is NCCL's ROCm counterpart. ProcessGroupNCCL talks to it through the
# NCCL API (hipify maps <nccl.h> to <rccl/rccl.h>). Bundled third_party/nccl
# is CUDA-only; cmake/External/rccl.cmake requires USE_SYSTEM_NCCL and
# find_package(rccl). MPI is not required to enable this path.
export USE_NCCL=ON
export USE_SYSTEM_NCCL=ON
export HIP_PATH=`hipconfig -p`
export ROCM_PATH=`hipconfig -R`

# pytorch uses clang, not hipcc
export HIP_CLANG_PATH=%{rocmllvm_bindir}
export PYTORCH_ROCM_ARCH=%{rocm_gpu_list_default}

# System clang cannot auto-detect rocm-device-libs bitcode; set both
# HIP_DEVICE_LIB_PATH and HIPFLAGS so compiler detection and CMake
# builds can find it under <resource-dir>/lib/amdgcn/bitcode.
# LLVM 23 HIP bundler requires a full host triple via --target, but
# compiler-rt is installed under %{_target_platform} (no -gnu env), so
# alias it through a build-local resource dir. The compile-only HIP
# compiler-ID probe yields the real Clang ID/version and keeps the
# ABI probe linking against the aliased builtins.
export CMAKE_HIP_COMPILER_ID_TEST_FLAGS_FIRST=-c
export _hip_resource_dir="$(%{rocmllvm_bindir}/clang -print-resource-dir)"
export _hip_resource_farm="%{_builddir}/hip-resource-dir"
mkdir -p "$_hip_resource_farm/lib"
ln -sfn "$_hip_resource_dir/include" "$_hip_resource_farm/include"
ln -sfn "$_hip_resource_dir/lib/amdgcn" "$_hip_resource_farm/lib/amdgcn"
ln -sfn "$_hip_resource_dir/lib/%{_target_platform}" \
    "$_hip_resource_farm/lib/%{_target_platform}"
ln -sfn "$_hip_resource_dir/lib/%{_target_platform}" \
    "$_hip_resource_farm/lib/%{_target_platform}-gnu"
export HIP_DEVICE_LIB_PATH="$_hip_resource_farm/lib/amdgcn/bitcode"
export HIPFLAGS="--target=%{_target_cpu}-openruyi-linux-gnu --rocm-device-lib-path=$HIP_DEVICE_LIB_PATH -resource-dir=$_hip_resource_farm"

export CMAKE_NO_SYSTEM_FROM_IMPORTED=ON
%endif

export LDFLAGS="-fuse-ld=lld %{build_ldflags}"
export CMAKE_LIBRARY_PATH=%{_libdir}
export CMAKE_PREFIX_PATH="%{_prefix}:%{_libdir}/cmake:%{python3_sitearch}"

# See 2001-force-cblas-complex-dot-for-openblas.patch
export PYTORCH_BLAS_USE_CBLAS_DOT=ON

%install -p
%if %{with rocm}
export USE_ROCM=ON
export USE_ROCM_CK=OFF
export USE_NCCL=ON
export USE_SYSTEM_NCCL=ON
export HIP_PATH=`hipconfig -p`
export ROCM_PATH=`hipconfig -R`

# pytorch uses clang, not hipcc
export HIP_CLANG_PATH=%{rocmllvm_bindir}
export PYTORCH_ROCM_ARCH=%{rocm_gpu_list_default}
# Reuse the resource-dir farm created in %build.
export CMAKE_HIP_COMPILER_ID_TEST_FLAGS_FIRST=-c
export _hip_resource_farm="%{_builddir}/hip-resource-dir"
export HIP_DEVICE_LIB_PATH="$_hip_resource_farm/lib/amdgcn/bitcode"
export HIPFLAGS="--target=%{_target_cpu}-openruyi-linux-gnu --rocm-device-lib-path=$HIP_DEVICE_LIB_PATH -resource-dir=$_hip_resource_farm"
%endif

%install -a
# Split runtime compilation headers from the CMake dependencies of the SDK.
sed -i -E '\#%{python3_sitearch}/torch/(include|share/cmake)(/|$)#d' \
    %{pyproject_files}

%if %{with test}
# Test files belong to -test, not the main package
sed -i \
    -e '\#%{python3_sitearch}/torch/bin/\(FileStoreTest\|HashStoreTest\|ProcessGroupGlooAsyncTest\|ProcessGroupGlooTest\|ProcessGroupNCCLErrorsTest\|ProcessGroupNCCLTest\|TCPStoreTest\|test_aoti_abi_check\|test_api\|test_cpp_rpc\|test_dist_autograd\|test_jit\|test_lazy\|test_shim\)$#d' \
    -e '\#%{python3_sitearch}/torch/bin/\(script_module_v4\.ptl\|test_interpreter_async\.pt\)$#d' \
    -e '\#%{python3_sitearch}/torch/bin/upgrader_models#d' \
    -e '\#%{python3_sitearch}/torch/lib/\(libaoti_custom_ops\|libbackend_with_compiler\|libc10d_hip_test\|libjitbackend_test\|libtorchbind_test\)\.so$#d' \
    -e '\#%{python3_sitearch}/torch/test/#d' \
    -e '\#%{python3_sitearch}/torch/test$#d' \
    %{pyproject_files}
%endif

%check -a
%if %{with test}
# Default %check only checks imports
# Additionally run a small functional smoke against the just-built tree:
# real matmul, autograd, a training step, a complex dot/vdot guard, and
# (ROCm) a compile-time check that ProcessGroupNCCL/RCCL was built in
# Fedora/Debian/Arch do not run PyTorch's own test/*.py suite at build time either;
# A smoke is enough to catch base functionality
PYTHONPATH="%{buildroot}%{python3_sitearch}:%{buildroot}%{python3_sitelib}" \
PYTHONDONTWRITEBYTECODE=1 \
%{__python3} -sP %{SOURCE1}
%endif

%files -f %{pyproject_files}
%doc README.md NOTICE
%{_bindir}/torchfrtrace
%{_bindir}/torchrun

%files inductor-devel
%license LICENSE NOTICE
%if %{without system_tensorpipe}
%license third_party/tensorpipe/LICENSE.txt
%endif
%dir %{python3_sitearch}/torch
%{python3_sitearch}/torch/include/

%files devel
%{python3_sitearch}/torch/share/cmake/

%if %{with test}
%files test
%{python3_sitearch}/torch/bin/FileStoreTest
%{python3_sitearch}/torch/bin/HashStoreTest
%{python3_sitearch}/torch/bin/ProcessGroupGlooTest
%if %{with rocm}
%{python3_sitearch}/torch/bin/ProcessGroupGlooAsyncTest
%{python3_sitearch}/torch/bin/ProcessGroupNCCLErrorsTest
%{python3_sitearch}/torch/bin/ProcessGroupNCCLTest
%endif
%{python3_sitearch}/torch/bin/TCPStoreTest
%{python3_sitearch}/torch/bin/script_module_v4.ptl
%{python3_sitearch}/torch/bin/test_aoti_abi_check
%{python3_sitearch}/torch/bin/test_api
%{python3_sitearch}/torch/bin/test_cpp_rpc
%{python3_sitearch}/torch/bin/test_dist_autograd
%{python3_sitearch}/torch/bin/test_interpreter_async.pt
%{python3_sitearch}/torch/bin/test_jit
%{python3_sitearch}/torch/bin/test_lazy
%{python3_sitearch}/torch/bin/test_shim
%{python3_sitearch}/torch/bin/upgrader_models/
%{python3_sitearch}/torch/lib/libaoti_custom_ops.so
%{python3_sitearch}/torch/lib/libbackend_with_compiler.so
%if %{with rocm}
%{python3_sitearch}/torch/lib/libc10d_hip_test.so
%endif
%{python3_sitearch}/torch/lib/libjitbackend_test.so
%{python3_sitearch}/torch/lib/libtorchbind_test.so
%{python3_sitearch}/torch/test/
%endif

%changelog
%autochangelog
