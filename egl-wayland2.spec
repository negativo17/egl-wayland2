%global wayland_protocols_version 1.49

Name:           egl-wayland2
Version:        1.0.3
Release:        1%{?dist}
Summary:        Dma-buf-based Wayland external platform library
# src/wayland/dma-buf.h is GPL 2, rest is Apache 2.0
License:        Apache-2.0 and GPL-2.0
URL:            https://github.com/NVIDIA/%{name}

Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz

# Wayland protocols are too old on RHEL 8/9:
Source1:        https://gitlab.freedesktop.org/wayland/wayland-protocols/-/releases/%{wayland_protocols_version}/downloads/wayland-protocols-%{wayland_protocols_version}.tar.xz

BuildRequires:  cmake
BuildRequires:  meson
BuildRequires:  libtool
BuildRequires:  pkgconfig(egl) >= 1.5
BuildRequires:  pkgconfig(eglexternalplatform) >= 1.1
BuildRequires:  pkgconfig(gbm) >= 21.2.0
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-egl-backend) >= 3
BuildRequires:  pkgconfig(wayland-scanner)
BuildRequires:  pkgconfig(wayland-server)

# Required for directory ownership
Requires:       libglvnd-egl%{?_isa}

%description
This is a new implementation of the EGL External Platform Library for Wayland
(EGL_KHR_platform_wayland), using the NVIDIA driver's new platform surface
interface, which simplifies a lot of the library and improves window resizing.

%prep
%autosetup -a 1

mkdir pkgconfig
cat > pkgconfig/wayland-protocols.pc << EOF
pkgdatadir=$(pwd)/wayland-protocols-%{wayland_protocols_version}

Name: Wayland Protocols
Description: Wayland protocol files
Version: %{wayland_protocols_version}
EOF

%build
export PKG_CONFIG_PATH=$(pwd)/pkgconfig${PKG_CONFIG_PATH:+:$PKG_CONFIG_PATH}
%meson
%meson_build

%install
%meson_install
find %{buildroot} -name '*.la' -delete
rm -f %{buildroot}%{_libdir}/libnvidia-egl-wayland2.so

%files
%doc README.md
%license LICENSE
%{_libdir}/libnvidia-egl-wayland2.so.1
%{_libdir}/libnvidia-egl-wayland2.so.1.*
%{_datadir}/egl/egl_external_platform.d/09_nvidia_wayland2.json

%changelog
* Fri Dec 11 2026 Simone Caronni <negativo17@gmail.com> - 1.0.3-1
- Update to 1.0.3.
- Bundle wayland-protocols 1.49 instead of single protocol files.

* Fri Sep 04 2026 Simone Caronni <negativo17@gmail.com> - 1.0.2-1
- Update to 1.0.2.

* Sat Mar 07 2026 Simone Caronni <negativo17@gmail.com> - 1.0.1-11
- Update to 1.0.1 final.

* Mon Jan 12 2026 Simone Caronni <negativo17@gmail.com> - 1.0.1~20260109git1893c37-10
- Update to latest snapshot.

* Tue Dec 23 2025 Simone Caronni <negativo17@gmail.com> - 1.0.1~20251222gitf4a2d32-9
- Update to latest snapshot.

* Mon Dec 15 2025 Simone Caronni <negativo17@gmail.com> - 1.0.1~20251213gitada1c37-8
- Update to latest snapshot.

* Thu Nov 27 2025 Simone Caronni <negativo17@gmail.com> - 1.0.1~20251124git3e5b643-7
- Update to latest snapshot.

* Mon Nov 17 2025 Simone Caronni <negativo17@gmail.com> - 1.0.1~20251112git0c15809-6
- Update to latest snapshot.

* Wed Oct 22 2025 Simone Caronni <negativo17@gmail.com> - 1.0.1~20251022gite16cb0f-5
- Update to latest snapshot.

* Mon Oct 20 2025 Simone Caronni <negativo17@gmail.com> - 1.0.1~20251018git295712b-4
- Update to latest snapshot.

* Thu Aug 07 2025 Simone Caronni <negativo17@gmail.com> - 1.0.0~20250806gitd4deb7c-3
- Update to latest snapshot.

* Wed Aug 06 2025 Simone Caronni <negativo17@gmail.com> - 1.0.0~20250806gitd4deb7c-2
- Update to latest snapshot.

* Wed Aug 06 2025 Simone Caronni <negativo17@gmail.com> - 1.0.0~20250805git33c9941-1
- First import based on Fedora egl-wayland2.
