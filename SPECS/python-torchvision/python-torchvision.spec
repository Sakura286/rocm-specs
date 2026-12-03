# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: CHEN Xuan <chenxuan@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname torchvision
%global llvm_maj_ver 22
%global torch_min_version 2.14
%global torch_build_min_version 2.15.0

%global flavor @BUILD_FLAVOR@%{nil}
%if "%{flavor}" == "rocm"
%bcond rocm 1
%global toolchain clang
%else
%bcond rocm 0
%endif

%bcond test 0

# openRuyi deliberately exposes the CPU and ROCm backend as separate RPMs.
# Require the matching backend explicitly.
%global __requires_exclude ^python3(\\.[0-9]+)?dist\\(torch\\)

%if %{with rocm}
Name:           python-%{srcname}-rocm
%else
Name:           python-%{srcname}
%endif
Version:        0.29.2
Release:        %autorelease
Summary:        Image and video datasets for torch deep learning
License:        BSD-3-Clause AND BSD-2-Clause AND MIT
URL:            https://github.com/pytorch/vision
#!RemoteAsset:  sha256:6239575329eb0149ff7a7f5cabfab254129f758961afdba650aab37276d8196d
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz
BuildSystem:    pyproject

BuildOption(prep):  -n vision-%{version}
BuildOption(install):  %{srcname}
# torchvision.image_stable is a torch operator .so, not a Python extension module; skip import check
BuildOption(check):  -e '%{srcname}.image_stable'
BuildOption(check):  -e '%{srcname}.io.video'
# The stable operator library is loaded through torch.ops.load_library.
BuildOption(check):  -e '%{srcname}._C_stable'

BuildRequires:  ninja
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(libwebp)
BuildRequires:  pkgconfig(pybind11)
BuildRequires:  pkgconfig(python3)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  pyproject-rpm-macros
BuildRequires:  python-rpm-macros
BuildRequires:  python3dist(numpy)
BuildRequires:  python3dist(packaging)
BuildRequires:  python3dist(pillow)
BuildRequires:  python3dist(pip)
BuildRequires:  python3dist(setuptools)
BuildRequires:  python3dist(wheel)
%if %{with test}
BuildRequires:  python3dist(pytest)
%endif
%if %{with rocm}
BuildRequires:  clang(major) = %{llvm_maj_ver}
BuildRequires:  cmake(hip)
BuildRequires:  cmake(hipblas)
BuildRequires:  cmake(hipblaslt)
BuildRequires:  cmake(hipsolver)
BuildRequires:  cmake(hipsparse)
BuildRequires:  cmake(rocm-core)
BuildRequires:  cmake(rocprim)
BuildRequires:  cmake(rocthrust)
BuildRequires:  compiler-rt(major) = %{llvm_maj_ver}
BuildRequires:  hipcc
BuildRequires:  lld(major) = %{llvm_maj_ver}
BuildRequires:  llvm(major) = %{llvm_maj_ver}
BuildRequires:  python-torch-rocm-devel >= %{torch_build_min_version}
BuildRequires:  rocm-device-libs
BuildRequires:  rocm-llvm-macros
%else
BuildRequires:  gcc-c++
BuildRequires:  python-torch-devel >= %{torch_build_min_version}
%endif

Requires:       python3dist(numpy)
Requires:       python3dist(pillow)
%if %{with rocm}
Requires:       python-torch-rocm >= %{torch_min_version}
Provides:       python3-%{srcname}-rocm = %{version}-%{release}
Provides:       python3-%{srcname}-rocm%{?_isa} = %{version}-%{release}
Conflicts:      python-%{srcname}
%else
Requires:       python-torch >= %{torch_min_version}
Provides:       python3-%{srcname} = %{version}-%{release}
Provides:       python3-%{srcname}%{?_isa} = %{version}-%{release}
%python_provide python3-%{srcname}
Conflicts:      python-%{srcname}-rocm
%endif

%patchlist
2001-Add-HIP-detect-logic.patch
2002-Use-flavor-specific-torch-build-dependency.patch
2003-Use-stable-accelerator-stream-API.patch

%description
The torchvision package consists of popular datasets, model architectures,
and common image transformations for computer vision.

%prep -a
# Need some debug info
sed -i 's/append("-g0")/append("-g")/' setup.py

%generate_buildrequires
# The RPM flavor supplies the torch runtime and build dependencies.
%pyproject_buildrequires -R

%build -p
export MAX_JOBS=%{_smp_build_ncpus}
export BUILD_VERSION=%{version}
export TORCHVISION_USE_WEBP=1
%if %{with rocm}
export FORCE_CUDA=1
export ROCM_HOME=%{_prefix}
export HIP_CLANG_PATH=%{rocmllvm_bindir}
export PATH=%{rocmllvm_bindir}:$PATH
export PYTORCH_ROCM_ARCH=%{rocm_gpu_list_default}
%endif

%install -a
# exec permission
for f in `find %{buildroot}%{python3_sitearch} -name '*.py'`; do
    if [ ! -x $f ]; then
        sed -i '1{\@^#!/usr/bin@d}' $f
    fi
done

%check -a
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="%{buildroot}%{python3_sitearch}" %{python3} -P - <<'PYTHON'
import torch
from torchvision.ops import nms

boxes = torch.tensor([[0., 0., 4., 4.], [0., 0., 4., 4.], [5., 5., 9., 9.]])
scores = torch.tensor([0.9, 0.8, 0.7])
assert nms(boxes, scores, 0.5).tolist() == [0, 2]
PYTHON
%if %{with test}
%pytest
%endif

%files -f %{pyproject_files}
%doc README.md
%license LICENSE

%changelog
%autochangelog
