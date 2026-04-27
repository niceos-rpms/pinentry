%bcond_with gtk2
%bcond_with kf6
%bcond_with qt

Name:           pinentry
Version:        1.3.1
Release:        1%{?dist}
Summary:        Interactive interface for entering and displaying passwords
Summary(ru):    Интерактивный интерфейс для ввода и отображения паролей

License:        GPL-2.0-or-later
URL:            https://www.gnupg.org/
Source0:        https://gnupg.org/ftp/gcrypt/pinentry/%{name}-%{version}.tar.bz2
Patch1:         https://src.fedoraproject.org/rpms/pinentry/raw/rawhide/f/pinentry-1.1.1-coverity.patch

# RU: Вспомогательный скрипт для универсального вызова pinentry.
# EN: Helper wrapper script for a generic pinentry entry point.
Source10:       pinentry-wrapper

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  gettext-devel
BuildRequires:  gcc
BuildRequires:  gnupg
BuildRequires:  libassuan-devel
BuildRequires:  libcap-devel
BuildRequires:  libgpg-error-devel
BuildRequires:  make
BuildRequires:  ncurses-devel
# BuildRequires: pkgconfig(libsecret-1)
%if %{with gtk2}
BuildRequires:  pkgconfig(gtk+-2.0)
%endif
%if %{with qt}
BuildRequires:  pkgconfig(Qt6Core)
BuildRequires:  pkgconfig(Qt6Gui)
BuildRequires:  pkgconfig(Qt6Widgets)
%endif
%if %{with kf6}
BuildRequires:  pkgconfig(KF6GuiAddons)
BuildRequires:  pkgconfig(KF6WindowSystem)
%endif
# BuildRequires: desktop-file-utils

Provides:       %{name}-curses = %{version}-%{release}

%description
pinentry is a program for secure entry of passphrases and other secret data. It
is commonly used by GnuPG and other applications that need a trusted prompt for
secrets. pinentry supports multiple frontends, including curses, GTK, Qt, Emacs,
and a simple TTY interface.

%description -l ru
pinentry — программа для безопасного ввода паролей и других секретных данных.
Используется как интерфейс для GnuPG и других приложений, требующих ввода
конфиденциальной информации. Поддерживает различные интерфейсы, включая curses,
GTK, Qt, Emacs и простой TTY-режим.

%package gnome3
Summary:        Graphical password entry dialog integrated with GNOME 3
Summary(ru):    Графический интерфейс ввода паролей, интегрированный с GNOME 3
Requires:       %{name} = %{version}-%{release}
Provides:       %{name}-gui = %{version}-%{release}

%description -n %{name}-gnome3
GNOME-oriented graphical pinentry frontend used to securely prompt for
passphrases in desktop sessions.

%description -l ru -n %{name}-gnome3
Графический фронтенд pinentry для окружения GNOME, предназначенный для безопасного
ввода паролей в графической сессии.

%if %{with gtk2}
%package gtk
Summary:        GTK-based graphical interface for entering passwords
Summary(ru):    Графический интерфейс ввода паролей на базе GTK
Requires:       %{name} = %{version}-%{release}
Provides:       %{name}-gui = %{version}-%{release}
Provides:       pinentry-gtk2 = %{version}-%{release}

%description -n %{name}-gtk
GTK-based pinentry frontend for secure passphrase entry in graphical sessions.

%description -l ru -n %{name}-gtk
GTK-фронтенд pinentry для безопасного ввода паролей в графической среде.
%endif

%package qt
Summary:        Qt-based graphical interface for entering passwords
Summary(ru):    Графический интерфейс ввода паролей на базе Qt
Requires:       %{name} = %{version}-%{release}
Provides:       %{name}-gui = %{version}-%{release}
Provides:       pinentry-qt6 = %{version}-%{release}
Obsoletes:      pinentry-qt4 < 0.8.0-2
Obsoletes:      pinentry-qt5 < 1.2.1-7
%if ! %{with gtk2}
Obsoletes:      %{name}-gtk < %{version}-%{release}
%endif

%description -n %{name}-qt
Qt pinentry frontend providing a convenient graphical dialog for secure password
entry.

%description -l ru -n %{name}-qt
Qt-фронтенд pinentry, предоставляющий удобный графический диалог для безопасного
ввода паролей.

%package emacs
Summary:        Emacs integration for pinentry
Summary(ru):    Интеграция pinentry с Emacs
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-emacs
Emacs pinentry frontend allowing passphrase prompts inside Emacs.

%description -l ru -n %{name}-emacs
Фронтенд pinentry для Emacs, позволяющий вводить пароли и секретные данные прямо
в среде Emacs.

%package tty
Summary:        Interactive command line interface for entering passwords
Summary(ru):    Интерактивный интерфейс командной строки для ввода паролей
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-tty
Simple TTY pinentry frontend for secure passphrase entry without a graphical
environment.

%description -l ru -n %{name}-tty
TTY-фронтенд pinentry для безопасного ввода паролей без графической среды.

%prep
%autosetup -p1

%build
# autoreconf -fiv
%configure \
    --disable-rpath \
    --disable-dependency-tracking \
    --without-libcap \
    --disable-pinentry-fltk \
    --enable-pinentry-gnome3 \
%if %{with gtk2}
    --enable-pinentry-gtk2 \
%else
    --disable-pinentry-gtk2 \
%endif
%if %{with qt}
    --disable-pinentry-qt \
%endif
    --disable-pinentry-qt5 \
    --enable-pinentry-emacs \
    --enable-pinentry-tty \
    --enable-libsecret

%make_build

%install
%make_install

%if %{with gtk2}
ln -s pinentry-gtk-2 %{buildroot}%{_bindir}/pinentry-gtk
%endif
ln -s pinentry-qt %{buildroot}%{_bindir}/pinentry-qt4
ln -s pinentry-qt %{buildroot}%{_bindir}/pinentry-qt5

install -p -m 0755 -D %{SOURCE10} %{buildroot}%{_bindir}/pinentry

rm -fv %{buildroot}%{_infodir}/dir

# desktop-file-validate %{buildroot}%{_datadir}/applications/org.gnupg.pinentry-qt.desktop
install -d %{buildroot}%{_datadir}/pixmaps

%files
%license COPYING
%doc AUTHORS ChangeLog NEWS README THANKS TODO
%{_bindir}/pinentry-curses
%{_bindir}/pinentry
%{_infodir}/pinentry.info*

%files gnome3
# %{_bindir}/pinentry-gnome3

%if %{with gtk2}
%files gtk
%{_bindir}/pinentry-gtk-2
%{_bindir}/pinentry-gtk
%endif

%files qt
%{_bindir}/pinentry-qt4
%{_bindir}/pinentry-qt5
%if %{with qt}
%{_bindir}/pinentry-qt
%{_datadir}/applications/org.gnupg.pinentry-qt.desktop
%{_datadir}/pixmaps/pinentry.png
%endif

%files emacs
%{_bindir}/pinentry-emacs

%files tty
%{_bindir}/pinentry-tty

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 1.3.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
