# LinuxCNC retrofit examples

> **Example only, untested on hardware.** These files show the structure of a LinuxCNC configuration for a
> Mesa 7I76E and a remapped M6. They are not a working machine configuration. Pin names, scales, limits and
> timings must be checked against your card's firmware, your LinuxCNC version and your machine. Generate your
> own base configuration with PnCconf and adapt from there. Wiring and safety are your responsibility:
> emergency stop and guard interlocks must be hard-wired and must not depend on the PC. MIT licence.
> ElectronIx, [electronix.co.in](https://electronix.co.in).

These files go with our guide
[LinuxCNC tool changer: M6 remap, HAL and ClassicLadder](https://electronix.co.in/special-purpose-machines/guides/linuxcnc-tool-changer).
They are for reading and adapting, not for loading onto a machine as they are.

## What is here

| Path | What it shows |
|---|---|
| `7i76e/mesa_7i76e_example.ini` | INI extract: servo period, card IP, kinematics, one joint, spindle limit |
| `7i76e/hal/mesa_7i76e_example.hal` | HAL for a Mesa 7I76E over Ethernet: 3 step/dir axes, field I/O, spindle 0-10 V |
| `atc/atc_example.ini` | INI extract: M6 remapped to a G-code subroutine with the standard prolog and epilog |
| `atc/subroutines/toolchange.ngc` | Generic carousel tool change: orient, change height, index, drawbar, with a timeout on every wait |
| `atc/hal/atc_example.hal` | Pins between motion, ClassicLadder and the 7I76E for the changer |
| `atc/python/toplevel.py`, `atc/python/remap.py` | The two-line Python glue the remap needs |
| `atc/ladder/README.md` | What the carousel ladder has to do (the ladder file itself is not included) |

## Before you use any of it

- Build your own base configuration with PnCconf for your card and firmware, then copy ideas across.
- Mesa now sells the 7I76EU in place of the 7I76E. Check the board name your card reports with
  `halcmd show pin hm2` and change `hm2_7i76e.0` everywhere if it differs.
- Check every pin name on your own machine with `halcmd show pin`.
- Run the tool change sequence step by step, slowly, with no tool, then with a dummy, before a real tool goes in.
- LinuxCNC INI files only allow comments on their own line. A comment after a value
  (`SCALE = 800 # steps`) becomes part of the value. These examples keep every comment on its own line.

## Not included

- The ClassicLadder program (`atc_carousel.clp`). `atc/ladder/README.md` lists what it must do.
- Spindle orient wiring for M19 (`spindle.0.orient`, `spindle.0.is-oriented` and your drive's orient logic).
- Homing, soft limits, the tool table and the rest of a full INI.

## Checked against

The LinuxCNC documentation, read on 2026-12-17:

- Remap (M6 remap, prolog and epilog, `(abort, ...)`, the tool-change loop):
  https://linuxcnc.org/docs/html/remap/remap.html
- M-codes (M19, M64 to M68, M66 modes and `#5399`): https://linuxcnc.org/docs/html/gcode/m-code.html
- INI file layout and comments: https://linuxcnc.org/docs/html/config/ini-config.html
- hm2_eth (card address as shipped, dedicated interface): https://linuxcnc.org/docs/html/man/man9/hm2_eth.9.html
- ClassicLadder: https://linuxcnc.org/docs/html/ladder/classic-ladder.html
- iocontrol pins: https://linuxcnc.org/docs/html/config/core-components.html

None of it has been run on a machine yet. If you run it and find a mistake, open an issue.

## Licence

MIT. See [LICENSE](LICENSE).
