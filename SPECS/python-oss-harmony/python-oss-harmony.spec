# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname oss-harmony
%global pypi_name oss_harmony

Name:           python-%{srcname}
Version:        0.0.12
Release:        %autorelease
Summary:        Python bindings for the Harmony response format
License:        Apache-2.0
URL:            https://github.com/oss-harmony/harmony
VCS:            git:https://github.com/oss-harmony/harmony.git
#!RemoteAsset:  sha256:6a2dd2db3ecd5ac771768c0a3091a2e1ee1354cbfcd61efa1283c26f300f0fcd
Source0:        https://files.pythonhosted.org/packages/source/o/%{srcname}/%{pypi_name}-%{version}.tar.gz
BuildSystem:    pyproject

BuildOption(install):  -l openai_harmony

BuildRequires:  pkgconfig(python3)
BuildRequires:  pyproject-rpm-macros
BuildRequires:  python3dist(maturin) >= 1.8
BuildRequires:  python3dist(pip)
BuildRequires:  python3dist(pydantic) >= 2.11.7
BuildRequires:  rust
BuildRequires:  rust-rpm-macros
BuildRequires:  crate(anyhow-1/default) >= 1.0.98
BuildRequires:  crate(base64-0.22/default) >= 0.22.1
BuildRequires:  crate(bstr-1/default) >= 1.5.0
BuildRequires:  crate(fancy-regex-0.13/default) >= 0.13.0
BuildRequires:  crate(pretty-assertions-1/default) >= 1.4.1
BuildRequires:  crate(pyo3-0.29/abi3-py38)
BuildRequires:  crate(pyo3-0.29/default)
BuildRequires:  crate(pyo3-0.29/extension-module)
BuildRequires:  crate(rustc-hash-1/default) >= 1.1.0
BuildRequires:  crate(serde-1/default) >= 1.0.219
BuildRequires:  crate(serde-1/derive)
BuildRequires:  crate(serde-json-1/default) >= 1.0.140
BuildRequires:  crate(serde-json-1/preserve-order)
BuildRequires:  crate(serde-with-3/default) >= 3.12.0
BuildRequires:  crate(sha2-0.10/default) >= 0.10.9
BuildRequires:  crate(thiserror-2/default) >= 2.0.12
BuildRequires:  crate(zstd-0.14/default)

Provides:       python3-%{srcname} = %{version}-%{release}
Provides:       python3-%{srcname}%{?_isa} = %{version}-%{release}
%python_provide python3-%{srcname}
# Both distributions install the openai_harmony module.
Conflicts:      python-openai-harmony

%description
The oss-harmony Python bindings render and parse messages in the Harmony
response format used by gpt-oss models. The module is named openai_harmony.

%prep -a
%rust_setup_registry
rm -f Cargo.lock

%generate_buildrequires
%pyproject_buildrequires

%files -f %{pyproject_files}
%doc README.md
%license LICENSE

%changelog
%autochangelog
