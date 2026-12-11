# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: CHEN Xuan <chenxuan@iscas.ac.cn>
# SPDX-FileContributor: Yifan Xu <xuyifan@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global rocm_release 10.2
%global rocm_patch 0
%global rocm_version %{rocm_release}.%{rocm_patch}

%global llvm_maj_ver 24

%global tensile_version 4.33.0

%bcond test 0

Name:           hipsparselt
Version:        %{rocm_version}
Release:        %autorelease
Summary:        A SPARSE marshaling library
License:        MIT
URL:            https://github.com/ROCm/rocm-libraries
#!RemoteAsset:  sha256:55aabddfbdd489af3db6da561adac1489495b2793b95106ff3bb4f9bc5f43e9a
Source0:        https://github.com/ROCm/rocm-libraries/releases/download/therock-10.2/hipsparselt.tar.gz
#!RemoteAsset:  sha256:01270735c4451975e0e16065b8d19b76d433b1284ea8b2f054d1c20791e10f49
Source1:        https://github.com/ROCm/rocm-libraries/releases/download/therock-10.2/hipblaslt.tar.gz
# rocisa compiles the release-matched conversion glue into its Python module.
#!RemoteAsset:  sha256:3a452c0c40abdef1326157892127a5495d3ff46f93ba8c359bc2ed281d69578c
Source2:        https://github.com/ROCm/rocm-libraries/releases/download/therock-10.2/stinkytofu.tar.gz
# Patches for hipBLASLt's tensilelite (applied during prep inside hipBLASLt/)
Source3:        0001-hipblaslt-tensilelite-use-system-paths.patch
# Heartbeat during tensilelite ParallelMap2 kernel generation: without periodic
# output the silent phase trips OBS's logidlelimit and times out on slow workers
# (riscv64 emulation). Same fix as rocm-specs hipblaslt.
Source4:        2000-tensilelite-add-heartbeat-during-parallel-map.patch
# Use the distribution nanobind for the bundled hipBLASLt sources.
Source5:        2001-hipblaslt-tensilelite-use-system-nanobind.patch
# Keep only the small post-codegen fields in the parent process; the full
# KernelCodeGenResult list retained every compressed assembly source and
# exhausted 20.9 GiB riscv64 workers at the end of sparse codegen.
Source6:        2002-tensilelite-return-minimal-kernel-results.patch
Source7:        2003-tensilelite-log-codegen-memory.patch
BuildSystem:    cmake

BuildOption(conf):  -DBLAS_INCLUDE_DIR=%{_includedir}/flexiblas
%if %{with test}
BuildOption(conf):  -DHIPSPARSELT_BUILD_TESTING=ON
BuildOption(conf):  -DHIPSPARSELT_ENABLE_CLIENT=ON
%else
BuildOption(conf):  -DHIPSPARSELT_BUILD_TESTING=OFF
BuildOption(conf):  -DHIPSPARSELT_ENABLE_CLIENT=OFF
%endif
BuildOption(conf):  -DCMAKE_Fortran_COMPILER=gfortran
BuildOption(conf):  -DCMAKE_VERBOSE_MAKEFILE=ON
BuildOption(conf):  -DCMAKE_INSTALL_RPATH=%{_libdir}/llvm%{llvm_maj_ver}/lib/%{_target_platform}
BuildOption(conf):  -DGPU_TARGETS="gfx942;gfx950"
BuildOption(conf):  -DTENSILELITE_LIBRARY_FORMAT=msgpack
BuildOption(conf):  -Dnanobind_ROOT=%(python3 -m nanobind --cmake_dir)
BuildOption(conf):  -G Ninja
# Offload bundle IDs require an explicit host environment component.
BuildOption(conf):  -DCMAKE_CXX_COMPILER_TARGET=%{_target_cpu}-openruyi-linux-gnu
%ifarch riscv64
# The native GCC directory omits the GNU environment required by offload IDs.
BuildOption(conf):  -DCMAKE_CXX_COMPILER_ARG1="--gcc-triple=%{_target_platform}"
%endif
%ifarch riscv64
BuildOption(conf):  -DCMAKE_HIP_FLAGS_INIT="--target=%{_target_cpu}-openruyi-linux-gnu --gcc-triple=%{_target_platform}"
# Reduce simultaneous codegen allocations on the default OBS workers.
BuildOption(conf):  -DTENSILELITE_BUILD_PARALLEL_LEVEL=2
%else
BuildOption(conf):  -DCMAKE_HIP_FLAGS_INIT="--target=%{_target_cpu}-openruyi-linux-gnu"
%endif
BuildOption(conf):  -DHIPBLASLT_TENSILELITE_PATH=%{_builddir}/%{buildsubdir}/hipblaslt/tensilelite
# Consume the distribution Origami package inside the bundled hipBLASLt tree.
BuildOption(conf):  -DHIPBLASLT_ENABLE_THEROCK=ON
# Only TensileLite codegen is used; the RocRoller backend is not packaged.
BuildOption(conf):  -DHIPBLASLT_ENABLE_ROCROLLER=OFF
BuildOption(conf):  -DHIPBLASLT_ENABLE_OPENMP=OFF
BuildOption(conf):  -DCMAKE_C_COMPILER=%{rocmllvm_bindir}/clang
BuildOption(conf):  -DCMAKE_CXX_COMPILER=%{rocmllvm_bindir}/clang++

BuildRequires:  clang(major) = %{llvm_maj_ver}
BuildRequires:  clang%{llvm_maj_ver}-tools-extra
BuildRequires:  cmake
BuildRequires:  cmake(amd_comgr)
BuildRequires:  rocm-hip-devel >= %{rocm_version}
BuildRequires:  cmake(hip)
BuildRequires:  hipsparse-devel >= %{rocm_version}
BuildRequires:  cmake(hipsparse)
BuildRequires:  cmake(hsa-runtime64)
BuildRequires:  cmake(origami)
BuildRequires:  cmake(rocm_smi)
BuildRequires:  rocsparse-devel >= %{rocm_version}
BuildRequires:  cmake(rocsparse)
BuildRequires:  compiler-rt(major) = %{llvm_maj_ver}
BuildRequires:  gcc-fortran
BuildRequires:  lld(major) = %{llvm_maj_ver}
BuildRequires:  llvm(major) = %{llvm_maj_ver}
BuildRequires:  ninja
BuildRequires:  libomp-devel(major) = %{llvm_maj_ver}
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(msgpack)
BuildRequires:  pkgconfig(python3)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  python3dist(joblib)
# Let joblib/loky reap Tensile workers when one dies; without psutil it falls
# back to pgrep, which the minimal build root does not provide.
BuildRequires:  python3dist(psutil)
BuildRequires:  python3dist(pytest)
BuildRequires:  python3dist(packaging)
BuildRequires:  python3dist(filelock)
BuildRequires:  python3dist(numpy)
BuildRequires:  python3dist(msgpack)
# nanobind is used to build the rocisa native module (build-time only)
BuildRequires:  python3dist(nanobind)
BuildRequires:  python3dist(pyyaml)
BuildRequires:  python3dist(setuptools)
BuildRequires:  rocm-cmake
BuildRequires:  rocm-device-libs
BuildRequires:  rocminfo
BuildRequires:  rocm-llvm-macros
BuildRequires:  roctracer-devel

%if %{with test}
BuildRequires:  chrpath
BuildRequires:  pkgconfig(openblas)
BuildRequires:  pkgconfig(gtest)
BuildRequires:  pkgconfig(gmock)
%endif

%global _description %{expand:
hipSPARSELt is a SPARSE marshaling library that provides general sparse
matrix-matrix multiplication using structured sparsity. It offers a flexible
API and supports multiple backends.
}

%description
%{_description}

%package        devel
Summary:        The hipSPARSELt development package
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
The hipSPARSELt development package.

%if %{with test}
%package        test
Summary:        Tests for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    test
%{_description}
%endif

%prep
%autosetup -p1 -n %{name}
tar xf %{SOURCE1}
cd hipblaslt
# Restore the monorepo sibling source layout for the rocisa conversion glue.
# hipsparselt sets ROCM_LIBRARIES_ROOT to <source>/../.., i.e. BUILD/, so
# stinkytofu must land in BUILD/shared/, one level above the build root.
# From this nested hipblaslt/ directory that is ../../../shared (compare
# hipblaslt.spec, which uses ../../shared from its top-level source dir).
mkdir -p ../../../shared
tar -xf %{SOURCE2} -C ../../../shared
patch --fuzz=0 -p1 < %{SOURCE3}
patch --fuzz=0 -p1 < %{SOURCE4}
patch --fuzz=0 -p1 < %{SOURCE5}
patch --fuzz=0 -p1 < %{SOURCE6}
patch --fuzz=0 -p1 < %{SOURCE7}
find tensilelite -type f -name "*.py" -exec sed -i 's/amdclang++/clang++/g; s/amdclang/clang/g' {} +
cd ..

%conf -p
# The GNU host target differs from the distribution LLVM runtime directory.
export LIBRARY_PATH=%{_libdir}/llvm%{llvm_maj_ver}/lib/%{_target_platform}${LIBRARY_PATH:+:$LIBRARY_PATH}
export PATH=%{rocmllvm_bindir}:$PATH
export TENSILE_ROCM_ASSEMBLER_PATH=%{rocmllvm_bindir}/clang++
export TENSILE_ROCM_OFFLOAD_BUNDLER_PATH=%{rocmllvm_bindir}/clang-offload-bundler

%build
export PATH=%{rocmllvm_bindir}:$PATH
export LIBRARY_PATH=%{_libdir}/llvm%{llvm_maj_ver}/lib/%{_target_platform}${LIBRARY_PATH:+:$LIBRARY_PATH}
# Check upstream host-only true16 regressions before generating the full library.
%cmake_build --target _rocisa
export PYTHONPATH="$PWD/%{_vpath_builddir}/hipblaslt-codegen/hipblaslt/tensilelite/rocisa:$PWD/hipblaslt/tensilelite${PYTHONPATH:+:$PYTHONPATH}"
ROCISA_BACKEND=rocisa python3 -m pytest -q -o addopts= \
    --confcutdir=hipblaslt/tensilelite/tensilelite/Tests/unit \
    hipblaslt/tensilelite/tensilelite/Tests/unit/test_amax_true16_activation.py
%cmake_build

%install -a
rm -f %{buildroot}%{_datadir}/doc/hipsparselt/LICENSE.md

%files
%doc README.md
%license LICENSE.md
%{_libdir}/libhipsparselt.so.*
%{_libdir}/hipsparselt/

%files devel
%{_includedir}/hipsparselt/
%{_libdir}/cmake/hipsparselt/
%{_libdir}/libhipsparselt.so

%if %{with test}
%files test
%{_bindir}/hipsparselt*
%endif

%changelog
%autochangelog
