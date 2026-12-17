# Copy stdglue.py into this folder from your LinuxCNC install:
#   package install: /usr/share/linuxcnc/ncfiles/remap_lib/python-stdglue/stdglue.py
#   source tree:     nc_files/remap_lib/python-stdglue/stdglue.py
# It provides change_prolog and change_epilog, used by the REMAP line in atc_example.ini.
from stdglue import *
