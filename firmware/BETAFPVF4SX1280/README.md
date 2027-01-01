# BETAFPVF4SX1280: BETAFPV Cetus X, light version

**The Tricky OS v1.3 pre beta**

> **Pre beta.** So far this board has only had a short hover test. A mistake in the firmware can make your drone spin up, flip, fly away or drop out of the air. Only flash it if you can fix your drone yourself, at your own risk.

- **Drones:** Cetus X, analog, with built-in ExpressLRS. Your radio must run ExpressLRS 3.x
- **Gyro:** BMI270
- **Analog only.** `status` must say `OSD: MAX7456`.
- **Board name:** `version` must say exactly `BETAFPVF4SX1280`. Another name or gyro? Don't flash, the wrong motors can spin.
- The pins in `resource` must match the guide.

## Files

Open a file, then click the download button (arrow down) at the top right.

| File | What it's for |
|---|---|
| [PRE_BETA_BETAFPVF4SX1280_READ_FIRST.pdf](PRE_BETA_BETAFPVF4SX1280_READ_FIRST.pdf) | The guide. Follow it from start to finish |
| [tricky_os_v1.3_BETAFPVF4SX1280.hex](tricky_os_v1.3_BETAFPVF4SX1280.hex) | The firmware for this board only |
| [tricky_os_font.mcm](tricky_os_font.mcm) | The OSD font. Don't skip it |
| [COMMANDS_TO_PASTE.txt](COMMANDS_TO_PASTE.txt) | The CLI commands from the guide |

The guide names folders from the full zip. These are the same files. Everything at once is in the zip on the [Releases page](../../../../releases).

## Before you flash

1. Props off, and **turn your radio off**.
2. Save your own `diff all` and `dump all`. The first install wipes your settings.
3. **Upload the font with the battery plugged in.** On many boards, USB doesn't power the OSD chip.

Licence: GNU GPL v3 or later, no warranty. The source is in [source](../../source).
