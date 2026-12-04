# Product integration for the Motorola Dolby DAX3 prebuilts.

PRODUCT_SOONG_NAMESPACES += hardware/dolby

PRODUCT_COPY_FILES += \
    hardware/dolby/proprietary/system/etc/permissions/com.ape.dolby.settings.xml:$(TARGET_COPY_OUT_SYSTEM)/etc/permissions/com.ape.dolby.settings.xml \
    hardware/dolby/proprietary/system/etc/sysconfig/hiddenapi-whitelist-com.ape.dolby.settings.xml:$(TARGET_COPY_OUT_SYSTEM)/etc/sysconfig/hiddenapi-whitelist-com.ape.dolby.settings.xml \
    hardware/dolby/proprietary/system_ext/etc/permissions/com.dolby.daxservice.xml:$(TARGET_COPY_OUT_SYSTEM_EXT)/etc/permissions/com.dolby.daxservice.xml \
    hardware/dolby/proprietary/vendor/etc/dolby/dax-default.xml:$(TARGET_COPY_OUT_VENDOR)/etc/dolby/dax-default.xml \
    hardware/dolby/proprietary/vendor/etc/init/dms-service.rc:$(TARGET_COPY_OUT_VENDOR)/etc/init/dms-service.rc \
    hardware/dolby/proprietary/vendor/etc/init/vendor.dolby.media.c2-default-service-dax.rc:$(TARGET_COPY_OUT_VENDOR)/etc/init/vendor.dolby.media.c2-default-service-dax.rc \
    hardware/dolby/proprietary/vendor/etc/media_codecs_dolby_audio.xml:$(TARGET_COPY_OUT_VENDOR)/etc/media_codecs_dolby_audio.xml

# Motorola Dolby feature properties.
PRODUCT_VENDOR_PROPERTIES += \
    ro.vendor.dolby.dax.version=DAX3_3.12.0.8_r1

PRODUCT_SYSTEM_PROPERTIES += \
    ro.moto.general.feature.dolby_game_profile=true

PRODUCT_PACKAGES += \
    libcodec2_soft_ac4dec \
    libcodec2_soft_common_dolby \
    libcodec2_soft_ddpdec \
    libcodec2_store_dolby \
    libdapparamstorage \
    libdeccfg \
    libdlbac4_oem \
    libdlbdsservice \
    libdlbpreg \
    libdmshal \
    libdlbvolaidl \
    libswdapaidl \
    libswgamedapaidl \
    vendor.dolby.dms-V1-ndk \
    vendor.dolby.hardware.dms@2.0 \
    DolbyAtmos \
    daxService \
    dms-service.xml \
    vendor.dolby.media.c2-default-service-dax.xml \
    vendor.dolby.dms.service \
    vendor.dolby.media.c2-default-service-dax
