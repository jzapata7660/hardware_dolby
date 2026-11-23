# Hardware Dolby — Motorola Moto G05

Integration of proprietary Dolby Atmos DAX3 / DMS components from the Motorola Moto G05 stock firmware into custom Android ROMs.

## Target

| Item | Details |
| --- | --- |
| Device | Motorola Moto G05 (`lamu` / `lamul`) |
| Platform | MediaTek MT6768 |
| Source firmware | Motorola stock Android 15 (`VVTA35.51-158`) |
| Target ROM | RisingOS 9 / Android 17 |
| Integration | Built into the ROM; no root or Magisk required |

## Integration

Include the Dolby product makefile in the device product configuration:

```make
$(call inherit-product, hardware/dolby/dolby.mk)
```

The device and common trees must provide compatible audio configuration and supporting policies.

## Current status

**Functional on Motorola Moto G05 running RisingOS 9 / Android 17.**

- Dolby Atmos launches and its main services are operational.
- Dolby audio profiles work on both the built-in speaker and Bluetooth audio.
- Spatial audio is working on the built-in speaker.
- Spatial audio behavior over Bluetooth remains to be confirmed.

The integration is usable, although full compatibility across all audio outputs and other ROMs is not guaranteed.

## Related device trees

- [Motorola Moto G05 device tree](https://github.com/jzapata7660/android_device_motorola_lamu_17)
- [MediaTek MT6768 common device tree](https://github.com/jzapata7660/android_device_motorola_mt6768-common-17)

## Notice

This project contains proprietary Motorola/Dolby components extracted from stock firmware. Their inclusion here does not imply permission or a license to redistribute the proprietary binaries. All respective trademarks and rights belong to their owners.
