# Hardware Dolby - Motorola Moto G05

Dolby Atmos DAX3 AIDL proprietary components extracted from
Motorola Moto G05 (lamu) stock Android 15 firmware.

## Target
- Device: Motorola Moto G05 (lamu)
- Platform: MediaTek MT6768
- Source firmware: Android 15 (VVTA35.51-158)
- Target ROM: RisingOS 9 / Android 17

## Integration

Include the following in the device product configuration:

$(call inherit-product, hardware/dolby/dolby.mk)

## Status

Work in progress. Build and runtime compatibility are not yet verified.

## Notice

Contains proprietary Motorola/Dolby components.
No license to redistribute these binaries is implied.
