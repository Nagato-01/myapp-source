from flask import Flask, jsonify
import os
import socket
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "message": "GitOps Demo App",
        "version": os.getenv('APP_VERSION', '1.0.0'),
        "hostname": socket.gethostname(),
        "timestamp": datetime.now().isoformat()
    })

@app.route('/health')
def health():
    return jsonify({"status": "healthy"}), 200

@app.route('/version')
def version():
    return jsonify({
        "version": os.getenv('APP_VERSION', '1.0.0'),
        "build": os.getenv('BUILD_NUMBER', 'local')
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=False)