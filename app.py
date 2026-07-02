from flask import Flask, render_template, jsonify
import platform
import datetime
import random

app = Flask(__name__)

start_time = datetime.datetime.now()

@app.route('/')
def home():
    uptime = datetime.datetime.now() - start_time
    system_info = {
        'os': platform.system(),
        'release': platform.release(),
        'python_version': platform.python_version(),
        'uptime': str(uptime).split('.')[0]
    }
    return render_template('index.html', info=system_info)

@app.route('/api/stats')
def stats():
    # Simulated dynamic stats for the dashboard
    return jsonify({
        'cpu': round(random.uniform(5.0, 25.0), 1),
        'memory': round(random.uniform(40.0, 60.0), 1),
        'network': round(random.uniform(1.0, 10.0), 2)
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
