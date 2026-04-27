Name:           libusb-compat-0.1
Version:        0.1.8
Release:        1%{?dist}
Summary:        Compatibility layer for old libusb 0.1 API
Summary(ru):    Слой совместимости для старого API libusb 0.1
License:        LGPL-2.1-or-later
URL:            https://github.com/libusb/libusb-compat-0.1
Source0:        https://github.com/libusb/libusb-compat-0.1/releases/download/v%{version}/libusb-compat-%{version}.tar.bz2
Patch0:         https://src.fedoraproject.org/rpms/libusb-compat-0.1/raw/rawhide/f/libusb-config-multilib.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  libtool
BuildRequires:  libusb1-devel
BuildRequires:  make

# RU: Указывает, что библиотека устаревшая.
# EN: Marks the library as deprecated.
Provides:       deprecated()

# RU: libusb был удалён, оставляем совместимость.
# EN: libusb was removed, keep compatibility.
Provides:       libusb = 1:%{version}-%{release}
Obsoletes:      libusb < 1:%{version}-%{release}

# RU: Начиная с 0.1.6 библиотека делает dlopen на libusb1.
# EN: Since 0.1.6 the library dlopens libusb1.
Requires:       libusb1%{?_isa}

%description
This package provides a shim/compatibility layer on top of libusb1 offering the
old 0.1 API for applications which have not been ported to the 1.0 API yet.
Wherever possible, applications should be ported to and use the 1.0 API instead
of relying on this compatibility library.

%description -l ru
Пакет предоставляет слой совместимости поверх libusb1, реализующий старый API 0.1
для приложений, которые ещё не перенесены на API 1.0. По возможности приложения
следует переносить на API 1.0 и не полагаться на эту библиотеку совместимости.

%package devel
Summary:        Development files for %{name}
Summary(ru):    Файлы разработки для %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Obsoletes:      libusb-devel < 1:%{version}-%{release}

%description -n %{name}-devel
Header files, libraries and pkg-config data for developing applications that use
libusb-0.1. New applications should use libusb-1.0 instead.

%description -l ru -n %{name}-devel
Заголовочные файлы, библиотеки и pkg-config данные для разработки приложений под
libusb-0.1. Новым приложениям следует использовать libusb-1.0.

%package tests-examples
Summary:        Tests and examples for %{name}
Summary(ru):    Тесты и примеры для %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       libusb-tests-examles = 1:%{version}-%{release}
Obsoletes:      libusb-tests-examles < 1:%{version}-%{release}

%description -n %{name}-tests-examples
This package contains tests and examples for %{name}.

%description -l ru -n %{name}-tests-examples
Пакет содержит тесты и примеры для %{name}.

%prep
%autosetup -p1 -n libusb-compat-%{version}

autoreconf -vif

%build
%configure --disable-static --enable-examples-build
%make_build

%install
%make_install
find %{buildroot} -type f -name '*.la' -delete

# RU: Установка примеров как отдельных утилит.
# EN: Install examples as standalone utilities.
for i in lsusb testlibusb; do
    install -Dpm 0755 examples/.libs/$i %{buildroot}%{_bindir}/libusb-compat-0.1-$i
done


%check
LD_LIBRARY_PATH=libusb/.libs ldd -r %{buildroot}%{_bindir}/libusb-compat-0.1-lsusb
LD_LIBRARY_PATH=libusb/.libs %{buildroot}%{_bindir}/libusb-compat-0.1-lsusb
LD_LIBRARY_PATH=libusb/.libs %{buildroot}%{_bindir}/libusb-compat-0.1-testlibusb

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license COPYING
%doc AUTHORS NEWS README
%{_libdir}/libusb-0.1.so.*

%files devel
%license COPYING
%{_includedir}/usb.h
%{_libdir}/libusb.so
%{_libdir}/pkgconfig/libusb.pc
%{_bindir}/libusb-config

%files tests-examples
%license COPYING
%{_bindir}/libusb-compat-0.1-lsusb
%{_bindir}/libusb-compat-0.1-testlibusb

%changelog
* Thu Jan 29 2026 NiceOS Team <niceos@ncsgp.ru> - 0.1.8-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
