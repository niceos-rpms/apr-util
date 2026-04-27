%global apuver 1

Name:           apr-util
Version:        1.6.3
Release:        1%{?dist}
Summary:        Apache Portable Runtime utilities library
Summary(ru):    Библиотека утилит Apache Portable Runtime
License:        Apache-2.0 AND (Beerware AND LicenseRef-Fedora-Public-Domain AND OLDAP-2.7 AND BSD-4.3RENO)
URL:            https://apr.apache.org
Source0:        https://archive.apache.org/dist/apr/%{name}-%{version}.tar.bz2

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  apr-devel
BuildRequires:  expat-devel
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  nss-devel
BuildRequires:  openldap-devel
BuildRequires:  openssl-devel
BuildRequires:  postgresql16-devel
BuildRequires:  sqlite-devel
BuildRequires:  unixODBC-devel

Requires:       apr
Requires:       expat

%description
APR-util provides additional utility functionality for the Apache Portable Runtime (APR), including database access, cryptography, XML processing, and other helper components.

%description -l ru
APR-util предоставляет дополнительные утилиты для Apache Portable Runtime (APR), включая поддержку баз данных, криптографию, обработку XML и другие вспомогательные компоненты.

%package devel
Summary:        Development files for APR-util
Summary(ru):    Файлы разработки для APR-util
Requires:       %{name} = %{version}-%{release}
Requires:       apr-devel
Requires:       expat-devel
Requires:       util-linux-devel

%description -n %{name}-devel
Development headers, symlinks and pkg-config files for building applications against APR-util.

%description -l ru -n %{name}-devel
Заголовочные файлы, ссылки на библиотеки и файлы pkg-config для разработки приложений, использующих APR-util.

%package ldap
Summary:        LDAP support for APR-util
Summary(ru):    Поддержка LDAP для APR-util
Requires:       %{name} = %{version}-%{release}
Requires:       openldap

%description -n %{name}-ldap
LDAP support module for APR-util.

%description -l ru -n %{name}-ldap
Модуль поддержки LDAP для APR-util.

%package pgsql
Summary:        PostgreSQL support for APR-util
Summary(ru):    Поддержка PostgreSQL для APR-util
Requires:       %{name} = %{version}-%{release}
Requires:       postgresql16-libs

%description -n %{name}-pgsql
PostgreSQL DBD driver module for APR-util.

%description -l ru -n %{name}-pgsql
Модуль драйвера PostgreSQL (DBD) для APR-util.

%package sqlite
Summary:        SQLite support for APR-util
Summary(ru):    Поддержка SQLite для APR-util
Requires:       %{name} = %{version}-%{release}
Requires:       sqlite

%description -n %{name}-sqlite
SQLite DBD driver module for APR-util.

%description -l ru -n %{name}-sqlite
Модуль драйвера SQLite (DBD) для APR-util.

%package odbc
Summary:        ODBC support for APR-util
Summary(ru):    Поддержка ODBC для APR-util
Requires:       %{name} = %{version}-%{release}
Requires:       unixODBC

%description -n %{name}-odbc
ODBC DBD driver module for APR-util.

%description -l ru -n %{name}-odbc
Модуль драйвера ODBC (DBD) для APR-util.

%package openssl
Summary:        OpenSSL crypto support for APR-util
Summary(ru):    Криптография OpenSSL для APR-util
Requires:       %{name} = %{version}-%{release}
Requires:       openssl-libs

%description -n %{name}-openssl
OpenSSL crypto provider module for APR-util.

%description -l ru -n %{name}-openssl
Криптопровайдер OpenSSL для APR-util.

%package nss
Summary:        NSS crypto support for APR-util
Summary(ru):    Криптография NSS для APR-util
Requires:       %{name} = %{version}-%{release}
Requires:       nss

%description -n %{name}-nss
NSS crypto provider module for APR-util.

%description -l ru -n %{name}-nss
Криптопровайдер NSS для APR-util.

%prep
%autosetup -n %{name}-%{version}

%build
%configure \
    --with-apr=%{_prefix} \
    --with-ldap \
    --without-gdbm \
    --with-sqlite3 \
    --with-pgsql \
    --without-mysql \
    --without-sqlite2 \
    --with-openssl=%{_prefix} \
    --with-nss \
    --without-freetds \
    --with-crypto \
    --with-odbc

%make_build

%install
%make_install

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%post -n %{name}-ldap -p /sbin/ldconfig
%postun -n %{name}-ldap -p /sbin/ldconfig

%post -n %{name}-pgsql -p /sbin/ldconfig
%postun -n %{name}-pgsql -p /sbin/ldconfig

%post -n %{name}-sqlite -p /sbin/ldconfig
%postun -n %{name}-sqlite -p /sbin/ldconfig

%post -n %{name}-odbc -p /sbin/ldconfig
%postun -n %{name}-odbc -p /sbin/ldconfig

%post -n %{name}-openssl -p /sbin/ldconfig
%postun -n %{name}-openssl -p /sbin/ldconfig

%post -n %{name}-nss -p /sbin/ldconfig
%postun -n %{name}-nss -p /sbin/ldconfig

%files
%license LICENSE
%doc NOTICE README
%{_libdir}/aprutil.exp
%{_libdir}/libaprutil-%{apuver}.so.*
%dir %{_libdir}/%{name}-%{apuver}/

%files -n %{name}-devel
%{_libdir}/libaprutil-%{apuver}.so
%{_bindir}/apu-%{apuver}-config
%{_includedir}/*
%{_libdir}/pkgconfig/%{name}-%{apuver}.pc

%files -n %{name}-ldap
%{_libdir}/%{name}-%{apuver}/apr_ldap*

%files -n %{name}-pgsql
%{_libdir}/%{name}-%{apuver}/apr_dbd_pgsql*

%files -n %{name}-sqlite
%{_libdir}/%{name}-%{apuver}/apr_dbd_sqlite*

%files -n %{name}-odbc
%{_libdir}/%{name}-%{apuver}/apr_dbd_odbc.so
%{_libdir}/%{name}-%{apuver}/apr_dbd_odbc-1.so

%files -n %{name}-openssl
%{_libdir}/%{name}-%{apuver}/apr_crypto_openssl*

%files -n %{name}-nss
%{_libdir}/%{name}-%{apuver}/apr_crypto_nss*

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 1.6.3-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
