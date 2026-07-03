def analyze_file_movements(mounts):

    result = {

        "recommendations": [],

        "priority": "Healthy",

        "message": "No file movement required."

    }

    # ------------------------------------------
    # Separate DATA mount points
    # ------------------------------------------

    data_mounts = []

    for mount in mounts:

        if "DATA_MP" in mount["name"].upper():

            data_mounts.append(mount)

    if len(data_mounts) < 2:

        return result

    # ------------------------------------------
    # Sort by Usage
    # ------------------------------------------

    overloaded = sorted(

        data_mounts,

        key=lambda x: x["usedPercent"],

        reverse=True

    )

    free_mounts = sorted(

        data_mounts,

        key=lambda x: x["free"],

        reverse=True

    )

    # ------------------------------------------
    # Analyze overloaded mounts
    # ------------------------------------------

    for source in overloaded:

        if source["usedPercent"] < 75:
            continue

        destination = None

        for candidate in free_mounts:

            if candidate["name"] == source["name"]:
                continue

            if candidate["free"] > 5:

                destination = candidate

                break

        if destination is None:
            continue

        files = sorted(

            source["files"],

            key=lambda x: x["SizeGB"],

            reverse=True

        )

        for file in files:

            if file["Extension"].lower() not in [".mdf", ".ndf"]:
                continue

            if file["SizeGB"] > destination["free"]:
                continue

            new_source_used = round(

                source["used"] - file["SizeGB"],

                2

            )

            new_source_percent = round(

                (new_source_used / source["capacity"]) * 100,

                1

            )

            new_dest_used = round(

                destination["used"] + file["SizeGB"],

                2

            )

            new_dest_percent = round(

                (new_dest_used / destination["capacity"]) * 100,

                1

            )

            result["recommendations"].append({

                "database": file["Name"],

                "moveFrom": source["name"],

                "moveTo": destination["name"],

                "fileSizeGB": file["SizeGB"],

                "currentUsage": source["usedPercent"],

                "predictedSourceUsage": new_source_percent,

                "predictedDestinationUsage": new_dest_percent,

                "confidence": 98,

                "reason": "Destination mount has sufficient free capacity."

            })

            break

    count = len(result["recommendations"])

    if count == 0:

        result["priority"] = "Healthy"

        result["message"] = "No movement recommendations."

    elif count <= 2:

        result["priority"] = "Warning"

        result["message"] = f"{count} movement recommendation(s) available."

    else:

        result["priority"] = "Critical"

        result["message"] = "Multiple overloaded data mounts detected."

    return result