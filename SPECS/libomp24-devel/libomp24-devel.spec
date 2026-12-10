# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: CHEN Xuan <chenxuan@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# This is a deliberately narrow rebuild of the OpenMP subpackage of openRuyi's
# llvm-snapshot (llvm24).  The distribution Python 3.15 rebuild cannot install
# the upstream libomp24-devel because its gdb OMPD module,
# /usr/lib64/llvm24/share/gdb/python/ompd/ompdModule.so, was linked against
# libpython3.14.so.1.0.  Building the complete llvm24 package would duplicate
# all LLVM components; this package builds only the OpenMP runtime and ships
# only the -devel files that ROCm needs, with the optional gdb plugin disabled.
#
# The libomp24 runtime itself does not link Python and remains provided by
# openruyi.  This package therefore replaces only libomp24-devel.

%global maj_ver 24
%global min_ver 0
%global patch_ver 0
%global git_ver git20261109.b1de84e
%global git_commit b1de84ea1aa8c686639f4c0144e045e4a2a12510
%global src_tarball_dir llvm-project-%{git_commit}

%global install_prefix %{_libdir}/llvm%{maj_ver}
%global install_libdir %{install_prefix}/lib
%global llvm_triple %{_target_platform}

Name:           libomp%{maj_ver}-devel
Version:        %{maj_ver}.%{min_ver}.%{patch_ver}~%{git_ver}.1
Release:        %autorelease
Summary:        OpenMP header files (%{maj_ver})
License:        Apache-2.0 WITH LLVM-exception OR NCSA
URL:            http://openmp.llvm.org
#!RemoteAsset:  sha256:84d435841d4227537f27ba89ca7647013264b380050c520b28c74e452e466963
Source0:        https://github.com/llvm/llvm-project/archive/%{git_commit}.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  ninja
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3-devel

Provides:       libomp-devel(major) = %{maj_ver}
Requires:       libomp%{maj_ver}%{?_isa}

%description
OpenMP header files, CMake module and static tools library for LLVM %{maj_ver}.
This package is rebuilt from the same fixed llvm-project source as openRuyi's
libomp%{maj_ver} package.  It intentionally replaces only the -devel subpackage
so the OpenMP runtime remains the distribution build; the optional gdb OMPD
plugin is not built because it is the only file that introduced the hard
libpython3.14 dependency.

%prep
%autosetup -T -b 0 -n %{src_tarball_dir}

%build
cmake -S runtimes -B build -G Ninja \
    -DLLVM_ENABLE_RUNTIMES=openmp \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_C_COMPILER=gcc \
    -DCMAKE_CXX_COMPILER=g++ \
    -DCMAKE_INSTALL_PREFIX=%{install_prefix} \
    -DCMAKE_INSTALL_INCLUDEDIR=lib/clang/%{maj_ver}/include \
    -DOPENMP_INSTALL_LIBDIR=lib/%{llvm_triple} \
    -DLIBOMP_OMPD_SUPPORT=ON \
    -DLIBOMP_OMPD_GDB_SUPPORT=OFF \
    -DLIBOMP_INSTALL_ALIASES=OFF \
    -DPython3_EXECUTABLE=%{__python3}
cmake --build build --target openmp

%install
DESTDIR=%{buildroot} cmake --install build --component openmp
# The runtime files stay in openruyi's libomp24 package; shipping them here
# would duplicate files and risk replacing the matched runtime.
rm -f %{buildroot}%{install_libdir}/%{llvm_triple}/libomp.so
rm -f %{buildroot}%{install_libdir}/%{llvm_triple}/libompd.so
rm -f %{buildroot}%{install_libdir}/%{llvm_triple}/libarcher.so

%files
%license openmp/LICENSE.TXT
%{install_libdir}/clang/%{maj_ver}/include/omp.h
%{install_libdir}/clang/%{maj_ver}/include/ompx.h
%{install_libdir}/clang/%{maj_ver}/include/omp-tools.h
%{install_libdir}/clang/%{maj_ver}/include/ompt.h
%{install_libdir}/clang/%{maj_ver}/include/ompt-multiplex.h
%{install_libdir}/%{llvm_triple}/libarcher_static.a
%{install_libdir}/%{llvm_triple}/cmake/openmp

%changelog
%autochangelog
