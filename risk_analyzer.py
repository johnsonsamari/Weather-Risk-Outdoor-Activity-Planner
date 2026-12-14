# MEMBER 2: Activity Risk Analyzer
# Evaluates forecast conditions and assigns a risk level to an outdoor activity.

class ActivityRiskAnalyzer:
    ACTIVITIES = [
        "Football", "Jogging", "Farming", "Picnic", "Travelling",
        "Outdoor Event", "Cycling", "Hiking"
    ]

    def analyze(self, forecast, activity: str) -> dict:
        activity = activity.strip().title()
        if activity not in self.ACTIVITIES:
            raise ValueError("Please choose an activity from the available list.")

        score = 0
        reasons = []

        if forecast.temperature >= 35:
            score += 3
            reasons.append("Very high temperature may cause heat stress.")
        elif forecast.temperature >= 30:
            score += 1
            reasons.append("Warm conditions: take breaks and drink water.")

        if forecast.precipitation_probability >= 70:
            score += 3
            reasons.append("High chance of rain; wet conditions may affect safety.")
        elif forecast.precipitation_probability >= 40:
            score += 1
            reasons.append("Some chance of rain; consider carrying protection.")

        if forecast.wind_speed >= 40:
            score += 3
            reasons.append("Strong wind may make outdoor activity unsafe.")
        elif forecast.wind_speed >= 25:
            score += 1
            reasons.append("Wind may affect comfort or control during activity.")

        if forecast.uv_index >= 8:
            score += 2
            reasons.append("Very high UV exposure; use sun protection.")
        elif forecast.uv_index >= 6:
            score += 1
            reasons.append("High UV exposure; limit direct sun.")

        # Activities with greater exposure or physical exertion need extra caution.
        if activity in {"Football", "Jogging", "Cycling", "Hiking"} and forecast.temperature >= 30:
            score += 1
            reasons.append("This activity involves physical effort in warm weather.")

        if score >= 6:
            category = "Avoid"
        elif score >= 3:
            category = "Risky"
        elif score >= 1:
            category = "Manageable"
        else:
            category = "Safe"

        if not reasons:
            reasons.append("No major risk indicators were detected in this forecast.")

        return {"activity": activity, "risk": category, "score": score, "reasons": reasons}
