#!/usr/bin/env python3
"""Static consistency checks for the Dolby DMS vendor policy."""

from pathlib import Path
import re
import sys


REPO_ROOT = Path(__file__).resolve().parents[1]
ROOT = REPO_ROOT / "sepolicy" / "vendor"
MATRIX = REPO_ROOT / "vintf" / "compatibility_matrix_dolby.xml"
REQUIRED_FILES = (
    "hal_aidl_dms.te",
    "hal_aidl_dms_default.te",
    "service.te",
    "file.te",
    "file_contexts",
    "service_contexts",
    "property.te",
    "property_contexts",
    "vendor_init.te",
)
CHECKS = (
    ("hal_aidl_dms.te", r"^\s*hal_attribute\(aidl_dms\)\s*$", "DMS HAL attribute"),
    (
        "hal_aidl_dms.te",
        r"^\s*hal_attribute_service\(hal_aidl_dms,\s*hal_aidl_dms_service\)\s*$",
        "DMS service association",
    ),
    (
        "hal_aidl_dms.te",
        r"^\s*binder_call\(hal_aidl_dms_default,\s*hal_audio_default\)\s*$",
        "DMS to audio HAL Binder call",
    ),
    (
        "hal_aidl_dms.te",
        r"^\s*binder_call\(hal_aidl_dms_default,\s*platform_app_36\)\s*$",
        "DMS callback Binder call",
    ),
    (
        "hal_aidl_dms_default.te",
        r"^\s*type\s+hal_aidl_dms_default,\s*domain\s*;",
        "DMS process domain",
    ),
    (
        "hal_aidl_dms_default.te",
        r"^\s*hal_server_domain\(hal_aidl_dms_default,\s*hal_aidl_dms\)\s*$",
        "DMS HAL server association",
    ),
    (
        "hal_aidl_dms_default.te",
        r"^\s*allow hal_aidl_dms_default vendor_dolby_file:dir create_dir_perms;\s*$",
        "DMS private directory permissions",
    ),
    (
        "hal_aidl_dms_default.te",
        r"^\s*allow hal_aidl_dms_default vendor_dolby_file:file create_file_perms;\s*$",
        "DMS private file permissions",
    ),
    (
        "service.te",
        r"^\s*type\s+hal_aidl_dms_service,\s*service_manager_type,\s*hal_service_type,\s*protected_service\s*;",
        "DMS service type",
    ),
    (
        "file.te",
        r"^\s*type\s+vendor_dolby_file,\s*file_type,\s*data_file_type\s*;",
        "Dolby data file type",
    ),
    (
        "file_contexts",
        r"^/vendor/bin/hw/vendor\\\.dolby\\\.dms\\\.service\s+u:object_r:hal_aidl_dms_default_exec:s0\s*$",
        "DMS executable label",
    ),
    (
        "file_contexts",
        r"^/data/vendor/dolby\(/\.\*\)\?\s+u:object_r:vendor_dolby_file:s0\s*$",
        "DMS data directory label",
    ),
    (
        "service_contexts",
        r"^vendor\.dolby\.dms\.IDms/default\s+u:object_r:hal_aidl_dms_service:s0\s*$",
        "DMS AIDL service label",
    ),
    (
        "property_contexts",
        r"^ro\.vendor\.dolby\.\s+u:object_r:vendor_mot_dolby_prop:s0 prefix string\s*$",
        "Dolby vendor property label",
    ),
    (
        "vendor_init.te",
        r"^\s*set_prop\(vendor_init,\s*vendor_mot_dolby_prop\)\s*$",
        "vendor_init Dolby property permission",
    ),
)


def main() -> int:
    contents = {}
    for name in REQUIRED_FILES:
        path = ROOT / name
        if not path.is_file():
            print(f"FAIL: missing {path}", file=sys.stderr)
            return 1
        contents[name] = path.read_text(encoding="utf-8")
        print(f"OK: {path.relative_to(ROOT.parent.parent)}")

    for name, pattern, description in CHECKS:
        if re.search(pattern, contents[name], re.MULTILINE) is None:
            print(f"FAIL: {name}: missing {description}", file=sys.stderr)
            return 1
        print(f"OK: {description}")

    board_config = (REPO_ROOT / "BoardConfig.mk").read_text(encoding="utf-8")
    if "BOARD_VENDOR_SEPOLICY_DIRS += $(DOLBY_PATH)/sepolicy/vendor" not in board_config:
        print("FAIL: BoardConfig.mk does not register the Dolby vendor policy directory", file=sys.stderr)
        return 1
    if "compatibility_matrix_dolby.xml" not in board_config or not MATRIX.is_file():
        print("FAIL: DMS framework compatibility matrix is not registered or missing", file=sys.stderr)
        return 1
    matrix = MATRIX.read_text(encoding="utf-8")
    if '<name>vendor.dolby.dms</name>' not in matrix or '<instance>default</instance>' not in matrix:
        print("FAIL: DMS AIDL default instance is missing from the matrix", file=sys.stderr)
        return 1
    print("OK: BoardConfig registers the policy directory and DMS matrix")

    for path in ROOT.glob("*.te"):
        if re.search(r"^\s*permissive\s+", path.read_text(encoding="utf-8"), re.MULTILINE):
            print(f"FAIL: permissive domain in {path}", file=sys.stderr)
            return 1

    print("PASS: static Dolby DMS policy checks.")
    print("NOTE: This does not compile policy, evaluate platform neverallow rules, or test audio.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
