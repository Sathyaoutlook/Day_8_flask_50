from flask import Flask, jsonify, request, render_template
from datetime import datetime
import random

app = Flask(__name__)

USERS = [
    {"id": 1, "name": "Mugunthan"},
    {"id": 2, "name": "Arivu"},
    {"id": 3, "name": "Priya"}
]

PRODUCTS = [
    {"id": 1, "name": "Laptop", "price": 50000, "stock": True},
    {"id": 2, "name": "Mouse", "price": 700, "stock": False},
    {"id": 3, "name": "Keyboard", "price": 1200, "stock": True},
    {"id": 4, "name": "Monitor", "price": 9000, "stock": True}
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/time')
def api_time():
    return jsonify({"time": datetime.now().strftime('%Y-%m-%d %H:%M:%S')})

@app.route('/api/users')
def api_users():
    return jsonify({"users": USERS})

@app.route('/api/products')
def api_products():
    return jsonify({"products": PRODUCTS})

@app.route('/api/random')
def api_random():
    return jsonify({"joke": random.choice(["Why did the chicken cross the road? To get to the other side!", "Knock knock! Who's there? Boo. Boo who? Don't cry, it's just a joke."])}), 200

@app.route('/api/submit', methods=['POST'])
def api_submit():
    data = request.get_json()
    return jsonify({"success": True, "received": data}), 201

@app.route('/api/put', methods=['PUT'])
def api_put():
    data = request.get_json()
    return jsonify({"success": True, "updated": data}), 200

@app.route('/api/error')
def api_error():
    return jsonify({"error": "Something went wrong!"}), 400

@app.route('/api/search')
def api_search():
    q = request.args.get('q', '').lower()
    suggestions = [u['name'] for u in USERS if q in u['name'].lower()]
    return jsonify({"suggestions": suggestions})

if __name__ == '__main__':
    app.run(debug=True)
