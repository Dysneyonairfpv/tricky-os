# BETAFPVG473: BETAFPV Matrix 1S 5IN1, first version, and Air 5IN1

**The Tricky OS v1.3 pre beta**

> **Pre beta.** Nobody has flown this board with the Tricky OS yet. I don't have this flight controller, so I have no way to flight-test it. A mistake in the firmware can make your drone spin up, flip, fly away or drop out of the air. Only flash it if you can fix your drone yourself, at your own risk.

- **Drones:** Meteor75 Pro (not the older F4 one), Air75, Air65 Champion
- **Air65 Racing and Freestyle (Air 4IN1):** not tried yet, and the wiring is not checked. Only flash if the board name, the gyro and all pins match. If not, don't flash.
- **Gyro:** BMI270, ICM42688P
- **Analog only.** `status` must say `OSD: MAX7456`.
- **Board name:** `version` must say exactly `BETAFPVG473`. Another name or gyro? Don't flash, the wrong motors can spin.
- The pins in `resource` must match the guide.

## Files

Open a file, then click the download button (arrow down) at the top right.

| File | What it's for |
|---|---|
| [PRE_BETA_BETAFPVG473_READ_FIRST.pdf](PRE_BETA_BETAFPVG473_READ_FIRST.pdf) | The guide. Follow it from start to finish |
| [tricky_os_v1.3_BETAFPVG473.hex](tricky_os_v1.3_BETAFPVG473.hex) | The firmware for this board only |
| [tricky_os_font.mcm](tricky_os_font.mcm) | The OSD font. Don't skip it |
| [COMMANDS_TO_PASTE.txt](COMMANDS_TO_PASTE.txt) | The CLI commands from the guide |

The guide names folders from the full zip. These are the same files. Everything at once is in the zip on the [Releases page](../../../../releases).

## Before you flash

1. Props off, and **turn your radio off**.
2. Save your own `diff all` and `dump all`. The first install wipes your settings.
3. **Upload the font with the battery plugged in.** On many boards, USB doesn't power the OSD chip.

Licence: GNU GPL v3 or later, no warranty. The source is in [source](../../source).
