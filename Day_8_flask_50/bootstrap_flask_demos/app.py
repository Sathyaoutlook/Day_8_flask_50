from flask import Flask, render_template, jsonify, request
from datetime import datetime
import random

app = Flask(__name__)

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

@app.route('/')
def index():
    return render_template('index.html', users=USERS, products=PRODUCTS)

@app.route('/api/users')
def api_users():
    return jsonify({"users": USERS})

@app.route('/api/products')
def api_products():
    return jsonify({"products": PRODUCTS})

@app.route('/api/login', methods=['POST'])
def api_login():
    data = request.get_json()
    if data.get('username') == 'admin' and data.get('password') == 'admin':
        return jsonify({"success": True, "message": "Login successful"})
    return jsonify({"success": False, "message": "Invalid credentials"}), 401

if __name__ == '__main__':
    app.run(debug=True)
