# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: CHEN Xuan <chenxuan@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# hipFile tests are system tests that need a GPU to run
%bcond test 0

%global rocm_release 7.14
%global rocm_patch   1
%global rocm_version %{rocm_release}.%{rocm_patch}

%global llvm_maj_ver 23

Name:           hipfile
Version:        %{rocm_version}
Release:        %autorelease
Summary:        Direct-to-GPU file I/O library for ROCm
License:        MIT
URL:            https://github.com/ROCm/rocm-systems
#!RemoteAsset:  sha256:3a6ae6ef43378d2d6dab797d777e51f06bbfcf60c0d84577d1dfdcea116ece66
Source0:        https://github.com/ROCm/rocm-systems/releases/download/therock-%{version}/hipfile.tar.gz
BuildSystem:    cmake

BuildOption(prep):  -n hipfile

BuildOption(conf):  -G Ninja
BuildOption(conf):  -DCMAKE_C_COMPILER=%{rocmllvm_bindir}/clang
BuildOption(conf):  -DCMAKE_CXX_COMPILER=%{rocmllvm_bindir}/clang++
BuildOption(conf):  -DCMAKE_HIP_COMPILER=%{rocmllvm_bindir}/clang++
BuildOption(conf):  -DCMAKE_HIP_ARCHITECTURES=%{rocm_gpu_list_default}
BuildOption(conf):  -DCMAKE_INSTALL_LIBDIR=%{_lib}
# Upstream defaults ROCM_PATH to /opt/rocm and otherwise reads
# ${ROCM_PATH}/.info/version, which openRuyi does not provide
# (rocm-core removes it); pass both explicitly.
BuildOption(conf):  -DROCM_PATH=%{_prefix}
BuildOption(conf):  -DROCM_VERSION=%{rocm_version}
# The 7.14.1 option is AIS_INSTALL_EXAMPLES (renamed HIPFILE_* in 10.2).
BuildOption(conf):  -DAIS_INSTALL_EXAMPLES=OFF
BuildOption(conf):  -DBUILD_TESTING=%{?with_test:ON}%{!?with_test:OFF}

BuildRequires:  clang(major) = %{llvm_maj_ver}
BuildRequires:  clang%{llvm_maj_ver}-tools-extra
BuildRequires:  cmake
BuildRequires:  cmake(amd_comgr)
BuildRequires:  cmake(hip)
BuildRequires:  cmake(hsa-runtime64)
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

# ais-check is an env-python3 script; rpmbuild only auto-requires
# /usr/bin/env for it (observed on the ROCm 10 hipfile RPM), so
# declare the interpreter explicitly.
Requires:       python3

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
# project(... LANGUAGES HIP) reads ROCM_PATH from the environment.
export ROCM_PATH=%{_prefix}
export HIP_PATH=%{_prefix}
# HIPFLAGS reaches CMake HIP compiler-id detection. The full host
# triple lets LLVM 23 bundle device code; -no-hip-rt avoids clang's
# implicit <prefix>/lib lookup for libamdhip64, which the hip-lang
# imported target already links explicitly from lib64. LLVM 23 device
# bitcode lives in <resource-dir>/lib/amdgcn/bitcode, and compiler-rt
# is installed under %{_target_platform} (no -gnu env), so alias both
# through a build-local resource dir for the real ID/ABI probes and
# device-code linking; no --gcc-triple is needed on LLVM 23.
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
export HIPFLAGS="--target=%{_target_cpu}-openruyi-linux-gnu -no-hip-rt -resource-dir=$_hip_resource_farm --rocm-device-lib-path=$HIP_DEVICE_LIB_PATH $HIPFLAGS"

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
