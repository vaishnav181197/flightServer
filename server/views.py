import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response
from datetime import datetime

API_KEY = "3824641de910e2c6ae4d0107048f6ece"

@api_view(["GET"])
def flight_data(request):
    #fetch query parameters for origin and destination
    # default to SYD to MEL if not provided
    origin = request.GET.get("origin", "SYD")
    destination = request.GET.get("destination", "MEL")

    url = f"http://api.aviationstack.com/v1/flights?access_key={API_KEY}&dep_iata={origin}&arr_iata={destination}"

    res = requests.get(url).json()

    if "data" in res:
        flights = res["data"]

        # Extract trends
        trend = []
        for f in flights[:20]:  # limit for free tier
            dep_time = f.get("departure", {}).get("scheduled")
            airline = f.get("airline", {}).get("name")
            flight_no = f.get("flight", {}).get("iata")
            if dep_time:
                trend.append({
                    "date": dep_time.split("T")[0],
                    "airline": airline,
                    "flight_no": flight_no
                })

        # Count flights per day
        counts = {}
        for t in trend:
            counts[t["date"]] = counts.get(t["date"], 0) + 1
        summary = {
            "total_flights": len(flights),
            "days_tracked": len(counts),
            "busiest_day": max(counts, key=counts.get) if counts else None
        }

        return Response({"summary": summary, "trends": counts, "sample": trend})

    return Response({"error": "No data available"})