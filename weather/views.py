from django.shortcuts import render
import requests

def index(request):
    city = ""
    data = {}

    if request.method == "POST":
        city = request.POST.get("city")

        response = requests.get(
            f"https://wttr.in/{city}?format=j1"
        ).json()

        data = {
            "temp": response["current_condition"][0]["temp_C"],
            "humidity": response["current_condition"][0]["humidity"],
            "pressure": response["current_condition"][0]["pressure"],
        }

    return render(request, "index.html", {
        "city": city,
        "data": data
    })