# Hardware Dolby — Motorola Moto G05

Integration of proprietary Dolby Atmos DAX3 / DMS components from the Motorola Moto G05 stock firmware into custom Android ROMs.

## Target

| Item | Details |
| --- | --- |
| Device | Motorola Moto G05 (`lamu` / `lamul`) |
| Platform | MediaTek MT6768 |
| Source firmware | Motorola stock Android 15 (`VVTA35.51-158`) |
| Latest tested stock firmware | `VVTA35.51-158-2` |
| Target ROM | RisingOS 9 / Android 17 |
| Integration | Built into the ROM; no root or Magisk required |

## Integration

Include the Dolby product makefile in the device product configuration:

```make
$(call inherit-product, hardware/dolby/dolby.mk)
```

Compatible audio configurations, supporting policies and additional device tree changes are required.

## Current status

**Functional on Motorola Moto G05 running RisingOS 9 / Android 17, with known issues.**

- Dolby Atmos and its main services are operational.
- Audio profiles and equalizer are working.
- Surround virtualizer works on both the built-in speaker and Bluetooth audio.
- Spatial Audio over Bluetooth is currently functional. The previous loss of spatial processing was traced to `vdhe=0`; the original trigger remains unconfirmed and the issue has not been reproduced after reinstalling the ROM.

## Known issues

- Switching from Spatial Audio to another profile may cause the surround virtualizer to stop responding audibly.
- Interrupting and resuming audio playback may trigger the same issue.

Both surround virtualizer issues have also been reproduced on the latest Motorola stock firmware (`VVTA35.51-158-2`) and are not exclusive to this port.

**Temporary workaround:** Switch to the Custom profile and then return to the desired profile.

## Development status

The integration is still under development and is not yet standalone. Testing is ongoing to verify long-term stability.

Three Dolby audio effect blobs have been updated to `VVTA35.51-158-2`, but these changes have not yet been tested in a new ROM build.

This integration has only been tested on a personal build of RisingOS 9 (Android 17), dated November 23, 2026. Compatibility with other builds, ROMs or devices has not been verified.

## Related device trees

- [Motorola Moto G05 device tree](https://github.com/jzapata7660/android_device_motorola_lamu_17)
- [MediaTek MT6768 common device tree](https://github.com/jzapata7660/android_device_motorola_mt6768-common-17)

## Credits

- Motorola and Dolby — Original proprietary components.
- [Mumba4iris](https://github.com/Mumba4iris/hardware_dolby) — Dolby integration reference.

## Notice

This project contains proprietary Motorola/Dolby components extracted from stock firmware. All respective trademarks and rights belong to their owners. Inclusion does not imply permission to redistribute these components.
