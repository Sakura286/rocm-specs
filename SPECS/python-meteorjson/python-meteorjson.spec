# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname meteorjson

Name:           python-%{srcname}
Version:        3.13.0
Release:        %autorelease
Summary:        JSON serialization and deserialization for Python
License:        MPL-2.0 AND (Apache-2.0 OR MIT) AND MIT AND BSD-3-Clause AND Unicode-3.0 AND BSL-1.0 AND (Apache-2.0 WITH LLVM-exception)
URL:            https://github.com/trailofbits/meteorjson
VCS:            git:https://github.com/trailofbits/meteorjson.git
#!RemoteAsset:  sha256:0e88f4df859e88580cda521e9c84a22260f35cddd94fe9be91b2938e6ba35cdd
Source0:        https://files.pythonhosted.org/packages/source/m/%{srcname}/%{srcname}-%{version}.tar.gz
BuildSystem:    pyproject

BuildOption(install):  -l %{srcname}

BuildRequires:  pkgconfig(python3)
BuildRequires:  pyproject-rpm-macros
BuildRequires:  python3dist(maturin)
BuildRequires:  python3dist(pip)
BuildRequires:  cargo
BuildRequires:  gcc
BuildRequires:  rust >= 1.95

Provides:       python3-%{srcname} = %{version}-%{release}
Provides:       python3-%{srcname}%{?_isa} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
MeteorJSON is a Rust extension for encoding and decoding JSON in Python.
It supports dataclasses, native date and time objects, and NumPy arrays.

%prep -a
# Keep the crate sources and lockfile shipped in the upstream sdist.
mkdir bundled-licenses
for notice in include/cargo/*/LICENSE* include/cargo/*/COPYRIGHT* \
    include/cargo/*/COPYING* include/cargo/*/UNLICENSE* include/cargo/*/NOTICE*; do
    if [ -f "$notice" ]; then
        cp --parents "$notice" bundled-licenses/
    fi
done
sed -n '2,20p' include/yyjson/yyjson.h > bundled-licenses/yyjson-MIT

%generate_buildrequires
%pyproject_buildrequires

%build -p
export CARGO_NET_OFFLINE=true
%ifarch riscv64
export RUST_MIN_STACK=33554432
%endif

%files -f %{pyproject_files}
%doc README.md
%license LICENSE-APACHE LICENSE-MIT LICENSE-MPL-2.0 bundled-licenses

%changelog
%autochangelog
