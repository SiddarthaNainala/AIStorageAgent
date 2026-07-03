from datetime import datetime


def calculate_mount_statistics(mount_name, files):

    total_used = round(

        sum(file["SizeGB"] for file in files),

        2

    )

    # Enterprise capacities

    capacities = {

        "DATA_MP_1": 1500,
        "DATA_MP_2": 1200,
        "DATA_MP_3": 1000,
        "DATA_MP_4": 800,
        "DATA_MP_5": 600,

        "LOG_MP_1": 500,
        "LOG_MP_2": 500,

        "SQLBACKUP_MP_1": 3000,
        "SQLBACKUP_MP_2": 3000,

        "LOGBACKUP_MP": 1500

    }

    capacity = capacities.get(

        mount_name,

        1000

    )

    free = round(

        capacity - total_used,

        2

    )

    used_percent = round(

        (total_used / capacity) * 100,

        2

    )

    largest = max(

        files,

        key=lambda x: x["SizeGB"]

    )

    oldest = max(

        files,

        key=lambda x: x["DaysOld"]

    )

    newest = min(

        files,

        key=lambda x: x["DaysOld"]

    )

    return {

        "name": mount_name,

        "capacity": capacity,

        "used": total_used,

        "free": free,

        "usedPercent": used_percent,

        "fileCount": len(files),

        "backupCount": len(

            [

                f

                for f in files

                if f["Extension"] in [".bak", ".trn"]

            ]

        ),

        "mdfCount": len(

            [

                f

                for f in files

                if f["Extension"] == ".mdf"

            ]

        ),

        "ndfCount": len(

            [

                f

                for f in files

                if f["Extension"] == ".ndf"

            ]

        ),

        "ldfCount": len(

            [

                f

                for f in files

                if f["Extension"] == ".ldf"

            ]

        ),

        "largestFile": largest["Name"],

        "largestFileSizeGB": largest["SizeGB"],

        "oldestFile": oldest["Name"],

        "newestFile": newest["Name"],

        "files": files

    }