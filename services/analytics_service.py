from services.config_service import get_thresholds


def get_mount_health(mount):

    thresholds = get_thresholds()

    healthy_limit = thresholds["Healthy"]
    warning_limit = thresholds["Warning"]

    usage = mount["usedPercent"]

    mount_name = mount["name"].upper()

    # -----------------------------------------
    # Determine Health
    # -----------------------------------------

    if usage >= warning_limit:

        status = "Critical"
        color = "#ef4444"
        health_score = 25

    elif usage >= healthy_limit:

        status = "Warning"
        color = "#f59e0b"
        health_score = 65

    else:

        status = "Healthy"
        color = "#22c55e"
        health_score = 100

    # -----------------------------------------
    # AI Recommendation Based on Mount Type
    # -----------------------------------------

    recommendation = "No action required."

    if status == "Critical":

        if "DATA" in mount_name:

            recommendation = (
                "Move large MDF/NDF files to another data mount "
                "or extend storage immediately."
            )

        elif "LOG_MP" == mount_name:

            recommendation = (
                "Take transaction log backups, investigate log growth "
                "and shrink the log if appropriate."
            )

        elif "SQLBACKUPS" in mount_name:

            recommendation = (
                "Delete obsolete FULL/DIFF backups based on the configured "
                "retention policy."
            )

        elif "LOG_BACKUP" in mount_name:

            recommendation = (
                "Delete old transaction log backups after verifying "
                "the backup chain."
            )

        else:

            recommendation = (
                "Immediate administrator action required."
            )

    elif status == "Warning":

        if "DATA" in mount_name:

            recommendation = (
                "Review database growth and consider moving large MDF files."
            )

        elif "LOG_MP" == mount_name:

            recommendation = (
                "Monitor log growth and verify transaction log backups."
            )

        elif "SQLBACKUPS" in mount_name:

            recommendation = (
                "Review backup retention and delete obsolete backups."
            )

        elif "LOG_BACKUP" in mount_name:

            recommendation = (
                "Review transaction log backup retention."
            )

        else:

            recommendation = (
                "Monitor storage usage."
            )

    else:

        if "DATA" in mount_name:

            recommendation = (
                "Data mount is healthy."
            )

        elif "LOG_MP" == mount_name:

            recommendation = (
                "Log mount operating normally."
            )

        elif "SQLBACKUPS" in mount_name:

            recommendation = (
                "Backup storage healthy."
            )

        elif "LOG_BACKUP" in mount_name:

            recommendation = (
                "Transaction log backup storage healthy."
            )

        else:

            recommendation = (
                "No action required."
            )

    return {

        "status": status,

        "color": color,

        "healthScore": health_score,

        "recommendation": recommendation

    }


def analyze_storage(data):

    for mount in data["mounts"]:

        health = get_mount_health(mount)

        mount["status"] = health["status"]
        mount["color"] = health["color"]
        mount["healthScore"] = health["healthScore"]
        mount["recommendation"] = health["recommendation"]

    return data