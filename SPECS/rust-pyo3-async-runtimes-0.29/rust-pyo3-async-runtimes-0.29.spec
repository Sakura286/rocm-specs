# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name pyo3-async-runtimes
%global full_version 0.29.0
%global pkgname pyo3-async-runtimes-0.29

Name:           rust-pyo3-async-runtimes-0.29
Version:        0.29.0
Release:        %autorelease
Summary:        Rust crate "pyo3-async-runtimes"
License:        Apache-2.0
URL:            https://github.com/PyO3/pyo3-async-runtimes
#!RemoteAsset:  sha256:b3ef68daa7316a3fac65e5e18b2203f010346de1c1c53456811a2624673ab046
Source0:        https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

Requires:       crate(futures-channel-0.3/default) >= 0.3.0
Requires:       crate(futures-util-0.3/default) >= 0.3.0
Requires:       crate(once-cell-1/default) >= 1.14.0
Requires:       crate(pin-project-lite-0.2/default) >= 0.2.0
Requires:       crate(pyo3-0.29/default) >= 0.29.0

%description
Source code for the Rust crate "pyo3-async-runtimes".

%package     -n %{name}+async-channel
Summary:        PyO3 async runtimes with the "async-channel" feature
Provides:       crate(%{pkgname}/async-channel) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(async-channel-2/default) >= 2.3.0

%description -n %{name}+async-channel
Enable the "async-channel" feature of the Rust pyo3-async-runtimes crate.

%package     -n %{name}+async-std
Summary:        PyO3 async runtimes with the "async-std" feature
Provides:       crate(%{pkgname}/async-std) = %{version}
Provides:       crate(%{pkgname}/async-std-runtime) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(async-std-1/default) >= 1.12.0
Requires:       crate(async-std-1/unstable) >= 1.12.0

%description -n %{name}+async-std
Enable the "async-std" feature of the Rust pyo3-async-runtimes crate.

Additionally, this package also provides the "async-std-runtime" feature.

%package     -n %{name}+clap
Summary:        PyO3 async runtimes with the "clap" feature
Provides:       crate(%{pkgname}/clap) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(clap-4/default) >= 4.5.0

%description -n %{name}+clap
Enable the "clap" feature of the Rust pyo3-async-runtimes crate.

%package     -n %{name}+inventory
Summary:        PyO3 async runtimes with the "inventory" feature
Provides:       crate(%{pkgname}/inventory) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(inventory-0.3/default) >= 0.3.0

%description -n %{name}+inventory
Enable the "inventory" feature of the Rust pyo3-async-runtimes crate.

# The optional attributes feature needs the unshipped macros crate.

%package     -n %{name}+testing
Summary:        PyO3 async runtimes with the "testing" feature
Provides:       crate(%{pkgname}/testing) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/clap) = %{version}
Requires:       crate(%{pkgname}/inventory) = %{version}

%description -n %{name}+testing
Enable the "testing" feature of the Rust pyo3-async-runtimes crate.

%package     -n %{name}+tokio
Summary:        PyO3 async runtimes with the "tokio" feature
Provides:       crate(%{pkgname}/tokio) = %{version}
Provides:       crate(%{pkgname}/tokio-runtime) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tokio-1/default) >= 1.13.0
Requires:       crate(tokio-1/rt) >= 1.13.0
Requires:       crate(tokio-1/rt-multi-thread) >= 1.13.0
Requires:       crate(tokio-1/time) >= 1.13.0

%description -n %{name}+tokio
Enable the "tokio" feature of the Rust pyo3-async-runtimes crate.

Additionally, this package also provides the "tokio-runtime" feature.

%package     -n %{name}+unstable-streams
Summary:        PyO3 async runtimes with the "unstable-streams" feature
Provides:       crate(%{pkgname}/unstable-streams) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/async-channel) = %{version}
Requires:       crate(futures-channel-0.3/sink) >= 0.3.0
Requires:       crate(futures-util-0.3/sink) >= 0.3.0

%description -n %{name}+unstable-streams
Enable the "unstable-streams" feature of the Rust pyo3-async-runtimes crate.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
