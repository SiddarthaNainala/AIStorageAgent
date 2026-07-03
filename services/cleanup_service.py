from engines.backup_engine import analyze_backup_mount
from engines.log_engine import analyze_log_mount


def build_cleanup_center(data):

    cleanup = {

        "totalRecoverableGB": 0,

        "obsoleteFiles": 0,

        "criticalItems": 0,

        "warningItems": 0,

        "items": []

    }

    mounts = data["mounts"]

    total_used = sum(
        mount["used"] for mount in mounts
    )

    # =====================================================
    # Backup Cleanup
    # =====================================================

    for mount in mounts:

        mount_name = mount["name"].upper()

        if not mount_name.startswith("SQLBACKUP"):
            continue

        backup = analyze_backup_mount(mount)

        cleanup["totalRecoverableGB"] += backup.get(
            "estimatedRecoveryGB",
            0
        )

        cleanup["obsoleteFiles"] += len(
            backup.get("cleanupCandidates", [])
        )

        if backup.get("priority") == "Critical":

            cleanup["criticalItems"] += len(
                backup.get("cleanupCandidates", [])
            )

        elif backup.get("priority") == "Warning":

            cleanup["warningItems"] += len(
                backup.get("cleanupCandidates", [])
            )

        for file in backup.get("cleanupCandidates", []):

            cleanup["items"].append({

                "category": "Backup",

                "database": file["database"],

                "file": file["file"],

                "mount": mount["name"],

                "type": file["type"],

                "sizeGB": file["sizeGB"],

                "ageDays": file["daysOld"],

                "reason": file["reason"],

                "recommendedAction": "Delete"

            })

    # =====================================================
    # Transaction Log Cleanup
    # =====================================================

    for mount in mounts:

        mount_name = mount["name"].upper()

        if not mount_name.startswith("LOG_MP"):
            continue

        log = analyze_log_mount(mount)

        cleanup["totalRecoverableGB"] += log.get(
            "estimatedRecoverableGB",
            0
        )

        if log.get("priority") == "Critical":

            cleanup["criticalItems"] += len(
                log.get("largeLogFiles", [])
            )

        elif log.get("priority") == "Warning":

            cleanup["warningItems"] += len(
                log.get("largeLogFiles", [])
            )

        for file in log.get("largeLogFiles", []):

            cleanup["items"].append({

                "category": "Transaction Log",

                "database": file["database"],

                "file": file["file"],

                "mount": mount["name"],

                "type": "LDF",

                "sizeGB": file["sizeGB"],

                "ageDays": "-",

                "reason": file["severity"],

                "recommendedAction": "Shrink Transaction Log",

                "estimatedRecoverableGB": file.get(
                    "estimatedRecoverableGB",
                    0
                ),

                "recommendation": file.get(
                    "recommendation",
                    ""
                )

            })

    # =====================================================
    # Safety Validation
    # =====================================================

    cleanup["totalRecoverableGB"] = min(

        round(cleanup["totalRecoverableGB"], 2),

        round(total_used, 2)

    )

    data["cleanupCenter"] = cleanup

    return data