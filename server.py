import os
from flask import Flask, jsonify, request

app = Flask(__name__)
squat_data = {"repCount": 0, "totalReps": 12, "lastUpdate": ""}

@app.route('/', methods=['GET'])
def get_root():
    return jsonify(message="Squat Rep Counter Server Running")

@app.route('/squat', methods=['GET'])
def get_squat_data():
    return jsonify(squat_data)

@app.route('/squat', methods=['POST'])
def update_squat_data():
    data = request.get_json()
    if "repCount" in data:
        squat_data["repCount"] = data["repCount"]
    if "totalReps" in data:
        squat_data["totalReps"] = data["totalReps"]
    if "lastUpdate" in data:
        squat_data["lastUpdate"] = data["lastUpdate"]
    print(f"Updated squat data: {squat_data}")
    return jsonify(success=True, data=squat_data)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port, debug=False)
