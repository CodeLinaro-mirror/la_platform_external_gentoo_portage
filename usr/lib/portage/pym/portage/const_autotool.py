# Copyright: 2005-2009 Gentoo Foundation
# Distributed under the terms of the GNU General Public License v2

# all vars that are to wind up in portage_const must have their name listed in __all__

__all__ = ["EPREFIX", "SYSCONFDIR", "PORTAGE_BASE",
		"portageuser", "portagegroup", "rootuser", "rootuid", "rootgid",
		"PORTAGE_BASH", "PORTAGE_MV"]

from os import path

EPREFIX      = "/usr/local/google/home/vapier/src/android/mdk/build/portage/tmp/prefix-portage-2.2.14/destdir"
SYSCONFDIR   = "/usr/local/google/home/vapier/src/android/mdk/build/portage/tmp/prefix-portage-2.2.14/destdir/usr/etc"
PORTAGE_BASE = "/usr/local/google/home/vapier/src/android/mdk/build/portage/tmp/prefix-portage-2.2.14/destdir/usr/lib/portage"

portagegroup = "eng"
portageuser  = "vapier"
rootuser     = "vapier"
rootuid      = 145691
rootgid      = 5000

PORTAGE_BASH = "/bin/bash"
PORTAGE_MV   = "/bin/mv"
