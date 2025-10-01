from flask import Flask, render_template, request, jsonify
import datetime
import csv
import os

app = Flask(__name__)

DATA_FILE = "attendance.csv"

COMPANY_LAT = 30.0444
COMPANY_LON = 31.2357
RADIUS = 0.01

if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Action", "Time", "Latitude", "Longitude", "IP"])

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/mark", methods=["POST"])
def mark():
    name = request.form.get("name")
    action = request.form.get("action")
    lat = float(request.form.get("latitude", 0))
    lon = float(request.form.get("longitude", 0))
    user_ip = request.remote_addr
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    if abs(lat - COMPANY_LAT) > RADIUS or abs(lon - COMPANY_LON) > RADIUS:
        return jsonify({"status": "error", "message": "⚠️ You are not inside company location!"})

    with open(DATA_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([name, action, now, lat, lon, user_ip])

    return jsonify({"status": "success", "message": f"✅ {action.upper()} recorded for {name} at {now}"})

if __name__ == "__main__":
    app.run(debug=True)
