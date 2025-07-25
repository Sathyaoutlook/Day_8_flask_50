# Flask JSON API Demos

This project demonstrates serving a variety of JSON endpoints with Flask.

## Endpoints
- `/api/time`: Returns current server time
- `/api/users`: Returns list of users (supports pagination)
- `/api/random`: Returns a random number or message
- `/api/status`: Returns app status, uptime, and version
- `/api/products`: Returns product list
- `/api/greet?name=...`: Returns a greeting
- `/api/error`: Returns a JSON error
- Custom headers and error handling included

## Usage
```bash
pip install -r requirements.txt
python app.py
```
