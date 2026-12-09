# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: CHEN Xuan <chenxuan@iscas.ac.cn>
# SPDX-FileContributor: Yifan Xu <xuyifan@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global rocm_release 10.2
%global rocm_patch 0
%global rocm_version %{rocm_release}.%{rocm_patch}

%global llvm_maj_ver 24

Name:           hipify
Version:        %{rocm_version}
Release:        %autorelease
Summary:        Convert CUDA to HIP
License:        MIT
URL:            https://github.com/ROCm/HIPIFY
#!RemoteAsset:  sha256:7052750ddfbf9675097c2780625e4676d91f7189eb631627519638117060cf0f
Source0:        https://github.com/ROCm/HIPIFY/archive/118b213d89bea7bb7bedddae3e5ec7b14d4a26c5/HIPIFY-118b213d89bea7bb7bedddae3e5ec7b14d4a26c5.tar.gz
BuildSystem:    cmake

# Use the distribution LLVM layout.
Patch0:         0001-prepare-hipify-cmake.patch
# Avoid loading the full Clang CMake package (ClangIR/MLIR targets and the
# static archives via clang-static/mlir-devel): HIPIFY links the clang-cpp
# dylib. This drops clang-static, llvm-static and mlir-devel from the
# buildroot.
Patch1:         0002-use-clang-dylib-without-clang-package.patch

BuildOption(prep):  -n HIPIFY-118b213d89bea7bb7bedddae3e5ec7b14d4a26c5

BuildOption(conf):  -DCMAKE_CXX_COMPILER=%{rocmllvm_bindir}/clang++
BuildOption(conf):  -DCMAKE_C_COMPILER=%{rocmllvm_bindir}/clang
BuildOption(conf):  -DCMAKE_PREFIX_PATH=%{rocmllvm_cmakedir}/..

BuildRequires:  chrpath
BuildRequires:  clang(major) = %{llvm_maj_ver}
BuildRequires:  clang-devel(major) = %{llvm_maj_ver}
BuildRequires:  clang%{llvm_maj_ver}-tools-extra
BuildRequires:  clang%{llvm_maj_ver}-tools-extra-devel
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  lld(major) = %{llvm_maj_ver}
BuildRequires:  lld-devel(major) = %{llvm_maj_ver}
BuildRequires:  llvm(major) = %{llvm_maj_ver}
BuildRequires:  llvm-devel(major) = %{llvm_maj_ver}
BuildRequires:  perl
BuildRequires:  pkgconfig(zlib)
BuildRequires:  rocm-llvm-macros

Requires:       clang%{llvm_maj_ver}-libs

%description
HIPIFY is a set of tools to translate CUDA source code into portable
HIP C++ automatically.

%check
echo "void f(int *a, const cudaDeviceProp *b) { cudaChooseDevice(a,b); }" > b.cu
echo '#include "hip/hip_runtime.h"' > e.hip
echo "void f(int *a, const hipDeviceProp_t *b) { hipChooseDevice(a,b); }" >> e.hip
perl ./bin/hipify-perl b.cu -o t.hip
diff e.hip t.hip

%install -a
rm -rf %{buildroot}/usr/hip
# Fix executable perm:
chmod a+x %{buildroot}%{_bindir}/*
# Fix script shebang (Fedora doesn't allow using "env"):
sed -i 's|\(/usr/bin/\)env perl|\1perl|' %{buildroot}%{_bindir}//hipify-perl

# Fix
# /usr/bin/hipify-clang: error while loading shared libraries: libclang-cpp.so.19.0git
chrpath %{buildroot}%{_bindir}/hipify-clang -r %{_libdir}/llvm%{llvm_maj_ver}/lib

rm -rf %{buildroot}%{_includedir}
# Upstream standalone discovery looks in ../include/hipify/include.
# Reuse the matching system Clang resources instead of copying headers.
mkdir -p %{buildroot}%{_includedir}
ln -s ../%{_lib}/llvm%{llvm_maj_ver}/lib/clang/%{llvm_maj_ver} \
    %{buildroot}%{_includedir}/hipify

%files
%doc README.md
%license LICENSE.txt
%{_bindir}/hipify-clang
%{_bindir}/hipify-perl
%{_libexecdir}/hipify
%{_includedir}/hipify

%changelog
%autochangelog
