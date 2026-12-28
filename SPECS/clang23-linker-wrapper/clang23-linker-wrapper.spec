# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global llvm_root %{_libdir}/llvm23
%global wrapper_dir %{_libexecdir}/%{name}
%global test_file clang/test/OffloadTools/clang-linker-wrapper/linker-wrapper-hip-amdgcnspirv.c

Name:           clang23-linker-wrapper
Version:        23.1.7
Release:        %autorelease
Summary:        Clang 23 linker wrapper with four-component HIP host bundle targets
License:        Apache-2.0 WITH LLVM-exception
URL:            https://github.com/llvm/llvm-project
#!RemoteAsset:  sha256:dad1251bcc0b96000c6dc68097b571b7de9794cb77c30c0adbd35d297de6923c
Source0:        %{url}/releases/download/llvmorg-%{version}/llvm-project-%{version}.src.tar.xz

# Backport https://github.com/llvm/llvm-project/pull/216938 (merged upstream).
Patch1000:      1000-clang-linker-wrapper-use-four-component-hip-host-triple.patch

# Locate companion tools beside Clang when using the private wrapper.
Patch2004:      2004-use-versioned-llvm-tools.patch

BuildRequires:  binutils
BuildRequires:  clang23-devel
BuildRequires:  gcc-c++
BuildRequires:  lld23
BuildRequires:  llvm23-devel
BuildRequires:  tar
BuildRequires:  xz

Requires:       clang23%{?_isa}
Requires:       clang23-tools-extra%{?_isa}

%description
This package builds the HIP linker wrapper against the installed LLVM 23
and Clang libraries. Clang and Clang++ use the patched tool through their
default configuration files. The original tool remains available for
direct invocation.

%prep
%setup -q -T -c
tar -xJf %{SOURCE0} --strip-components=1 \
    llvm-project-%{version}.src/clang/LICENSE.TXT \
    llvm-project-%{version}.src/clang/tools/clang-linker-wrapper \
    llvm-project-%{version}.src/%{test_file}
%autopatch -p1

%build
cd clang/tools/clang-linker-wrapper
%{llvm_root}/bin/llvm-tblgen -I %{llvm_root}/include \
    -gen-opt-parser-defs LinkerWrapperOpts.td -o LinkerWrapperOpts.inc
%{__cxx} %{build_cxxflags} $(%{llvm_root}/bin/llvm-config --cxxflags) \
    -DLLVM_TOOLS_DIR='"%{llvm_root}/bin"' \
    ClangLinkerWrapper.cpp %{build_ldflags} -L%{llvm_root}/lib \
    -lclang-cpp -lLLVM -o clang-linker-wrapper

%install
install -Dm755 clang/tools/clang-linker-wrapper/clang-linker-wrapper \
    %{buildroot}%{wrapper_dir}/clang-linker-wrapper
# Keep the search directory private so no other tools are redirected.
install -d %{buildroot}%{llvm_root}/bin
for driver in clang clang++; do
    echo '-B%{wrapper_dir}/' > "%{buildroot}%{llvm_root}/bin/$driver.cfg"
done

%check
export PATH=%{llvm_root}/bin:$PATH
wrapper=%{buildroot}%{wrapper_dir}/clang-linker-wrapper
llvm-offload-binary -o test.out \
    --image=file=%{test_file},kind=hip,triple=amdgcn-amd-amdhsa,arch=gfx90a
"$wrapper" --dry-run --host-triple=x86_64-apple-macosx15.0.0 \
    --emit-fatbin-only test.out -o test.hipfb > dry.log 2>&1
FileCheck %{test_file} --check-prefix=HOST-TRIPLE < dry.log
for env in unknown gnu; do
    host=%{_target_cpu}-openruyi-linux
    if [ "$env" = gnu ]; then host=$host-gnu; fi
    "$wrapper" --dry-run --host-triple="$host" --emit-fatbin-only \
        test.out -o test.hipfb > dry.log 2>&1
    grep -F -- "-targets=host-%{_target_cpu}-openruyi-linux-$env,hip-amdgcn-amd-amdhsa--gfx90a" dry.log
done

# Exercise tool lookup with a minimal user PATH.
echo 'extern "C" __attribute__((device)) int test = 42;' > probe.hip
%ifarch riscv64
# Clang 23 emits soft-float registration objects for RDC on LP64D hosts.
# Test the non-RDC HIP bundle here and probe RDC separately.
PATH=%{_bindir} %{llvm_root}/bin/clang++ -B"%{buildroot}%{wrapper_dir}/" -nogpuinc -nogpulib \
    --offload-arch=gfx1100 -fPIC -c probe.hip -o probe.o
strings probe.o | grep -F "host-%{_target_cpu}-openruyi-linux-unknown-"
%else
PATH=%{_bindir} %{llvm_root}/bin/clang++ -B"%{buildroot}%{wrapper_dir}/" -nogpuinc -nogpulib \
    --offload-arch=gfx1100 -fgpu-rdc -fPIC -c probe.hip -o probe.o
PATH=%{_bindir} %{llvm_root}/bin/clang++ -B"%{buildroot}%{wrapper_dir}/" -nogpulib -no-hip-rt \
    --offload-arch=gfx1100 -fgpu-rdc --hip-link -shared -nostdlib probe.o -o probe.so
strings probe.so | grep -F "host-%{_target_cpu}-openruyi-linux-unknown-"
%endif

%files
%license clang/LICENSE.TXT
%{wrapper_dir}/
%{llvm_root}/bin/clang.cfg
%{llvm_root}/bin/clang++.cfg

%changelog
%autochangelog
