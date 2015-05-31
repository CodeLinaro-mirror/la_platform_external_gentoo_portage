# Copyright: 2005-2009 Gentoo Foundation
# Distributed under the terms of the GNU General Public License v2

# all vars that are to wind up in portage_const must have their name listed in __all__

__all__ = ["EPREFIX", "SYSCONFDIR", "PORTAGE_BASE",
		"portageuser", "portagegroup", "rootuser", "rootuid", "rootgid",
		"PORTAGE_BASH", "PORTAGE_MV"]

import os

EPREFIX      = os.path.realpath(os.path.abspath(__file__) + '../' * 7)
SYSCONFDIR   = os.path.join(EPREFIX, 'etc')
PORTAGE_BASE = os.path.join(EPREFIX, 'usr/lib/portage')

portagegroup = "eng"
portageuser  = "vapier"
rootuser     = "vapier"
rootuid      = 145691
rootgid      = 5000

PORTAGE_BASH = "/bin/bash"
PORTAGE_MV   = "/bin/mv"
