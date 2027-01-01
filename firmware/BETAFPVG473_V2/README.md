# BETAFPVG473_V2: BETAFPV Matrix 1S 5IN1 II

**The Tricky OS v1.3 beta**

- **Drones:** Air65 II, Air75 II, Meteor65 Pro II, Meteor75 Pro II
- **Gyro:** BMI270. Not test-flown: ICM42688P, ICM42622P, LSM6DSK320X
- **Analog only.** `status` must say `OSD: MAX7456`.
- **Board name:** `version` must say exactly `BETAFPVG473_V2`. Another name or gyro? Don't flash, the wrong motors can spin.

## Files

Open a file, then click the download button (arrow down) at the top right.

| File | What it's for |
|---|---|
| [READ_THIS_FIRST.pdf](READ_THIS_FIRST.pdf) | The guide. Follow it from start to finish |
| [tricky_os_v1.3_BETAFPVG473_V2.hex](tricky_os_v1.3_BETAFPVG473_V2.hex) | The firmware for this board only |
| [tricky_os_font.mcm](tricky_os_font.mcm) | The OSD font. Don't skip it |
| [COMMANDS_TO_PASTE.txt](COMMANDS_TO_PASTE.txt) | The CLI commands from the guide |

The guide names folders from the full zip. These are the same files. Everything at once is in the zip on the [Releases page](../../../../releases).

## Before you flash

1. Props off, and **turn your radio off**.
2. Save your own `diff all`. The first install wipes your settings.
3. **Upload the font with the battery plugged in.** On many boards, USB doesn't power the OSD chip.

Licence: GNU GPL v3 or later, no warranty. The source is in [source](../../source).
