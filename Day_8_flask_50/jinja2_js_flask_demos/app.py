from flask import Flask, render_template, jsonify, request, url_for
from datetime import datetime
import random

app = Flask(__name__)

USERS = [
    {"id": 1, "name": "Mugunthan", "score": 92},
    {"id": 2, "name": "Arivu", "score": 85},
    {"id": 3, "name": "Priya", "score": 78}
]

@app.route('/')
def index():
    return render_template('index.html', users=USERS, user_id=USERS[0]['id'])

@app.route('/api/users')
def api_users():
    return jsonify({"users": USERS})

@app.route('/api/user/<int:user_id>')
def api_user(user_id):
    user = next((u for u in USERS if u['id'] == user_id), None)
    if user:
        return jsonify(user)
    return jsonify({"error": "User not found"}), 404

@app.route('/api/update_score', methods=['POST'])
def api_update_score():
    data = request.get_json()
    user_id = data.get('user_id')
    new_score = data.get('score')
    for u in USERS:
        if u['id'] == user_id:
            u['score'] = new_score
            return jsonify({"success": True, "user": u})
    return jsonify({"success": False, "error": "User not found"}), 404

if __name__ == '__main__':
    app.run(debug=True)
