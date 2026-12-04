# Hardware Dolby — Motorola Moto G05

Dolby Atmos DAX3 / DMS integration from Motorola stock firmware into custom Android ROMs.

## Target

- Device: Motorola Moto G05 (`lamu` / `lamul`).
- Platform: MediaTek MT6768.
- Stock firmware: Android 15 (`VVTA35.51-158`).
- Latest tested stock firmware: `VVTA35.51-158-2`.
- Tested ROM: RisingOS 9 (Android 17).
- Integration: Built into the ROM.

## Integration

```make
$(call inherit-product, hardware/dolby/dolby.mk)
```

Additional audio configurations, SELinux policies and device tree changes are required.

## Current status

**Unstable — Development temporarily paused.**

Testing on RisingOS 9 (Android 17) has shown inconsistent behavior across installations of the same ROM build:

- In one installation, Dolby Atmos was partially functional, with Bluetooth Spatial Audio not working.
- In a subsequent installation, Bluetooth Spatial Audio worked initially. However, Dolby audio processing over Bluetooth stopped working after regular ROM usage, with no apparent trigger.

The root cause remains undetermined.

## Known issues

- Unstable Dolby audio processing over Bluetooth.
- Surround virtualizer may stop responding after switching profiles or interrupting playback. Similar behavior has also been observed on stock firmware.
- Updated audio effect blobs remain untested.

Compatibility with other ROMs, builds and devices has not been verified.

## Related device trees

- [Motorola Moto G05](https://github.com/jzapata7660/android_device_motorola_lamu_17)
- [MediaTek MT6768 common](https://github.com/jzapata7660/android_device_motorola_mt6768-common-17)

## Credits

- Motorola and Dolby — Original proprietary components.
- [Mumba4iris](https://github.com/Mumba4iris/hardware_dolby) — Integration reference.

## Notice

This repository contains proprietary components extracted from stock firmware. All rights belong to their respective owners. Inclusion does not imply permission to redistribute them.
