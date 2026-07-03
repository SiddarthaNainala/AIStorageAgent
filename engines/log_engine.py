def analyze_log_mount(mount):

    result = {

        "largeLogFiles": [],

        "estimatedRecoverableGB": 0,

        "priority": "Healthy",

        "message": "Transaction log usage is healthy."

    }

    files = mount.get("files", [])

    for file in files:

        if file["Extension"].lower() != ".ldf":
            continue

        size = file["SizeGB"]

        # Thresholds
        if size >= 10:

            severity = "Critical"

        elif size >= 5:

            severity = "Warning"

        else:

            severity = "Healthy"

        if severity != "Healthy":

            recoverable = round(size * 0.40, 2)

            result["largeLogFiles"].append({

                "database": file["Name"].replace(".ldf", ""),

                "file": file["Name"],

                "sizeGB": size,

                "estimatedRecoverableGB": recoverable,

                "severity": severity,

                "recommendation": [

                    "Verify active transactions.",

                    "Verify recent LOG backups.",

                    "Check log reuse wait reason.",

                    "Shrink log only if free space is confirmed."

                ]

            })

            result["estimatedRecoverableGB"] += recoverable

    result["estimatedRecoverableGB"] = round(

        result["estimatedRecoverableGB"],

        2

    )

    count = len(result["largeLogFiles"])

    if count == 0:

        result["priority"] = "Healthy"

        result["message"] = "No oversized transaction log files detected."

    elif any(x["severity"] == "Critical" for x in result["largeLogFiles"]):

        result["priority"] = "Critical"

        result["message"] = f"{count} oversized transaction log file(s) detected."

    else:

        result["priority"] = "Warning"

        result["message"] = f"{count} large transaction log file(s) detected."

    return result