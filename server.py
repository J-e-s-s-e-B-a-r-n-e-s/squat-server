import os
from flask import Flask, jsonify, request

app = Flask(__name__)

# Now include all expected squat state keys with defaults
squat_data = {
    "repCount": 0,
    "totalReps": 12,
    "lastUpdate": "",
    "squatStage": "idle",
    "goDownCounter": 3,
    "liftUpCounter": 1,
    "squatInterrupted": False
}

@app.route('/', methods=['GET'])
def get_root():
    return jsonify(message="Squat Rep Counter Server Running")

@app.route('/squat', methods=['GET'])
def get_squat_data():
    # Always return ALL fields for the HUD to consume
    return jsonify({"data": squat_data, "success": True})

@app.route('/squat', methods=['POST'])
def update_squat_data():
    data = request.get_json()
    # Update only fields present in POST (but allow all keys)
    for key in squat_data:
        if key in data:
            squat_data[key] = data[key]
    print(f"Updated squat data: {squat_data}")
    return jsonify(success=True, data=squat_data)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port, debug=False)
