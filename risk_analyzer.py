"""Rule-based activity risk analysis; safety decisions are not delegated to AI."""
class ActivityRiskAnalyzer:
    def analyze(self, activity: str, forecast) -> dict:
        reasons = []
        temp = forecast.temperature_c
        rain = forecast.precipitation_probability
        wind = forecast.wind_speed_kmh
        code = forecast.weather_code
        thunderstorm = code in {95,96,99}
        heavy_rain = code in {65,82}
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
                reasons.append("No major risk trigger in this simplified rule set; continue checking local alerts.")
        else:
            level = "Avoid" if thunderstorm or temp >= 40 or wind >= 60 else "Risky"
        activity_note = {
            "Football":"Consider heat, rain, slippery ground and lightning.",
            "Jogging":"Avoid extreme heat and lightning; carry water.",
            "Farming":"Check rainfall, soil conditions and local agricultural advice.",
            "Picnic":"Consider rain, wind, shade and safe shelter.",
            "Travelling":"Check road conditions and official travel advisories.",
            "Outdoor event":"Have shelter and a weather contingency plan."
        }.get(activity, "Use activity-specific precautions.")
        return {"level":level,"reasons":reasons,"activity_note":activity_note}
