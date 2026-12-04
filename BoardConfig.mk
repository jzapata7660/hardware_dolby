# Board-level inputs required by the Dolby DMS AIDL HAL.
DOLBY_PATH := hardware/dolby

BOARD_VENDOR_SEPOLICY_DIRS += $(DOLBY_PATH)/sepolicy/vendor

DEVICE_FRAMEWORK_COMPATIBILITY_MATRIX_FILE += \
    $(DOLBY_PATH)/vintf/compatibility_matrix_dolby.xml
