from services.config_service import get_backup_retention


def analyze_backup_mount(mount):

    retention = get_backup_retention()

    result = {

        "cleanupCandidates": [],

        "estimatedRecoveryGB": 0,

        "priority": "Healthy",

        "message": "No backup cleanup required."

    }

    files = mount.get("files", [])

    for file in files:

        if file["Extension"].lower() != ".bak":
            continue

        name = file["Name"].upper()

        retention_days = retention["FULL"]
        backup_type = "FULL"

        if "_DIFF_" in name:

            retention_days = retention["DIFF"]
            backup_type = "DIFF"

        elif "_LOG_" in name:

            retention_days = retention["LOG"]
            backup_type = "LOG"

        if file["DaysOld"] > retention_days:

            result["cleanupCandidates"].append({

                "database": file["Name"].split("_")[0],

                "file": file["Name"],

                "type": backup_type,

                "sizeGB": file["SizeGB"],

                "daysOld": file["DaysOld"],

                "retentionDays": retention_days,

                "reason": f"{backup_type} backup exceeded retention."

            })

            result["estimatedRecoveryGB"] += file["SizeGB"]

    result["estimatedRecoveryGB"] = round(

        result["estimatedRecoveryGB"],

        2

    )

    count = len(result["cleanupCandidates"])

    if count == 0:

        result["priority"] = "Healthy"

        result["message"] = "All backup files are within retention."

    elif count <= 5:

        result["priority"] = "Warning"

        result["message"] = f"{count} backup files exceed retention."

    else:

        result["priority"] = "Critical"

        result["message"] = f"{count} obsolete backup files detected."

    return result