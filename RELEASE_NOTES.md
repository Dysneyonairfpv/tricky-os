## The Tricky OS v1.3

Three new tricks, your own logo at startup, new animations, and more boards.

**Every board needs its own file.** Check your board name, gyro and OSD with the guide before you flash. Not on the list, or not sure? Don't flash.

| Board name | For | Folder in the zip |
|---|---|---|
| `BETAFPVG473_V2` | BETAFPV Matrix 1S 5IN1 II | 2 |
| `FLYWOOF405S_AIO` | Flywoo GOKU F405 ERVT, analog | 2 |
| `BETAFPVG473` | BETAFPV Matrix 1S 5IN1, first version, and Air 5IN1 | 3, pre beta |
| `CRAZYBEE473` | Happymodel CrazyG473 | 4, pre beta |
| `BETAFPVF4SX1280` | BETAFPV Cetus X, light version | 5, pre beta |

Pre beta means not properly flown yet: the Cetus X only had a short hover test, the other two have never been flown. I don't have those two flight controllers, so I have no way to flight-test them. Analog OSD only, HD drones don't work.

### Install
Download the zip below and start with `READ THIS FIRST.pdf` in folder 1. Pre beta boards have their own guide in their folder. Props off, save your own `diff all` first, and turn your radio off before you flash.

### New since v1.2
- New tricks: ORBIT, JUICY FLICK and SNAPBACK, and an easier MOONWALK indoors
- Your own logo in the startup animation
- Cloud trails, a new spray when you fly backwards, and faster animations near top speed

### Good to know
Version 1.3 has been flown on the Matrix 1S 5IN1 II (BMI270) and the GOKU F405 (ICM42688P). Other gyros on those boards are not test-flown. Own logos have only been tried on one drone so far.

Scores are saved about a second after you have landed and disarmed, so wait a few seconds before you unplug.

Most tricks have been tested mainly in simulation, so expect missed and false ones. Please report them in Issues, with goggle video if you can.

Builds: `Dec 30 2026 / 23:12:00`, Cetus X `23:32:00`

Based on Betaflight, GNU GPL v3 or later, no warranty. Source is in the zip and in this repository. Not an official Betaflight, BETAFPV, Flywoo or Happymodel release.
