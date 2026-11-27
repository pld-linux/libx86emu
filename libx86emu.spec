#
# Conditional build:
%bcond_without	tests	# build without tests
#
Summary:	x86 CPU real mode emulator
Summary(pl.UTF-8):	Emulator trybu rzeczywistego procesorów Intel x86
Name:		libx86emu
Version:	3.7
Release:	1
License:	MIT
Group:		Libraries
Source0:	https://github.com/wfeldt/libx86emu/archive/%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	d06e7e79e9042aedfb71aaaae7fcccf6
URL:		https://github.com/wfeldt/libx86emu
%{?with_tests:BuildRequires:	nasm}
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Small x86 emulation library with focus of easy usage and extended
execution logging functions.

%description -l pl.UTF-8
Mała biblioteka emulacji x86, skupiająca się na łatwym użyciu i
rozszerzonych funkcjach do logowania wykonywania.

%package devel
Summary:	Header files for x86emu library
Summary(pl.UTF-8):	Pliki nagłówkowe biblioteki x86emu
Group:		Development/Libraries
Requires:	%{name} = %{version}-%{release}
Obsoletes:	x86emu-devel < 1

%description devel
Header files for x86emu library.

%description devel -l pl.UTF-8
Pliki nagłówkowe biblioteki x86emu.

%package static
Summary:	Static x86emu library
Summary(pl.UTF-8):	Statyczna biblioteka x86emu
Group:		Development/Libraries
Requires:	%{name} = %{version}-%{release}

%description static
Static x86emu library.

%description static -l pl.UTF-8
Statyczna biblioteka x86emu.

%prep
%setup -q

%build
%{__make} \
	CC="%{__cc}" \
	CFLAGS="%{rpmcflags} -fPIC -fvisibility=hidden -fomit-frame-pointer -Wall" \
	LDFLAGS="%{rpmldflags}" \
	GIT2LOG=true \
	GITDEPS= \
	VERSION=%{version} \
	MAJOR_VERSION=%(echo %{version} | cut -d. -f1)

ar crs libx86emu.a *.o

%if %{with tests}
%{__make} -j1 -C test \
	CC="%{__cc}" \
	CFLAGS="%{rpmcflags}" \
	LDFLAGS="%{rpmldflags}"
%endif

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT \
	LIBDIR=%{_libdir} \
	GIT2LOG=true \
	GITDEPS= \
	VERSION=%{version} \
	MAJOR_VERSION=%(echo %{version} | cut -d. -f1)

install libx86emu.a $RPM_BUILD_ROOT%{_libdir}

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc LICENSE README.md
%attr(755,root,root) %{_libdir}/libx86emu.so.*.*
%ghost %{_libdir}/libx86emu.so.3

%files devel
%defattr(644,root,root,755)
%{_libdir}/libx86emu.so
%{_includedir}/x86emu.h

%files static
%defattr(644,root,root,755)
%{_libdir}/libx86emu.a
