# CRAZYBEE473: Happymodel CrazyG473

**The Tricky OS v1.3 pre beta**

> **Pre beta.** Nobody has flown this board with the Tricky OS yet. I don't have this flight controller, so I have no way to flight-test it. A mistake in the firmware can make your drone spin up, flip, fly away or drop out of the air. Only flash it if you can fix your drone yourself, at your own risk.

- **Drones:** Mobula6 2024 V3
- **Mobula8 UART ELRS V3 (X14):** not tried yet, and the wiring is not checked. Only flash if the board name, the gyro and all pins match. If not, don't flash.
- **Gyro:** ICM42688P. LSM6DSV16X is the least proven
- **Analog only.** `status` must say `OSD: MAX7456`.
- **Board name:** `version` must say exactly `CRAZYBEE473`. Another name or gyro? Don't flash, the wrong motors can spin.
- Not for the "Ultra" board from January 2027. The pins in `resource` must match the guide.

## Files

Open a file, then click the download button (arrow down) at the top right.

| File | What it's for |
|---|---|
| [PRE_BETA_CRAZYBEE473_READ_FIRST.pdf](PRE_BETA_CRAZYBEE473_READ_FIRST.pdf) | The guide. Follow it from start to finish |
| [tricky_os_v1.3_CRAZYBEE473.hex](tricky_os_v1.3_CRAZYBEE473.hex) | The firmware for this board only |
| [tricky_os_font.mcm](tricky_os_font.mcm) | The OSD font. Don't skip it |
| [COMMANDS_TO_PASTE.txt](COMMANDS_TO_PASTE.txt) | The CLI commands from the guide |

The guide names folders from the full zip. These are the same files. Everything at once is in the zip on the [Releases page](../../../../releases).

## Before you flash

1. Props off, and **turn your radio off**.
2. Save your own `diff all` and `dump all`. The first install wipes your settings.
3. **Upload the font with the battery plugged in.** On many boards, USB doesn't power the OSD chip.

Licence: GNU GPL v3 or later, no warranty. The source is in [source](../../source).
