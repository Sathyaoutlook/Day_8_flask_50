from flask import Flask, jsonify, request, make_response
from datetime import datetime, timedelta
import random

app = Flask(__name__)
app_version = "1.0.0"
start_time = datetime.now()

USERS = [
    {"id": 1, "name": "Mugunthan", "email": "mugu.7533@gmail.com"},
    {"id": 2, "name": "Arivu", "email": "arivu@example.com"},
    {"id": 3, "name": "Priya", "email": "priya@example.com"}
]

PRODUCTS = [
    {"id": 1, "name": "Laptop", "price": 50000, "stock": True},
    {"id": 2, "name": "Mouse", "price": 700, "stock": False},
    {"id": 3, "name": "Keyboard", "price": 1200, "stock": True},
    {"id": 4, "name": "Monitor", "price": 9000, "stock": True}
]

@app.route('/api/time')
def api_time():
    return jsonify({"time": datetime.now().strftime('%Y-%m-%d %H:%M:%S')})

@app.route('/api/users')
def api_users():
    page = int(request.args.get('page', 1))
    limit = int(request.args.get('limit', 2))
    offset = (page - 1) * limit
    paginated = USERS[offset:offset+limit]
    resp = make_response(jsonify({"users": paginated, "page": page, "total": len(USERS)}))
    resp.headers['X-Custom-Header'] = 'DemoHeader'
    return resp

@app.route('/api/random')
def api_random():
    if random.choice([True, False]):
        return jsonify({"number": random.randint(1, 100)})
    return jsonify({"message": random.choice(["Hello!", "Good luck!", "Have a nice day!"])}), 200

@app.route('/api/status')
def api_status():
    uptime = str(datetime.now() - start_time).split('.')[0]
    return jsonify({"status": "ok", "uptime": uptime, "app_version": app_version})

@app.route('/api/products')
def api_products():
    return jsonify({"products": PRODUCTS})

@app.route('/api/greet')
def api_greet():
    name = request.args.get('name', 'Guest')
    return jsonify({"greeting": f"Hello, {name}!"})

@app.route('/api/error')
def api_error():
    return jsonify({"error": "Resource not found"}), 404

@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": "Not found"}), 404

@app.errorhandler(500)
def server_error(e):
    return jsonify({"error": "Internal Server Error"}), 500

if __name__ == '__main__':
    app.run(debug=True)
