# The release is a single self-contained executable with its JavaScript payload
# appended to it: stripping or touching it would break it
%global debug_package %{nil}
%global __strip /bin/true
%global __brp_mangle_shebangs %{nil}

Name:           claude
Version:        2.1.358
Release:        1%{?dist}
Summary:        Claude Code, Anthropic's agentic coding tool for the terminal

# Proprietary, redistributed as published on the project's GitHub releases.
# Use is subject to https://www.anthropic.com/legal/commercial-terms
License:        LicenseRef-Anthropic-Commercial
URL:            https://github.com/anthropics/claude-code
# The "v" is TAG_PREFIX from package.env; change both together
# Both architectures are always sources: COPR downloads the sources once, for
# all chroots, so a source chosen with %ifarch is missing on the other arch
Source0:        %{url}/releases/download/v%{version}/claude-linux-x64.tar.gz
Source1:        %{url}/releases/download/v%{version}/claude-linux-arm64.tar.gz

ExclusiveArch:  x86_64 aarch64

Recommends:     git-core
Recommends:     ripgrep

%description
Claude Code is an agentic coding tool that lives in your terminal,
understands your codebase and helps you code faster by executing routine
tasks, explaining complex code and handling git workflows through natural
language commands.

This package repackages the official Linux release of Claude Code.

%prep
# The archive holds only the claude executable, not a directory
%setup -q -c -T
%ifarch aarch64
tar xzf %{SOURCE1}
%else
tar xzf %{SOURCE0}
%endif

%build
# Nothing to build: the release is a prebuilt executable

%install
install -Dpm 0755 claude %{buildroot}%{_bindir}/claude

%check
%{buildroot}%{_bindir}/claude --version

%files
%{_bindir}/claude

%changelog
* Thu Dec 24 2026 github-actions <github-actions@users.noreply.github.com> - 2.1.358-1
- Update to 2.1.358

* Wed Dec 23 2026 github-actions <github-actions@users.noreply.github.com> - 2.1.357-1
- Update to 2.1.357

* Tue Dec 22 2026 github-actions <github-actions@users.noreply.github.com> - 2.1.356-1
- Update to 2.1.356

* Tue Dec 22 2026 github-actions <github-actions@users.noreply.github.com> - 2.1.355-1
- Update to 2.1.355

* Tue Dec 22 2026 github-actions <github-actions@users.noreply.github.com> - 2.1.354-1
- Update to 2.1.354

* Fri Dec 18 2026 github-actions <github-actions@users.noreply.github.com> - 2.1.353-1
- Update to 2.1.353

* Thu Dec 17 2026 github-actions <github-actions@users.noreply.github.com> - 2.1.352-1
- Update to 2.1.352

* Thu Dec 17 2026 github-actions <github-actions@users.noreply.github.com> - 2.1.351-1
- Update to 2.1.351

* Wed Dec 16 2026 github-actions <github-actions@users.noreply.github.com> - 2.1.348-1
- Update to 2.1.348

* Tue Dec 15 2026 github-actions <github-actions@users.noreply.github.com> - 2.1.347-1
- Update to 2.1.347

* Sat Dec 12 2026 github-actions <github-actions@users.noreply.github.com> - 2.1.346-1
- Update to 2.1.346

* Fri Dec 11 2026 github-actions <github-actions@users.noreply.github.com> - 2.1.345-1
- Update to 2.1.345

* Thu Dec 10 2026 github-actions <github-actions@users.noreply.github.com> - 2.1.341-1
- Update to 2.1.341

* Wed Dec 09 2026 github-actions <github-actions@users.noreply.github.com> - 2.1.340-1
- Update to 2.1.340

* Tue Dec 08 2026 github-actions <github-actions@users.noreply.github.com> - 2.1.339-1
- Update to 2.1.339

* Sat Dec 05 2026 github-actions <github-actions@users.noreply.github.com> - 2.1.337-1
- Update to 2.1.337

* Fri Dec 04 2026 github-actions <github-actions@users.noreply.github.com> - 2.1.336-1
- Update to 2.1.336

* Thu Dec 03 2026 github-actions <github-actions@users.noreply.github.com> - 2.1.335-1
- Update to 2.1.335

* Wed Dec 02 2026 github-actions <github-actions@users.noreply.github.com> - 2.1.334-1
- Update to 2.1.334

* Tue Dec 01 2026 github-actions <github-actions@users.noreply.github.com> - 2.1.333-1
- Update to 2.1.333

* Wed Nov 25 2026 github-actions <github-actions@users.noreply.github.com> - 2.1.332-1
- Update to 2.1.332

* Tue Nov 24 2026 github-actions <github-actions@users.noreply.github.com> - 2.1.331-1
- Update to 2.1.331

* Sat Nov 21 2026 github-actions <github-actions@users.noreply.github.com> - 2.1.330-1
- Update to 2.1.330

* Fri Nov 20 2026 github-actions <github-actions@users.noreply.github.com> - 2.1.329-1
- Update to 2.1.329

* Thu Nov 19 2026 github-actions <github-actions@users.noreply.github.com> - 2.1.328-1
- Update to 2.1.328

* Wed Nov 18 2026 github-actions <github-actions@users.noreply.github.com> - 2.1.327-1
- Update to 2.1.327

* Tue Nov 17 2026 github-actions <github-actions@users.noreply.github.com> - 2.1.326-1
- Update to 2.1.326

* Mon Nov 16 2026 github-actions <github-actions@users.noreply.github.com> - 2.1.325-1
- Update to 2.1.325

* Mon Nov 16 2026 oytal COPR <noreply@localhost> - 2.1.323-2
- List both architectures' tarballs as sources: COPR downloads sources once
  for all chroots, so the aarch64 build had no tarball

* Fri Nov 13 2026 oytal COPR <noreply@localhost> - 2.1.323-1
- Initial COPR package
