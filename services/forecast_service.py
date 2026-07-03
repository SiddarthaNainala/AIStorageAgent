def generate_forecast(data):

    forecasts = []

    DAILY_GROWTH = 2

    for mount in data["mounts"]:

        current = mount["usedPercent"]

        remaining = max(0, 100 - current)

        if remaining == 0:

            days = 0

        else:

            days = round(remaining / DAILY_GROWTH)

        forecasts.append({

            "mount": mount["name"],

            "currentUsage": current,

            "predictedFullInDays": days

        })

    data["forecast"] = forecasts

    return data