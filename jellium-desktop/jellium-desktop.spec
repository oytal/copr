# Upstream publishes no tags or releases: this is a snapshot of one commit.
# To update: set commit, snapdate and (if upstream bumped it) check the CEF
# version in src/Cargo.lock still downloads.
%global commit      194d646bb305de6ec4d47b4965679dc6da763bf5
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global snapdate    20261123

# CEF and the Rust binary ship without useful debuginfo
%global debug_package %{nil}
# CEF's bundled libraries are not system libraries
%global __provides_exclude_from ^%{_libdir}/%{name}/.*
%global __requires_exclude ^(libcef|libvk_swiftshader|libvulkan|libEGL|libGLESv2|libvk_swiftshader)\\.so.*$

%global appid net.nullsum.JelliumDesktop

Name:           jellium-desktop
Version:        0^%{snapdate}git%{shortcommit}
Release:        1%{?dist}
Summary:        Unofficial desktop client for Jellyfin

# Bundled Chromium Embedded Framework is BSD-3-Clause (plus Chromium's own mix)
License:        GPL-2.0-only AND BSD-3-Clause
URL:            https://github.com/andrewrabert/jellium-desktop
Source0:        %{url}/archive/%{commit}/%{name}-%{commit}.tar.gz

ExclusiveArch:  x86_64 aarch64

BuildRequires:  cargo
BuildRequires:  rust
BuildRequires:  clang-devel
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  desktop-file-utils
BuildRequires:  pkgconfig(mpv)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-protocols)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(xkbcommon-x11)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(gl)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(gbm)
BuildRequires:  pkgconfig(alsa)
BuildRequires:  pkgconfig(atk)
BuildRequires:  pkgconfig(atk-bridge-2.0)
BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(pango)
BuildRequires:  pkgconfig(nss)
BuildRequires:  pkgconfig(nspr)
BuildRequires:  pkgconfig(xcomposite)
BuildRequires:  pkgconfig(xdamage)
BuildRequires:  pkgconfig(xrandr)
BuildRequires:  pkgconfig(cups)
BuildRequires:  pkgconfig(libudev)

Requires:       hicolor-icon-theme
Requires:       xdg-utils

%description
Jellium Desktop is an unofficial desktop client for the Jellyfin media server.
It hosts jellyfin-web in the Chromium Embedded Framework (CEF) and plays video
with mpv. The CEF runtime is downloaded at build time from the CEF project's
builds and installed privately under %{_libdir}/%{name}.

%prep
%autosetup -n %{name}-%{commit}

%build
export CARGO_HOME=%{_builddir}/cargo
export RUSTFLAGS="%{build_rustflags} -Cstrip=symbols"
cargo xtask build --out build

%install
install -dm 0755 %{buildroot}%{_libdir}/%{name}
# only the runtime tree: not build/cargo-target
install -pm 0755 build/jellium-desktop %{buildroot}%{_libdir}/%{name}/
cp -a build/*.so* build/*.pak build/*.dat build/*.bin build/locales build/mpv \
    %{buildroot}%{_libdir}/%{name}/
install -dm 0755 %{buildroot}%{_bindir}
ln -s %{_libdir}/%{name}/jellium-desktop %{buildroot}%{_bindir}/jellium-desktop
install -Dpm 0644 resources/linux/%{appid}.desktop \
    %{buildroot}%{_datadir}/applications/%{appid}.desktop
install -Dpm 0644 resources/linux/%{appid}.svg \
    %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/%{appid}.svg
install -Dpm 0644 resources/linux/%{appid}.metainfo.xml \
    %{buildroot}%{_metainfodir}/%{appid}.metainfo.xml

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{appid}.desktop
test -x %{buildroot}%{_libdir}/%{name}/jellium-desktop
test -f %{buildroot}%{_libdir}/%{name}/libcef.so

%files
%license LICENSE
%doc README.md
%{_bindir}/jellium-desktop
%{_libdir}/%{name}/
%{_datadir}/applications/%{appid}.desktop
%{_datadir}/icons/hicolor/scalable/apps/%{appid}.svg
%{_metainfodir}/%{appid}.metainfo.xml

%changelog
* Mon Nov 30 2026 oytal COPR <noreply@localhost> - 0^20261123git194d646-1
- Initial COPR package (snapshot of upstream commit 194d646)
