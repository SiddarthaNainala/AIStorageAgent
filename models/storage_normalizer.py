def normalize_mount(raw_mount):

    return {

        "name": raw_mount.get("name") or raw_mount.get("MountPoint"),

        "capacity": float(
            raw_mount.get("capacity",
            raw_mount.get("CapacityGB", 0))
        ),

        "used": float(
            raw_mount.get("used",
            raw_mount.get("UsedGB", 0))
        ),

        "free": float(
            raw_mount.get("free",
            raw_mount.get("FreeGB", 0))
        ),

        "usedPercent": float(
            raw_mount.get("usedPercent",
            raw_mount.get("UsedPercent", 0))
        ),

        "fileCount": raw_mount.get(
            "fileCount",
            raw_mount.get("FileCount", 0)
        ),

        "mdfCount": raw_mount.get(
            "mdfCount",
            raw_mount.get("MDFCount", 0)
        ),

        "ndfCount": raw_mount.get(
            "ndfCount",
            raw_mount.get("NDFCount", 0)
        ),

        "ldfCount": raw_mount.get(
            "ldfCount",
            raw_mount.get("LDFCount", 0)
        ),

        "backupCount": raw_mount.get(
            "backupCount",
            raw_mount.get("BackupCount", 0)
        ),

        "largestFile": raw_mount.get(
            "largestFile",
            raw_mount.get("LargestFile")
        ),

        "largestFileSizeGB": raw_mount.get(
            "largestFileSizeGB",
            raw_mount.get("LargestFileSizeGB", 0)
        ),

        "oldestFile": raw_mount.get(
            "oldestFile",
            raw_mount.get("OldestFile")
        ),

        "newestFile": raw_mount.get(
            "newestFile",
            raw_mount.get("NewestFile")
        ),

        "files": raw_mount.get(
            "files",
            raw_mount.get("Files", [])
        )

    }


def normalize_storage(data):

    normalized = []

    for mount in data["mounts"]:

        normalized.append(normalize_mount(mount))

    data["mounts"] = normalized

    return data