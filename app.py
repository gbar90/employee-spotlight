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

achievement_quotes = [
    "for their exceptional leadership and innovative solutions",
    "for going above and beyond in customer support",
    "for outstanding teamwork and collaboration",
    "for implementing creative solutions to complex problems",
    "for maintaining high quality standards consistently",
    "for mentoring and supporting team members",
    "for driving significant process improvements",
    "for exceptional project management skills",
    "for bringing positive energy to the workplace",
    "for demonstrating remarkable problem-solving abilities"
]

@app.route('/update_team', methods=['POST'])
def update_team():
    global employees
    new_employees = request.json.get('employees', [])
    if new_employees:
        employees = new_employees
        return jsonify({'status': 'success', 'employees': employees})
    return jsonify({'error': 'Invalid data'}), 400

@app.route('/')
def index():
    return render_template('index.html', employees=employees, winners=winners_history)

@app.route('/select_winner')
def select_winner():
    if not employees:
        return jsonify({'error': 'No employees available'}), 400
    
    winner = random.choice(employees)
    quote = random.choice(achievement_quotes)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    winners_history.insert(0, {
        'name': winner,
        'date': timestamp,
        'quote': quote
    })
    
    # Keep only last 10 winners
    if len(winners_history) > 10:
        winners_history.pop()
    
    return jsonify({
        'winner': winner,
        'quote': quote,
        'timestamp': timestamp
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
