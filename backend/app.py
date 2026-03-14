from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)


def determine_status(gpa: float, year: int) -> str:
    """Determine student academic status based on GPA."""
    if gpa >= 3.7:
        return "Dean's List"
    elif gpa >= 3.0:
        return "Good Standing"
    elif gpa >= 2.0:
        return "Satisfactory"
    else:
        return "Academic Probation"


@app.route("/process", methods=["POST"])
def process_form():
    """Process student registration form data from the Express frontend."""
    data = request.get_json()

    if not data:
        return jsonify({"error": "No JSON data received"}), 400

    # Validate required fields
    required_fields = ["first_name", "last_name", "email", "age", "gpa", "department", "year"]
    missing = [f for f in required_fields if not data.get(f)]
    if missing:
        return jsonify({"error": f"Missing required fields: {', '.join(missing)}"}), 422

    try:
        age = int(data["age"])
        gpa = float(data["gpa"])
        year = int(data["year"])
    except (ValueError, TypeError) as e:
        return jsonify({"error": f"Invalid data types: {str(e)}"}), 422

    # Validate ranges
    if not (0.0 <= gpa <= 4.0):
        return jsonify({"error": "GPA must be between 0.0 and 4.0"}), 422
    if not (16 <= age <= 100):
        return jsonify({"error": "Age must be between 16 and 100"}), 422

    full_name = f"{data['first_name'].strip()} {data['last_name'].strip()}"
    status = determine_status(gpa, year)

    student = {
        "full_name": full_name,
        "first_name": data["first_name"].strip(),
        "last_name": data["last_name"].strip(),
        "email": data["email"].strip().lower(),
        "age": age,
        "gpa": round(gpa, 2),
        "department": data["department"],
        "year": year,
        "bio": data.get("bio", "").strip(),
        "status": status,
    }

    response = {
        "success": True,
        "message": f"Welcome, {full_name}! Your registration has been received.",
        "student": student,
        "processed_by": "v1.0",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }

    return jsonify(response), 200


@app.route("/health", methods=["GET"])
def health():
    """Health check endpoint."""
    return jsonify({"status": "ok", "service": "backend", "timestamp": datetime.now().isoformat()}), 200


@app.route("/", methods=["GET"])
def index():
    return jsonify({"message": "Flask backend is running. POST to /process to submit data."}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
