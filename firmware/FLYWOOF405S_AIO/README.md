# FLYWOOF405S_AIO: Flywoo GOKU F405 ERVT, analog

**The Tricky OS v1.3 beta**

- **Drones:** Firefly16 and Firefly18 1S Nano Baby V3 Analog
- **Gyro:** ICM42688P. Not test-flown: BMI270, MPU6000
- **Analog only.** `status` must say `OSD: MAX7456`.
- **Board name:** `version` must say exactly `FLYWOOF405S_AIO`. Another name or gyro? Don't flash, the wrong motors can spin.
- **Not for the GOKU HD boards**, which show the same board name. The pins in `resource` must match the GOKU guide.

## Files

Open a file, then click the download button (arrow down) at the top right.

| File | What it's for |
|---|---|
| [READ_THIS_FIRST.pdf](READ_THIS_FIRST.pdf) | The guide. Follow it from start to finish |
| [FLYWOO_GOKU_F405_README.pdf](FLYWOO_GOKU_F405_README.pdf) | Extra checks for the GOKU |
| [tricky_os_v1.3_FLYWOOF405S_AIO.hex](tricky_os_v1.3_FLYWOOF405S_AIO.hex) | The firmware for this board only |
| [tricky_os_font.mcm](tricky_os_font.mcm) | The OSD font. Don't skip it |
| [COMMANDS_TO_PASTE.txt](COMMANDS_TO_PASTE.txt) | The CLI commands from the guide |

The guide names folders from the full zip. These are the same files. Everything at once is in the zip on the [Releases page](../../../../releases).

## Before you flash

1. Props off, and **turn your radio off**.
2. Save your own `diff all` and `dump all`. The first install wipes your settings.
3. **Upload the font with the battery plugged in.** On many boards, USB doesn't power the OSD chip.

Licence: GNU GPL v3 or later, no warranty. The source is in [source](../../source).
