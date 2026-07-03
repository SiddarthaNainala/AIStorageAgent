from engines.backup_engine import analyze_backup_mount
from engines.log_engine import analyze_log_mount
from engines.data_engine import analyze_data_mounts
from engines.movement_engine import analyze_file_movements


def generate_recommendations(data):

    mounts = data["mounts"]

    recommendations = []

    # --------------------------------------------------
    # Backup Analysis
    # --------------------------------------------------

    for mount in mounts:

        mount_name = mount["name"].upper()

        if "SQLBACKUP" in mount_name or "BACKUP" in mount_name:

            backup_result = analyze_backup_mount(mount)

            if backup_result["priority"] != "Healthy":

                recommendations.append({

                    "category": "Backup",

                    "priority": backup_result["priority"],

                    "mount": mount["name"],

                    "title": "Backup Retention Cleanup",

                    "description": backup_result["message"],

                    "estimatedRecoveryGB": backup_result["estimatedRecoveryGB"],

                    "details": backup_result["cleanupCandidates"]

                })

    # --------------------------------------------------
    # Transaction Log Analysis
    # --------------------------------------------------

    for mount in mounts:

        mount_name = mount["name"].upper()

        if "LOG_MP" in mount_name:

            log_result = analyze_log_mount(mount)

            if log_result["priority"] != "Healthy":

                recommendations.append({

                    "category": "Transaction Log",

                    "priority": log_result["priority"],

                    "mount": mount["name"],

                    "title": "Large Transaction Log Files",

                    "description": log_result["message"],

                    "estimatedRecoveryGB": log_result["estimatedRecoverableGB"],

                    "details": log_result["largeLogFiles"]

                })

    # --------------------------------------------------
    # Data File Analysis
    # --------------------------------------------------

    data_result = analyze_data_mounts(mounts)

    if data_result["priority"] != "Healthy":

        recommendations.append({

            "category": "Data Files",

            "priority": data_result["priority"],

            "mount": "DATA",

            "title": "Large Database Files",

            "description": data_result["message"],

            "estimatedRecoveryGB": data_result["estimatedRecoveryGB"],

            "details": data_result["movementCandidates"]

        })

    # --------------------------------------------------
    # Movement Recommendations
    # --------------------------------------------------

    movement_result = analyze_file_movements(mounts)

    if movement_result["priority"] != "Healthy":

        recommendations.append({

            "category": "Storage Balancing",

            "priority": movement_result["priority"],

            "mount": "DATA",

            "title": "Recommended File Movements",

            "description": movement_result["message"],

            "estimatedRecoveryGB": 0,

            "details": movement_result["recommendations"]

        })

    # --------------------------------------------------
    # Sort Recommendations
    # --------------------------------------------------

    priority_order = {

        "Critical": 1,

        "Warning": 2,

        "Healthy": 3

    }

    recommendations.sort(

        key=lambda x: priority_order.get(

            x["priority"],

            99

        )

    )

    # --------------------------------------------------
    # Attach to Dashboard Data
    # --------------------------------------------------

    data["recommendations"] = recommendations

    return data