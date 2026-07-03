from services.storage_reader import read_storage
from models.storage_normalizer import normalize_storage
from services.analytics_service import analyze_storage
from services.file_analysis_service import analyze_files
from services.cleanup_service import build_cleanup_center
from services.recommendation_service import generate_recommendations
from services.forecast_service import generate_forecast
from engines.decision_engine import build_ai_decisions


def get_dashboard_data(environment="PROD", server=None):

    # Read selected server
    data = read_storage(environment, server)

    if data["status"] != "Success":
        return data

    data = normalize_storage(data)
    data = analyze_storage(data)
    data = analyze_files(data)
    data = build_cleanup_center(data)
    data = generate_recommendations(data)
    data = generate_forecast(data)

    mounts = data["mounts"]

    summary = {
        "environment": data.get("environment"),
        "server": data.get("server"),

        "totalCapacity": 0,
        "totalUsed": 0,
        "totalFree": 0,

        "critical": 0,
        "warning": 0,
        "healthy": 0,

        "totalFiles": 0,
        "totalBackups": 0,

        "largestFile": "",
        "largestFileSize": 0,

        "overallHealthScore": 100,
        "overallStatus": "Healthy",

        "estimatedRecoverableGB": 0,
        "cleanupCandidates": 0,

        "largestLogFile": "",
        "largestLogFileGB": 0
    }

    totalHealth = 0

    # -------------------------------------------------
    # Process Mounts
    # -------------------------------------------------

    for mount in mounts:

        summary["totalCapacity"] += mount["capacity"]
        summary["totalUsed"] += mount["used"]
        summary["totalFree"] += mount["free"]

        summary["totalFiles"] += mount["fileCount"]
        summary["totalBackups"] += mount["backupCount"]

        totalHealth += mount["healthScore"]

        if mount["largestFileSizeGB"] > summary["largestFileSize"]:

            summary["largestFileSize"] = mount["largestFileSizeGB"]
            summary["largestFile"] = mount["largestFile"]

        if mount["status"] == "Critical":

            summary["critical"] += 1

        elif mount["status"] == "Warning":

            summary["warning"] += 1

        else:

            summary["healthy"] += 1

    # -------------------------------------------------
    # File Analysis
    # -------------------------------------------------

    if "fileAnalysis" in data:

        fa = data["fileAnalysis"]

        summary["estimatedRecoverableGB"] = fa.get(
            "estimatedRecoverableGB",
            0
        )

        summary["cleanupCandidates"] = fa.get(
            "totalCleanupCandidates",
            0
        )

        if fa.get("largeLogFiles"):

            largest = max(
                fa["largeLogFiles"],
                key=lambda x: x["sizeGB"]
            )

            summary["largestLogFile"] = largest["name"]
            summary["largestLogFileGB"] = largest["sizeGB"]

    # -------------------------------------------------
    # Cleanup Center
    # -------------------------------------------------

    if "cleanupCenter" in data:

        cc = data["cleanupCenter"]

        summary["estimatedRecoverableGB"] = cc.get(
            "totalRecoverableGB",
            summary["estimatedRecoverableGB"]
        )

        summary["cleanupCandidates"] = cc.get(
            "obsoleteFiles",
            summary["cleanupCandidates"]
        )

    # -------------------------------------------------
    # Overall Health
    # -------------------------------------------------

    if len(mounts):

        summary["overallHealthScore"] = round(
            totalHealth / len(mounts),
            1
        )

    if summary["critical"] > 0:

        summary["overallStatus"] = "Critical"

    elif summary["warning"] > 0:

        summary["overallStatus"] = "Warning"

    else:

        summary["overallStatus"] = "Healthy"

    summary["totalCapacity"] = round(summary["totalCapacity"], 2)
    summary["totalUsed"] = round(summary["totalUsed"], 2)
    summary["totalFree"] = round(summary["totalFree"], 2)

    # Recoverable space cannot exceed used space
    summary["estimatedRecoverableGB"] = round(
        min(
            summary["estimatedRecoverableGB"],
            summary["totalUsed"]
        ),
        2
    )

    data["summary"] = summary

    data = build_ai_decisions(data)

    return data