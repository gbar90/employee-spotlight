from flask import Flask, render_template, jsonify
import random
from datetime import datetime

app = Flask(__name__)

# Store employees and winners in memory
employees = [
    "Shivon", "Quyen", "Annie", "Bert", "Gianfranco",
    "Max", "G", "Soroush", "Andrew", "Jeff"
]

winners_history = []

@app.route('/')
def index():
    return render_template('index.html', employees=employees, winners=winners_history)

@app.route('/select_winner')
def select_winner():
    if not employees:
        return jsonify({'error': 'No employees available'}), 400
    
    winner = random.choice(employees)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    winners_history.insert(0, {'name': winner, 'date': timestamp})
    
    # Keep only last 10 winners
    if len(winners_history) > 10:
        winners_history.pop()
    
    return jsonify({
        'winner': winner,
        'timestamp': timestamp
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
