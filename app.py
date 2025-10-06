# from flask import Flask, render_template, jsonify
# import requests
# from datetime import datetime, timedelta

# app = Flask(__name__)

# # Delhi coordinates
# LATITUDE = 28.6519
# LONGITUDE = 77.2315

# def fetch_rainfall(days: int):
#     today = datetime.utcnow().date()
#     start_date = today - timedelta(days=days-1)
#     url = f"https://archive-api.open-meteo.com/v1/archive?latitude={LATITUDE}&longitude={LONGITUDE}&start_date={start_date}&end_date={today}&daily=precipitation_sum&timezone=auto"
#     print (url)
#     try:
#         r = requests.get(url, timeout=10)
#         r.raise_for_status()
#         data = r.json()
#         rainfall = data['daily']['precipitation_sum']
#     except Exception:
        
#         print(" check hello")
#         rainfall = [5, 10, 0, 8, 15, 3, 0][:days]
#     print (rainfall)
#     return rainfall

# @app.route("/")
# def index():
#     return render_template("index.html")

# @app.route("/rainfall/<period>")
# def rainfall(period):
#     mapping = {"week": 7, "month": 30, "halfyear": 180, "annual": 365}
#     days = mapping.get(period.lower(), 7)
#     data = fetch_rainfall(days)
#     return jsonify(data)

# if __name__ == "__main__":
#     app.run(host="0.0.0.0", port=5050, debug=True)





from flask import Flask, render_template, jsonify, request
import requests
from datetime import datetime, timedelta

app = Flask(__name__)
dlatitude = 28.6519
dlongitude = 77.2315

def geocode_location(location_name):
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={location_name}&count=1"
    print(url)
    try:
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        data = r.json()
        if "results" in data and len(data["results"]) > 0:
            print(data["results"][0]["latitude"], data["results"][0]["longitude"])
            return data["results"][0]["latitude"], data["results"][0]["longitude"]
    except:
        pass
   
    return dlatitude, dlongitude

def fetch_rainfall(lat, lon, days: int):
    today = datetime.utcnow().date()
    start_date = today - timedelta(days=days-1)
    url = f"https://archive-api.open-meteo.com/v1/archive?latitude={lat}&longitude={lon}&start_date={start_date}&end_date={today}&daily=precipitation_sum&timezone=auto"
    try:
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        data = r.json()
        rainfall = data['daily']['precipitation_sum']
    except Exception:
        rainfall = [round((i*3)%10 + 2,1) for i in range(days)]
    return rainfall

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/rainfall/<period>")
def rainfall(period):
    location = request.args.get("location", "Delhi")
    lat, lon = geocode_location(location)
    
    mapping = {"week":7, "month":30, "halfyear":180, "annual":365}
    days = mapping.get(period.lower(), 7)
    data = fetch_rainfall(lat, lon, days)
    return jsonify(data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050, debug=True)


