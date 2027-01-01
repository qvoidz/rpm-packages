%global debug_package %{nil}
%global __os_install_post %{nil}
# CC-Switch publishes an official Linux RPM (Tauri app). Repack it
# byte-for-byte under the name ccswitch. The payload is one clean ELF
# binary linking only system libraries (gtk3 / webkit2gtk-4.1 /
# ayatana appindicator), so rpm's automatic dependency generation
# resolves the host sonames correctly and no filter is needed.
# scripts/check-updates.py rewrites Version and Source0 from
# releases/latest (tag v<version>, asset
# CC-Switch-v<version>-Linux-x86_64.rpm).
Name:           ccswitch
Version:        4.0.67
Release:        1%{?dist}
Summary:        CC Switch - desktop switcher for Claude Code / Codex providers
License:        MIT
URL:            https://github.com/farion1231/cc-switch
Source0:        https://github.com/farion1231/cc-switch/releases/download/v4.0.67/CC-Switch-v4.0.67-Linux-x86_64.rpm

ExclusiveArch:  x86_64
BuildRequires:  cpio
BuildRequires:  coreutils
BuildRequires:  rpm

# The upstream payload owns no directories itself: the desktop file lives
# in /usr/share/applications (desktop-file-utils) and the icons in
# /usr/share/icons/hicolor (hicolor-icon-theme); keep those packages as
# the directory owners so uninstall leaves no orphaned skeletons.
Requires:       desktop-file-utils
Requires:       hicolor-icon-theme

%description
CC Switch is a desktop app for switching and managing API provider
configurations of AI coding CLIs: swap Claude Code and Codex between
providers at one click, with preset templates and config backup. This
package repackages the official upstream Linux x86_64 RPM without
rebuilding or modifying the application binary.

%prep
echo "Source0 tracks the official CC-Switch RPM from GitHub releases."

%build
:

%install
mkdir -p %{buildroot}
cd %{buildroot}
rpm2cpio %{SOURCE0} | cpio -idm --quiet --no-absolute-filenames
{
  find %{buildroot} -mindepth 1 -type d \
    ! -path '%{buildroot}/usr/bin' ! -path '%{buildroot}/usr/sbin' \
    ! -path '%{buildroot}/usr/lib' ! -path '%{buildroot}/usr/lib64' \
    -printf '/%%P\n' | awk '{ if ($0 ~ /[[:space:]]/) print "%%dir \"" $0 "\""; else print "%%dir " $0 }'
  find %{buildroot} -mindepth 1 \( -type f -o -type l \) -printf '/%%P\n' |
    awk '{ if ($0 ~ /[[:space:]]/) print "\"" $0 "\""; else print $0 }'
} | sort > %{_builddir}/%{name}-filelist

%post
if command -v update-desktop-database >/dev/null 2>&1; then
    update-desktop-database -q || :
fi
if command -v gtk-update-icon-cache >/dev/null 2>&1; then
    gtk-update-icon-cache -qf %{_datadir}/icons/hicolor 2>/dev/null || :
fi

%postun
if command -v update-desktop-database >/dev/null 2>&1; then
    update-desktop-database -q || :
fi
if command -v gtk-update-icon-cache >/dev/null 2>&1; then
    gtk-update-icon-cache -qf %{_datadir}/icons/hicolor 2>/dev/null || :
fi

%files -f %{_builddir}/%{name}-filelist

%changelog
* Fri Jan 01 2027 COPR Builder <copr@example.invalid> - 4.0.67-1
- Update to upstream CC Switch v4.0.67
* Thu Dec 31 2026 COPR Builder <copr@example.invalid> - 4.0.66-1
- Update to upstream CC Switch v4.0.66
* Tue Dec 29 2026 COPR Builder <copr@example.invalid> - 4.0.65-1
- Update to upstream CC Switch v4.0.65
* Mon Dec 28 2026 COPR Builder <copr@example.invalid> - 4.0.64-1
- Update to upstream CC Switch v4.0.64
* Sun Dec 27 2026 COPR Builder <copr@example.invalid> - 4.0.63-1
- Update to upstream CC Switch v4.0.63
* Sat Dec 26 2026 COPR Builder <copr@example.invalid> - 4.0.62-1
- Update to upstream CC Switch v4.0.62
* Thu Dec 24 2026 COPR Builder <copr@example.invalid> - 4.0.61-1
- Update to upstream CC Switch v4.0.61
* Tue Dec 22 2026 COPR Builder <copr@example.invalid> - 4.0.60-1
- Update to upstream CC Switch v4.0.60
* Sat Dec 19 2026 COPR Builder <copr@example.invalid> - 4.0.59-1
- Update to upstream CC Switch v4.0.59
* Sat Dec 19 2026 COPR Builder <copr@example.invalid> - 4.0.58-1
- Update to upstream CC Switch v4.0.58
* Fri Dec 18 2026 COPR Builder <copr@example.invalid> - 4.0.57-1
- Update to upstream CC Switch v4.0.57
* Tue Dec 15 2026 COPR Builder <copr@example.invalid> - 4.0.56-1
- Update to upstream CC Switch v4.0.56
* Mon Dec 14 2026 COPR Builder <copr@example.invalid> - 4.0.54-1
- Update to upstream CC Switch v4.0.54
* Sun Dec 13 2026 COPR Builder <copr@example.invalid> - 4.0.53-1
- Update to upstream CC Switch v4.0.53
* Thu Dec 10 2026 COPR Builder <copr@example.invalid> - 4.0.52-1
- Update to upstream CC Switch v4.0.52
* Wed Dec 09 2026 COPR Builder <copr@example.invalid> - 4.0.51-1
- Update to upstream CC Switch v4.0.51
* Tue Dec 08 2026 COPR Builder <copr@example.invalid> - 4.0.50-1
- Update to upstream CC Switch v4.0.50
* Mon Dec 07 2026 COPR Builder <copr@example.invalid> - 4.0.49-1
- Update to upstream CC Switch v4.0.49
* Sat Dec 05 2026 COPR Builder <copr@example.invalid> - 4.0.48-1
- Update to upstream CC Switch v4.0.48
* Wed Dec 02 2026 COPR Builder <copr@example.invalid> - 4.0.47-1
- Update to upstream CC Switch v4.0.47
* Tue Dec 01 2026 COPR Builder <copr@example.invalid> - 4.0.46-1
- Update to upstream CC Switch v4.0.46
* Mon Nov 30 2026 COPR Builder <copr@example.invalid> - 4.0.45-1
- Update to upstream CC Switch v4.0.45
* Sat Nov 28 2026 COPR Builder <copr@example.invalid> - 4.0.44-1
- Initial package: repack the official CC-Switch RPM as ccswitch
