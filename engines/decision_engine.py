from datetime import datetime


def build_ai_decisions(data):

    summary = data["summary"]

    recommendations = data.get("recommendations", [])

    forecast = data.get("forecast", [])

    file_analysis = data.get("fileAnalysis", {})

    decisions = []

    risk_score = 0

    # ------------------------------------
    # Mount Health
    # ------------------------------------

    risk_score += summary["critical"] * 20
    risk_score += summary["warning"] * 10

    # ------------------------------------
    # Cleanup Candidates
    # ------------------------------------

    risk_score += min(
        summary["cleanupCandidates"],
        20
    )

    # ------------------------------------
    # Large Log Files
    # ------------------------------------

    large_logs = len(
        file_analysis.get(
            "largeLogFiles",
            []
        )
    )

    risk_score += large_logs * 5

    # ------------------------------------
    # Forecast Risk
    # ------------------------------------

    for item in forecast:

        days = item["predictedFullInDays"]

        if days <= 3:

            risk_score += 20

        elif days <= 7:

            risk_score += 10

    # ------------------------------------
    # AI Recommendations
    # ------------------------------------

    for rec in recommendations:

        decisions.append({

            "title": rec["title"],

            "severity": rec["priority"],

            "category": rec["category"],

            "description": rec["description"],

            "confidence": 98,

            "estimatedRecoveryGB": rec.get(
                "estimatedRecoveryGB",
                0
            ),

            "automationReady": True,

            "generatedOn": datetime.now().strftime(
                "%d-%b-%Y %H:%M"
            )

        })

    # ------------------------------------
    # Forecast Alerts
    # ------------------------------------

    for item in forecast:

        if item["predictedFullInDays"] <= 3:

            decisions.append({

                "title": f'{item["mount"]} nearing capacity',

                "severity": "Critical",

                "category": "Forecast",

                "description": (
                    f'{item["mount"]} is predicted to '
                    f'become full within '
                    f'{item["predictedFullInDays"]} days.'
                ),

                "confidence": 95,

                "estimatedRecoveryGB": 0,

                "automationReady": False,

                "generatedOn": datetime.now().strftime(
                    "%d-%b-%Y %H:%M"
                )

            })

    risk_score = min(risk_score, 100)

    if risk_score >= 75:

        overall = "Critical"

    elif risk_score >= 40:

        overall = "Warning"

    else:

        overall = "Healthy"

    data["decisionEngine"] = {

        "riskScore": risk_score,

        "environmentStatus": overall,

        "generatedOn": datetime.now().strftime(
            "%d-%b-%Y %H:%M"
        ),

        "totalInsights": len(decisions),

        "insights": decisions

    }

    return data