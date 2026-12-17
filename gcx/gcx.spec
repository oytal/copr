# go.mod can ask for a newer Go than Fedora ships (1.27.3, f44 has 1.26), so
# GOTOOLCHAIN=auto downloads it. Needs ENABLE_NET=on in package.env.
%global debug_package %{nil}
%global goipath github.com/grafana/gcx

Name:           gcx
Version:        1.12.0
Release:        1%{?dist}
Summary:        CLI for managing Grafana and Grafana Cloud resources

License:        Apache-2.0
URL:            https://github.com/grafana/gcx
# The "v" is TAG_PREFIX from package.env; change both together
Source0:        %{url}/archive/refs/tags/v%{version}/%{name}-%{version}.tar.gz

ExclusiveArch:  x86_64 aarch64

BuildRequires:  golang
BuildRequires:  gcc
BuildRequires:  git-core

%description
gcx manages Grafana and Grafana Cloud resources from the terminal:
dashboards, alerting, SLOs, Synthetic Monitoring, queries against metrics,
logs and traces, and more. Its output is also designed for coding agents.

%prep
%autosetup -n %{name}-%{version}

%build
export GOPATH=%{_builddir}/go
export GOMODCACHE=%{_builddir}/go/pkg/mod
export GOFLAGS="-mod=mod -modcacherw"
export GOPROXY=https://proxy.golang.org,direct
export GOTOOLCHAIN=auto
export CGO_ENABLED=1
export CGO_CFLAGS="%{build_cflags}"
export CGO_LDFLAGS="%{build_ldflags}"
go build -trimpath -buildmode=pie \
    -ldflags "-s -w -X main.version=%{version} -linkmode=external -extldflags '%{build_ldflags}'" \
    -o %{name} ./cmd/%{name}

# No usage events or release lookups from the build host
export GCX_TELEMETRY=disabled GCX_NO_UPDATE_NOTIFIER=1
for shell in bash zsh fish; do
    ./%{name} completion $shell > %{name}.$shell
done

%install
install -Dpm 0755 %{name} %{buildroot}%{_bindir}/%{name}
install -Dpm 0644 %{name}.bash %{buildroot}%{bash_completions_dir}/%{name}
install -Dpm 0644 %{name}.zsh %{buildroot}%{zsh_completions_dir}/_%{name}
install -Dpm 0644 %{name}.fish %{buildroot}%{fish_completions_dir}/%{name}.fish

%check
export GCX_TELEMETRY=disabled GCX_NO_UPDATE_NOTIFIER=1
%{buildroot}%{_bindir}/%{name} --version | grep -F '%{version}'

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}
%{bash_completions_dir}/%{name}
%{zsh_completions_dir}/_%{name}
%{fish_completions_dir}/%{name}.fish

%changelog
* Thu Dec 17 2026 github-actions <github-actions@users.noreply.github.com> - 1.12.0-1
- Update to 1.12.0

* Tue Dec 15 2026 github-actions <github-actions@users.noreply.github.com> - 1.11.0-1
- Update to 1.11.0

* Thu Dec 10 2026 oytal COPR <noreply@localhost> - 1.10.0-1
- Initial COPR package
