# MEMBER 3: Recommendation Engine and Input Validation
# Creates practical guidance based on the risk result and forecast.

from datetime import datetime


class RecommendationEngine:
    def recommend(self, forecast, risk_result: dict) -> dict:
        risk = risk_result["risk"]
        activity = risk_result["activity"]

        if risk == "Avoid":
            advice = [
                "Consider postponing the activity or moving it indoors.",
                "Check a fresh forecast before making another plan.",
            ]
            best_time = "Postpone if possible; today's forecast shows significant risk."
        elif risk == "Risky":
            advice = [
                "Consider shortening the activity or choosing a safer location.",
                "Avoid the hottest part of the day and monitor weather updates.",
                "Stop if anyone feels dizzy, weak, or unwell.",
            ]
            best_time = "Early morning or late afternoon may be more comfortable; reassess conditions."
        elif risk == "Manageable":
            advice = [
                "Carry water and take regular breaks.",
                "Use sunscreen, a hat, or suitable rain protection as needed.",
                "Keep checking conditions during the activity.",
            ]
            best_time = "Early morning or late afternoon is generally preferable."
        else:
            advice = [
                "Keep drinking water and use suitable sun protection.",
                "Bring basic supplies appropriate to the activity.",
                "Check the forecast again before leaving.",
            ]
            best_time = "The day appears generally suitable; choose a convenient daylight period."

        packing = ["Water bottle", "Phone", "Basic first-aid supplies"]
        if forecast.uv_index >= 6 or forecast.temperature >= 28:
            packing += ["Sunscreen", "Cap or hat"]
        if forecast.precipitation_probability >= 30:
            packing += ["Umbrella or raincoat"]
        if activity in {"Hiking", "Cycling"}:
            packing += ["Suitable footwear", "Activity safety equipment"]

        return {
            "best_time": best_time,
            "advice": advice,
            "packing_checklist": packing,
        }


def validate_location(location: str) -> str:
    cleaned = location.strip()
    if len(cleaned) < 2:
        raise ValueError("Enter a valid location with at least two characters.")
    return cleaned


def validate_date(date_text: str) -> str:
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
    except ValueError as exc:
        raise ValueError("Date must be in YYYY-MM-DD format.") from exc
    return date_text
