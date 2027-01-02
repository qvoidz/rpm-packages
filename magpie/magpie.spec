%global debug_package %{nil}
%global __os_install_post %{nil}
# Magpie publishes two raw ELF binaries per release: the desktop app
# (Tauri, dynamically linked against the system's gtk3 / webkit2gtk-4.1)
# and the CLI (static Go). rpm's automatic dependency generation resolves
# the desktop binary's host sonames correctly, so no filter is needed.
# scripts/check-updates.py rewrites Version and both Source URLs from
# releases/latest of yetone/magpie-releases (tag v<version>, assets
# magpie-linux-amd64 and magpie-cli-linux-amd64; both are required).
Name:           magpie
Version:        0.1.8247
Release:        1%{?dist}
Summary:        Magpie - one local gateway for every AI coding agent
License:        MIT
URL:            https://usemagpie.ai/
Source0:        https://github.com/yetone/magpie-releases/releases/download/v0.1.8247/magpie-linux-amd64
Source1:        https://github.com/yetone/magpie-releases/releases/download/v0.1.8247/magpie-cli-linux-amd64

ExclusiveArch:  x86_64
BuildRequires:  coreutils

# desktop-file-utils owns the applications directory the desktop file
# lands in, so uninstall leaves no orphaned directories.
Requires:       desktop-file-utils

%description
Magpie runs a local gateway (127.0.0.1:3425, OpenAI / Anthropic / Gemini
protocol compatible) that lets every AI coding agent - Claude Code,
Codex, Gemini CLI, opencode, pi, Goose and more - share the same model
providers, subscriptions and accounts, with routing, failover, usage
accounting and local secret redaction. This package ships the official
upstream desktop binary as /usr/bin/magpie and the headless CLI as
/usr/bin/magpie-cli, byte-for-byte unmodified.

%prep
echo "Source0/Source1 are the official magpie desktop and CLI binaries."

%build
:

%install
mkdir -p %{buildroot}%{_bindir}
install -m 0755 %{SOURCE0} %{buildroot}%{_bindir}/magpie
install -m 0755 %{SOURCE1} %{buildroot}%{_bindir}/magpie-cli
# Upstream publishes no Linux desktop file; ship a minimal one so the
# gateway app can be started from the application menu.
mkdir -p %{buildroot}%{_datadir}/applications
cat > %{buildroot}%{_datadir}/applications/magpie.desktop <<'EOF'
[Desktop Entry]
Type=Application
Name=Magpie
GenericName=AI Agent Gateway
Comment=One gateway for every AI coding agent
Exec=/usr/bin/magpie
Terminal=false
Categories=Development;
StartupNotify=false
EOF

%check
test -x %{buildroot}%{_bindir}/magpie
test -x %{buildroot}%{_bindir}/magpie-cli
test -f %{buildroot}%{_datadir}/applications/magpie.desktop

%post
if command -v update-desktop-database >/dev/null 2>&1; then
    update-desktop-database -q || :
fi

%postun
if command -v update-desktop-database >/dev/null 2>&1; then
    update-desktop-database -q || :
fi

%files
%{_bindir}/magpie
%{_bindir}/magpie-cli
%{_datadir}/applications/magpie.desktop

%changelog
* Sat Jan 02 2027 COPR Builder <copr@example.invalid> - 0.1.8247-1
- Update to upstream Magpie v0.1.8247
* Fri Jan 01 2027 COPR Builder <copr@example.invalid> - 0.1.8185-1
- Update to upstream Magpie v0.1.8185
* Thu Dec 31 2026 COPR Builder <copr@example.invalid> - 0.1.8098-1
- Update to upstream Magpie v0.1.8098
* Wed Dec 30 2026 COPR Builder <copr@example.invalid> - 0.1.8044-1
- Update to upstream Magpie v0.1.8044
* Tue Dec 29 2026 COPR Builder <copr@example.invalid> - 0.1.7949-1
- Update to upstream Magpie v0.1.7949
* Mon Dec 28 2026 COPR Builder <copr@example.invalid> - 0.1.7899-1
- Update to upstream Magpie v0.1.7899
* Sun Dec 27 2026 COPR Builder <copr@example.invalid> - 0.1.7805-1
- Update to upstream Magpie v0.1.7805
* Sat Dec 26 2026 COPR Builder <copr@example.invalid> - 0.1.7712-1
- Update to upstream Magpie v0.1.7712
* Fri Dec 25 2026 COPR Builder <copr@example.invalid> - 0.1.7559-1
- Update to upstream Magpie v0.1.7559
* Thu Dec 24 2026 COPR Builder <copr@example.invalid> - 0.1.7328-1
- Update to upstream Magpie v0.1.7328
* Wed Dec 23 2026 COPR Builder <copr@example.invalid> - 0.1.7129-1
- Update to upstream Magpie v0.1.7129
* Tue Dec 22 2026 COPR Builder <copr@example.invalid> - 0.1.7042-1
- Update to upstream Magpie v0.1.7042
* Mon Dec 21 2026 COPR Builder <copr@example.invalid> - 0.1.6988-1
- Update to upstream Magpie v0.1.6988
* Sat Dec 19 2026 COPR Builder <copr@example.invalid> - 0.1.6847-1
- Update to upstream Magpie v0.1.6847
* Sat Dec 19 2026 COPR Builder <copr@example.invalid> - 0.1.6713-1
- Update to upstream Magpie v0.1.6713
* Fri Dec 18 2026 COPR Builder <copr@example.invalid> - 0.1.6651-1
- Update to upstream Magpie v0.1.6651
* Thu Dec 17 2026 COPR Builder <copr@example.invalid> - 0.1.6643-1
- Update to upstream Magpie v0.1.6643
* Wed Dec 16 2026 COPR Builder <copr@example.invalid> - 0.1.6632-1
- Update to upstream Magpie v0.1.6632
* Tue Dec 15 2026 COPR Builder <copr@example.invalid> - 0.1.6570-1
- Update to upstream Magpie v0.1.6570
* Mon Dec 14 2026 COPR Builder <copr@example.invalid> - 0.1.6462-1
- Update to upstream Magpie v0.1.6462
* Sun Dec 13 2026 COPR Builder <copr@example.invalid> - 0.1.6343-1
- Update to upstream Magpie v0.1.6343
* Sat Dec 12 2026 COPR Builder <copr@example.invalid> - 0.1.6319-1
- Update to upstream Magpie v0.1.6319
* Fri Dec 11 2026 COPR Builder <copr@example.invalid> - 0.1.6199-1
- Update to upstream Magpie v0.1.6199
* Thu Dec 10 2026 COPR Builder <copr@example.invalid> - 0.1.6098-1
- Update to upstream Magpie v0.1.6098
* Wed Dec 09 2026 COPR Builder <copr@example.invalid> - 0.1.6003-1
- Update to upstream Magpie v0.1.6003
* Tue Dec 08 2026 COPR Builder <copr@example.invalid> - 0.1.5916-1
- Update to upstream Magpie v0.1.5916
* Mon Dec 07 2026 COPR Builder <copr@example.invalid> - 0.1.5863-1
- Update to upstream Magpie v0.1.5863
* Sun Dec 06 2026 COPR Builder <copr@example.invalid> - 0.1.5791-1
- Update to upstream Magpie v0.1.5791
* Sat Dec 05 2026 COPR Builder <copr@example.invalid> - 0.1.5692-1
- Update to upstream Magpie v0.1.5692
* Fri Dec 04 2026 COPR Builder <copr@example.invalid> - 0.1.5604-1
- Update to upstream Magpie v0.1.5604
* Thu Dec 03 2026 COPR Builder <copr@example.invalid> - 0.1.5559-1
- Update to upstream Magpie v0.1.5559
* Wed Dec 02 2026 COPR Builder <copr@example.invalid> - 0.1.5427-1
- Update to upstream Magpie v0.1.5427
* Tue Dec 01 2026 COPR Builder <copr@example.invalid> - 0.1.5273-1
- Update to upstream Magpie v0.1.5273
* Mon Nov 30 2026 COPR Builder <copr@example.invalid> - 0.1.5142-1
- Update to upstream Magpie v0.1.5142
* Sun Nov 29 2026 COPR Builder <copr@example.invalid> - 0.1.5065-1
- Update to upstream Magpie v0.1.5065
* Sat Nov 28 2026 COPR Builder <copr@example.invalid> - 0.1.4992-1
- Update to upstream Magpie v0.1.4992
* Sat Nov 28 2026 COPR Builder <copr@example.invalid> - 0.1.4989-1
- Initial package: official desktop and CLI binaries plus a minimal
  desktop entry (upstream publishes no Linux .desktop file)
