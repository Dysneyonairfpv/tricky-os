# The Tricky OS

![The Tricky OS V1.3 startup screen](docs/cover.png)

**Betaflight for 1S whoops, with trick scores, combos and crash screams in your OSD.** By Dysney.FPV.

> **Every board needs its own file.** The wrong file can spin the wrong motors.
> Go by the board name in the CLI, not by the name of the drone. Not on the list, or not sure? Don't flash.
>
> **Version 1.3 has been flown on two boards:** the Matrix 1S 5IN1 II with the BMI270 and the GOKU F405 with the ICM42688P.

## Which boards

Connect USB, open the CLI in the Betaflight app and type `version`, then `status`.

| Board name in `version` | For | Gyros you can flash | Status | Guide |
|---|---|---|---|---|
| `BETAFPVG473_V2` | BETAFPV Matrix 1S 5IN1 II: Air65 II, Air75 II, Meteor65 Pro II, Meteor75 Pro II | BMI270. Not test-flown: ICM42688P, ICM42622P, LSM6DSK320X | Flown | [Read this first](docs/READ_THIS_FIRST.pdf) |
| `FLYWOOF405S_AIO` | Flywoo GOKU F405 ERVT, analog: Firefly16 and 18 1S Nano Baby V3 Analog | ICM42688P. Not test-flown: BMI270, MPU6000 | Flown | [Read this first](docs/READ_THIS_FIRST.pdf), plus the [GOKU checks](docs/FLYWOO_GOKU_F405.pdf) |
| `BETAFPVG473` | BETAFPV Matrix 1S 5IN1, first version, and Air 5IN1: Meteor75 Pro (not the older F4 one), Air75, Air65 Champion. Air65 Racing and Freestyle (Air 4IN1): not tried yet, see below | BMI270, ICM42688P | Pre beta | [Matrix, first version](docs/PRE_BETA_BETAFPVG473.pdf) |
| `CRAZYBEE473` | Happymodel CrazyG473: Mobula6 2024 V3. Mobula8 UART ELRS V3 (X14): not tried yet, see below. Not the "Ultra" board from January 2027 | ICM42688P. LSM6DSV16X is the least proven | Pre beta | [CrazyG473](docs/PRE_BETA_CRAZYBEE473.pdf) |
| `BETAFPVF4SX1280` | BETAFPV Cetus X with built-in ExpressLRS, light version. Radio on ExpressLRS 3.x | BMI270 | Pre beta | [Cetus X](docs/PRE_BETA_BETAFPVF4SX1280.pdf) |

- **Flown** means it has been test-flown on that board, with the gyro that isn't marked as not test-flown.
- **Pre beta** means not properly flown yet. The Cetus X only had a short hover test, and the other two have never been flown: I don't have those two flight controllers, so I have no way to flight-test them. Only try it if you can fix your drone yourself.
- **Analog only.** `status` must say `OSD: MAX7456`. HD drones (O4, HDZero, Walksnail) don't work, even if the board name matches. No OSD line? Some boards only start that chip on battery: props off, VTX antenna on, and check again.
- **Air 4IN1 and X14:** not tried yet, and the wiring is not checked. Only flash if the board name, the gyro and all pins match. If not, don't flash.
- **Another gyro than in the table, or no gyro name:** stop, don't flash.
- The GOKU and the pre beta boards also need the right pins in `resource`. Their guides list them.
- The accelerometer must be on. Tricks need it.

Another board? [What to send me](docs/WHAT_TO_SEND_ME.pdf) shows what I need to look at it.

## Download

Get the zip from the [website](https://dysneyonairfpv.github.io/tricky-os/) or the [Releases page](../../releases). It has the firmware for all five boards, the font, the logo page, the guides and the source.

Only want the files for your board? They are also in the [firmware folder](firmware), one folder per board name.

## What it does

| Effect | When you see it |
|---|---|
| Startup | Clouds and pixel dust pull together into the logo, or into your own |
| Arming texts | A different line when you arm. Plain ARMED in turtle mode |
| Crash screams | Bigger with a harder hit, each time in another place |
| Wind and cloud trails | When you punch and tilt forward, and at speed on straights |
| Corner dust | Sprays to the outside of your turn, and past you when you fly backwards |
| Tricks and combos | Names, points and multipliers while you fly |
| Saved scores | High score, best combo and last session after the flight |

The Cetus X gets a light version: no clouds in flight and a simpler spray.

You can change the effects from your goggles: stick menu > **DYSNEY FX**. Flying inside? Set **Place** to INDOOR there.

## Tricks

| Trick | Points | Trick | Points |
|---|---|---|---|
| Moonwalk | 20, grows | Touch and go | 200 |
| Yaw spin | 80 | Power flip | 225 |
| **Orbit** (new) | 100 | Immelmann | 250 |
| Roll | 100 | Dead drop | 300 |
| Frontflip, backflip | 150 | Powerloop | 400 |
| Inverted | 150, grows | Matty flip | 400 |
| Split-S | 200 | Rubik's Cube, Cubik's Rube | 500 |
| **Juicy flick** (new) | 200 | Trippy spin | 500 |
| **Snapback** (new) | 200 | | |

Quick tricks in a row make a combo: all points added up, times the number of tricks. You have 4 seconds for the next trick indoors and 6 seconds outdoors. A hard crash loses the combo.

Scores are saved about a second after you have landed and disarmed. Wait a few seconds before you unplug the battery.

## Install

Follow the guide for your board from start to finish. For the Matrix 1S 5IN1 II and the GOKU there is also a [short version](docs/SHORT_VERSION.pdf).

- **Turn your radio off** before you flash, and leave it off until flashing is finished.
- **Props off** until every check in the guide is done.
- **Betaflight app 2026.6 or newer.**
- **Save your own `diff all` first**, and `dump all` too if your guide asks for it. The first install wipes your settings.
- **Never use somebody else's settings file.** The board can be mounted in another direction, and the drone can flip or shoot away when you arm.
- **Upload the font**, or the effects show up as random characters.

## Your own logo

Download [`make_your_logo.html`](logo-tool/make_your_logo.html) and open it in your browser. It turns a picture into a font for your drone, and your picture stays on your computer. **Only use fonts and logos made here:** the font from the download, or your own from this logo page. Other fonts, other logo tools and the custom logo button in the Betaflight app break the animations. Own logos are new and have only been tried on one drone so far.

## Good to know

- Most tricks have been tested mainly in simulation. Expect missed tricks and false ones.
- It is based on a development version of Betaflight (2026.6.0-alpha), not a stable release.
- Fly the first packs low, over something soft, away from people.

## Report a bug or a missed trick

Open an **Issue**. Goggle video (DVR) helps most.

## Source and licence

The Tricky OS is a modified version of [Betaflight](https://github.com/betaflight/betaflight), under the [GNU GPL v3](LICENSE) or later, without any warranty. All changes are in [`source/`](source), with [build steps](source/BUILD.txt). The source of the logo page is in [`logo-tool/source/`](logo-tool/source). If you share the firmware, share the source with it.

This is not an official Betaflight, BETAFPV, Flywoo or Happymodel release.
