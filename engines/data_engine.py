def analyze_data_mounts(mounts):

    result = {

        "movementCandidates": [],

        "largestDatabaseFiles": [],

        "estimatedRecoveryGB": 0,

        "priority": "Healthy",

        "message": "Data mount utilization is healthy."

    }

    # -----------------------------------------
    # Analyze DATA Mounts
    # -----------------------------------------

    for mount in mounts:

        if "DATA_MP" not in mount["name"].upper():
            continue

        files = mount.get("files", [])

        # -------------------------------------
        # Sort database files by size
        # -------------------------------------

        db_files = []

        for file in files:

            ext = file["Extension"].lower()

            if ext in [".mdf", ".ndf"]:

                db_files.append(file)

        db_files.sort(

            key=lambda x: x["SizeGB"],

            reverse=True

        )

        # -------------------------------------
        # Store Largest Database Files
        # -------------------------------------

        for file in db_files[:5]:

            result["largestDatabaseFiles"].append({

                "database": file["Name"],

                "mount": mount["name"],

                "sizeGB": file["SizeGB"]

            })

        # -------------------------------------
        # Detect overloaded DATA mounts
        # -------------------------------------

        if mount["usedPercent"] >= 75:

            if len(db_files) > 0:

                largest = db_files[0]

                result["movementCandidates"].append({

                    "database": largest["Name"],

                    "mount": mount["name"],

                    "sizeGB": largest["SizeGB"],

                    "currentUsage": mount["usedPercent"],

                    "reason": "Largest file on high utilization mount."

                })

                result["estimatedRecoveryGB"] += largest["SizeGB"]

    # -----------------------------------------
    # Final Summary
    # -----------------------------------------

    result["estimatedRecoveryGB"] = round(

        result["estimatedRecoveryGB"],

        2

    )

    count = len(result["movementCandidates"])

    if count == 0:

        result["priority"] = "Healthy"

        result["message"] = "All DATA mount points are healthy."

    elif count <= 2:

        result["priority"] = "Warning"

        result["message"] = f"{count} data file movement candidate(s) detected."

    else:

        result["priority"] = "Critical"

        result["message"] = f"{count} overloaded DATA mount(s) detected."

    return result