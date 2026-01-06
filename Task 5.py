def weather_summary(weather):
    if not weather:
        return {}

    # Find hottest day
    hottest = max(weather, key=lambda x: x["temp"])

    # Calculate average temperature
    avg_temp = round(
        sum(day["temp"] for day in weather) / len(weather), 2
    )

    # Count rainy days
    rainy_days = sum(1 for day in weather if day["rain"])

    # Summary dictionary
    summary = {
        "hottest_day": hottest["day"],
        "hottest_temp": hottest["temp"],
        "average_temperature": avg_temp,
        "rainy_days": rainy_days
    }

    return summary


# ---------------- Example Usage ----------------

weather = [
    {"day": "Mon", "temp": 32, "rain": False},
    {"day": "Tue", "temp": 35, "rain": True},
    {"day": "Wed", "temp": 30, "rain": False}
]

result = weather_summary(weather)
print(result)
