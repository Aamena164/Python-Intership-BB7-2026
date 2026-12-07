from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/api/status')
def api_status():
    return {
        "status": "active",
        "uptime": "24h",
        "version": 1.0
    }

if __name__ == '__main__':
    app.run(debug=True)
