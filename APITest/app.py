from flask import Flask, request, jsonify

app = Flask(__name__)

# Sample employee database
employees = [
    {"id": 1, "name": "John", "department": "IT"},
    {"id": 2, "name": "David", "department": "HR"}
]


# GET API - Welcome message
@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Employee Microservice is running"})


# GET API - Fetch all employees
@app.route("/employees", methods=["GET"])
def get_employees():
    return jsonify(employees), 200


# GET API - Fetch employee by ID
@app.route("/employees/<int:emp_id>", methods=["GET"])
def get_employee(emp_id):
    for employee in employees:
        if employee["id"] == emp_id:
            return jsonify(employee), 200

    return jsonify({"message": "Employee not found"}), 404


# POST API - Add new employee
@app.route("/employees", methods=["POST"])
def add_employee():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"message": "Valid JSON object required"}), 400

    if not isinstance(data.get("name"), str) or not data["name"].strip():
        return jsonify({"message": "Employee name is required"}), 400

    if not isinstance(data.get("department"), str) or not data["department"].strip():
        return jsonify({"message": "Department is required"}), 400

    new_employee = {
        "id": max((emp["id"] for emp in employees), default=0) + 1,
        "name": data["name"],
        "department": data["department"]
    }

    employees.append(new_employee)

    return jsonify(new_employee), 201


# Start microservice
if __name__ == "__main__":
    app.run(port=5000, debug=True)
