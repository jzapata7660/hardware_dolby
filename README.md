# Hardware Dolby — Motorola Moto G05

Integration of proprietary Dolby Atmos DAX3 / DMS components from the Motorola Moto G05 stock firmware into custom Android ROMs.

## Target

| Item | Details |
| --- | --- |
| Device | Motorola Moto G05 (`lamu` / `lamul`) |
| Platform | MediaTek MT6768 |
| Source firmware | Motorola stock Android 15 (`VVTA35.51-158`) |
| Tested ROM | RisingOS 9 / Android 17 |
| Integration | ROM-side, without root or Magisk |

## Integration

Include the Dolby product makefile in the device product configuration:

```make
$(call inherit-product, hardware/dolby/dolby.mk)
```

This repository contains the Dolby integration required by the device build, including the applicable proprietary components and configuration. The device and common trees must also provide compatible audio HAL configuration, VINTF declarations, and SELinux policy.

## Implementation and validation

The port was developed and debugged around the stock Motorola Dolby DAX3/DMS stack:

- Integration of Dolby applications, services, libraries, and audio-effect configuration.
- Resolution of service startup, Binder communication, and SELinux integration issues.
- Runtime checks of Dolby DMS/DAX services and the DAP audio effect.
- AudioFlinger verification showing the Dolby Laboratories DAP effect registered, enabled, and not suspended during playback.
- Listening tests confirming audible differences between Dolby profiles on Bluetooth headphones.

**Current status: functional on the tested RisingOS 9 / Android 17 build.**

The integration is confirmed to load and process audio, and the Dolby profiles produce audible changes. This does **not** mean every Dolby feature and output route has been fully validated.

## Known limitations / pending verification

- **Spatial audio over Bluetooth:** its audible effect is currently inconclusive and requires a controlled A/B test at a fixed volume and profile.
- Other output routes (wired headphones and speaker) and long-term behavior after route changes still need systematic validation.
- Compatibility with other ROMs or Android versions has not been established.

## Related device trees

- [Motorola Moto G05 device tree](https://github.com/jzapata7660/android_device_motorola_lamu_17)
- [MediaTek MT6768 common device tree](https://github.com/jzapata7660/android_device_motorola_mt6768-common-17)

## Notice

This project contains proprietary Motorola/Dolby components extracted from stock firmware. Their inclusion here does not imply permission or a license to redistribute the proprietary binaries. All respective trademarks and rights belong to their owners.
