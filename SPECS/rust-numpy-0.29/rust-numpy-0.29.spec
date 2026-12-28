# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name numpy
%global full_version 0.29.0
%global pkgname numpy-0.29

Name:           rust-numpy-0.29
Version:        0.29.0
Release:        %autorelease
Summary:        Rust crate "numpy"
License:        BSD-2-Clause
URL:            https://github.com/PyO3/rust-numpy
#!RemoteAsset:  sha256:6a5b15d63a5ff39e378daed0e1340d3a5964703ea9712eb09a0dc66fade996f4
Source0:        https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

Patch2000:      2000-select-openruyi-crates.patch

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

Requires:       crate(libc-0.2/default) >= 0.2.0
Requires:       crate(ndarray-0.16/default) >= 0.16.0
Requires:       crate(num-complex-0.4/default) >= 0.4.0
Requires:       crate(num-integer-0.1/default) >= 0.1.0
Requires:       crate(num-traits-0.2/default) >= 0.2.0
Requires:       crate(pyo3-0.29/macros) >= 0.29.0
Requires:       crate(pyo3-build-config-0.29) >= 0.29.0
Requires:       crate(pyo3-build-config-0.29/resolve-config) >= 0.29.0
Requires:       crate(rustc-hash-2/default) >= 2.0.0

%description
Source code for the Rust crate "numpy".

%package     -n %{name}+half
Summary:        PyO3-based Rust bindings of the NumPy C-API - feature "half"
Provides:       crate(%{pkgname}/half) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(half-2) >= 2.0.0

%description -n %{name}+half
Enable the "half" feature of the Rust numpy crate.

%package     -n %{name}+nalgebra
Summary:        PyO3-based Rust bindings of the NumPy C-API - feature "nalgebra"
Provides:       crate(%{pkgname}/nalgebra) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(nalgebra-0.34) >= 0.34.0

%description -n %{name}+nalgebra
Enable the "nalgebra" feature of the Rust numpy crate.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
