"""Rule-based activity risk analysis; safety decisions are not delegated to AI."""


class ActivityRiskAnalyzer:
    # Short safety note shown for each activity. The keys double as the list
    # of activities offered in the app's dropdown (see ACTIVITIES below).
    ACTIVITY_NOTES = {
        "Football": "Consider heat, rain, slippery ground and lightning.",
        "Jogging": "Avoid extreme heat and lightning; carry water.",
        "Farming": "Check rainfall, soil conditions and local agricultural advice.",
        "Picnic": "Consider rain, wind, shade and safe shelter.",
        "Travelling": "Check road conditions and official travel advisories.",
        "Outdoor event": "Have shelter and a weather contingency plan.",
        "Hiking": "Check trail conditions, carry water and tell someone your route.",
        "Cycling": "Wear a helmet and avoid wet or windy roads.",
    }
    ACTIVITIES = list(ACTIVITY_NOTES)

    def analyze(self, forecast, activity: str) -> dict:
        reasons = []
        temp = forecast.temperature
        rain = forecast.precipitation_probability
        wind = forecast.wind_speed
        code = forecast.weather_code

        thunderstorm = code in {95, 96, 99}
        heavy_rain = code in {65, 82}

        if thunderstorm:
            reasons.append("Thunderstorm forecast: postpone outdoor activity and seek shelter.")
        if heavy_rain or rain >= 80:
            reasons.append("High rain risk; surfaces may be slippery and visibility may be reduced.")
        if temp >= 38:
            reasons.append("Very high temperature; heat illness is a concern.")
        if wind >= 50:
            reasons.append("Strong winds may make outdoor activity unsafe.")

        if not reasons:
            if temp >= 34 or rain >= 50 or wind >= 30:
                level = "Manageable"
                reasons.append("Conditions may be workable with precautions and monitoring.")
            else:
                level = "Safe"
                reasons.append(
                    "No major risk trigger in this simplified rule set; "
                    "continue checking local alerts."
                )
        else:
            level = "Avoid" if thunderstorm or temp >= 40 or wind >= 60 else "Risky"

        activity_note = self.ACTIVITY_NOTES.get(activity, "Use activity-specific precautions.")

        return {
            "activity": activity,
            "risk": level,
            "reasons": reasons,
            "activity_note": activity_note,
        }
