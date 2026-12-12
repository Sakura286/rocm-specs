# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: CHEN Xuan <chenxuan@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# hipFile tests are system tests that need a GPU to run
%bcond test 0

%global rocm_release 10.2
%global rocm_patch 0
%global rocm_version %{rocm_release}.%{rocm_patch}

%global llvm_maj_ver 24

Name:           hipfile
Version:        %{rocm_version}
Release:        %autorelease
Summary:        Direct-to-GPU file I/O library for ROCm
License:        MIT
URL:            https://github.com/ROCm/rocm-systems
# ROCm 10.2.0 source release uses the therock-10.2 tag.
#!RemoteAsset:  sha256:97a6199bd4b9dd61533698a7f56c2e9bf8b1b8d513e6166bcb9140dda5fac725
Source0:        https://github.com/ROCm/rocm-systems/releases/download/therock-10.2/hipfile.tar.gz
BuildSystem:    cmake

BuildOption(prep):  -n hipfile

BuildOption(conf):  -G Ninja
# Offload bundle IDs require an explicit host environment component.
BuildOption(conf):  -DCMAKE_CXX_COMPILER_TARGET=%{_target_cpu}-openruyi-linux-gnu
%ifarch riscv64
# The native GCC directory omits the GNU environment required by offload IDs.
BuildOption(conf):  -DCMAKE_CXX_COMPILER_ARG1="--gcc-triple=%{_target_platform}"
BuildOption(conf):  -DCMAKE_HIP_FLAGS_INIT="--target=%{_target_cpu}-openruyi-linux-gnu --gcc-triple=%{_target_platform}"
%else
BuildOption(conf):  -DCMAKE_HIP_FLAGS_INIT="--target=%{_target_cpu}-openruyi-linux-gnu"
%endif
BuildOption(conf):  -DCMAKE_C_COMPILER=%{rocmllvm_bindir}/clang
BuildOption(conf):  -DCMAKE_CXX_COMPILER=%{rocmllvm_bindir}/clang++
BuildOption(conf):  -DCMAKE_HIP_ARCHITECTURES=%{rocm_gpu_list_default}
BuildOption(conf):  -DCMAKE_INSTALL_LIBDIR=%{_lib}
# Upstream defaults ROCM_PATH to /opt/rocm and otherwise reads
# ${ROCM_PATH}/.info/version, which openRuyi does not provide
# (rocm-core removes it); pass both explicitly.
BuildOption(conf):  -DROCM_PATH=%{_prefix}
BuildOption(conf):  -DROCM_VERSION=%{rocm_version}
# Keep the upstream-default rocprofiler-register integration.
BuildOption(conf):  -DHIPFILE_ROCPROFILER_REGISTER=ON
BuildOption(conf):  -DHIPFILE_INSTALL_EXAMPLES=OFF
# Upstream defines AIS_TESTING on the library itself in test builds.
BuildOption(conf):  -DBUILD_TESTING=%{?with_test:ON}%{!?with_test:OFF}

BuildRequires:  clang(major) = %{llvm_maj_ver}
BuildRequires:  clang%{llvm_maj_ver}-tools-extra
BuildRequires:  cmake
BuildRequires:  cmake(amd_comgr)
BuildRequires:  cmake(hip)
BuildRequires:  cmake(hsa-runtime64)
BuildRequires:  cmake(rocprofiler-register)
BuildRequires:  compiler-rt(major) = %{llvm_maj_ver}
BuildRequires:  lld(major) = %{llvm_maj_ver}
BuildRequires:  llvm(major) = %{llvm_maj_ver}
BuildRequires:  ninja
BuildRequires:  pkgconfig(mount)
BuildRequires:  rocm-cmake
BuildRequires:  rocm-device-libs
BuildRequires:  rocm-hip-devel >= %{rocm_version}
BuildRequires:  rocm-llvm-macros
%if %{with test}
BuildRequires:  cmake(GTest)
%endif

%global _description %{expand:
hipFile is AMD's Infinity Storage library that provides direct-to-GPU
I/O for the ROCm platform. The library provides C APIs for synchronous,
asynchronous, and batch I/O operations, and automatically falls back to
POSIX I/O when operations are unable to use the direct-to-GPU path.
PyTorch links hipfile as hip::hipfile for its GDS (GPUDirect Storage)
support on ROCm.
}

%description
%{_description}

%package        devel
Summary:        Libraries and headers for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       cmake(hip)

%description    devel
%{_description}

%conf -p
export PATH=%{rocmllvm_bindir}:$PATH
# CMake probes HIP before hipFile reads its ROCM_PATH cache entry.
# Clang's device bitcode is in the versioned resource directory.
export HIP_DEVICE_LIB_PATH="$(%{rocmllvm_bindir}/clang -print-resource-dir)/amdgcn/bitcode"
export HIPFLAGS="--rocm-device-lib-path=$HIP_DEVICE_LIB_PATH"

%install -a
rm -f %{buildroot}%{_datadir}/doc/%{name}/LICENSE.md

%check
%if %{with test}
%ctest
%endif

%files
%doc README.md
%license LICENSE.md
%{_bindir}/ais-check
%{_bindir}/ais-stats
%{_libdir}/libhipfile.so.0{,.*}

%files devel
%{_includedir}/hipfile.h
%{_includedir}/hipfile-api-trace.h
%{_libdir}/cmake/hipfile/
%{_libdir}/libhipfile.so

%changelog
%autochangelog
