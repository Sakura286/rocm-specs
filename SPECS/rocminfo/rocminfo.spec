# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: CHEN Xuan <chenxuan@iscas.ac.cn>
# SPDX-FileContributor: Yifan Xu <xuyifan@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global upstreamname rocminfo
%global rocm_release 10.2
%global rocm_patch 0
%global rocm_version %{rocm_release}.%{rocm_patch}

%global pkg_desc ROCm system info utility

Name:           rocminfo
Version:        %{rocm_version}
Release:        %autorelease
Summary:        %{pkg_desc}
License:        NCSA
URL:            https://github.com/ROCm/rocminfo
#!RemoteAsset:  sha256:71ecf36b4c51a6d3a397ad13c108fe3a91cc45dbbb20365bc394de963d5126c9
Source0:        https://github.com/ROCm/rocm-systems/releases/download/therock-10.2/rocminfo.tar.gz
BuildSystem:    cmake

BuildOption(prep):  -n rocminfo

BuildOption(conf):  -DROCM_DIR=%{_prefix}

BuildRequires:  make
BuildRequires:  clang
BuildRequires:  cmake
BuildRequires:  rocr-runtime-devel >= %{rocm_version}
BuildRequires:  pkgconfig(python3)
BuildRequires:  cmake(hsa-runtime64) >= 1.0

%description
%{pkg_desc}

%prep -a
sed -i -e 's@/usr/bin/env python3@/usr/bin/python3@' rocm_agent_enumerator

%install -a
chmod 755 %{buildroot}%{_bindir}/*

%files
%doc README.md
%license License.txt
%{_bindir}/rocm_agent_enumerator
%{_bindir}/rocminfo
#Duplicated files:
%exclude %{_docdir}/*/License.txt

%changelog
%autochangelog
