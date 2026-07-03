from services.config_service import get_backup_retention


def analyze_files(data):

    retention = get_backup_retention()

    analysis = {

        "largestFiles": [],

        "cleanupCandidates": [],

        "largeLogFiles": [],

        "estimatedRecoverableGB": 0,

        "totalCleanupCandidates": 0

    }

    for mount in data["mounts"]:

        mount_name = mount["name"]

        files = mount["files"]

        # ------------------------------------------
        # Largest Files
        # ------------------------------------------

        sorted_files = sorted(
            files,
            key=lambda x: x["SizeGB"],
            reverse=True
        )

        for file in sorted_files[:5]:

            analysis["largestFiles"].append({

                "mount": mount_name,

                "name": file["Name"],

                "sizeGB": file["SizeGB"],

                "extension": file["Extension"]

            })

        # ------------------------------------------
        # Backup Cleanup Candidates
        # ------------------------------------------

        for file in files:

            ext = file["Extension"].lower()

            if ext != ".bak":
                continue

            retention_days = 7

            file_name = file["Name"].upper()

            if "_FULL_" in file_name:

                retention_days = retention["FULL"]

            elif "_DIFF_" in file_name:

                retention_days = retention["DIFF"]

            elif "_LOG_" in file_name:

                retention_days = retention["LOG"]

            if file["DaysOld"] > retention_days:

                analysis["cleanupCandidates"].append({

                    "mount": mount_name,

                    "name": file["Name"],

                    "sizeGB": file["SizeGB"],

                    "daysOld": file["DaysOld"],

                    "retentionDays": retention_days,

                    "reason": f"Older than {retention_days} day retention."

                })

                analysis["estimatedRecoverableGB"] += file["SizeGB"]

        # ------------------------------------------
        # Large Log Files
        # ------------------------------------------

        for file in files:

            if file["Extension"].lower() == ".ldf":

                if file["SizeGB"] >= 5:

                    analysis["largeLogFiles"].append({

                        "mount": mount_name,

                        "name": file["Name"],

                        "sizeGB": file["SizeGB"]

                    })

    analysis["largestFiles"] = sorted(

        analysis["largestFiles"],

        key=lambda x: x["sizeGB"],

        reverse=True

    )[:10]

    analysis["estimatedRecoverableGB"] = round(

        analysis["estimatedRecoverableGB"],

        2

    )

    analysis["totalCleanupCandidates"] = len(

        analysis["cleanupCandidates"]

    )

    data["fileAnalysis"] = analysis

    return data