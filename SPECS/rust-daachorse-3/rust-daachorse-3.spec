# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name daachorse
%global full_version 3.0.3
%global pkgname daachorse-3

Name:           rust-daachorse-3
Version:        3.0.3
Release:        %autorelease
Summary:        Rust crate "daachorse"
License:        MIT OR Apache-2.0
URL:            https://github.com/daac-tools/daachorse
#!RemoteAsset:  sha256:5614204febbc33cc07a2806aa6440b904ac012b68eecc37f4493ea4a76455a3d
Source0:        https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/alloc) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for the Rust crate "daachorse".

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
