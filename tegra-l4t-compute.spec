%global debug_package %{nil}
%global _build_id_links none
%global __brp_strip %{nil}
%global __brp_strip_comment_note %{nil}
%global __brp_strip_static_archive %{nil}
%global __brp_strip_lto %{nil}
%global __os_install_post_build_reproducibility %{nil}

Name: tegra-l4t-compute
Version: 36.5.2
Release: 2%{?dist}
Summary: NVIDIA R36 private userspace libraries for Xavier CUDA
License: LicenseRef-NVIDIA-Proprietary
URL: https://developer.nvidia.com/embedded/jetson-linux
ExclusiveArch: aarch64
BuildRequires: python3
BuildRequires: dpkg
# Some vendor helpers request this unversioned DT_NEEDED name; the real driver
# symlink is included here, not the toolkit's link-only stub.
Provides: libcuda.so()(64bit)

Source89: vendor-sources.inc
%include %{_sourcedir}/vendor-sources.inc

%description
Checksum-pinned private libraries from NVIDIA L4T R36.5.2. The private
directory layout follows the headless Xavier recipe. No graphics
vendor dispatch files, Xorg drivers, Debian scripts, or system libraries from
Ubuntu are installed. This is a third-party local package, not a Fedora package.

%prep
%setup -q -n %{repack_source_dir}
python3 repack.py --manifest %{SOURCE88} --packages %{_sourcedir} --output payload

%build
# Vendor ELF binaries are intentionally not changed.

%install
mkdir -p %{buildroot}
cp -a payload/. %{buildroot}/

%files
%license %{_licensedir}/%{name}
%dir %{_prefix}/lib/aarch64-linux-gnu
%{_prefix}/lib/aarch64-linux-gnu/nvidia
%config(noreplace) %{_sysconfdir}/ld.so.conf.d/tegra-compute.conf
%{_datadir}/tegra-source-manifests/%{name}.json

%changelog
* Tue Dec 15 2026 Xavier maintainers - 36.5.2-2
- Reject vendor file collisions with inconsistent modes

* Fri Dec 04 2026 Dan Hansen <1077068+danhansen@users.noreply.github.com> - 36.5.2-1
- Rebase private compute libraries onto JetPack 6.2.3

* Sun Nov 08 2026 Dan Hansen <1077068+danhansen@users.noreply.github.com> - 36.4.4-1
- Package the original R36 private library set without graphics dispatch changes
