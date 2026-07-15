from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import os

# Cloudant Functions
from cloudant_db import (
    create_database,
    save_appointment,
    get_appointments
)

load_dotenv()

app = Flask(__name__)
CORS(app)

PORT = int(os.getenv("FLASK_PORT", 5000))


# -----------------------------
# Home
# -----------------------------
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "project": "MedBot",
        "version": "1.0",
        "status": "Running"
    })


# -----------------------------
# Health Check
# -----------------------------
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "success": True,
        "message": "Backend is running successfully."
    })


# -----------------------------
# Appointment API
# -----------------------------
@app.route("/appointment", methods=["POST"])
def appointment():

    data = request.get_json()

    if not data:
        return jsonify({
            "success": False,
            "message": "No JSON data received."
        }), 400

    required_fields = [
        "name",
        "phone",
        "department",
        "date",
        "time"
    ]

    missing = []

    for field in required_fields:
        if field not in data or str(data[field]).strip() == "":
            missing.append(field)

    if missing:
        return jsonify({
            "success": False,
            "message": "Missing required fields",
            "missing_fields": missing
        }), 400

    try:

        save_appointment(data)

        return jsonify({
            "success": True,
            "message": "Appointment saved successfully.",
            "appointment": data
        })

    except Exception as e:

        return jsonify({
            "success": False,
            "message": str(e)
        }), 500


# -----------------------------
# Get Appointments
# -----------------------------
@app.route("/appointments", methods=["GET"])
def appointments():

    try:

        appointments = get_appointments()

        return jsonify({
            "success": True,
            "count": len(appointments),
            "appointments": appointments
        })

    except Exception as e:

        return jsonify({
            "success": False,
            "message": str(e)
        }), 500


# -----------------------------
# Doctors API
# -----------------------------
@app.route("/doctors", methods=["GET"])
def doctors():

    return jsonify([
        {
            "name": "Dr. Raj Sharma",
            "department": "Cardiology",
            "experience": "10 Years"
        },
        {
            "name": "Dr. Amit Singh",
            "department": "Neurology",
            "experience": "8 Years"
        },
        {
            "name": "Dr. Rahul Gupta",
            "department": "Orthopedic",
            "experience": "12 Years"
        },
        {
            "name": "Dr. Neha Verma",
            "department": "Dental",
            "experience": "7 Years"
        },
        {
            "name": "Dr. Vivek Kumar",
            "department": "ENT",
            "experience": "9 Years"
        }
    ])


# -----------------------------
# Hospital Location
# -----------------------------
@app.route("/hospital-location", methods=["GET"])
def hospital_location():

    return jsonify({
        "hospital": "MedBot Hospital",
        "address": "Lucknow, Uttar Pradesh",
        "timing": "09:00 AM - 06:00 PM",
        "google_maps": "https://maps.google.com"
    })


# -----------------------------
# 404 Error
# -----------------------------
@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "success": False,
        "message": "API Not Found"
    }), 404


# -----------------------------
# 500 Error
# -----------------------------
@app.errorhandler(500)
def server_error(error):
    return jsonify({
        "success": False,
        "message": "Internal Server Error"
    }), 500


# -----------------------------
# Run Server
# -----------------------------
if __name__ == "__main__":

    create_database()

    app.run(
        host="0.0.0.0",
        port=PORT,
        debug=True
    )